# CBB scorecard

Generated 2026-12-22 10:51 UTC. 1930 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1231 on or after it (forward).**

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
sample ran **48.0% favourites** (n=1927) and **50.1% overs** (n=1930) and **72.1% moneyline favourites** (n=1722).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1231 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 50-69 | 42.0 | 37.7 | 4.3 | +15.96 | 13.4 | 0.32 | 38.7 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.3 | -12.0 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 6-7 | 46.2 | 38.7 | 7.4 | +1.34 | 10.3 | 2.18 | 76.9 | keep collecting (13/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.9 | -40.9 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1011-918 | 52.4 | 49.7 | 2.7 | -12.82 | -0.7 | 0.03 | 38.1 | no edge shown yet |
| rlm_ratio | both | 27-29 | 48.2 | 37.8 | 10.4 | +31.26 | 55.8 | 0.22 | 46.4 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 179-114 | 61.1 | 58.1 | 2.9 | -5.88 | -2.0 | -0.12 | 37.9 | no edge shown yet |
| sharp_gap | both | 142-123 | 53.6 | 49.7 | 3.9 | +18.44 | 7.0 | 0.06 | 39.6 | no edge shown yet |
| money_moving | both | 103-84 | 55.1 | 49.2 | 5.9 | +31.0 | 16.6 | 0.4 | 46.0 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.1 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 498-466 | 51.7 | 52.7 | -1.1 | -65.71 | -6.8 | 0.48 | 47.5 | DROP: below break-even |
| follow_move+money_level | both | 81-31 | 72.3 | 58.2 | 14.1 | +17.35 | 15.5 | 0.14 | 41.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 71-50 | 58.7 | 48.2 | 10.5 | +33.82 | 28.0 | 0.24 | 41.3 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 102-64 | 61.4 | 55.9 | 5.5 | +0.86 | 0.5 | -0.05 | 37.3 | no edge shown yet |
| follow_move+money_moving | both | 50-36 | 58.1 | 47.6 | 10.6 | +33.91 | 39.4 | 0.56 | 45.3 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 60-35 | 63.2 | 54.8 | 8.4 | +9.46 | 10.0 | 0.37 | 46.3 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 63.4 | -1.8 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 50-69 | 42.0 | 37.7 | 4.3 | +15.96 | 13.4 | 0.32 | 38.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 27-29 | 48.2 | 37.8 | 10.4 | +31.26 | 55.8 | 0.22 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-20 | 48.7 | 36.2 | 12.5 | +27.87 | 71.5 | -0.04 | 41.0 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | both | 22-26 | 45.8 | 37.5 | 8.4 | +24.78 | 51.6 | 0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 27-29 | 48.2 | 37.8 | 10.4 | +31.26 | 55.8 | 0.22 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 78-48 | 61.9 | 55.8 | 6.2 | +14.96 | 11.9 | 0.88 | 54.8 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-21 | 46.2 | 39.6 | 6.5 | +22.53 | 57.8 | 0.61 | 43.6 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-12 | 57.1 | 35.5 | 21.6 | +33.53 | 119.7 | 1.21 | 60.7 | keep collecting (28/30) |
| money_moving+sharp_gap | both | 63-50 | 55.8 | 47.0 | 8.8 | +36.3 | 32.1 | 0.47 | 48.7 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.1 | 7.0 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 56.7 | -1.7 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-9 | 43.8 | 40.8 | 2.9 | +2.43 | 15.2 | 0.95 | 62.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.6 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-4 | 55.6 | 40.9 | 14.7 | +3.43 | 38.1 | 1.64 | 66.7 | keep collecting (9/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.2 | -14.2 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 6-7 | 46.2 | 38.7 | 7.4 | +1.34 | 10.3 | 2.18 | 76.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-4 | 42.9 | 37.7 | 5.2 | +1.56 | 22.3 | 2.11 | 85.7 | keep collecting (7/30) |
| money_delta+sharp_gap | both | 4-7 | 36.4 | 36.3 | 0.1 | -0.53 | -4.8 | 2.57 | 90.9 | keep collecting (11/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.2 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.2 | 3.8 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.8 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.1 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.6 | 1.7 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.5 | 7.5 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.2 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 35.7 | 64.3 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.9 | -40.9 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 46.1 | -36.1 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-3 | 50.0 | 36.1 | 13.9 | +2.56 | 42.6 | 1.97 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 39.3 | 35.7 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.4 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 37.2 | -37.2 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.2 | -20.2 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-52 | 33.3 | 31.4 | 1.9 | +10.79 | 13.8 | 0.32 | 35.9 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 15.9 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 22-16 | 57.9 | 49.7 | 8.2 | +4.26 | 11.2 | 0.32 | 44.7 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.3 | -17.8 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.6 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-5 | 28.6 | 28.7 | -0.1 | -0.35 | -5.0 | 2.47 | 100.0 | keep collecting (7/30) |
| money_delta | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | keep collecting (4/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.9 | -40.9 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 369-318 | 53.7 | 48.9 | 4.9 | -5.46 | -0.8 | -0.07 | 39.7 | no edge shown yet |
| follow_move | spread | 280-263 | 51.6 | 50.4 | 1.2 | -1.19 | -0.2 | -0.02 | 30.4 | no edge shown yet |
| follow_move | total | 362-337 | 51.8 | 50.0 | 1.8 | -6.17 | -0.9 | 0.18 | 42.3 | no edge shown yet |
| rlm_ratio | moneyline | 15-21 | 41.7 | 31.0 | 10.6 | +28.22 | 78.4 | -0.1 | 38.9 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 12-6 | 66.7 | 49.6 | 17.0 | +5.04 | 28.0 | 0.61 | 61.1 | keep collecting (18/30) |
| money_level | moneyline | 107-50 | 68.2 | 65.1 | 3.1 | -7.24 | -4.6 | -0.18 | 38.9 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.0 | -9.0 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 66-55 | 54.5 | 50.3 | 4.2 | +4.84 | 4.0 | -0.08 | 38.0 | no edge shown yet |
| sharp_gap | moneyline | 80-61 | 56.7 | 49.5 | 7.2 | +23.88 | 16.9 | -0.19 | 39.0 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 59-50 | 54.1 | 50.0 | 4.1 | +3.88 | 3.6 | 0.29 | 39.4 | no edge shown yet |
| money_moving | moneyline | 53-40 | 57.0 | 48.4 | 8.6 | +29.32 | 31.5 | 0.42 | 49.5 | PROMOTE: beats break-even and its own base rate |
| money_moving | spread | 4-8 | 33.3 | 50.4 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 46-36 | 56.1 | 50.0 | 6.1 | +6.03 | 7.4 | 0.32 | 42.7 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.1 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.1 | 4.6 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 234-224 | 51.1 | 56.1 | -5.0 | -57.14 | -12.5 | 0.52 | 49.6 | DROP: below break-even |
| consensus_gap | spread | 114-93 | 55.1 | 49.3 | 5.8 | +5.28 | 2.6 | 0.29 | 40.6 | no edge shown yet |
| consensus_gap | total | 150-149 | 50.2 | 50.0 | 0.1 | -13.85 | -4.6 | 0.55 | 49.2 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 67.4 | 2.2 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-52 | 33.3 | 31.4 | 1.9 | +10.79 | 13.8 | 0.32 | 35.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-21 | 41.7 | 31.0 | 10.6 | +28.22 | 78.4 | -0.1 | 38.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 39-25 | 60.9 | 46.7 | 14.3 | +29.5 | 46.1 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+rlm_ratio | moneyline | 11-16 | 40.7 | 30.3 | 10.5 | +24.56 | 91.0 | -0.17 | 37.0 | keep collecting (27/30) |
| rlm_quiet+sharp_gap | moneyline | 12-18 | 40.0 | 30.1 | 9.9 | +23.6 | 78.7 | -0.08 | 36.7 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-21 | 41.7 | 31.0 | 10.6 | +28.22 | 78.4 | -0.1 | 38.9 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 48-24 | 66.7 | 60.1 | 6.6 | +11.99 | 16.7 | 0.78 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.5 | 13.1 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 59.9 | 6.0 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 33-14 | 70.2 | 59.5 | 10.7 | +5.92 | 12.6 | 0.49 | 46.8 | no edge shown yet |
| money_level+sharp_gap | moneyline | 62-28 | 68.9 | 60.9 | 8.0 | +0.56 | 0.6 | -0.27 | 35.6 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 34-26 | 56.7 | 44.3 | 12.4 | +33.89 | 56.5 | 0.47 | 51.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 47-12 | 79.7 | 65.5 | 14.1 | +5.38 | 9.1 | -0.04 | 35.6 | no edge shown yet |
| follow_move+money_moving | moneyline | 27-19 | 58.7 | 45.4 | 13.3 | +29.82 | 64.8 | 0.44 | 41.3 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | moneyline | 10-15 | 40.0 | 33.8 | 6.2 | +21.17 | 84.7 | 0.74 | 48.0 | keep collecting (25/30) |
| money_moving+rlm_ratio | moneyline | 12-9 | 57.1 | 30.7 | 26.4 | +32.89 | 156.6 | 1.09 | 57.1 | keep collecting (21/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-5 | 44.4 | 33.4 | 11.0 | +3.66 | 40.7 | 0.13 | 44.4 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.9 | -40.9 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-5 | 28.6 | 28.7 | -0.1 | -0.35 | -5.0 | 2.47 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-5 | 28.6 | 28.7 | -0.1 | -0.35 | -5.0 | 2.47 | 100.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.7 | 21.3 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.7 | 21.3 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.7 | 21.3 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 39.3 | 35.7 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.1 | -23.8 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 37.2 | -37.2 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.9 | -26.2 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.3 | -4.7 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 28.7 | 71.3 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 71.3 | -71.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.4 | 0.6 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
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
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.3 | -27.0 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.7 | 1.3 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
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
| follow_move+money_level | total | 30-15 | 66.7 | 50.2 | 16.4 | +12.3 | 27.3 | 0.31 | 51.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 30-20 | 60.0 | 49.9 | 10.1 | +7.55 | 15.1 | 0.52 | 50.0 | no edge shown yet |
| money_level+sharp_gap | total | 37-27 | 57.8 | 50.2 | 7.6 | +6.62 | 10.3 | 0.12 | 40.6 | no edge shown yet |
| follow_move+money_moving | total | 21-14 | 60.0 | 49.9 | 10.1 | +5.22 | 14.9 | 0.6 | 51.4 | no edge shown yet |
| money_level+money_moving | total | 26-16 | 61.9 | 50.3 | 11.6 | +7.63 | 18.2 | 0.12 | 45.2 | no edge shown yet |
| follow_move+rlm_quiet | total | 22-16 | 57.9 | 49.7 | 8.2 | +4.26 | 11.2 | 0.32 | 44.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 12-6 | 66.7 | 49.6 | 17.0 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.6 | 17.0 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 10-7 | 58.8 | 49.6 | 9.2 | +2.18 | 12.8 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 12-6 | 66.7 | 49.6 | 17.0 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.6 | 8.7 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.6 | 17.0 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 28-17 | 62.2 | 50.0 | 12.2 | +8.5 | 18.9 | 0.33 | 42.2 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 27-20 | 57.4 | 49.9 | 7.5 | +4.39 | 9.3 | 1.04 | 63.8 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.3 | -11.4 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.1 | -14.8 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.6 | -16.3 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.6 | -16.3 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.6 | 10.4 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-6 | 62.5 | 50.2 | 12.3 | +3.02 | 18.9 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.4 | -17.0 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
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
| rlm_quiet | both | 483-690 | 41.2 | 41.3 | -0.1 | -65.97 | -5.6 |  |  | no edge shown yet |
| pin_move | both | 946-930 | 50.4 | 49.3 | 1.1 | -4.76 | -0.3 |  |  | no edge shown yet |
| money_delta | both | 531-637 | 45.5 | 43.6 | 1.8 | -16.1 | -1.4 |  |  | no edge shown yet |
| pin_rlm | both | 241-316 | 43.3 | 40.7 | 2.6 | +1.24 | 0.2 |  |  | no edge shown yet |
| follow_move | both | 1478-1458 | 50.3 | 49.6 | 0.7 | -115.79 | -3.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 339-456 | 42.6 | 41.6 | 1.1 | -27.45 | -3.5 |  |  | no edge shown yet |
| money_level | both | 1947-1481 | 56.8 | 55.7 | 1.1 | -148.41 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | both | 1564-1703 | 47.9 | 48.1 | -0.2 | -212.17 | -6.5 |  |  | DROP: below break-even |
| money_moving | both | 1570-1699 | 48.0 | 48.3 | -0.3 | -212.34 | -6.5 |  |  | DROP: below break-even |
| pin_value | both | 662-614 | 51.9 | 49.3 | 2.6 | +15.73 | 1.2 |  |  | no edge shown yet |
| consensus_gap | both | 558-453 | 55.2 | 54.0 | 1.2 | -40.92 | -4.0 |  |  | no edge shown yet |
| follow_move+pin_move | both | 696-682 | 50.5 | 49.3 | 1.2 | +9.67 | 0.7 |  |  | no edge shown yet |
| money_delta+money_moving | both | 396-519 | 43.3 | 42.5 | 0.8 | -24.59 | -2.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 394-513 | 43.4 | 42.4 | 1.0 | -20.24 | -2.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1521-1659 | 47.8 | 48.1 | -0.3 | -201.45 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 392-222 | 63.8 | 61.2 | 2.6 | -6.6 | -1.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 483-690 | 41.2 | 41.3 | -0.1 | -65.97 | -5.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 250-286 | 46.6 | 42.6 | 4.0 | +41.2 | 7.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 186-132 | 58.5 | 55.3 | 3.2 | -3.19 | -1.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 784-580 | 57.5 | 56.1 | 1.3 | -48.68 | -3.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 994-860 | 53.6 | 53.2 | 0.4 | -103.97 | -5.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 988-859 | 53.5 | 53.1 | 0.4 | -104.98 | -5.7 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 236-219 | 51.9 | 52.0 | -0.1 | -17.62 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 140-106 | 56.9 | 53.4 | 3.5 | +13.28 | 5.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 171-155 | 52.5 | 48.5 | 3.9 | +18.73 | 5.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 236-221 | 51.6 | 51.5 | 0.2 | -16.97 | -3.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 752-812 | 48.1 | 47.9 | 0.2 | -73.0 | -4.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 240-190 | 55.8 | 49.9 | 5.9 | +34.58 | 8.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 749-820 | 47.7 | 47.7 | 0.0 | -78.69 | -5.0 |  |  | DROP: below break-even |
| money_level+pin_move | both | 473-415 | 53.3 | 53.5 | -0.2 | -34.28 | -3.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 335-308 | 52.1 | 50.4 | 1.7 | -15.8 | -2.5 |  |  | no edge shown yet |
| money_moving+pin_move | both | 499-523 | 48.8 | 47.7 | 1.2 | +3.54 | 0.3 |  |  | no edge shown yet |
| money_moving+pin_value | both | 303-291 | 51.0 | 48.6 | 2.4 | +6.96 | 1.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 307-277 | 52.6 | 49.9 | 2.6 | -2.67 | -0.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 492-532 | 48.0 | 47.5 | 0.6 | -8.62 | -0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 307-299 | 50.7 | 48.7 | 1.9 | +2.4 | 0.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 259-335 | 43.6 | 43.4 | 0.2 | -36.68 | -6.2 |  |  | no edge shown yet |
| money_delta+pin_move | both | 180-198 | 47.6 | 44.6 | 3.0 | +10.47 | 2.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 156-225 | 40.9 | 40.4 | 0.5 | -22.36 | -5.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 339-456 | 42.6 | 41.6 | 1.1 | -27.45 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 268-379 | 41.4 | 40.7 | 0.7 | -18.38 | -2.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 333-444 | 42.9 | 41.6 | 1.2 | -22.11 | -2.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 220-330 | 40.0 | 39.5 | 0.5 | -13.97 | -2.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 268-385 | 41.0 | 40.6 | 0.4 | -23.76 | -3.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 339-456 | 42.6 | 41.6 | 1.1 | -27.45 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 121-134 | 47.5 | 47.2 | 0.3 | -17.72 | -6.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 32-53 | 37.6 | 39.8 | -2.1 | -21.61 | -25.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 31-31 | 50.0 | 39.7 | 10.3 | +0.14 | 0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 168-243 | 40.9 | 41.3 | -0.4 | -29.53 | -7.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 24-31 | 43.6 | 40.3 | 3.3 | -6.15 | -11.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 58-53 | 52.3 | 46.3 | 6.0 | +1.16 | 1.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 238-305 | 43.8 | 40.7 | 3.1 | +9.08 | 1.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 241-316 | 43.3 | 40.7 | 2.6 | +1.24 | 0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 92-99 | 48.2 | 46.5 | 1.7 | -12.58 | -6.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 57-52 | 52.3 | 40.7 | 11.6 | +26.44 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 201-232 | 46.4 | 41.2 | 5.2 | +41.35 | 9.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 120-170 | 41.4 | 40.4 | 1.0 | -12.12 | -4.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 230-250 | 47.9 | 42.5 | 5.4 | +47.12 | 9.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 203-214 | 48.7 | 43.0 | 5.7 | +51.07 | 12.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 135-172 | 44.0 | 39.1 | 4.9 | +39.06 | 12.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 201-232 | 46.4 | 41.2 | 5.2 | +41.35 | 9.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 113-88 | 56.2 | 47.2 | 9.1 | +35.38 | 17.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 70-68 | 50.7 | 48.5 | 2.3 | +6.25 | 4.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 58-43 | 57.4 | 48.1 | 9.3 | +10.37 | 10.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+pin_value | both | 63-55 | 53.4 | 46.4 | 7.0 | +3.62 | 3.1 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 144-354 | 28.9 | 29.3 | -0.4 | -43.71 | -8.8 |  |  | no edge shown yet |
| rlm_quiet | spread | 111-112 | 49.8 | 51.2 | -1.4 | -8.83 | -4.0 |  |  | no edge shown yet |
| rlm_quiet | total | 228-224 | 50.4 | 49.7 | 0.8 | -13.42 | -3.0 |  |  | no edge shown yet |
| pin_move | moneyline | 225-245 | 47.9 | 46.9 | 1.0 | +23.71 | 5.0 |  |  | no edge shown yet |
| pin_move | spread | 350-340 | 50.7 | 50.3 | 0.4 | -20.86 | -3.0 |  |  | no edge shown yet |
| pin_move | total | 371-345 | 51.8 | 50.0 | 1.8 | -7.6 | -1.1 |  |  | no edge shown yet |
| money_delta | moneyline | 123-262 | 31.9 | 30.4 | 1.5 | -13.56 | -3.5 |  |  | no edge shown yet |
| money_delta | spread | 172-174 | 49.7 | 50.6 | -0.9 | -17.91 | -5.2 |  |  | no edge shown yet |
| money_delta | total | 236-201 | 54.0 | 49.7 | 4.3 | +15.37 | 3.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 71-187 | 27.5 | 30.0 | -2.5 | -25.6 | -9.9 |  |  | DROP: below break-even |
| pin_rlm | spread | 47-35 | 57.3 | 50.5 | 6.8 | +7.64 | 9.3 |  |  | no edge shown yet |
| pin_rlm | total | 123-94 | 56.7 | 49.7 | 7.0 | +19.21 | 8.9 |  |  | no edge shown yet |
| follow_move | moneyline | 507-531 | 48.8 | 48.6 | 0.2 | -77.39 | -7.5 |  |  | DROP: below break-even |
| follow_move | spread | 435-417 | 51.1 | 50.4 | 0.7 | -17.04 | -2.0 |  |  | no edge shown yet |
| follow_move | total | 536-510 | 51.2 | 50.0 | 1.3 | -21.36 | -2.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 94-235 | 28.6 | 29.7 | -1.1 | -31.21 | -9.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 58-57 | 50.4 | 50.6 | -0.2 | -4.04 | -3.5 |  |  | no edge shown yet |
| rlm_ratio | total | 187-164 | 53.3 | 49.7 | 3.6 | +7.8 | 2.2 |  |  | no edge shown yet |
| money_level | moneyline | 778-343 | 69.4 | 67.5 | 1.9 | -62.16 | -5.5 |  |  | DROP: below break-even |
| money_level | spread | 570-518 | 52.4 | 49.5 | 2.9 | -4.3 | -0.4 |  |  | no edge shown yet |
| money_level | total | 599-620 | 49.1 | 50.3 | -1.1 | -81.95 | -6.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 447-588 | 43.2 | 44.3 | -1.1 | -111.1 | -10.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 533-536 | 49.9 | 49.8 | 0.1 | -54.32 | -5.1 |  |  | DROP: below break-even |
| sharp_gap | total | 584-579 | 50.2 | 49.9 | 0.3 | -46.75 | -4.0 |  |  | no edge shown yet |
| money_moving | moneyline | 452-579 | 43.8 | 44.9 | -1.0 | -107.31 | -10.4 |  |  | DROP: below break-even |
| money_moving | spread | 537-532 | 50.2 | 49.8 | 0.4 | -46.65 | -4.4 |  |  | no edge shown yet |
| money_moving | total | 581-588 | 49.7 | 49.9 | -0.2 | -58.39 | -5.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-62 | 30.3 | 38.7 | -8.4 | +6.28 | 7.1 |  |  | no edge shown yet |
| pin_value | spread | 291-266 | 52.2 | 50.0 | 2.2 | -13.21 | -2.4 |  |  | no edge shown yet |
| pin_value | total | 344-286 | 54.6 | 50.1 | 4.5 | +22.66 | 3.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 304-244 | 55.5 | 57.5 | -2.0 | -55.53 | -10.1 |  |  | no edge shown yet |
| consensus_gap | spread | 104-92 | 53.1 | 49.7 | 3.4 | -2.27 | -1.2 |  |  | no edge shown yet |
| consensus_gap | total | 150-117 | 56.2 | 50.1 | 6.1 | +16.88 | 6.3 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 255-103 | 71.2 | 69.3 | 1.9 | -7.32 | -2.0 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 183-196 | 48.3 | 46.8 | 1.5 | +26.79 | 7.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 144-354 | 28.9 | 29.3 | -0.4 | -43.71 | -8.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 76-120 | 38.8 | 29.3 | 9.5 | +46.29 | 23.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 99-76 | 56.6 | 59.6 | -3.1 | -24.07 | -13.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 324-150 | 68.4 | 67.5 | 0.9 | -35.64 | -7.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 424-562 | 43.0 | 44.2 | -1.2 | -100.31 | -10.2 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 221-304 | 42.1 | 43.7 | -1.6 | -49.75 | -9.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 215-304 | 41.4 | 43.1 | -1.6 | -50.2 | -9.7 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 302-178 | 62.9 | 63.0 | -0.1 | -45.86 | -9.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 295-177 | 62.5 | 62.6 | -0.1 | -47.78 | -10.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 94-235 | 28.6 | 29.7 | -1.1 | -31.21 | -9.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 79-207 | 27.6 | 29.0 | -1.3 | -20.57 | -7.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 92-227 | 28.8 | 29.7 | -0.9 | -26.23 | -8.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 74-195 | 27.5 | 28.7 | -1.2 | -13.65 | -5.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 81-207 | 28.1 | 28.8 | -0.7 | -18.09 | -6.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 94-235 | 28.6 | 29.7 | -1.1 | -31.21 | -9.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 113-119 | 48.7 | 54.0 | -5.3 | -26.4 | -11.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-37 | 14.0 | 29.7 | -15.7 | -28.97 | -67.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 7-23 | 23.3 | 28.7 | -5.3 | -13.29 | -44.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 110-119 | 48.0 | 53.1 | -5.0 | -26.36 | -11.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.3 | -4.3 | -10.3 | -38.1 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | moneyline | 11-20 | 35.5 | 36.9 | -1.4 | -8.64 | -27.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 70-179 | 28.1 | 29.9 | -1.8 | -18.9 | -7.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 71-187 | 27.5 | 30.0 | -2.5 | -25.6 | -9.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-27 | 35.7 | 38.8 | -3.1 | +9.79 | 23.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 15-31 | 32.6 | 35.2 | -2.6 | -14.54 | -31.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 58-36 | 61.7 | 58.6 | 3.1 | +11.0 | 11.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 114-75 | 60.3 | 65.9 | -5.6 | -17.66 | -9.3 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 17-35 | 32.7 | 30.3 | 2.4 | +7.66 | 14.7 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 63-154 | 29.0 | 31.6 | -2.6 | -35.44 | -16.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 63-126 | 33.3 | 30.0 | 3.3 | +20.58 | 10.9 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 106-241 | 30.5 | 30.1 | 0.4 | -11.1 | -3.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 36-76 | 32.1 | 31.3 | 0.8 | +1.22 | 1.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 36-107 | 25.2 | 30.5 | -5.3 | -26.08 | -18.2 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 51-127 | 28.7 | 29.4 | -0.7 | -21.14 | -11.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 48-135 | 26.2 | 30.5 | -4.3 | -31.59 | -17.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 107-238 | 31.0 | 30.0 | 1.0 | -7.06 | -2.0 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 98-150 | 39.5 | 40.2 | -0.7 | +12.4 | 5.0 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 60-121 | 33.1 | 30.3 | 2.8 | +20.28 | 11.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 53-96 | 35.6 | 30.4 | 5.2 | +31.52 | 21.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 95-155 | 38.0 | 39.6 | -1.6 | +7.84 | 3.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 51-105 | 32.7 | 28.7 | 4.0 | +28.67 | 18.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 63-126 | 33.3 | 30.0 | 3.3 | +20.58 | 10.9 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-14 | 26.3 | 44.4 | -18.1 | +0.94 | 4.9 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 28.7 | -1.4 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 21-31 | 40.4 | 36.1 | 4.3 | -5.21 | -10.0 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 61.6 | -25.3 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-18 | 30.8 | 45.1 | -14.3 | -9.13 | -35.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | moneyline | 7-21 | 25.0 | 28.7 | -3.7 | +7.38 | 26.4 |  |  | keep collecting (28/30) |
| money_moving+pin_value | moneyline | 14-36 | 28.0 | 34.6 | -6.6 | +5.99 | 12.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-38 | 26.9 | 36.1 | -9.1 | +3.99 | 7.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-17 | 15.0 | 28.7 | -13.7 | -12.36 | -61.8 |  |  | keep collecting (20/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 28.7 | -6.5 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 234-221 | 51.4 | 50.5 | 1.0 | -6.33 | -1.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 531-530 | 50.0 | 49.8 | 0.2 | -50.06 | -4.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 111-112 | 49.8 | 51.2 | -1.4 | -8.83 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 413-388 | 51.6 | 49.5 | 2.0 | -15.36 | -1.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 414-393 | 51.3 | 49.5 | 1.8 | -19.53 | -2.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-65 | 48.4 | 51.2 | -2.8 | -8.35 | -6.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 75-63 | 54.3 | 49.8 | 4.6 | +1.76 | 1.3 |  |  | no edge shown yet |
| follow_move+money_level | spread | 193-168 | 53.5 | 49.9 | 3.5 | +8.26 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 207-190 | 52.1 | 50.3 | 1.9 | -0.92 | -0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 205-194 | 51.4 | 50.2 | 1.1 | -6.74 | -1.7 |  |  | no edge shown yet |
| money_level+pin_move | spread | 172-152 | 53.1 | 49.9 | 3.2 | +3.33 | 1.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 183-166 | 52.4 | 50.2 | 2.3 | -0.53 | -0.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 181-167 | 52.0 | 50.2 | 1.8 | -3.35 | -1.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 54-53 | 50.5 | 50.2 | 0.3 | -4.4 | -4.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 110-116 | 48.7 | 50.5 | -1.8 | -16.62 | -7.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 107-114 | 48.4 | 50.5 | -2.0 | -17.31 | -7.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 49-42 | 53.8 | 49.2 | 4.7 | +0.19 | 0.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 48-48 | 50.0 | 49.5 | 0.5 | -6.5 | -6.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 49-48 | 50.5 | 49.5 | 1.0 | -5.67 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 138-122 | 53.1 | 49.5 | 3.6 | -2.78 | -1.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 133-129 | 50.8 | 49.8 | 1.0 | -13.6 | -5.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 134-130 | 50.8 | 49.8 | 1.0 | -13.76 | -5.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 73-69 | 51.4 | 50.9 | 0.5 | -1.97 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 58-57 | 50.4 | 50.6 | -0.2 | -4.04 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 24-28 | 46.2 | 50.9 | -4.7 | -6.16 | -11.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 58-57 | 50.4 | 50.6 | -0.2 | -4.04 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 58-57 | 50.4 | 50.6 | -0.2 | -4.04 | -3.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 87-62 | 58.4 | 50.3 | 8.0 | +14.48 | 9.7 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 130-117 | 52.6 | 50.3 | 2.3 | -3.31 | -1.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 35-32 | 52.2 | 50.2 | 2.1 | -1.54 | -2.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 28-16 | 63.6 | 49.9 | 13.7 | +8.29 | 18.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-6 | 53.8 | 51.2 | 2.6 | +0.09 | 0.7 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | spread | 16-22 | 42.1 | 51.4 | -9.3 | -7.89 | -20.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 33-32 | 50.8 | 51.1 | -0.4 | -1.54 | -2.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 36-37 | 49.3 | 51.1 | -1.8 | -3.97 | -5.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 18-17 | 51.4 | 51.2 | 0.2 | -0.45 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 34-38 | 47.2 | 51.1 | -3.9 | -6.79 | -9.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-9 | 57.1 | 50.5 | 6.6 | +1.47 | 7.0 |  |  | keep collecting (21/30) |
| money_delta+pin_move | spread | 56-52 | 51.9 | 50.9 | 1.0 | -1.29 | -1.2 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 45-32 | 58.4 | 50.6 | 7.8 | +7.65 | 9.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 47-35 | 57.3 | 50.5 | 6.8 | +7.64 | 9.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 47-35 | 57.3 | 50.5 | 6.8 | +7.64 | 9.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 17-12 | 58.6 | 50.7 | 7.9 | +2.96 | 10.2 |  |  | keep collecting (29/30) |
| pin_rlm+sharp_gap | spread | 47-35 | 57.3 | 50.5 | 6.8 | +7.64 | 9.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 51.0 | 20.5 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 33-30 | 52.4 | 50.2 | 2.1 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 42-33 | 56.0 | 50.6 | 5.4 | +5.2 | 6.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 13-9 | 59.1 | 50.8 | 8.3 | +2.47 | 11.2 |  |  | keep collecting (22/30) |
| follow_move+pin_rlm | spread | 34-27 | 55.7 | 50.6 | 5.1 | +4.02 | 6.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 21-17 | 55.3 | 50.9 | 4.3 | +2.09 | 5.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 14-10 | 58.3 | 51.3 | 7.0 | +2.86 | 11.9 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | spread | 34-27 | 55.7 | 50.6 | 5.1 | +4.02 | 6.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 24-15 | 61.5 | 50.1 | 11.5 | +6.7 | 17.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 180-162 | 52.6 | 49.7 | 2.9 | +3.12 | 0.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 180-161 | 52.8 | 49.7 | 3.1 | +4.12 | 1.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 566-567 | 50.0 | 49.9 | 0.0 | -51.07 | -4.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 228-224 | 50.4 | 49.7 | 0.8 | -13.42 | -3.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 59-40 | 59.6 | 50.1 | 9.5 | +12.59 | 12.7 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 88-77 | 53.3 | 50.3 | 3.0 | +0.52 | 0.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 75-52 | 59.1 | 50.1 | 9.0 | +15.28 | 12.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 47-38 | 55.3 | 50.1 | 5.2 | +3.83 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 81-65 | 55.5 | 50.1 | 5.4 | +7.17 | 4.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 77-54 | 58.8 | 50.1 | 8.7 | +15.06 | 11.5 |  |  | no edge shown yet |
| follow_move+money_level | total | 267-262 | 50.5 | 50.2 | 0.2 | -21.3 | -4.0 |  |  | no edge shown yet |
| follow_move+money_moving | total | 324-318 | 50.5 | 49.9 | 0.5 | -22.33 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 279-265 | 51.3 | 50.0 | 1.3 | -10.79 | -2.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 148-114 | 56.5 | 50.1 | 6.4 | +19.16 | 7.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 329-322 | 50.5 | 49.9 | 0.6 | -21.74 | -3.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 279-294 | 48.7 | 50.2 | -1.5 | -42.75 | -7.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 187-188 | 49.9 | 50.2 | -0.4 | -19.95 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 189-172 | 52.4 | 50.3 | 2.1 | -3.96 | -1.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 279-289 | 49.1 | 50.2 | -1.1 | -37.68 | -6.6 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 218-207 | 51.3 | 49.9 | 1.4 | -8.34 | -2.0 |  |  | no edge shown yet |
| money_moving+pin_value | total | 156-126 | 55.3 | 50.0 | 5.3 | +14.56 | 5.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 169-142 | 54.3 | 50.1 | 4.3 | +9.78 | 3.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 216-210 | 50.7 | 49.9 | 0.8 | -13.11 | -3.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 159-131 | 54.8 | 50.0 | 4.8 | +12.17 | 4.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 123-112 | 52.3 | 49.7 | 2.6 | +0.73 | 0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 88-70 | 55.7 | 49.7 | 6.0 | +10.55 | 6.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 72-66 | 52.2 | 49.6 | 2.5 | +0.32 | 0.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 113-101 | 52.8 | 49.7 | 3.1 | +3.27 | 1.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 187-164 | 53.3 | 49.7 | 3.6 | +7.8 | 2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 96-80 | 54.5 | 49.7 | 4.8 | +8.22 | 4.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 153-135 | 53.1 | 49.7 | 3.5 | +6.16 | 2.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 183-160 | 53.4 | 49.7 | 3.7 | +8.16 | 2.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 128-118 | 52.0 | 49.6 | 2.4 | +0.13 | 0.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 153-140 | 52.2 | 49.7 | 2.6 | +1.12 | 0.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 187-164 | 53.3 | 49.7 | 3.6 | +7.8 | 2.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 28-8 | 77.8 | 49.8 | 27.9 | +17.31 | 48.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 19-10 | 65.5 | 49.7 | 15.8 | +7.27 | 25.1 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 19-6 | 76.0 | 49.8 | 26.2 | +11.12 | 44.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | total | 61-35 | 63.5 | 49.8 | 13.8 | +20.34 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 51-38 | 57.3 | 49.7 | 7.6 | +8.54 | 9.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 43-27 | 61.4 | 49.7 | 11.7 | +11.9 | 17.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 104-79 | 56.8 | 49.7 | 7.2 | +16.75 | 9.2 |  |  | no edge shown yet |
| money_delta+money_level | total | 46-50 | 47.9 | 49.9 | -2.0 | -8.11 | -8.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 63-46 | 57.8 | 49.7 | 8.1 | +11.88 | 10.9 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 23-18 | 56.1 | 49.7 | 6.4 | +3.1 | 7.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 44-38 | 53.7 | 49.9 | 3.8 | +1.91 | 2.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 121-91 | 57.1 | 49.7 | 7.4 | +20.35 | 9.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 123-94 | 56.7 | 49.7 | 7.0 | +19.21 | 8.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 108-85 | 56.0 | 49.7 | 6.3 | +14.35 | 7.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 104-79 | 56.8 | 49.7 | 7.2 | +16.75 | 9.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 123-94 | 56.7 | 49.7 | 7.0 | +19.21 | 8.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 70-57 | 55.1 | 49.7 | 5.5 | +7.54 | 5.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.7 | 19.0 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 43-26 | 62.3 | 49.7 | 12.6 | +13.02 | 18.9 |  |  | PROMOTE: beats break-even and its own base rate |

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
| rlm_quiet | both | 73-89 | 45.1 | 36.8 | 8.3 | +30.4 | 18.8 | 0.35 | 41.4 | PROMOTE: beats break-even and its own base rate |
| pin_move | both | 27-42 | 39.1 | 50.3 | -11.2 | -16.65 | -24.1 | 0.32 | 46.4 | DROP: below break-even |
| money_delta | both | 13-13 | 50.0 | 40.0 | 10.0 | +4.16 | 16.0 | 0.83 | 53.8 | keep collecting (26/30) |
| pin_rlm | both | 1-9 | 10.0 | 36.8 | -26.8 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1371-1231 | 52.7 | 50.3 | 2.4 | -50.74 | -1.9 | 0.08 | 39.2 | no edge shown yet |
| rlm_ratio | both | 50-39 | 56.2 | 37.6 | 18.6 | +48.1 | 54.0 | 0.4 | 51.7 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 277-184 | 60.1 | 58.6 | 1.5 | -22.06 | -4.8 | -0.23 | 37.7 | no edge shown yet |
| sharp_gap | both | 229-198 | 53.6 | 49.1 | 4.6 | +17.69 | 4.1 | 0.11 | 41.7 | no edge shown yet |
| money_moving | both | 161-141 | 53.3 | 50.1 | 3.3 | +18.41 | 6.1 | 0.34 | 45.7 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.8 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 672-687 | 49.4 | 51.3 | -1.9 | -113.51 | -8.4 | 0.45 | 46.9 | DROP: below break-even |
| consensus_gap+follow_move | both | 97-75 | 56.4 | 54.4 | 2.0 | +4.72 | 2.7 | 0.84 | 55.2 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.4 | -4.7 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.5 | -3.5 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.0 | -6.4 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 92-62 | 59.7 | 56.4 | 3.3 | +1.14 | 0.7 | 0.2 | 48.7 | no edge shown yet |
| money_level+sharp_gap | both | 156-100 | 60.9 | 56.1 | 4.9 | -2.1 | -0.8 | -0.1 | 39.5 | no edge shown yet |
| money_moving+sharp_gap | both | 96-83 | 53.6 | 47.6 | 6.0 | +30.77 | 17.2 | 0.41 | 48.6 | no edge shown yet |
| follow_move+money_level | both | 136-56 | 70.8 | 59.2 | 11.7 | +19.06 | 9.9 | 0.04 | 42.7 | no edge shown yet |
| follow_move+money_delta | both | 8-8 | 50.0 | 40.6 | 9.4 | +4.68 | 29.2 | 1.07 | 62.5 | keep collecting (16/30) |
| follow_move+money_moving | both | 84-58 | 59.2 | 49.4 | 9.8 | +39.0 | 27.5 | 0.63 | 50.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 120-72 | 62.5 | 48.4 | 14.1 | +51.97 | 27.1 | 0.33 | 45.3 | !! CHECK: follow_move+sharp_gap early both all sits +14.1 pts from its base (48.4%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.7 | -4.2 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 12-13 | 48.0 | 39.6 | 8.4 | +3.25 | 13.0 | 0.86 | 56.0 | keep collecting (25/30) |
| money_delta+sharp_gap | both | 9-11 | 45.0 | 37.8 | 7.2 | +2.47 | 12.4 | 1.08 | 70.0 | keep collecting (20/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 73-89 | 45.1 | 36.8 | 8.3 | +30.4 | 18.8 | 0.35 | 41.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-30 | 48.3 | 38.2 | 10.1 | +27.56 | 47.5 | 0.53 | 43.1 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 38-34 | 52.8 | 36.8 | 16.0 | +35.94 | 49.9 | 0.09 | 41.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 50-39 | 56.2 | 37.6 | 18.6 | +48.1 | 54.0 | 0.4 | 51.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-25 | 57.6 | 36.1 | 21.5 | +41.13 | 69.7 | 0.03 | 44.1 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 50-39 | 56.2 | 37.6 | 18.6 | +48.1 | 54.0 | 0.4 | 51.7 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 25-17 | 59.5 | 36.9 | 22.7 | +40.38 | 96.1 | 0.88 | 57.1 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.3 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.1 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.6 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.7 | 23.3 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.7 | 40.1 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.9 | -27.9 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.8 | -26.8 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.6 | -9.3 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.6 | 24.1 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.1 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-14 | 48.1 | 39.5 | 8.6 | +4.16 | 15.4 | 1.31 | 74.1 | keep collecting (27/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.6 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.9 | 5.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.7 | -28.0 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-5 | 44.4 | 35.5 | 8.9 | +3.26 | 36.2 | 0.38 | 44.4 | keep collecting (9/30) |
| money_delta+rlm_ratio | both | 5-5 | 50.0 | 36.7 | 13.3 | +4.9 | 49.0 | 1.74 | 80.0 | keep collecting (10/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.4 | 11.3 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.0 | -20.0 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-69 | 35.5 | 30.0 | 5.5 | +18.19 | 17.0 | 0.3 | 39.3 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 32-19 | 62.7 | 50.0 | 12.8 | +10.39 | 20.4 | 0.49 | 47.1 | PROMOTE: beats break-even and its own base rate |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.3 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-8 | 33.3 | 27.9 | 5.4 | +0.99 | 8.2 | 0.38 | 66.7 | keep collecting (12/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 7-5 | 58.3 | 50.0 | 8.4 | +1.3 | 10.8 | 1.42 | 50.0 | keep collecting (12/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.8 | -26.8 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 520-422 | 55.2 | 50.7 | 4.5 | -26.58 | -2.8 | 0.01 | 41.5 | no edge shown yet |
| follow_move | spread | 372-367 | 50.3 | 50.2 | 0.1 | -19.68 | -2.7 | -0.04 | 31.1 | no edge shown yet |
| follow_move | total | 479-442 | 52.0 | 50.0 | 2.0 | -4.48 | -0.5 | 0.23 | 43.4 | no edge shown yet |
| rlm_ratio | moneyline | 26-28 | 48.1 | 29.6 | 18.6 | +37.03 | 68.6 | 0.15 | 46.3 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 23-9 | 71.9 | 50.0 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 171-75 | 69.5 | 66.1 | 3.4 | -9.22 | -3.7 | -0.33 | 39.4 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.2 | -5.7 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 96-96 | 50.0 | 50.0 | -0.0 | -9.03 | -4.7 | -0.19 | 34.9 | no edge shown yet |
| sharp_gap | moneyline | 119-106 | 52.9 | 48.3 | 4.6 | +9.49 | 4.2 | -0.07 | 41.8 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 101-79 | 56.1 | 50.0 | 6.1 | +13.11 | 7.3 | 0.26 | 40.0 | no edge shown yet |
| money_moving | moneyline | 82-69 | 54.3 | 50.1 | 4.2 | +18.29 | 12.1 | 0.26 | 47.0 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 71-62 | 53.4 | 50.0 | 3.4 | +2.79 | 2.1 | 0.35 | 42.9 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.3 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.6 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.0 | -18.7 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 305-351 | 46.5 | 53.0 | -6.5 | -102.55 | -15.6 | 0.41 | 47.4 | DROP: below break-even |
| consensus_gap | spread | 161-139 | 53.7 | 49.3 | 4.3 | +0.59 | 0.2 | 0.29 | 40.3 | no edge shown yet |
| consensus_gap | total | 206-197 | 51.1 | 50.0 | 1.1 | -11.55 | -2.9 | 0.65 | 50.9 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 56-41 | 57.7 | 58.0 | -0.2 | +1.67 | 1.7 | 0.64 | 50.5 | no edge shown yet |
| follow_move+money_level | moneyline | 87-21 | 80.6 | 66.3 | 14.2 | +9.51 | 8.8 | -0.22 | 38.9 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.3 | -3.4 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.1 | -3.8 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-69 | 35.5 | 30.0 | 5.5 | +18.19 | 17.0 | 0.3 | 39.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-28 | 48.1 | 29.6 | 18.6 | +37.03 | 68.6 | 0.15 | 46.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 64-39 | 62.1 | 47.2 | 14.9 | +33.74 | 32.8 | 0.02 | 39.8 | PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | moneyline | 51-22 | 69.9 | 63.6 | 6.3 | +3.78 | 5.2 | 0.14 | 47.9 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-21 | 46.2 | 29.1 | 17.1 | +30.5 | 78.2 | -0.13 | 41.0 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-26 | 42.2 | 28.9 | 13.3 | +26.54 | 59.0 | -0.15 | 40.0 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-28 | 48.1 | 29.6 | 18.6 | +37.03 | 68.6 | 0.15 | 46.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 48-30 | 61.5 | 48.9 | 12.7 | +33.96 | 43.5 | 0.42 | 44.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | moneyline | 15-22 | 40.5 | 31.5 | 9.0 | +23.66 | 63.9 | 0.59 | 45.9 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-11 | 59.3 | 29.6 | 29.7 | +38.11 | 141.1 | 0.78 | 51.9 | keep collecting (27/30) |
| money_moving+sharp_gap | moneyline | 46-43 | 51.7 | 45.3 | 6.4 | +25.2 | 28.3 | 0.29 | 49.4 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.1 | -6.7 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 92-43 | 68.1 | 61.6 | 6.5 | -3.22 | -2.4 | -0.31 | 38.5 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 39.0 | -14.0 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 33.4 | 16.6 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.9 | 32.1 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.9 | -27.9 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.8 | -26.8 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.4 | -14.4 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.8 | -4.0 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-7 | 53.3 | 30.9 | 22.5 | +6.53 | 43.5 | 0.89 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.3 | -18.6 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.9 | 5.4 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.5 | -12.0 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.9 | 29.2 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 4-8 | 33.3 | 27.9 | 5.4 | +0.99 | 8.2 | 0.38 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.9 | 22.1 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.9 | 38.7 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 27.9 | 8.4 | +1.99 | 18.1 | 0.42 | 72.7 | keep collecting (11/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.9 | 5.4 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.1 | -72.1 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.2 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.1 | -3.6 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.1 | -12.7 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 48.9 | -7.7 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.5 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 4-10 | 28.6 | 49.4 | -20.8 | -6.44 | -46.0 | 0.86 | 50.0 | keep collecting (14/30) |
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
| consensus_gap+money_level | total | 9-12 | 42.9 | 50.0 | -7.2 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.2 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 37-33 | 52.9 | 50.0 | 2.8 | +0.69 | 1.0 | 0.09 | 45.7 | no edge shown yet |
| money_level+sharp_gap | total | 57-47 | 54.8 | 50.0 | 4.8 | +4.77 | 4.6 | 0.01 | 39.4 | no edge shown yet |
| money_moving+sharp_gap | total | 45-32 | 58.4 | 50.0 | 8.4 | +8.99 | 11.7 | 0.43 | 44.2 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.0 | -21.4 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 43-28 | 60.6 | 50.0 | 10.5 | +11.02 | 15.5 | 0.37 | 49.3 | no edge shown yet |
| follow_move+money_moving | total | 32-23 | 58.2 | 50.0 | 8.2 | +6.32 | 11.5 | 0.85 | 58.2 | no edge shown yet |
| follow_move+sharp_gap | total | 51-27 | 65.4 | 50.0 | 15.4 | +19.69 | 25.2 | 0.68 | 52.6 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 6-5 | 54.5 | 50.0 | 4.6 | +0.39 | 3.6 | 1.55 | 54.5 | keep collecting (11/30) |
| money_delta+sharp_gap | total | 5-4 | 55.6 | 50.0 | 5.6 | +0.48 | 5.4 | 1.89 | 66.7 | keep collecting (9/30) |
| follow_move+rlm_quiet | total | 32-19 | 62.7 | 50.0 | 12.8 | +10.39 | 20.4 | 0.49 | 47.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 49.9 | 11.2 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 18-7 | 72.0 | 49.9 | 22.1 | +9.49 | 38.0 | 0.52 | 44.0 | keep collecting (25/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 37-24 | 60.7 | 50.0 | 10.7 | +9.49 | 15.6 | 1.16 | 63.9 | no edge shown yet |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.6 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 23-9 | 71.9 | 50.0 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.2 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 23-9 | 71.9 | 50.0 | 21.9 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 8-5 | 61.5 | 50.0 | 11.6 | +2.36 | 18.1 | 1.0 | 69.2 | keep collecting (13/30) |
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
| rlm_quiet | both | 672-955 | 41.3 | 41.5 | -0.2 | -99.22 | -6.1 |  |  | DROP: below break-even |
| pin_move | both | 1447-1447 | 50.0 | 49.5 | 0.5 | -49.85 | -1.7 |  |  | DROP: below break-even |
| money_delta | both | 853-1069 | 44.4 | 43.8 | 0.6 | -75.56 | -3.9 |  |  | no edge shown yet |
| pin_rlm | both | 382-483 | 44.2 | 41.2 | 3.0 | +24.36 | 2.8 |  |  | no edge shown yet |
| follow_move | both | 2350-2234 | 51.3 | 50.4 | 0.9 | -205.32 | -4.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 542-684 | 44.2 | 42.6 | 1.6 | -23.35 | -1.9 |  |  | no edge shown yet |
| money_level | both | 3048-2305 | 56.9 | 55.6 | 1.4 | -223.58 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | both | 2427-2697 | 47.4 | 47.9 | -0.5 | -332.47 | -6.5 |  |  | DROP: below break-even |
| money_moving | both | 2433-2694 | 47.5 | 48.1 | -0.7 | -342.16 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 1024-980 | 51.1 | 48.8 | 2.3 | +19.69 | 1.0 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 892-909 | 49.5 | 51.1 | -1.6 | -133.47 | -7.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 315-259 | 54.9 | 53.6 | 1.3 | -16.63 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 386-464 | 45.4 | 48.6 | -3.1 | -50.81 | -6.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 224-194 | 53.6 | 52.3 | 1.3 | +14.0 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-73 | 39.2 | 38.6 | 0.5 | +0.88 | 0.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 309-303 | 50.5 | 47.2 | 3.3 | +25.69 | 4.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 56-74 | 43.1 | 39.9 | 3.2 | -1.52 | -1.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 385-470 | 45.0 | 48.0 | -3.0 | -51.15 | -6.0 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1220-1306 | 48.3 | 48.5 | -0.2 | -136.33 | -5.4 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1057-1046 | 50.3 | 49.6 | 0.7 | -26.5 | -1.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 310-349 | 47.0 | 42.2 | 4.8 | +44.76 | 6.8 |  |  | no edge shown yet |
| follow_move+pin_value | both | 367-312 | 54.1 | 49.5 | 4.5 | +25.71 | 3.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 542-684 | 44.2 | 42.6 | 1.6 | -23.35 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1222-1311 | 48.2 | 48.3 | -0.0 | -131.9 | -5.2 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 802-865 | 48.1 | 48.0 | 0.1 | -30.99 | -1.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 373-468 | 44.4 | 41.2 | 3.2 | +30.24 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 463-478 | 49.2 | 48.1 | 1.1 | -6.55 | -0.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 528-665 | 44.3 | 42.6 | 1.6 | -18.92 | -1.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2348-2614 | 47.3 | 47.9 | -0.6 | -314.24 | -6.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 360-389 | 48.1 | 43.1 | 5.0 | +65.45 | 8.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 467-438 | 51.6 | 49.6 | 2.0 | -10.06 | -1.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 320-330 | 49.2 | 43.9 | 5.3 | +62.16 | 9.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 802-874 | 47.9 | 47.8 | 0.0 | -36.91 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 103-97 | 51.5 | 46.1 | 5.4 | +15.2 | 7.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 310-349 | 47.0 | 42.2 | 4.8 | +44.76 | 6.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 382-483 | 44.2 | 41.2 | 3.0 | +24.36 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 96-76 | 55.8 | 48.4 | 7.4 | +12.1 | 7.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 469-487 | 49.1 | 48.2 | 0.9 | -10.31 | -1.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 542-684 | 44.2 | 42.6 | 1.6 | -23.35 | -1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 412-516 | 44.4 | 44.3 | 0.1 | -60.04 | -6.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1598-1401 | 53.3 | 52.9 | 0.4 | -155.39 | -5.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1584-1391 | 53.2 | 52.7 | 0.5 | -148.02 | -5.0 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1355-985 | 57.9 | 56.3 | 1.6 | -94.91 | -4.1 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 187-181 | 50.8 | 47.4 | 3.4 | -2.9 | -0.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 598-392 | 60.4 | 60.0 | 0.4 | -32.17 | -3.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 768-692 | 52.6 | 53.2 | -0.6 | -69.34 | -4.7 |  |  | DROP: below break-even |
| money_level+pin_value | both | 513-470 | 52.2 | 50.1 | 2.1 | -23.07 | -2.3 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 51-100 | 33.8 | 38.4 | -4.6 | -30.68 | -20.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 672-955 | 41.3 | 41.5 | -0.2 | -99.22 | -6.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 371-539 | 40.8 | 41.0 | -0.2 | -41.69 | -4.6 |  |  | no edge shown yet |
| money_delta+money_moving | both | 627-859 | 42.2 | 42.5 | -0.3 | -75.96 | -5.1 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 99-164 | 37.6 | 38.6 | -0.9 | -6.33 | -2.4 |  |  | no edge shown yet |
| money_delta+money_level | both | 239-249 | 49.0 | 47.1 | 1.9 | -9.26 | -1.9 |  |  | no edge shown yet |
| money_delta+pin_value | both | 183-161 | 53.2 | 47.1 | 6.1 | +29.62 | 8.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+sharp_gap | both | 622-848 | 42.3 | 42.4 | -0.1 | -69.78 | -4.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 302-454 | 39.9 | 39.7 | 0.3 | -21.66 | -2.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 363-531 | 40.6 | 41.0 | -0.4 | -40.21 | -4.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 206-315 | 39.5 | 41.0 | -1.4 | -52.95 | -10.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 340-399 | 46.0 | 43.0 | 3.0 | +32.75 | 4.4 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 178-238 | 42.8 | 39.5 | 3.3 | +28.42 | 6.8 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 299-343 | 46.6 | 45.3 | 1.3 | -4.55 | -0.7 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 121-99 | 55.0 | 46.4 | 8.6 | +17.41 | 7.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 202-270 | 42.8 | 41.0 | 1.8 | -5.68 | -1.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 279-362 | 43.5 | 42.6 | 0.9 | -29.43 | -4.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 94-105 | 47.2 | 48.2 | -0.9 | -8.32 | -4.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 198-464 | 29.9 | 28.6 | 1.3 | -46.13 | -7.0 |  |  | no edge shown yet |
| rlm_quiet | spread | 158-159 | 49.8 | 50.9 | -1.1 | -12.31 | -3.9 |  |  | no edge shown yet |
| rlm_quiet | total | 316-332 | 48.8 | 50.0 | -1.2 | -40.78 | -6.3 |  |  | DROP: below break-even |
| pin_move | moneyline | 329-351 | 48.4 | 47.5 | 0.9 | +27.54 | 4.0 |  |  | no edge shown yet |
| pin_move | spread | 545-556 | 49.5 | 50.3 | -0.8 | -59.18 | -5.4 |  |  | DROP: below break-even |
| pin_move | total | 573-540 | 51.5 | 50.0 | 1.5 | -18.21 | -1.6 |  |  | no edge shown yet |
| money_delta | moneyline | 173-431 | 28.6 | 29.6 | -1.0 | -58.29 | -9.7 |  |  | DROP: below break-even |
| money_delta | spread | 297-302 | 49.6 | 50.6 | -1.1 | -32.12 | -5.4 |  |  | no edge shown yet |
| money_delta | total | 383-336 | 53.3 | 50.0 | 3.3 | +14.86 | 2.1 |  |  | no edge shown yet |
| pin_rlm | moneyline | 110-264 | 29.4 | 29.3 | 0.1 | -5.79 | -1.5 |  |  | no edge shown yet |
| pin_rlm | spread | 72-59 | 55.0 | 50.6 | 4.3 | +6.42 | 4.9 |  |  | no edge shown yet |
| pin_rlm | total | 200-160 | 55.6 | 50.0 | 5.6 | +23.73 | 6.6 |  |  | no edge shown yet |
| follow_move | moneyline | 828-736 | 52.9 | 51.1 | 1.8 | -97.52 | -6.2 |  |  | DROP: below break-even |
| follow_move | spread | 685-683 | 50.1 | 50.1 | 0.0 | -55.99 | -4.1 |  |  | DROP: below break-even |
| follow_move | total | 837-815 | 50.7 | 50.0 | 0.7 | -51.81 | -3.1 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 133-315 | 29.7 | 29.5 | 0.2 | -28.94 | -6.5 |  |  | no edge shown yet |
| rlm_ratio | spread | 100-101 | 49.8 | 50.4 | -0.7 | -9.89 | -4.9 |  |  | no edge shown yet |
| rlm_ratio | total | 309-268 | 53.6 | 50.0 | 3.6 | +15.49 | 2.7 |  |  | no edge shown yet |
| money_level | moneyline | 1201-503 | 70.5 | 68.1 | 2.4 | -86.93 | -5.1 |  |  | DROP: below break-even |
| money_level | spread | 890-853 | 51.1 | 49.5 | 1.6 | -50.74 | -2.9 |  |  | no edge shown yet |
| money_level | total | 957-949 | 50.2 | 50.0 | 0.2 | -85.91 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 653-919 | 41.5 | 43.4 | -1.9 | -164.75 | -10.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 862-854 | 50.2 | 49.8 | 0.5 | -75.45 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | total | 912-924 | 49.7 | 50.0 | -0.3 | -92.26 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 666-900 | 42.5 | 44.1 | -1.6 | -151.91 | -9.7 |  |  | DROP: below break-even |
| money_moving | spread | 863-853 | 50.3 | 49.8 | 0.5 | -73.65 | -4.3 |  |  | DROP: below break-even |
| money_moving | total | 904-941 | 49.0 | 50.0 | -1.0 | -116.59 | -6.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-117 | 27.8 | 35.3 | -7.5 | +16.15 | 10.0 |  |  | no edge shown yet |
| pin_value | spread | 454-416 | 52.2 | 49.9 | 2.3 | -20.94 | -2.4 |  |  | no edge shown yet |
| pin_value | total | 525-447 | 54.0 | 50.0 | 4.0 | +24.48 | 2.5 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 445-523 | 46.0 | 52.3 | -6.3 | -139.46 | -14.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 190-167 | 53.2 | 49.5 | 3.7 | -3.97 | -1.1 |  |  | no edge shown yet |
| consensus_gap | total | 257-219 | 54.0 | 50.0 | 4.0 | +9.97 | 2.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 450-262 | 63.2 | 63.1 | 0.1 | -53.1 | -7.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 434-259 | 62.6 | 62.6 | -0.0 | -54.63 | -7.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 616-869 | 41.5 | 43.3 | -1.8 | -141.2 | -9.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 151-143 | 51.4 | 57.2 | -5.8 | -44.5 | -15.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-73 | 15.1 | 29.5 | -14.4 | -37.61 | -43.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 198-464 | 29.9 | 28.6 | 1.3 | -46.13 | -7.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 351-171 | 67.2 | 69.3 | -2.0 | -26.69 | -5.1 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 168-276 | 37.8 | 47.5 | -9.7 | -54.15 | -12.2 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 574-229 | 71.5 | 68.6 | 2.9 | -46.85 | -5.8 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 327-413 | 44.2 | 44.9 | -0.7 | -56.91 | -7.7 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 153-393 | 28.0 | 29.3 | -1.3 | -41.79 | -7.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 152-389 | 28.1 | 29.2 | -1.1 | -38.94 | -7.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 163-281 | 36.7 | 46.4 | -9.7 | -56.99 | -12.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 318-412 | 43.6 | 44.2 | -0.6 | -56.78 | -7.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 104-274 | 27.5 | 28.4 | -0.9 | -21.45 | -5.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 107-275 | 28.0 | 28.3 | -0.3 | -20.51 | -5.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 86-74 | 53.8 | 56.1 | -2.3 | +12.93 | 8.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-51 | 25.0 | 29.9 | -4.9 | -3.65 | -5.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 11-53 | 17.2 | 29.3 | -12.1 | -20.33 | -31.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 267-264 | 50.3 | 48.0 | 2.3 | +33.99 | 6.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 88-166 | 34.6 | 29.7 | 5.0 | +23.88 | 9.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 133-315 | 29.7 | 29.5 | 0.2 | -28.94 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 145-216 | 40.2 | 40.6 | -0.5 | +20.93 | 5.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 108-254 | 29.8 | 29.3 | 0.6 | +1.51 | 0.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 130-303 | 30.0 | 29.6 | 0.5 | -21.36 | -4.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 88-170 | 34.1 | 29.6 | 4.5 | +35.3 | 13.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 100-153 | 39.5 | 28.8 | 10.7 | +57.0 | 22.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 75-127 | 37.1 | 30.1 | 7.0 | +40.63 | 20.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 142-222 | 39.0 | 40.1 | -1.0 | +15.19 | 4.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 66-138 | 32.4 | 28.4 | 4.0 | +25.32 | 12.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 88-166 | 34.6 | 29.7 | 5.0 | +23.88 | 9.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 110-264 | 29.4 | 29.3 | 0.1 | -5.79 | -1.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 99-260 | 27.6 | 28.2 | -0.6 | -14.53 | -4.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 133-315 | 29.7 | 29.5 | 0.2 | -28.94 | -6.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-119 | 19.0 | 29.4 | -10.4 | -23.95 | -16.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-72 | 28.0 | 34.1 | -6.1 | +11.17 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 52-113 | 31.5 | 30.9 | 0.6 | +0.05 | 0.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 58-154 | 27.4 | 29.8 | -2.4 | -21.45 | -10.1 |  |  | no edge shown yet |
| money_delta+pin_value | moneyline | 9-39 | 18.8 | 27.9 | -9.2 | -3.8 | -7.9 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-69 | 25.8 | 32.7 | -6.9 | +14.43 | 15.5 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-28 | 33.3 | 40.5 | -7.2 | -2.86 | -6.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-28 | 22.2 | 27.9 | -5.7 | -1.29 | -3.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-73 | 24.7 | 33.4 | -8.7 | +10.43 | 10.8 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 87-201 | 30.2 | 31.2 | -0.9 | -42.33 | -14.7 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 35-55 | 38.9 | 33.8 | 5.1 | -0.11 | -0.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 70-173 | 28.8 | 30.3 | -1.5 | -31.39 | -12.9 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 181-118 | 60.5 | 66.2 | -5.6 | -25.43 | -8.5 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 22-30 | 42.3 | 34.7 | 7.6 | -3.87 | -7.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 28-42 | 40.0 | 36.1 | 3.9 | -8.45 | -12.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 67-162 | 29.3 | 29.1 | 0.2 | -27.9 | -12.2 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 62.9 | -18.1 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-21 | 25.0 | 40.5 | -15.5 | -3.86 | -13.8 |  |  | keep collecting (28/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.9 | -5.7 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.9 | -4.9 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 62-43 | 59.0 | 49.2 | 9.8 | +10.2 | 9.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 96-90 | 51.6 | 49.3 | 2.3 | -7.64 | -4.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 60-60 | 50.0 | 49.8 | 0.2 | -8.27 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 136-108 | 55.7 | 49.5 | 6.2 | +8.54 | 3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 96-90 | 51.6 | 49.4 | 2.2 | -7.7 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 367-353 | 51.0 | 49.8 | 1.1 | -19.23 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 357-362 | 49.7 | 50.2 | -0.6 | -35.28 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 53-47 | 53.0 | 50.6 | 2.4 | +1.38 | 1.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 143-113 | 55.9 | 49.8 | 6.1 | +12.25 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 100-101 | 49.8 | 50.4 | -0.7 | -9.89 | -4.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 366-356 | 50.7 | 49.8 | 0.9 | -22.91 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 300-297 | 50.3 | 50.0 | 0.2 | -25.53 | -4.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 70-59 | 54.3 | 50.6 | 3.6 | +4.6 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 213-209 | 50.5 | 49.6 | 0.8 | -24.6 | -5.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 98-100 | 49.5 | 50.4 | -0.9 | -10.82 | -5.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 852-843 | 50.3 | 49.8 | 0.5 | -73.57 | -4.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 72-59 | 55.0 | 50.6 | 4.3 | +6.42 | 4.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 203-198 | 50.6 | 50.1 | 0.5 | -20.01 | -5.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 64-60 | 51.6 | 50.6 | 1.1 | -1.74 | -1.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 301-298 | 50.3 | 50.0 | 0.2 | -25.61 | -4.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 24-22 | 52.2 | 50.6 | 1.6 | -0.93 | -2.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 53-47 | 53.0 | 50.6 | 2.4 | +1.38 | 1.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 72-59 | 55.0 | 50.6 | 4.3 | +6.42 | 4.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-17 | 54.1 | 50.3 | 3.8 | +0.46 | 1.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 214-210 | 50.5 | 49.6 | 0.8 | -24.83 | -5.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 100-101 | 49.8 | 50.4 | -0.7 | -9.89 | -4.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 346-334 | 50.9 | 49.6 | 1.3 | -19.48 | -2.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 54-58 | 48.2 | 50.1 | -1.9 | -9.08 | -8.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 665-642 | 50.9 | 49.5 | 1.4 | -42.42 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 106-89 | 54.4 | 49.1 | 5.3 | +1.91 | 1.0 |  |  | no edge shown yet |
| money_level+money_moving | spread | 663-638 | 51.0 | 49.5 | 1.5 | -40.17 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 279-282 | 49.7 | 49.8 | -0.1 | -30.16 | -5.4 |  |  | no edge shown yet |
| money_level+pin_value | spread | 225-210 | 51.7 | 49.4 | 2.4 | -15.69 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-23 | 53.1 | 50.5 | 2.6 | -0.62 | -1.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 111-118 | 48.5 | 50.6 | -2.1 | -16.59 | -7.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 95-94 | 50.3 | 50.1 | 0.1 | -8.48 | -4.5 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 180-193 | 48.3 | 50.4 | -2.2 | -30.47 | -8.2 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 78-59 | 56.9 | 50.5 | 6.4 | +9.44 | 6.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 176-189 | 48.2 | 50.4 | -2.2 | -30.14 | -8.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 158-159 | 49.8 | 50.9 | -1.1 | -12.31 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 33-22 | 60.0 | 51.0 | 9.0 | +8.24 | 15.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 57-50 | 53.3 | 51.0 | 2.3 | +2.28 | 2.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 38-26 | 59.4 | 50.2 | 9.2 | +8.28 | 12.9 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 92-99 | 48.2 | 50.8 | -2.6 | -15.38 | -8.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 40-55 | 42.1 | 50.5 | -8.3 | -18.93 | -19.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 34-34 | 50.0 | 50.8 | -0.8 | -3.22 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 47-51 | 48.0 | 51.0 | -3.0 | -7.61 | -7.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 58-49 | 54.2 | 51.0 | 3.2 | +4.15 | 3.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 87-88 | 49.7 | 51.1 | -1.4 | -7.2 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 20-13 | 60.6 | 51.3 | 9.3 | +5.41 | 16.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-9 | 50.0 | 50.9 | -0.9 | -1.24 | -6.9 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | spread | 20-26 | 43.5 | 50.9 | -7.4 | -8.41 | -18.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 214-197 | 52.1 | 50.0 | 2.1 | -1.12 | -0.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 485-501 | 49.2 | 50.0 | -0.8 | -62.11 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 485-490 | 49.7 | 50.0 | -0.3 | -50.97 | -5.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 880-902 | 49.4 | 50.0 | -0.6 | -99.47 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 141-132 | 51.6 | 50.0 | 1.6 | -7.4 | -2.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 78-60 | 56.5 | 50.0 | 6.5 | +9.35 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 145-123 | 54.1 | 50.0 | 4.1 | +5.97 | 2.2 |  |  | no edge shown yet |
| follow_move+money_moving | total | 526-540 | 49.3 | 50.0 | -0.6 | -60.2 | -5.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 538-543 | 49.8 | 50.0 | -0.2 | -52.21 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 308-292 | 51.3 | 50.0 | 1.3 | -13.75 | -2.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 275-244 | 53.0 | 50.0 | 2.9 | +1.0 | 0.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 250-212 | 54.1 | 50.0 | 4.1 | +12.82 | 2.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 316-332 | 48.8 | 50.0 | -1.2 | -40.78 | -6.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 357-352 | 50.4 | 50.0 | 0.4 | -26.4 | -3.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 207-214 | 49.2 | 50.0 | -0.8 | -23.47 | -5.6 |  |  | no edge shown yet |
| money_delta+money_moving | total | 294-273 | 51.9 | 50.0 | 1.9 | -3.7 | -0.7 |  |  | no edge shown yet |
| follow_move+money_level | total | 435-422 | 50.8 | 50.0 | 0.7 | -28.59 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 217-178 | 54.9 | 50.0 | 4.9 | +17.32 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 226-200 | 53.1 | 50.0 | 3.0 | +3.61 | 0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 231-204 | 53.1 | 50.0 | 3.1 | +4.08 | 0.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 122-98 | 55.5 | 50.0 | 5.4 | +10.98 | 5.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 126-99 | 56.0 | 50.0 | 6.0 | +13.54 | 6.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 102-73 | 58.3 | 50.0 | 8.3 | +17.67 | 10.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 45-22 | 67.2 | 50.0 | 17.2 | +18.24 | 27.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 29-18 | 61.7 | 50.0 | 11.7 | +8.17 | 17.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 92-102 | 47.4 | 50.0 | -2.5 | -17.44 | -9.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 294-270 | 52.1 | 50.0 | 2.2 | -0.7 | -0.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 201-208 | 49.1 | 50.0 | -0.8 | -22.91 | -5.6 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 109-100 | 52.2 | 50.0 | 2.2 | -0.67 | -0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 155-131 | 54.2 | 50.0 | 4.2 | +10.78 | 3.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 359-354 | 50.4 | 50.0 | 0.4 | -26.49 | -3.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 433-420 | 50.8 | 50.0 | 0.8 | -25.21 | -3.0 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 70-65 | 51.9 | 50.0 | 1.9 | -1.04 | -0.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 50.0 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-15 | 70.6 | 50.0 | 20.6 | +17.16 | 33.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 169-136 | 55.4 | 50.0 | 5.5 | +19.5 | 6.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 309-268 | 53.6 | 50.0 | 3.6 | +15.49 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 61-43 | 58.7 | 50.0 | 8.7 | +13.0 | 12.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 105-81 | 56.5 | 50.0 | 6.5 | +14.63 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 195-155 | 55.7 | 50.0 | 5.8 | +24.13 | 6.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 300-262 | 53.4 | 50.0 | 3.4 | +13.27 | 2.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 200-160 | 55.6 | 50.0 | 5.6 | +23.73 | 6.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 181-143 | 55.9 | 50.0 | 5.9 | +23.27 | 7.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 71-47 | 60.2 | 50.0 | 10.2 | +17.42 | 14.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 169-136 | 55.4 | 50.0 | 5.5 | +19.5 | 6.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 200-160 | 55.6 | 50.0 | 5.6 | +23.73 | 6.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 73-49 | 59.8 | 50.0 | 9.9 | +17.12 | 14.0 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 309-268 | 53.6 | 50.0 | 3.6 | +15.49 | 2.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 110-82 | 57.3 | 50.0 | 7.3 | +18.99 | 9.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 169-134 | 55.8 | 50.0 | 5.8 | +20.9 | 6.9 |  |  | no edge shown yet |
| money_delta+pin_value | total | 96-63 | 60.4 | 50.0 | 10.4 | +23.98 | 15.1 |  |  | !! IMPLAUSIBLE: money_delta+pin_value close total all 60.4% on n=159. A -110 market outside 40-60% at this sample is a measurement bug until proven otherwise. Recompute from source.  ||  PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 153-158 | 49.2 | 50.0 | -0.8 | -17.05 | -5.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 92-87 | 51.4 | 50.0 | 1.4 | -2.32 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 170-172 | 49.7 | 50.0 | -0.2 | -15.36 | -4.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 394-589 | 40.1 | -1.2 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 173-238 | 42.1 | 0.3 | -7.4 |  |
| rlm_quiet | close | <1k bets | 105-128 | 45.1 | 3.4 | 4.6 |  |
| rlm_quiet | close | pin $1-2k | 218-290 | 42.9 | -0.7 | -3.9 |  |
| rlm_quiet | close | pin $2k+ | 187-256 | 42.2 | 5.1 | 0.4 |  |
| rlm_quiet | close | pin limit <$1k | 113-106 | 51.6 | 1.9 | 2.4 |  |
| pin_move | close | 1-3k bets | 895-854 | 51.2 | 2.0 | 0.5 |  |
| pin_move | close | 3k+ bets | 368-414 | 47.1 | -2.9 | -8.4 |  |
| pin_move | close | <1k bets | 184-176 | 51.1 | 1.1 | 2.7 |  |
| pin_move | close | pin $1-2k | 681-658 | 50.9 | 0.9 | 0.2 |  |
| pin_move | close | pin $2k+ | 530-566 | 48.4 | -0.4 | -5.1 |  |
| pin_move | close | pin limit <$1k | 236-223 | 51.4 | 1.5 | 0.7 |  |
| money_delta | close | 1-3k bets | 514-640 | 44.5 | 0.4 | -6.1 |  |
| money_delta | close | 3k+ bets | 232-286 | 44.8 | 1.5 | -1.0 |  |
| money_delta | close | <1k bets | 107-143 | 42.8 | -0.3 | 0.0 |  |
| money_delta | close | pin $1-2k | 308-328 | 48.4 | 3.0 | 3.1 |  |
| money_delta | close | pin $2k+ | 226-316 | 41.7 | 1.2 | -6.6 |  |
| money_delta | close | pin limit <$1k | 131-113 | 53.7 | 3.9 | 4.7 |  |
| pin_rlm | close | 1-3k bets | 234-289 | 44.7 | 3.6 | 4.5 |  |
| pin_rlm | close | 3k+ bets | 95-140 | 40.4 | -0.8 | -9.7 |  |
| pin_rlm | close | <1k bets | 53-54 | 49.5 | 8.5 | 22.0 |  |
| pin_rlm | close | pin $1-2k | 173-200 | 46.4 | 3.0 | 7.0 |  |
| pin_rlm | close | pin $2k+ | 119-216 | 35.5 | 0.7 | -10.0 |  |
| pin_rlm | close | pin limit <$1k | 90-67 | 57.3 | 7.9 | 20.3 |  |
| follow_move | close | 1-3k bets | 1443-1349 | 51.7 | 1.6 | -3.6 |  |
| follow_move | close | 3k+ bets | 552-575 | 49.0 | -1.8 | -8.1 |  |
| follow_move | close | <1k bets | 355-307 | 53.6 | 2.5 | -1.6 |  |
| follow_move | close | pin $1-2k | 759-766 | 49.8 | -0.3 | -4.7 |  |
| follow_move | close | pin $2k+ | 661-592 | 52.8 | 2.2 | -1.4 |  |
| follow_move | close | pin limit <$1k | 285-271 | 51.3 | 1.2 | -1.1 |  |
| rlm_ratio | close | 1-3k bets | 336-430 | 43.9 | 1.2 | -2.4 |  |
| rlm_ratio | close | 3k+ bets | 126-174 | 42.0 | -0.5 | -8.6 |  |
| rlm_ratio | close | <1k bets | 80-80 | 50.0 | 7.5 | 13.3 |  |
| rlm_ratio | close | pin $1-2k | 206-222 | 48.1 | 3.7 | 6.1 |  |
| rlm_ratio | close | pin $2k+ | 116-179 | 39.3 | 2.9 | -6.5 |  |
| rlm_ratio | close | pin limit <$1k | 109-86 | 55.9 | 6.3 | 11.3 |  |
| money_level | close | 1-3k bets | 1892-1355 | 58.3 | 2.7 | -2.2 |  |
| money_level | close | 3k+ bets | 718-617 | 53.8 | -1.5 | -6.8 |  |
| money_level | close | <1k bets | 438-328 | 57.2 | 0.9 | -7.6 |  |
| money_level | close | pin $1-2k | 911-815 | 52.8 | -1.0 | -6.7 |  |
| money_level | close | pin $2k+ | 846-643 | 56.8 | -0.9 | -5.8 |  |
| money_level | close | pin limit <$1k | 324-320 | 50.3 | 0.0 | -4.7 |  |
| sharp_gap | close | 1-3k bets | 1477-1626 | 47.6 | -0.3 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 590-704 | 45.6 | -1.8 | -6.9 |  |
| sharp_gap | close | <1k bets | 360-363 | 49.8 | 1.2 | -3.8 |  |
| sharp_gap | close | pin $1-2k | 781-874 | 47.2 | -1.0 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 645-788 | 45.0 | -1.0 | -6.9 |  |
| sharp_gap | close | pin limit <$1k | 321-297 | 51.9 | 2.1 | 1.9 |  |
| money_moving | close | 1-3k bets | 1487-1623 | 47.8 | -0.3 | -6.8 |  |
| money_moving | close | 3k+ bets | 593-705 | 45.7 | -2.2 | -7.9 |  |
| money_moving | close | <1k bets | 353-362 | 49.4 | 1.0 | -3.3 |  |
| money_moving | close | pin $1-2k | 782-876 | 47.2 | -1.3 | -5.2 |  |
| money_moving | close | pin $2k+ | 656-778 | 45.7 | -0.4 | -5.9 |  |
| money_moving | close | pin limit <$1k | 313-309 | 50.3 | 0.5 | -1.1 |  |
| pin_value | close | 1-3k bets | 647-594 | 52.1 | 3.5 | 3.2 |  |
| pin_value | close | 3k+ bets | 230-262 | 46.7 | -2.5 | -9.5 |  |
| pin_value | close | <1k bets | 145-123 | 54.1 | 5.7 | 9.2 |  |
| pin_value | close | pin $1-2k | 481-483 | 49.9 | 1.0 | -2.1 |  |
| pin_value | close | pin $2k+ | 290-312 | 48.2 | 0.5 | -1.0 |  |
| pin_value | close | pin limit <$1k | 253-185 | 57.8 | 7.8 | 10.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 537-535 | 50.1 | -0.9 | -8.4 |  |
| consensus_gap | close | 3k+ bets | 239-219 | 52.2 | -0.5 | 1.6 |  |
| consensus_gap | close | <1k bets | 115-152 | 43.1 | -6.5 | -18.1 |  |
| consensus_gap | close | pin $1-2k | 267-250 | 51.6 | 0.1 | 1.8 |  |
| consensus_gap | close | pin $2k+ | 277-238 | 53.8 | -0.8 | -0.3 |  |
| consensus_gap | close | pin limit <$1k | 97-80 | 54.8 | 4.9 | 5.5 |  |
| consensus_gap+follow_move | close | 1-3k bets | 183-159 | 53.5 | 1.7 | -2.8 |  |
| consensus_gap+money_level | close | 1-3k bets | 371-209 | 64.0 | 3.9 | 2.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 235-272 | 46.4 | -1.8 | -7.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 136-112 | 54.8 | 3.8 | 8.2 |  |
| consensus_gap+pin_value | close | 1-3k bets | 194-189 | 50.7 | 3.7 | 3.2 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 235-276 | 46.0 | -1.7 | -7.8 |  |
| follow_move+money_level | close | 1-3k bets | 857-591 | 59.2 | 3.4 | -1.4 |  |
| follow_move+money_moving | close | 1-3k bets | 770-800 | 49.0 | 0.8 | -3.8 |  |
| follow_move+pin_move | close | 1-3k bets | 648-629 | 50.7 | 1.5 | -0.7 |  |
| follow_move+pin_value | close | 1-3k bets | 234-189 | 55.3 | 5.9 | 7.0 |  |
| follow_move+sharp_gap | close | 1-3k bets | 773-804 | 49.0 | 0.9 | -3.5 |  |
| money_level+money_moving | close | 1-3k bets | 1008-837 | 54.6 | 1.8 | -2.7 |  |
| money_level+pin_move | close | 1-3k bets | 491-411 | 54.4 | 1.6 | -1.0 |  |
| money_level+pin_value | close | 1-3k bets | 336-272 | 55.3 | 5.3 | 3.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 993-832 | 54.4 | 1.7 | -2.7 |  |
| money_moving+pin_move | close | 1-3k bets | 516-516 | 50.0 | 2.2 | 1.5 |  |
| money_moving+pin_value | close | 1-3k bets | 295-287 | 50.7 | 2.7 | 1.4 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1435-1576 | 47.7 | -0.3 | -6.5 |  |
| pin_move+pin_value | close | 1-3k bets | 296-256 | 53.6 | 4.0 | 2.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 519-521 | 49.9 | 2.2 | 1.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 300-296 | 50.3 | 2.3 | 0.6 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 394-589 | 40.1 | -1.2 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 216-336 | 39.1 | -1.6 | -6.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 54-98 | 35.5 | -3.3 | -14.8 |  |
| follow_move+money_delta | close | 1-3k bets | 260-310 | 45.6 | 0.9 | -6.1 |  |
| money_delta+money_level | close | 1-3k bets | 158-147 | 51.8 | 3.9 | 3.9 |  |
| money_delta+money_moving | close | 1-3k bets | 375-518 | 42.0 | -0.7 | -8.6 |  |
| money_delta+pin_value | close | 1-3k bets | 114-95 | 54.5 | 7.4 | 11.1 |  |
| money_delta+sharp_gap | close | 1-3k bets | 374-514 | 42.1 | -0.6 | -8.3 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 192-201 | 48.9 | 3.4 | 1.8 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-49 | 39.5 | 1.3 | 2.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 81-58 | 58.3 | 10.9 | 12.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 221-233 | 48.7 | 5.7 | 9.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 65-60 | 52.0 | 6.1 | 11.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 234-289 | 44.7 | 3.6 | 4.5 |  |
| money_delta+pin_rlm | close | 1-3k bets | 122-161 | 43.1 | 2.0 | -2.8 |  |
| money_moving+pin_rlm | close | 1-3k bets | 229-281 | 44.9 | 3.7 | 5.2 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 38-52 | 42.2 | 2.5 | -0.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 336-430 | 43.9 | 1.2 | -2.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 170-228 | 42.7 | -0.1 | -8.9 |  |
| money_level+rlm_ratio | close | 1-3k bets | 128-115 | 52.7 | 4.8 | 2.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 328-419 | 43.9 | 1.2 | -2.1 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 195-199 | 49.5 | 5.6 | 9.0 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 61-48 | 56.0 | 7.7 | 7.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 336-430 | 43.9 | 1.2 | -2.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 29-67 | 30.2 | -7.0 | -23.6 |  |
| follow_move+pin_rlm | close | 1-3k bets | 184-213 | 46.3 | 4.1 | 4.3 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 210-332 | 38.7 | -1.9 | -7.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 198-245 | 44.7 | 1.8 | 0.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 100-150 | 40.0 | 0.8 | 0.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 184-213 | 46.3 | 4.1 | 4.3 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 174-287 | 37.7 | -1.7 | -6.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 120-194 | 38.2 | -3.0 | -15.6 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 54-61 | 47.0 | -0.6 | -1.1 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 96-72 | 57.1 | 1.3 | 0.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 104-121 | 46.2 | -3.4 | 4.2 |  |
| consensus_gap+pin_move | close | 3k+ bets | 71-60 | 54.2 | -0.0 | -0.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.3 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 82-77 | 51.6 | 3.2 | 4.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 8.5 | 11.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 104-121 | 46.2 | -2.6 | 5.9 |  |
| follow_move+money_moving | close | 3k+ bets | 280-352 | 44.3 | -4.3 | -13.5 |  |
| follow_move+pin_move | close | 3k+ bets | 285-295 | 49.1 | -1.0 | -4.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 84-100 | 45.7 | 3.2 | 0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 84-93 | 47.5 | -2.4 | -10.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 126-174 | 42.0 | -0.5 | -8.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 278-352 | 44.1 | -3.9 | -12.6 |  |
| money_moving+pin_move | close | 3k+ bets | 192-252 | 43.2 | -5.2 | -13.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 91-133 | 40.6 | -0.4 | -8.9 |  |
| money_moving+pin_value | close | 3k+ bets | 107-142 | 43.0 | -5.5 | -13.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 120-168 | 41.7 | -0.8 | -9.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 569-679 | 45.6 | -2.0 | -7.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 90-115 | 43.9 | 0.8 | -2.6 |  |
| pin_move+pin_value | close | 3k+ bets | 105-127 | 45.3 | -4.4 | -14.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 84-97 | 46.4 | 2.5 | 0.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 189-256 | 42.5 | -5.6 | -14.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-30 | 44.4 | -2.9 | -15.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 84-100 | 45.7 | 3.2 | 0.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 95-140 | 40.4 | -0.8 | -9.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-24 | 48.9 | 0.3 | -7.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 109-143 | 43.3 | -5.4 | -13.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 126-174 | 42.0 | -0.5 | -8.6 |  |
| follow_move+money_delta | close | 3k+ bets | 99-144 | 40.7 | -2.9 | -12.2 |  |
| money_level+money_moving | close | 3k+ bets | 365-372 | 49.5 | -3.1 | -9.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 356-366 | 49.3 | -2.9 | -8.9 |  |
| follow_move+money_level | close | 3k+ bets | 303-270 | 52.9 | -3.6 | -10.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-42 | 46.2 | -0.5 | -7.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 151-119 | 55.9 | -3.9 | -8.1 |  |
| money_level+pin_move | close | 3k+ bets | 181-190 | 48.8 | -5.4 | -12.6 |  |
| money_level+pin_value | close | 3k+ bets | 114-135 | 45.8 | -4.7 | -14.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 20-25 | 44.4 | 3.1 | -4.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 173-238 | 42.1 | 0.3 | -7.4 |  |
| money_delta+money_moving | close | 3k+ bets | 175-228 | 43.4 | 1.0 | -0.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 76-118 | 39.2 | -0.9 | -10.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 94-145 | 39.3 | -1.9 | -12.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 90-143 | 38.6 | -2.8 | -14.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 34-38 | 47.2 | 8.0 | 28.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 53-83 | 39.0 | -1.4 | -10.2 |  |
| money_delta+sharp_gap | close | 3k+ bets | 171-221 | 43.6 | 1.4 | 0.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 100-117 | 46.1 | 3.2 | 1.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 49-69 | 41.5 | 1.4 | -3.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 25-34 | 42.4 | -6.7 | -19.5 |  |
| money_delta+money_level | close | 3k+ bets | 61-70 | 46.6 | 0.7 | -6.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-26 | 49.0 | 4.4 | 1.3 |  |
| money_delta+pin_value | close | 3k+ bets | 48-53 | 47.5 | 0.4 | -6.5 |  |
| money_delta+pin_move | close | 3k+ bets | 81-103 | 44.0 | -1.3 | -5.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 57-74 | 43.5 | 2.4 | -0.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 68-88 | 43.6 | 1.6 | -2.1 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 225-188 | 54.5 | 0.9 | -7.9 |  |
| money_level+sharp_gap | close | <1k bets | 235-189 | 55.4 | 1.5 | -7.4 |  |
| money_moving+sharp_gap | close | <1k bets | 344-355 | 49.2 | 0.9 | -3.4 |  |
| consensus_gap+money_level | close | <1k bets | 76-63 | 54.7 | -5.5 | -18.6 |  |
| consensus_gap+money_moving | close | <1k bets | 47-71 | 39.8 | -8.4 | -19.0 |  |
| consensus_gap+pin_move | close | <1k bets | 17-22 | 43.6 | -10.0 | -14.7 |  |
| consensus_gap+pin_value | close | <1k bets | 32-37 | 46.4 | 0.1 | 7.3 |  |
| consensus_gap+sharp_gap | close | <1k bets | 46-73 | 38.7 | -9.0 | -20.6 |  |
| money_level+pin_move | close | <1k bets | 96-88 | 52.2 | -1.3 | -6.0 |  |
| money_level+pin_value | close | <1k bets | 63-62 | 50.4 | 0.3 | -5.4 |  |
| money_moving+pin_move | close | <1k bets | 94-94 | 50.0 | 2.3 | 9.1 |  |
| money_moving+pin_value | close | <1k bets | 61-48 | 56.0 | 8.2 | 18.6 |  |
| pin_move+pin_value | close | <1k bets | 66-54 | 55.0 | 5.6 | 7.6 |  |
| pin_move+sharp_gap | close | <1k bets | 94-94 | 50.0 | 2.1 | 7.3 |  |
| pin_value+sharp_gap | close | <1k bets | 60-47 | 56.1 | 8.2 | 19.1 |  |
| follow_move+money_delta | close | <1k bets | 53-62 | 46.1 | 2.2 | 3.7 |  |
| follow_move+money_moving | close | <1k bets | 170-151 | 53.0 | 3.9 | 3.5 |  |
| follow_move+pin_move | close | <1k bets | 124-119 | 51.0 | 1.0 | 4.0 |  |
| follow_move+sharp_gap | close | <1k bets | 171-152 | 52.9 | 3.6 | 1.7 |  |
| money_delta+money_moving | close | <1k bets | 77-113 | 40.5 | -0.9 | 1.3 |  |
| money_delta+pin_move | close | <1k bets | 26-39 | 40.0 | -4.6 | -2.6 |  |
| money_delta+sharp_gap | close | <1k bets | 77-113 | 40.5 | -0.9 | 1.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 105-128 | 45.1 | 3.4 | 4.6 |  |
| follow_move+rlm_ratio | close | <1k bets | 80-80 | 50.0 | 7.5 | 13.3 |  |
| money_delta+rlm_quiet | close | <1k bets | 33-38 | 46.5 | 5.5 | 13.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 41-46 | 47.1 | 4.6 | 10.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 63-56 | 52.9 | 11.3 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 80-78 | 50.6 | 8.0 | 14.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 52-49 | 51.5 | 11.3 | 25.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 61-58 | 51.3 | 9.6 | 21.1 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 80-80 | 50.0 | 7.5 | 13.3 |  |
| follow_move+money_level | close | <1k bets | 195-121 | 61.7 | 3.6 | -3.5 |  |
| consensus_gap+money_delta | close | <1k bets | 11-28 | 28.2 | -8.1 | -11.7 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.6 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 23-35 | 39.7 | -0.7 | 3.7 |  |
| money_moving+pin_rlm | close | <1k bets | 53-54 | 49.5 | 8.5 | 22.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 53-54 | 49.5 | 8.5 | 22.0 |  |
| money_delta+pin_value | close | <1k bets | 21-13 | 61.8 | 14.7 | 38.1 |  |
| consensus_gap+follow_move | close | <1k bets | 36-28 | 56.2 | -0.3 | -12.3 |  |
| follow_move+pin_rlm | close | <1k bets | 42-36 | 53.8 | 11.8 | 33.6 |  |
| follow_move+pin_value | close | <1k bets | 49-29 | 62.8 | 13.5 | 20.3 |  |
| pin_move+pin_rlm | close | <1k bets | 49-41 | 54.4 | 10.9 | 31.8 |  |
| pin_move+rlm_quiet | close | <1k bets | 42-37 | 53.2 | 9.5 | 33.2 |  |
| pin_move+rlm_ratio | close | <1k bets | 41-34 | 54.7 | 10.6 | 33.6 |  |
| pin_rlm+pin_value | close | <1k bets | 14-7 | 66.7 | 22.2 | 46.5 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 29-19 | 60.4 | 20.9 | 64.1 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 42-36 | 53.8 | 11.8 | 33.6 |  |
| pin_value+rlm_quiet | close | <1k bets | 15-10 | 60.0 | 11.0 | 17.9 |  |
| pin_value+rlm_ratio | close | <1k bets | 12-4 | 75.0 | 26.5 | 47.8 |  |
| money_delta+money_level | close | <1k bets | 20-32 | 38.5 | -6.8 | -24.1 |  |
| money_level+pin_rlm | close | <1k bets | 15-15 | 50.0 | 4.7 | -2.6 |  |
| money_level+rlm_ratio | close | <1k bets | 23-24 | 48.9 | 3.0 | -4.6 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.6 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.5 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 103-82 | 55.7 | 1.9 | 0.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 116-126 | 47.9 | -1.5 | 2.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 102-87 | 54.0 | 1.2 | 6.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-25 | 45.7 | 4.3 | 20.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 140-144 | 49.3 | 1.9 | -0.0 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 114-123 | 48.1 | -0.5 | 4.1 |  |
| follow_move+money_moving | close | pin $1-2k | 427-464 | 47.9 | -0.7 | -3.7 |  |
| follow_move+pin_move | close | pin $1-2k | 490-495 | 49.7 | -0.1 | -1.8 |  |
| follow_move+pin_rlm | close | pin $1-2k | 146-158 | 48.0 | 3.6 | 9.3 |  |
| follow_move+pin_value | close | pin $1-2k | 177-169 | 51.2 | 1.4 | -3.3 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 206-222 | 48.1 | 3.7 | 6.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 430-465 | 48.0 | -0.5 | -3.5 |  |
| money_moving+pin_move | close | pin $1-2k | 376-403 | 48.3 | -0.5 | -0.9 |  |
| money_moving+pin_rlm | close | pin $1-2k | 168-191 | 46.8 | 3.1 | 8.3 |  |
| money_moving+pin_value | close | pin $1-2k | 204-229 | 47.1 | -1.4 | -7.0 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 202-212 | 48.8 | 4.0 | 7.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 757-849 | 47.1 | -1.1 | -4.8 |  |
| pin_move+pin_rlm | close | pin $1-2k | 167-173 | 49.1 | 4.2 | 11.9 |  |
| pin_move+pin_value | close | pin $1-2k | 219-221 | 49.8 | -0.1 | -5.0 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 157-154 | 50.5 | 4.7 | 12.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 379-408 | 48.2 | -0.4 | -1.2 |  |
| pin_rlm+pin_value | close | pin $1-2k | 43-50 | 46.2 | -1.5 | -7.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 146-158 | 48.0 | 3.6 | 9.3 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 173-200 | 46.4 | 3.0 | 7.0 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-42 | 50.6 | 1.4 | -3.8 |  |
| pin_value+sharp_gap | close | pin $1-2k | 206-227 | 47.6 | -0.9 | -6.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 206-222 | 48.1 | 3.7 | 6.1 |  |
| follow_move+money_level | close | pin $1-2k | 435-376 | 53.6 | -0.3 | -5.8 |  |
| money_level+rlm_ratio | close | pin $1-2k | 75-66 | 53.2 | 5.9 | 3.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 486-496 | 49.5 | -1.9 | -8.4 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 14-23 | 37.8 | -4.6 | -16.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 218-290 | 42.9 | -0.7 | -3.9 |  |
| money_level+money_moving | close | pin $1-2k | 490-500 | 49.5 | -2.1 | -8.7 |  |
| consensus_gap+money_level | close | pin $1-2k | 169-133 | 56.0 | -1.3 | -5.2 |  |
| money_level+pin_value | close | pin $1-2k | 242-226 | 51.7 | 1.7 | -3.3 |  |
| money_level+pin_move | close | pin $1-2k | 365-340 | 51.8 | -0.8 | -5.4 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 131-161 | 44.9 | 1.3 | 6.0 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 146-174 | 45.6 | 0.6 | 4.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 81-106 | 43.3 | 0.4 | 9.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 106-138 | 43.4 | 1.0 | 6.4 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 131-165 | 44.3 | 1.0 | 4.2 |  |
| money_level+pin_rlm | close | pin $1-2k | 54-49 | 52.4 | 6.2 | 2.7 |  |
| follow_move+money_delta | close | pin $1-2k | 160-175 | 47.8 | 2.4 | 0.9 |  |
| money_delta+money_moving | close | pin $1-2k | 222-265 | 45.6 | 1.4 | 0.7 |  |
| money_delta+pin_move | close | pin $1-2k | 148-148 | 50.0 | 3.5 | 6.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 98-114 | 46.2 | 3.1 | 6.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 110-124 | 47.0 | 2.9 | 3.5 |  |
| money_delta+sharp_gap | close | pin $1-2k | 221-261 | 45.9 | 1.7 | 1.4 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 92-85 | 52.0 | 4.3 | 1.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-36 | 47.8 | 6.5 | 27.1 |  |
| money_delta+pin_value | close | pin $1-2k | 91-79 | 53.5 | 5.3 | 7.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 72-105 | 40.7 | -2.0 | -5.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 38-63 | 37.6 | -11.4 | -27.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 92-63 | 59.4 | 1.6 | -2.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-50 | 30.6 | -4.9 | -30.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 188-118 | 61.4 | -3.1 | -5.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 101-138 | 42.3 | -6.3 | -7.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 84-79 | 51.5 | -1.4 | -5.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 96-98 | 49.5 | 4.2 | 9.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -6.0 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 101-142 | 41.6 | -6.8 | -7.7 |  |
| follow_move+money_delta | close | pin $2k+ | 94-133 | 41.4 | 1.0 | -8.3 |  |
| follow_move+money_level | close | pin $2k+ | 367-243 | 60.2 | 0.6 | -3.1 |  |
| follow_move+money_moving | close | pin $2k+ | 300-338 | 47.0 | 0.6 | -5.8 |  |
| follow_move+pin_move | close | pin $2k+ | 406-391 | 50.9 | 1.9 | -0.3 |  |
| follow_move+pin_value | close | pin $2k+ | 86-76 | 53.1 | 4.6 | 6.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 116-179 | 39.3 | 2.9 | -6.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 294-340 | 46.4 | 0.1 | -6.4 |  |
| money_delta+money_level | close | pin $2k+ | 61-58 | 51.3 | 6.3 | 3.4 |  |
| money_delta+money_moving | close | pin $2k+ | 163-250 | 39.5 | 1.1 | -7.1 |  |
| money_delta+pin_move | close | pin $2k+ | 89-138 | 39.2 | -2.3 | -12.9 |  |
| money_delta+pin_value | close | pin $2k+ | 48-63 | 43.2 | -0.7 | -6.7 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 55-93 | 37.2 | 0.5 | -10.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 161-247 | 39.5 | 1.1 | -6.9 |  |
| money_level+money_moving | close | pin $2k+ | 439-407 | 51.9 | -1.1 | -5.6 |  |
| money_level+pin_move | close | pin $2k+ | 273-226 | 54.7 | -1.1 | -4.5 |  |
| money_level+pin_value | close | pin $2k+ | 134-137 | 49.4 | -0.9 | -8.3 |  |
| money_level+rlm_ratio | close | pin $2k+ | 39-39 | 50.0 | 5.0 | 0.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 433-412 | 51.2 | -1.6 | -6.2 |  |
| money_moving+pin_move | close | pin $2k+ | 274-321 | 46.1 | 0.0 | -5.6 |  |
| money_moving+pin_value | close | pin $2k+ | 142-168 | 45.8 | -0.7 | -1.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 116-177 | 39.6 | 3.2 | -5.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 637-770 | 45.3 | -0.7 | -6.3 |  |
| pin_move+pin_value | close | pin $2k+ | 129-133 | 49.2 | 0.4 | -5.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 92-121 | 43.2 | 5.4 | 2.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 270-325 | 45.4 | -0.6 | -6.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-18 | 45.5 | 1.8 | -10.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 142-172 | 45.2 | -1.4 | -2.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 116-179 | 39.3 | 2.9 | -6.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -9.2 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-24 | 33.3 | -1.0 | -28.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 94-139 | 40.3 | 4.9 | -1.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 187-256 | 42.2 | 5.1 | 0.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 119-213 | 35.8 | 1.2 | -9.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 90-146 | 38.1 | 3.9 | -5.6 |  |
| pin_move+pin_rlm | close | pin $2k+ | 104-149 | 41.1 | 4.5 | -0.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 133-169 | 44.0 | 5.7 | 3.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 59-106 | 35.8 | 3.8 | -3.8 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 94-139 | 40.3 | 4.9 | -1.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 119-216 | 35.5 | 0.7 | -10.0 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 69-125 | 35.6 | 3.6 | -6.6 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 89-147 | 37.7 | 3.3 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 57-119 | 32.4 | -2.1 | -16.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 38-27 | 58.5 | 14.8 | 17.1 |  |
| pin_rlm+pin_value | close | pin $2k+ | 22-33 | 40.0 | -0.3 | -4.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 54-88 | 38.0 | 1.5 | -9.9 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 18-24 | 42.9 | -0.9 | 7.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 69-71 | 49.3 | -0.6 | -5.3 |  |
| money_level+money_moving | close | pin limit <$1k | 163-166 | 49.5 | -0.5 | -5.4 |  |
| money_level+sharp_gap | close | pin limit <$1k | 163-158 | 50.8 | 0.7 | -3.3 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 298-282 | 51.4 | 1.6 | 1.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 52-49 | 51.5 | 1.1 | -4.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 38-28 | 57.6 | 8.3 | 15.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 73-61 | 54.5 | 4.9 | 6.1 |  |
| follow_move+money_moving | close | pin limit <$1k | 175-171 | 50.6 | 0.8 | -1.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 184-171 | 51.8 | 1.9 | 1.1 |  |
| money_level+pin_move | close | pin limit <$1k | 130-126 | 50.8 | 0.6 | -3.4 |  |
| money_level+pin_value | close | pin limit <$1k | 137-107 | 56.1 | 6.1 | 6.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 119-84 | 58.6 | 8.6 | 13.5 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 40-21 | 65.6 | 15.8 | 22.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 47-41 | 53.4 | 4.2 | 6.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 50-44 | 53.2 | 3.9 | 5.6 |  |
| follow_move+money_level | close | pin limit <$1k | 146-142 | 50.7 | 0.3 | -4.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 161-160 | 50.2 | 0.3 | -1.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 104-67 | 60.8 | 10.8 | 15.4 |  |
| money_moving+pin_move | close | pin limit <$1k | 152-141 | 51.9 | 2.1 | 3.2 |  |
| money_moving+pin_value | close | pin limit <$1k | 117-81 | 59.1 | 9.2 | 14.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 153-141 | 52.0 | 2.2 | 3.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 121-88 | 57.9 | 8.0 | 12.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 113-106 | 51.6 | 1.9 | 2.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 77-64 | 54.6 | 5.1 | 10.0 |  |
| money_delta+money_moving | close | pin limit <$1k | 108-96 | 52.9 | 3.2 | 3.7 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 19-12 | 61.3 | 12.7 | 30.8 |  |
| money_delta+money_level | close | pin limit <$1k | 35-37 | 48.6 | -1.6 | -6.9 |  |
| money_delta+pin_value | close | pin limit <$1k | 44-19 | 69.8 | 20.2 | 40.0 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 106-94 | 53.0 | 3.2 | 3.8 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 62-57 | 52.1 | 2.4 | 3.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.2 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 47-37 | 56.0 | 6.5 | 12.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 86-64 | 57.3 | 8.0 | 20.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 89-67 | 57.1 | 7.5 | 16.9 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 38-14 | 73.1 | 23.5 | 48.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 90-67 | 57.3 | 7.9 | 20.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 38-18 | 67.9 | 17.9 | 29.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 35-32 | 52.2 | 2.9 | 0.5 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 61-56 | 52.1 | 2.7 | 6.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 70-52 | 57.4 | 7.8 | 16.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 109-86 | 55.9 | 6.3 | 11.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 57-50 | 53.3 | 3.5 | 2.5 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 70-62 | 53.0 | 3.5 | 7.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 102-82 | 55.4 | 5.8 | 10.7 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 71-55 | 56.3 | 6.7 | 14.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 38-26 | 59.4 | 10.4 | 25.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 70-52 | 57.4 | 7.8 | 16.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 66-50 | 56.9 | 7.5 | 15.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 109-86 | 55.9 | 6.3 | 11.3 |  |
| money_level+pin_rlm | close | pin limit <$1k | 29-23 | 55.8 | 5.4 | 6.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 36-31 | 53.7 | 3.8 | 3.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 38-16 | 70.4 | 20.4 | 34.5 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-7 | 63.2 | 14.3 | 20.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 70-86 | 44.9 | 8.3 | 19.5 | 0.34 |
| rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.7 | -22.3 | -0.01 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.6 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.0 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.6 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.7 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.6 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 13-12 | 52.0 | 12.4 | 20.6 | 0.86 |
| money_delta | early | first seen late | 5-3 | 62.5 | 21.0 | 72.7 | 0.42 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.7 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -20.0 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.9 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.0 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1147-1019 | 53.0 | 2.6 | -1.4 | 0.07 |
| follow_move | early | first seen late | 159-134 | 54.3 | 2.1 | -6.8 | 0.2 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.1 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.3 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 47-37 | 56.0 | 18.3 | 56.0 | 0.41 |
| rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.1 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.5 | 25.9 | 0.46 |
| money_level | early | <1k bets | 263-179 | 59.5 | 0.7 | -6.4 | -0.25 |
| money_level | early | first seen late | 90-50 | 64.3 | 7.0 | 5.9 | 0.36 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | 0.3 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.6 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.6 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 220-189 | 53.8 | 4.5 | 4.5 | 0.11 |
| sharp_gap | early | first seen late | 70-61 | 53.4 | 5.9 | 15.1 | 0.38 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.0 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.6 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 153-135 | 53.1 | 3.2 | 6.3 | 0.33 |
| money_moving | early | first seen late | 61-31 | 66.3 | 16.2 | 23.8 | -0.18 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.6 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 35-39 | 47.3 | -0.9 | -10.8 | 0.17 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.4 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 563-583 | 49.1 | -2.2 | -10.2 | 0.45 |
| consensus_gap | early | first seen late | 75-98 | 43.4 | -5.5 | -13.5 | 0.26 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.3 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 38.9 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.3 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.5 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.0 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 22.3 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.3 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.4 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.3 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.5 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.6 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.1 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.7 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.1 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.1 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.1 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.1 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.9 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.9 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.9 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 88-72 | 55.0 | 0.9 | 1.4 | 0.91 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.2 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.2 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.8 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 85-59 | 59.0 | 2.5 | -0.8 | 0.19 |
| money_level+sharp_gap | early | <1k bets | 149-97 | 60.6 | 4.2 | -2.3 | -0.13 |
| money_moving+sharp_gap | early | <1k bets | 91-80 | 53.2 | 5.6 | 16.9 | 0.39 |
| follow_move+money_level | early | <1k bets | 126-55 | 69.6 | 10.0 | 6.5 | 0.0 |
| follow_move+money_delta | early | <1k bets | 8-7 | 53.3 | 13.4 | 37.9 | 1.15 |
| follow_move+money_moving | early | <1k bets | 78-57 | 57.8 | 8.3 | 25.7 | 0.62 |
| follow_move+sharp_gap | early | <1k bets | 112-69 | 61.9 | 13.1 | 26.2 | 0.31 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -4.2 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 12-12 | 50.0 | 10.9 | 17.7 | 0.9 |
| money_delta+sharp_gap | early | <1k bets | 9-10 | 47.4 | 10.2 | 18.3 | 1.14 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 70-86 | 44.9 | 8.3 | 19.5 | 0.34 |
| money_moving+rlm_quiet | early | <1k bets | 27-29 | 48.2 | 10.0 | 49.1 | 0.54 |
| rlm_quiet+sharp_gap | early | <1k bets | 36-32 | 52.9 | 16.3 | 52.9 | 0.05 |
| follow_move+rlm_ratio | early | <1k bets | 47-37 | 56.0 | 18.3 | 56.0 | 0.41 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-23 | 58.2 | 22.3 | 74.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 47-37 | 56.0 | 18.3 | 56.0 | 0.41 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.7 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.8 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.3 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.1 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.8 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.8 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -20.0 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.3 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.1 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.3 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.6 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 6.2 | 11.9 | 1.45 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.4 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.3 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.9 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.4 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 23-16 | 59.0 | 22.0 | 100.6 | 0.99 |
| money_delta+rlm_quiet | early | <1k bets | 4-4 | 50.0 | 16.3 | 53.2 | 0.42 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.3 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 14.0 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.9 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.0 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 19-14 | 57.6 | -2.5 | -12.2 | 0.83 |
| consensus_gap+money_moving | early | first seen late | 13-10 | 56.5 | 13.7 | 18.0 | 0.04 |
| consensus_gap+pin_value | early | first seen late | 17-23 | 42.5 | -4.1 | -20.7 | 0.44 |
| follow_move+rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.7 | -22.3 | -0.01 |
| follow_move+rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| follow_move+sharp_gap | early | first seen late | 33-24 | 57.9 | 7.8 | 4.8 | 0.34 |
| money_level+money_moving | early | first seen late | 45-17 | 72.6 | 17.4 | 24.4 | -0.14 |
| money_level+pin_value | early | first seen late | 10-9 | 52.6 | 3.0 | -1.1 | 0.42 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-8 | 20.0 | -14.8 | -11.0 | 0.01 |
| rlm_quiet+sharp_gap | early | first seen late | 3-9 | 25.0 | -12.3 | -9.9 | 0.26 |
| rlm_ratio+sharp_gap | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| money_level+sharp_gap | early | first seen late | 53-31 | 63.1 | 10.1 | 13.9 | 0.56 |
| money_moving+sharp_gap | early | first seen late | 37-21 | 63.8 | 16.9 | 29.1 | 0.07 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.5 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 5-3 | 62.5 | 21.0 | 72.7 | 0.42 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 4-3 | 57.1 | 16.6 | 71.1 | 0.49 |
| pin_value+sharp_gap | early | first seen late | 12-8 | 60.0 | 10.1 | 13.3 | 0.05 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 19-20 | 48.7 | -5.2 | -18.1 | 0.85 |
| consensus_gap+rlm_quiet | early | first seen late | 2-4 | 33.3 | -12.6 | -38.0 | 1.37 |
| follow_move+pin_value | early | first seen late | 15-17 | 46.9 | -1.9 | -12.3 | -0.03 |
| pin_value+rlm_quiet | early | first seen late | 1-5 | 16.7 | -29.7 | -69.5 | 0.17 |
| consensus_gap+sharp_gap | early | first seen late | 14-21 | 40.0 | -2.7 | 16.2 | 0.96 |
| follow_move+money_level | early | first seen late | 47-26 | 64.4 | 5.9 | -3.4 | 0.31 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.5 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 26-11 | 70.3 | 16.5 | 9.2 | -0.15 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.0 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 3-0 | 100.0 | 51.3 | 90.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-3 | 25.0 | -13.5 | -54.2 | 1.52 |
| money_moving+rlm_ratio | early | first seen late | 4-6 | 40.0 | 1.0 | -21.9 | 1.06 |
| consensus_gap+rlm_ratio | early | first seen late | 1-2 | 33.3 | -9.3 | -37.7 | 0.77 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -17.6 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.6 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.3 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 2.0 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.4 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.1 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.9 | -100.0 | -2.7 |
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
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -0.9 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.0 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -4.5 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.0 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.4 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.0 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -1.8 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.7 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.6 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.0 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.9 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 8.4 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.4 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.2 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.4 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.7 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.0 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.7 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.1 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.1 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.0 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.9 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.0 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-5 | 58.3 | 5.0 | 1.9 | -0.21 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 15.6 | 23.1 | 0.05 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | -0.03 |
| money_level+money_moving | early | pin limit <$1k | 16-7 | 69.6 | 18.7 | 29.9 | -0.03 |
| money_level+sharp_gap | early | pin limit <$1k | 17-12 | 58.6 | 12.0 | 13.6 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 19.1 | 30.1 | 0.08 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.0 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.5 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.0 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.3 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.1 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 18.9 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.1 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.1 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 3.9 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 27.9 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.5 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.4 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.8 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.4 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.1 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -26.3 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.4 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.9 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.8 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.1 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -1.0 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.9 | -100.0 | 1.1 |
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
| rlm_quiet | close | 1-3k bets | 275-416 | 39.8 | -1.3 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 127-176 | 41.9 | 0.4 | -7.9 |  |
| rlm_quiet | close | <1k bets | 81-98 | 45.3 | 3.6 | 7.7 |  |
| rlm_quiet | close | pin $1-2k | 171-205 | 45.5 | 1.8 | 1.4 |  |
| rlm_quiet | close | pin $2k+ | 132-191 | 40.9 | 3.8 | 0.9 |  |
| rlm_quiet | close | pin limit <$1k | 76-69 | 52.4 | 3.0 | 5.8 |  |
| pin_move | close | 1-3k bets | 583-538 | 52.0 | 3.1 | 2.5 |  |
| pin_move | close | 3k+ bets | 246-285 | 46.3 | -3.7 | -9.4 |  |
| pin_move | close | <1k bets | 117-104 | 52.9 | 3.3 | 8.9 |  |
| pin_move | close | pin $1-2k | 446-420 | 51.5 | 1.7 | 1.7 |  |
| pin_move | close | pin $2k+ | 353-372 | 48.7 | 0.1 | -3.1 |  |
| pin_move | close | pin limit <$1k | 147-138 | 51.6 | 1.6 | 1.0 |  |
| money_delta | close | 1-3k bets | 312-380 | 45.1 | 1.3 | -5.2 |  |
| money_delta | close | 3k+ bets | 151-176 | 46.2 | 2.8 | -0.6 |  |
| money_delta | close | <1k bets | 68-81 | 45.6 | 2.3 | 14.8 |  |
| money_delta | close | pin $1-2k | 192-210 | 47.8 | 2.6 | 3.0 |  |
| money_delta | close | pin $2k+ | 143-199 | 41.8 | 1.7 | -3.8 |  |
| money_delta | close | pin limit <$1k | 81-59 | 57.9 | 8.1 | 11.0 |  |
| pin_rlm | close | 1-3k bets | 146-192 | 43.2 | 2.6 | -1.8 |  |
| pin_rlm | close | 3k+ bets | 63-92 | 40.6 | -0.0 | -8.2 |  |
| pin_rlm | close | <1k bets | 32-32 | 50.0 | 8.9 | 31.2 |  |
| pin_rlm | close | pin $1-2k | 112-132 | 45.9 | 2.9 | 5.9 |  |
| pin_rlm | close | pin $2k+ | 80-146 | 35.4 | 0.6 | -12.1 |  |
| pin_rlm | close | pin limit <$1k | 49-38 | 56.3 | 6.9 | 16.5 |  |
| follow_move | close | 1-3k bets | 888-864 | 50.7 | 1.5 | -3.1 |  |
| follow_move | close | 3k+ bets | 359-395 | 47.6 | -2.7 | -9.9 |  |
| follow_move | close | <1k bets | 231-196 | 54.1 | 4.0 | 3.7 |  |
| follow_move | close | pin $1-2k | 497-477 | 51.0 | 1.6 | -0.9 |  |
| follow_move | close | pin $2k+ | 437-406 | 51.8 | 2.0 | -0.3 |  |
| follow_move | close | pin limit <$1k | 177-166 | 51.6 | 1.5 | 0.3 |  |
| rlm_ratio | close | 1-3k bets | 208-274 | 43.2 | 1.7 | -2.2 |  |
| rlm_ratio | close | 3k+ bets | 77-128 | 37.6 | -4.0 | -18.5 |  |
| rlm_ratio | close | <1k bets | 54-54 | 50.0 | 7.8 | 19.4 |  |
| rlm_ratio | close | pin $1-2k | 136-147 | 48.1 | 4.6 | 8.6 |  |
| rlm_ratio | close | pin $2k+ | 76-125 | 37.8 | 2.2 | -7.0 |  |
| rlm_ratio | close | pin limit <$1k | 65-52 | 55.6 | 6.1 | 12.8 |  |
| money_level | close | 1-3k bets | 1187-852 | 58.2 | 2.6 | -2.2 |  |
| money_level | close | 3k+ bets | 471-421 | 52.8 | -2.5 | -8.6 |  |
| money_level | close | <1k bets | 289-204 | 58.6 | 2.1 | -4.9 |  |
| money_level | close | pin $1-2k | 586-532 | 52.4 | -1.3 | -7.7 |  |
| money_level | close | pin $2k+ | 561-421 | 57.1 | -0.8 | -5.0 |  |
| money_level | close | pin limit <$1k | 197-198 | 49.9 | -0.7 | -5.7 |  |
| sharp_gap | close | 1-3k bets | 945-996 | 48.7 | 0.5 | -6.0 |  |
| sharp_gap | close | 3k+ bets | 376-484 | 43.7 | -3.7 | -12.5 |  |
| sharp_gap | close | <1k bets | 243-220 | 52.5 | 3.7 | 3.0 |  |
| sharp_gap | close | pin $1-2k | 500-565 | 46.9 | -0.9 | -5.0 |  |
| sharp_gap | close | pin $2k+ | 418-525 | 44.3 | -1.7 | -8.7 |  |
| sharp_gap | close | pin limit <$1k | 202-175 | 53.6 | 3.7 | 4.1 |  |
| money_moving | close | 1-3k bets | 952-994 | 48.9 | 0.6 | -5.6 |  |
| money_moving | close | 3k+ bets | 380-483 | 44.0 | -4.0 | -13.3 |  |
| money_moving | close | <1k bets | 238-219 | 52.1 | 3.4 | 3.2 |  |
| money_moving | close | pin $1-2k | 505-562 | 47.3 | -0.8 | -4.6 |  |
| money_moving | close | pin $2k+ | 428-517 | 45.3 | -0.8 | -7.2 |  |
| money_moving | close | pin limit <$1k | 200-180 | 52.6 | 2.8 | 2.5 |  |
| pin_value | close | 1-3k bets | 425-359 | 54.2 | 5.0 | 5.3 |  |
| pin_value | close | 3k+ bets | 146-176 | 45.3 | -4.3 | -12.7 |  |
| pin_value | close | <1k bets | 89-78 | 53.3 | 4.3 | 8.1 |  |
| pin_value | close | pin $1-2k | 314-295 | 51.6 | 2.2 | -0.5 |  |
| pin_value | close | pin $2k+ | 189-198 | 48.8 | 0.3 | -0.7 |  |
| pin_value | close | pin limit <$1k | 159-121 | 56.8 | 6.7 | 7.7 |  |
| consensus_gap | close | 1-3k bets | 325-255 | 56.0 | 2.7 | -4.7 |  |
| consensus_gap | close | 3k+ bets | 157-122 | 56.3 | 0.7 | -0.2 |  |
| consensus_gap | close | <1k bets | 75-74 | 50.3 | -3.6 | -8.2 |  |
| consensus_gap | close | pin $1-2k | 156-129 | 54.7 | 1.2 | 4.0 |  |
| consensus_gap | close | pin $2k+ | 193-129 | 59.9 | 2.2 | 4.4 |  |
| consensus_gap | close | pin limit <$1k | 46-37 | 55.4 | 5.8 | 5.2 |  |
| follow_move+pin_move | close | 1-3k bets | 422-403 | 51.2 | 2.4 | 1.5 |  |
| money_delta+money_moving | close | 1-3k bets | 233-308 | 43.1 | 0.5 | -6.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 233-306 | 43.2 | 0.7 | -6.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 927-975 | 48.7 | 0.5 | -5.7 |  |
| consensus_gap+money_level | close | 1-3k bets | 229-112 | 67.2 | 6.1 | 3.6 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 275-416 | 39.8 | -1.3 | -8.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 144-175 | 45.1 | 2.6 | 3.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 94-79 | 54.3 | 2.5 | -4.8 |  |
| follow_move+money_level | close | 1-3k bets | 483-337 | 58.9 | 3.4 | -0.3 |  |
| money_level+money_moving | close | 1-3k bets | 625-500 | 55.6 | 2.4 | -2.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 620-501 | 55.3 | 2.3 | -2.5 |  |
| consensus_gap+money_moving | close | 1-3k bets | 136-119 | 53.3 | 2.2 | -4.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 81-56 | 59.1 | 7.9 | 13.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 106-88 | 54.6 | 6.7 | 7.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 138-120 | 53.5 | 2.6 | -4.1 |  |
| follow_move+money_moving | close | 1-3k bets | 463-479 | 49.2 | 1.6 | -1.9 |  |
| follow_move+pin_value | close | 1-3k bets | 159-112 | 58.7 | 8.7 | 14.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 465-485 | 48.9 | 1.4 | -2.4 |  |
| money_level+pin_move | close | 1-3k bets | 297-234 | 55.9 | 3.0 | 1.6 |  |
| money_level+pin_value | close | 1-3k bets | 224-171 | 56.7 | 6.4 | 6.0 |  |
| money_moving+pin_move | close | 1-3k bets | 321-303 | 51.4 | 4.2 | 4.7 |  |
| money_moving+pin_value | close | 1-3k bets | 193-165 | 53.9 | 5.5 | 5.8 |  |
| pin_move+pin_value | close | 1-3k bets | 195-155 | 55.7 | 5.7 | 5.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 317-309 | 50.6 | 3.5 | 3.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 196-171 | 53.4 | 4.9 | 4.7 |  |
| follow_move+money_delta | close | 1-3k bets | 164-198 | 45.3 | 1.9 | -4.8 |  |
| money_delta+pin_move | close | 1-3k bets | 121-117 | 50.8 | 6.6 | 4.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 89-139 | 39.0 | -1.4 | -12.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 208-274 | 43.2 | 1.7 | -2.2 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 153-226 | 40.4 | 0.2 | -3.6 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 206-268 | 43.5 | 2.0 | -1.3 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 122-199 | 38.0 | -1.2 | -5.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 152-230 | 39.8 | -0.5 | -5.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 208-274 | 43.2 | 1.7 | -2.2 |  |
| money_delta+money_level | close | 1-3k bets | 83-72 | 53.5 | 5.7 | 4.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 17-37 | 31.5 | -6.7 | -36.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 19-22 | 46.3 | 7.8 | -5.5 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 104-150 | 40.9 | -0.2 | -9.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-20 | 42.9 | 3.9 | -8.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 42-28 | 60.0 | 13.3 | 16.3 |  |
| money_moving+pin_rlm | close | 1-3k bets | 146-187 | 43.8 | 3.1 | -0.3 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 146-192 | 43.2 | 2.6 | -1.8 |  |
| money_level+rlm_ratio | close | 1-3k bets | 69-58 | 54.3 | 7.9 | 5.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 28-30 | 48.3 | 7.5 | 2.4 |  |
| follow_move+pin_rlm | close | 1-3k bets | 121-141 | 46.2 | 5.0 | 7.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 73-104 | 41.2 | 1.2 | -11.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 141-153 | 48.0 | 5.7 | 7.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 127-131 | 49.2 | 6.3 | 11.8 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 75-108 | 41.0 | 1.9 | 5.5 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 121-141 | 46.2 | 5.0 | 7.8 |  |
| money_delta+pin_value | close | 1-3k bets | 69-49 | 58.5 | 11.7 | 20.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 40-40 | 50.0 | 1.7 | 8.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-26 | 58.1 | 9.7 | 10.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 36-36 | 50.0 | 4.4 | -3.4 |  |
| money_level+money_moving | close | 3k+ bets | 222-251 | 46.9 | -6.0 | -14.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 214-248 | 46.3 | -6.1 | -14.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 363-467 | 43.7 | -3.9 | -13.0 |  |
| follow_move+money_delta | close | 3k+ bets | 60-96 | 38.5 | -4.4 | -16.6 |  |
| follow_move+money_level | close | 3k+ bets | 183-179 | 50.6 | -6.0 | -14.7 |  |
| follow_move+money_moving | close | 3k+ bets | 176-244 | 41.9 | -6.5 | -19.1 |  |
| follow_move+pin_move | close | 3k+ bets | 192-202 | 48.7 | -1.4 | -4.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 54-67 | 44.6 | 3.3 | -1.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 77-128 | 37.6 | -4.0 | -18.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 172-245 | 41.2 | -6.5 | -18.7 |  |
| money_delta+money_level | close | 3k+ bets | 30-48 | 38.5 | -7.5 | -23.5 |  |
| money_delta+money_moving | close | 3k+ bets | 113-144 | 44.0 | 1.3 | -2.7 |  |
| money_delta+pin_move | close | 3k+ bets | 46-60 | 43.4 | -1.9 | -3.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 36-46 | 43.9 | 3.3 | 5.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 39-63 | 38.2 | -2.6 | -12.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 111-140 | 44.2 | 1.8 | -1.9 |  |
| money_level+pin_move | close | 3k+ bets | 114-128 | 47.1 | -7.5 | -16.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-17 | 37.0 | -7.4 | -28.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-30 | 30.2 | -16.1 | -41.8 |  |
| money_moving+pin_move | close | 3k+ bets | 120-167 | 41.8 | -6.8 | -16.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 60-86 | 41.1 | 0.6 | -6.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 73-124 | 37.1 | -4.6 | -19.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 59-73 | 44.7 | 1.9 | -0.3 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 51-63 | 44.7 | 1.9 | -2.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 117-171 | 40.6 | -7.6 | -17.3 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 54-67 | 44.6 | 3.3 | -1.3 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 63-92 | 40.6 | -0.0 | -8.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 77-128 | 37.6 | -4.0 | -18.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 106-73 | 59.2 | -2.1 | -5.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 70-69 | 50.4 | -2.4 | -2.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-69 | 50.0 | -1.7 | -2.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 127-176 | 41.9 | 0.4 | -7.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-85 | 46.5 | 4.1 | 3.6 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 42-58 | 42.0 | 2.2 | -4.2 |  |
| money_level+pin_value | close | 3k+ bets | 66-92 | 41.8 | -8.9 | -21.8 |  |
| money_moving+pin_value | close | 3k+ bets | 66-93 | 41.5 | -7.6 | -17.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 68-95 | 41.7 | -7.5 | -17.3 |  |
| consensus_gap+follow_move | close | 3k+ bets | 65-45 | 59.1 | 0.3 | -1.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 46-44 | 51.1 | 1.5 | 3.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 67-110 | 37.9 | -3.4 | -17.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 69-111 | 38.3 | -2.7 | -16.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 38-50 | 43.2 | 3.7 | 0.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 56-92 | 37.8 | -1.8 | -14.9 |  |
| pin_move+pin_value | close | 3k+ bets | 71-87 | 44.9 | -4.9 | -15.1 |  |
| follow_move+pin_value | close | 3k+ bets | 50-60 | 45.5 | -4.4 | -14.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 22-15 | 59.5 | 19.6 | 38.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 48-41 | 53.9 | -2.0 | -5.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 13-13 | 50.0 | 6.4 | -3.1 |  |
| money_delta+pin_value | close | 3k+ bets | 30-34 | 46.9 | -1.0 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 18-22 | 45.0 | -3.7 | -14.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | -0.3 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-8 | 55.6 | 13.7 | 8.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-15 | 54.5 | 6.5 | 3.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 2.5 | -4.8 |  |
| consensus_gap+money_level | close | <1k bets | 57-36 | 61.3 | -0.9 | -9.7 |  |
| consensus_gap+money_moving | close | <1k bets | 30-31 | 49.2 | -4.6 | -4.1 |  |
| consensus_gap+pin_value | close | <1k bets | 18-23 | 43.9 | -5.0 | 1.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 29-32 | 47.5 | -5.6 | -6.0 |  |
| follow_move+pin_move | close | <1k bets | 82-74 | 52.6 | 3.1 | 12.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 81-98 | 45.3 | 3.6 | 7.7 |  |
| money_level+money_moving | close | <1k bets | 147-106 | 58.1 | 3.9 | -2.2 |  |
| money_level+pin_value | close | <1k bets | 45-44 | 50.6 | 0.5 | -4.8 |  |
| money_level+sharp_gap | close | <1k bets | 154-107 | 59.0 | 4.5 | -1.8 |  |
| money_moving+pin_value | close | <1k bets | 44-32 | 57.9 | 9.2 | 20.3 |  |
| money_moving+sharp_gap | close | <1k bets | 231-214 | 51.9 | 3.4 | 3.8 |  |
| pin_move+rlm_quiet | close | <1k bets | 32-26 | 55.2 | 12.0 | 43.7 |  |
| pin_value+sharp_gap | close | <1k bets | 43-32 | 57.3 | 8.7 | 19.3 |  |
| follow_move+money_moving | close | <1k bets | 113-86 | 56.8 | 8.3 | 14.2 |  |
| follow_move+sharp_gap | close | <1k bets | 112-87 | 56.3 | 7.8 | 12.9 |  |
| money_level+pin_move | close | <1k bets | 62-50 | 55.4 | 2.1 | 1.1 |  |
| money_moving+rlm_quiet | close | <1k bets | 48-43 | 52.7 | 11.0 | 28.9 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 47-44 | 51.6 | 10.2 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 35-41 | 46.1 | 1.7 | 8.6 |  |
| follow_move+pin_rlm | close | <1k bets | 26-24 | 52.0 | 10.6 | 45.0 |  |
| follow_move+pin_value | close | <1k bets | 31-17 | 64.6 | 15.1 | 24.4 |  |
| follow_move+rlm_ratio | close | <1k bets | 54-54 | 50.0 | 7.8 | 19.4 |  |
| money_delta+money_moving | close | <1k bets | 50-67 | 42.7 | 0.7 | 16.5 |  |
| money_delta+pin_move | close | <1k bets | 13-21 | 38.2 | -6.7 | 11.6 |  |
| money_delta+pin_rlm | close | <1k bets | 11-20 | 35.5 | -6.0 | 10.2 |  |
| money_delta+pin_value | close | <1k bets | 14-5 | 73.7 | 26.5 | 77.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-28 | 47.2 | 5.7 | 20.1 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-30 | 45.5 | 2.7 | 15.1 |  |
| money_delta+sharp_gap | close | <1k bets | 50-67 | 42.7 | 0.7 | 16.5 |  |
| money_moving+pin_move | close | <1k bets | 58-50 | 53.7 | 6.2 | 21.5 |  |
| money_moving+pin_rlm | close | <1k bets | 32-32 | 50.0 | 8.9 | 31.2 |  |
| money_moving+rlm_ratio | close | <1k bets | 54-52 | 50.9 | 8.5 | 21.6 |  |
| pin_move+pin_rlm | close | <1k bets | 30-24 | 55.6 | 12.1 | 45.2 |  |
| pin_move+pin_value | close | <1k bets | 41-34 | 54.7 | 4.6 | 4.5 |  |
| pin_move+rlm_ratio | close | <1k bets | 25-20 | 55.6 | 12.2 | 53.1 |  |
| pin_move+sharp_gap | close | <1k bets | 58-49 | 54.2 | 6.7 | 22.7 |  |
| pin_rlm+pin_value | close | <1k bets | 9-4 | 69.2 | 23.0 | 37.6 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 22-14 | 61.1 | 22.4 | 80.1 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 26-24 | 52.0 | 10.6 | 45.0 |  |
| pin_rlm+sharp_gap | close | <1k bets | 32-32 | 50.0 | 8.9 | 31.2 |  |
| pin_value+rlm_quiet | close | <1k bets | 12-6 | 66.7 | 18.0 | 31.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 8-3 | 72.7 | 24.8 | 46.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 42-39 | 51.9 | 11.5 | 30.6 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 54-54 | 50.0 | 7.8 | 19.4 |  |
| consensus_gap+follow_move | close | <1k bets | 27-8 | 77.1 | 15.6 | 20.0 |  |
| consensus_gap+pin_move | close | <1k bets | 11-9 | 55.0 | -1.9 | -3.5 |  |
| follow_move+money_level | close | <1k bets | 118-61 | 65.9 | 7.9 | 5.6 |  |
| money_delta+money_level | close | <1k bets | 8-14 | 36.4 | -10.7 | -27.6 |  |
| money_level+pin_rlm | close | <1k bets | 6-8 | 42.9 | -4.9 | -18.7 |  |
| money_level+rlm_ratio | close | <1k bets | 10-11 | 47.6 | 1.0 | -8.0 |  |
| consensus_gap+money_delta | close | <1k bets | 7-7 | 50.0 | 7.8 | 77.3 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.0 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 2.9 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.2 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 142-170 | 45.5 | 1.5 | 1.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 141-168 | 45.6 | 1.7 | 2.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 488-548 | 47.1 | -0.9 | -4.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 61-36 | 62.9 | 7.8 | 8.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 104-76 | 57.8 | 0.0 | -4.9 |  |
| consensus_gap+money_moving | close | pin $1-2k | 61-61 | 50.0 | -0.4 | 7.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 58-43 | 57.4 | 4.4 | 8.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 73-73 | 50.0 | 1.4 | 2.6 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 61-60 | 50.4 | 0.5 | 9.7 |  |
| follow_move+money_level | close | pin $1-2k | 254-205 | 55.3 | 1.6 | -2.5 |  |
| follow_move+money_moving | close | pin $1-2k | 272-274 | 49.8 | 1.9 | 1.6 |  |
| follow_move+pin_move | close | pin $1-2k | 324-318 | 50.5 | 1.0 | 1.0 |  |
| follow_move+pin_value | close | pin $1-2k | 120-101 | 54.3 | 4.3 | 2.8 |  |
| follow_move+sharp_gap | close | pin $1-2k | 272-278 | 49.5 | 1.7 | 1.1 |  |
| money_level+money_moving | close | pin $1-2k | 291-302 | 49.1 | -2.4 | -9.8 |  |
| money_level+pin_move | close | pin $1-2k | 222-203 | 52.2 | -0.3 | -4.5 |  |
| money_level+pin_value | close | pin $1-2k | 166-148 | 52.9 | 2.7 | -1.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 286-302 | 48.6 | -2.6 | -10.2 |  |
| money_moving+pin_move | close | pin $1-2k | 230-236 | 49.4 | 0.9 | 2.0 |  |
| money_moving+pin_value | close | pin $1-2k | 137-131 | 51.1 | 2.2 | 1.4 |  |
| pin_move+pin_value | close | pin $1-2k | 147-130 | 53.1 | 2.9 | 0.6 |  |
| pin_move+sharp_gap | close | pin $1-2k | 230-242 | 48.7 | 0.6 | 0.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 139-132 | 51.3 | 2.4 | 1.6 |  |
| follow_move+money_delta | close | pin $1-2k | 105-116 | 47.5 | 2.6 | 1.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 171-205 | 45.5 | 1.8 | 1.4 |  |
| money_delta+pin_move | close | pin $1-2k | 89-83 | 51.7 | 5.9 | 11.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 60-79 | 43.2 | 0.5 | -0.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 112-125 | 47.3 | 2.4 | 8.5 |  |
| follow_move+pin_rlm | close | pin $1-2k | 97-106 | 47.8 | 4.1 | 12.7 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 136-147 | 48.1 | 4.6 | 8.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 109-111 | 49.5 | 4.9 | 13.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 100-98 | 50.5 | 5.5 | 16.9 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 66-79 | 45.5 | 3.0 | 16.4 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 97-106 | 47.8 | 4.1 | 12.7 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 112-132 | 45.9 | 2.9 | 5.9 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 86-105 | 45.0 | 2.8 | 10.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 107-123 | 46.5 | 3.4 | 9.1 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 136-147 | 48.1 | 4.6 | 8.6 |  |
| money_delta+money_level | close | pin $1-2k | 50-47 | 51.5 | 4.2 | -0.0 |  |
| money_delta+pin_rlm | close | pin $1-2k | 61-71 | 46.2 | 3.5 | 5.5 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 68-82 | 45.3 | 2.3 | 2.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 25-25 | 50.0 | 4.3 | -2.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 35-32 | 52.2 | 6.4 | 1.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 110-125 | 46.8 | 3.4 | 8.1 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 134-140 | 48.9 | 5.1 | 10.6 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 108-120 | 47.4 | 4.0 | 10.7 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-12 | 47.8 | 5.2 | -7.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-40 | 42.9 | -5.9 | -17.7 |  |
| money_delta+pin_value | close | pin $1-2k | 52-36 | 59.1 | 11.2 | 22.8 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-10 | 61.5 | 20.1 | 84.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.8 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 28-25 | 52.8 | 5.6 | 2.6 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-21 | 54.3 | 5.7 | 4.0 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-7 | 53.3 | 11.8 | 10.3 |  |
| follow_move+pin_move | close | pin $2k+ | 272-264 | 50.7 | 2.0 | 1.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 133-70 | 65.5 | 0.1 | -0.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 132-191 | 40.9 | 3.8 | 0.9 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 97-126 | 43.5 | 5.5 | 4.9 |  |
| money_level+money_moving | close | pin $2k+ | 287-270 | 51.5 | -1.6 | -6.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 281-274 | 50.6 | -2.3 | -7.0 |  |
| money_moving+sharp_gap | close | pin $2k+ | 415-513 | 44.7 | -1.2 | -7.8 |  |
| consensus_gap+pin_value | close | pin $2k+ | 62-52 | 54.4 | 6.7 | 11.2 |  |
| follow_move+money_level | close | pin $2k+ | 227-154 | 59.6 | -0.1 | -3.5 |  |
| follow_move+money_moving | close | pin $2k+ | 190-231 | 45.1 | -0.6 | -7.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 183-232 | 44.1 | -1.4 | -8.4 |  |
| money_level+pin_move | close | pin $2k+ | 172-134 | 56.2 | -0.1 | -2.7 |  |
| money_moving+pin_move | close | pin $2k+ | 177-208 | 46.0 | 0.3 | -4.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 173-211 | 45.1 | -0.5 | -5.8 |  |
| money_delta+money_level | close | pin $2k+ | 36-36 | 50.0 | 4.4 | 0.8 |  |
| money_delta+money_moving | close | pin $2k+ | 106-165 | 39.1 | 0.9 | -5.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 106-163 | 39.4 | 1.2 | -4.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 70-75 | 48.3 | -3.8 | -5.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 68-76 | 47.2 | -4.4 | -6.2 |  |
| money_level+pin_value | close | pin $2k+ | 79-86 | 47.9 | -2.7 | -11.1 |  |
| money_moving+pin_value | close | pin $2k+ | 86-104 | 45.3 | -2.1 | -6.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 86-107 | 44.6 | -3.0 | -8.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -5.4 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 23-17 | 57.5 | 12.8 | 10.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 80-143 | 35.9 | 1.3 | -11.0 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 80-146 | 35.4 | 0.6 | -12.1 |  |
| follow_move+money_delta | close | pin $2k+ | 63-93 | 40.4 | 0.8 | -7.9 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 76-125 | 37.8 | 2.2 | -7.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 36-68 | 34.6 | -1.2 | -12.8 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 76-124 | 38.0 | 2.4 | -6.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 76-125 | 37.8 | 2.2 | -7.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 25-26 | 49.0 | 4.7 | -4.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 65-35 | 65.0 | 3.9 | 5.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 60-45 | 57.1 | 2.0 | 3.1 |  |
| follow_move+pin_value | close | pin $2k+ | 53-45 | 54.1 | 4.9 | 12.4 |  |
| pin_move+pin_value | close | pin $2k+ | 83-88 | 48.5 | -0.9 | -8.5 |  |
| follow_move+pin_rlm | close | pin $2k+ | 66-96 | 40.7 | 5.9 | 2.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 66-96 | 40.7 | 5.9 | 2.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 14-17 | 45.2 | -1.0 | 19.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 62-108 | 36.5 | 2.6 | -6.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 61-108 | 36.1 | 2.0 | -7.1 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 38-66 | 36.5 | 0.8 | -9.0 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 47-91 | 34.1 | 2.3 | -6.2 |  |
| money_delta+pin_move | close | pin $2k+ | 58-88 | 39.7 | -1.3 | -8.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-79 | 31.3 | -2.9 | -18.0 |  |
| pin_move+pin_rlm | close | pin $2k+ | 72-101 | 41.6 | 5.2 | 1.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 64-83 | 43.5 | 6.5 | 5.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 45-77 | 36.9 | 4.9 | 1.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-22 | 40.5 | 2.4 | -2.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-11 | 42.1 | 2.8 | -9.7 |  |
| money_delta+pin_value | close | pin $2k+ | 30-41 | 42.3 | -2.4 | -2.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 15.9 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 11-11 | 50.0 | 5.6 | -2.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 16-20 | 44.4 | 1.9 | -14.1 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 21-11 | 65.6 | 16.1 | 24.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 23-24 | 48.9 | -1.3 | -8.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 24-24 | 50.0 | 0.9 | -4.7 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 36-30 | 54.5 | 4.8 | 3.2 |  |
| follow_move+money_level | close | pin limit <$1k | 91-88 | 50.8 | 0.2 | -4.2 |  |
| follow_move+money_moving | close | pin limit <$1k | 108-97 | 52.7 | 2.8 | 4.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 67-44 | 60.4 | 10.1 | 14.6 |  |
| money_level+money_moving | close | pin limit <$1k | 93-89 | 51.1 | 0.7 | -2.8 |  |
| money_level+pin_value | close | pin limit <$1k | 90-74 | 54.9 | 4.5 | 3.7 |  |
| money_moving+pin_value | close | pin limit <$1k | 80-56 | 58.8 | 8.8 | 11.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 100-100 | 50.0 | 0.0 | -0.8 |  |
| money_level+pin_move | close | pin limit <$1k | 79-78 | 50.3 | -0.1 | -4.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 192-169 | 53.2 | 3.4 | 3.7 |  |
| pin_move+pin_value | close | pin limit <$1k | 77-59 | 56.6 | 6.4 | 7.5 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 76-69 | 52.4 | 3.0 | 5.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 92-79 | 53.8 | 3.9 | 7.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-6 | 66.7 | 17.8 | 27.6 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 22-18 | 55.0 | 5.4 | 4.3 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.3 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.8 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-4 | 63.6 | 15.8 | 22.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 25-26 | 49.0 | -0.2 | -6.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 38-34 | 52.8 | 3.0 | 1.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 38-30 | 55.9 | 6.5 | 17.8 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 65-52 | 55.6 | 6.1 | 12.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 112-98 | 53.3 | 3.3 | 5.1 |  |
| money_delta+money_moving | close | pin limit <$1k | 65-51 | 56.0 | 6.3 | 7.6 |  |
| money_delta+pin_move | close | pin limit <$1k | 33-27 | 55.0 | 5.2 | 5.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 23-20 | 53.5 | 3.8 | 3.0 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 26-15 | 63.4 | 14.2 | 22.3 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 32-29 | 52.5 | 2.8 | 1.1 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 64-51 | 55.7 | 5.9 | 6.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 48-37 | 56.5 | 7.1 | 17.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 50-36 | 58.1 | 8.9 | 20.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 62-50 | 55.4 | 5.9 | 12.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 49-38 | 56.3 | 6.9 | 16.5 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 41-35 | 53.9 | 4.8 | 13.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 39-33 | 54.2 | 4.8 | 14.0 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 89-79 | 53.0 | 3.1 | 5.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 24-16 | 60.0 | 11.4 | 33.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 38-30 | 55.9 | 6.5 | 17.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 49-38 | 56.3 | 6.9 | 16.5 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 45-32 | 58.4 | 9.3 | 21.8 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 51-38 | 57.3 | 8.1 | 18.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 65-52 | 55.6 | 6.1 | 12.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-11 | 73.8 | 24.0 | 40.8 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 26-11 | 70.3 | 20.5 | 34.4 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 22-11 | 66.7 | 16.9 | 27.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 82-60 | 57.7 | 7.7 | 9.8 |  |
| money_level+sharp_gap | close | pin limit <$1k | 93-87 | 51.7 | 1.2 | -2.2 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 19-10 | 65.5 | 15.9 | 25.2 |  |
| money_delta+money_level | close | pin limit <$1k | 10-18 | 35.7 | -14.9 | -31.5 |  |
| money_level+pin_rlm | close | pin limit <$1k | 10-11 | 47.6 | -3.1 | -9.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 15-17 | 46.9 | -3.5 | -10.4 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.1 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 48-66 | 42.1 | 4.7 | 15.0 | 0.31 |
| rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.8 | -45.8 | 1.11 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 8.9 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.1 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.6 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.5 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -19.8 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.2 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 6-6 | 50.0 | 12.2 | 19.5 | 2.36 |
| money_delta | early | first seen late | 2-1 | 66.7 | 31.6 | 173.3 | -0.53 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.9 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.7 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.8 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 848-763 | 52.6 | 2.8 | 0.2 | 0.04 |
| follow_move | early | first seen late | 38-32 | 54.3 | 4.1 | -6.5 | 0.45 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.3 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 10.8 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 25-27 | 48.1 | 10.4 | 60.2 | 0.24 |
| rlm_ratio | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.3 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 19.1 | 29.9 | 0.29 |
| money_level | early | <1k bets | 166-110 | 60.1 | 1.7 | -4.4 | -0.13 |
| money_level | early | first seen late | 15-8 | 65.2 | 11.6 | 21.8 | 0.17 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -5.7 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.0 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.3 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 135-114 | 54.2 | 4.2 | 8.4 | 0.07 |
| sharp_gap | early | first seen late | 10-13 | 43.5 | 2.8 | 0.8 | 0.14 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -16.6 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.8 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -8.9 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 97-78 | 55.4 | 6.5 | 18.7 | 0.42 |
| money_moving | early | first seen late | 15-5 | 75.0 | 27.3 | 51.0 | -0.07 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.1 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 5-8 | 38.5 | -11.1 | -27.9 | 0.08 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.1 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.3 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.4 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 424-403 | 51.3 | -1.3 | -8.1 | 0.49 |
| consensus_gap | early | first seen late | 24-26 | 48.0 | -6.4 | -21.4 | 0.02 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.4 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 6.0 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.2 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.2 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 13.0 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.8 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.9 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 41.4 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.1 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.8 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.1 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.6 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.3 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.3 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.9 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 47.8 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 10.8 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 10.8 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.3 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.3 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 10.8 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.3 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 10.8 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.3 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.7 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 72-30 | 70.6 | 11.7 | 10.8 | 0.12 |
| follow_move+sharp_gap | early | <1k bets | 65-47 | 58.0 | 9.5 | 27.9 | 0.24 |
| money_level+sharp_gap | early | <1k bets | 96-61 | 61.1 | 4.9 | -1.1 | -0.06 |
| follow_move+money_moving | early | <1k bets | 46-35 | 56.8 | 9.4 | 39.1 | 0.59 |
| money_level+money_moving | early | <1k bets | 54-32 | 62.8 | 8.0 | 9.4 | 0.41 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -4.4 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 48-66 | 42.1 | 4.7 | 15.0 | 0.31 |
| follow_move+rlm_ratio | early | <1k bets | 25-27 | 48.1 | 10.4 | 60.2 | 0.24 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-18 | 50.0 | 14.3 | 80.5 | -0.11 |
| rlm_quiet+sharp_gap | early | <1k bets | 21-24 | 46.7 | 9.5 | 57.5 | 0.1 |
| rlm_ratio+sharp_gap | early | <1k bets | 25-27 | 48.1 | 10.4 | 60.2 | 0.24 |
| consensus_gap+follow_move | early | <1k bets | 70-47 | 59.8 | 4.3 | 9.8 | 0.94 |
| money_moving+rlm_quiet | early | <1k bets | 18-20 | 47.4 | 8.0 | 61.9 | 0.62 |
| money_moving+rlm_ratio | early | <1k bets | 15-11 | 57.7 | 22.4 | 128.7 | 1.38 |
| money_moving+sharp_gap | early | <1k bets | 60-47 | 56.1 | 9.3 | 34.1 | 0.47 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.4 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.1 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-9 | 40.0 | -1.6 | 9.1 | 1.16 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-3 | 62.5 | 22.7 | 55.4 | 1.85 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.2 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 6-6 | 50.0 | 12.2 | 19.5 | 2.36 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.3 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.0 | 4.7 | 2.83 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.8 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.6 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.6 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.7 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.5 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.8 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.8 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-2 | 60.0 | 26.6 | 71.2 | 2.36 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.7 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.7 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.7 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.4 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.8 | -45.8 | 1.11 |
| money_level+money_moving | early | first seen late | 11-3 | 78.6 | 27.3 | 55.5 | 0.04 |
| money_level+sharp_gap | early | first seen late | 8-6 | 57.1 | 11.8 | 33.2 | 0.28 |
| money_moving+sharp_gap | early | first seen late | 8-5 | 61.5 | 21.6 | 49.2 | 0.01 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.5 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 2-2 | 50.0 | 0.3 | -7.1 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 5-7 | 41.7 | -2.6 | -28.1 | 0.97 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.2 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -10.8 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.3 | -7.1 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-3 | 0.0 | -35.9 | -100.0 | 2.3 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -28.7 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-1 | 66.7 | 17.4 | 2.7 | -0.5 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -28.7 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 2-2 | 50.0 | 11.1 | -7.1 | 0.27 |
| follow_move+money_level | early | first seen late | 9-5 | 64.3 | 8.6 | -2.7 | 0.84 |
| money_delta+money_moving | early | first seen late | 2-1 | 66.7 | 31.6 | 173.3 | -0.53 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 2-1 | 66.7 | 31.6 | 173.3 | -0.53 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| consensus_gap+follow_move | early | first seen late | 6-5 | 54.5 | -3.0 | -11.5 | 1.12 |
| consensus_gap+money_level | early | first seen late | 4-1 | 80.0 | 17.6 | 25.1 | -0.2 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 40.5 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 3-5 | 37.5 | -11.5 | -30.6 | 0.5 |
| follow_move+money_moving | early | first seen late | 6-3 | 66.7 | 14.8 | -3.7 | 1.02 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 18.0 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 2-1 | 66.7 | 17.2 | 23.9 | 0.0 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.2 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.2 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -1.2 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| follow_move+money_delta | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 61.8 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 1-3 | 25.0 | -8.4 | -50.0 | 2.62 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 1-0 | 100.0 | 28.7 | 88.5 | 1.9 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-2 | 0.0 | -28.7 | -100.0 | 3.45 |
| money_moving+rlm_quiet | early | first seen late | 0-1 | 0.0 | -28.7 | -100.0 | 7.8 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 8.9 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -17.8 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.1 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.7 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.3 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.1 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -27.7 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.3 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.7 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.3 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 19.1 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 17.2 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -10.7 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -1.9 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.7 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.8 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.3 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.8 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.2 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.4 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.2 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.5 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.7 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.5 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.5 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.3 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.8 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 35.0 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 60.8 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.7 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.6 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.3 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.6 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 42.9 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.4 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.9 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 35.8 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.0 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.3 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.7 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.7 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.7 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.7 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.7 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.7 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.7 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.6 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.7 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
