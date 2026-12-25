# CBB scorecard

Generated 2026-12-25 01:54 UTC. 2014 graded games (4 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1315 on or after it (forward).**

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
sample ran **48.1% favourites** (n=2011) and **50.0% overs** (n=2014) and **72.7% moneyline favourites** (n=1790).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1315 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-77 | 40.3 | 37.5 | 2.8 | +9.83 | 7.6 | 0.33 | 39.5 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.4 | -12.0 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.4 | 2.8 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1079-984 | 52.3 | 49.7 | 2.6 | -29.8 | -1.4 | 0.04 | 37.9 | no edge shown yet |
| rlm_ratio | both | 27-32 | 45.8 | 36.8 | 9.0 | +28.26 | 47.9 | 0.21 | 45.8 | no edge shown yet |
| money_level | both | 198-120 | 62.3 | 58.6 | 3.6 | -2.22 | -0.7 | -0.09 | 38.1 | no edge shown yet |
| sharp_gap | both | 155-133 | 53.8 | 49.7 | 4.2 | +16.47 | 5.7 | 0.09 | 39.9 | no edge shown yet |
| money_moving | both | 113-97 | 53.8 | 49.4 | 4.4 | +23.45 | 11.2 | 0.32 | 43.8 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.1 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 522-488 | 51.7 | 52.8 | -1.1 | -68.27 | -6.8 | 0.49 | 47.5 | DROP: below break-even |
| follow_move+money_level | both | 91-35 | 72.2 | 59.0 | 13.2 | +17.49 | 13.9 | 0.22 | 42.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 78-56 | 58.2 | 48.5 | 9.7 | +31.31 | 23.4 | 0.31 | 42.5 | no edge shown yet |
| money_level+sharp_gap | both | 112-66 | 62.9 | 56.4 | 6.6 | +4.13 | 2.3 | -0.01 | 38.2 | no edge shown yet |
| follow_move+money_moving | both | 52-40 | 56.5 | 48.1 | 8.4 | +30.46 | 33.1 | 0.57 | 45.7 | no edge shown yet |
| money_level+money_moving | both | 69-40 | 63.3 | 55.5 | 7.8 | +9.0 | 8.3 | 0.31 | 45.0 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 64.0 | -2.4 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 52-77 | 40.3 | 37.5 | 2.8 | +9.83 | 7.6 | 0.33 | 39.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 27-32 | 45.8 | 36.8 | 9.0 | +28.26 | 47.9 | 0.21 | 45.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 35.1 | 10.2 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-30 | 44.4 | 37.2 | 7.3 | +22.64 | 41.9 | 0.2 | 40.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 27-32 | 45.8 | 36.8 | 9.0 | +28.26 | 47.9 | 0.21 | 45.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 83-52 | 61.5 | 55.8 | 5.7 | +13.95 | 10.3 | 0.9 | 54.8 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.9 | 6.1 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-13 | 55.2 | 34.7 | 20.5 | +32.53 | 112.2 | 1.1 | 58.6 | keep collecting (29/30) |
| money_moving+sharp_gap | both | 70-56 | 55.6 | 47.2 | 8.4 | +34.49 | 27.4 | 0.43 | 48.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.3 | 6.8 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 57.0 | -2.0 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-9 | 43.8 | 40.4 | 3.3 | +2.43 | 15.2 | 0.95 | 62.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.6 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 39.2 | 10.8 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.8 | -13.8 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.4 | 2.8 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 36.0 | 1.5 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.6 | 0.1 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.1 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.5 | 3.5 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.8 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.1 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.6 | 1.7 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.6 | 7.4 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 35.1 | 64.9 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.9 | -38.9 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.4 | -57.4 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.9 | -38.9 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.8 | -35.8 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.3 | 8.5 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.9 | 36.1 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.6 | -36.6 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.9 | -19.9 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-56 | 31.7 | 30.4 | 1.3 | +6.79 | 8.3 | 0.29 | 35.4 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.6 | -18.1 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.7 | -5.5 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 394-336 | 54.0 | 49.0 | 4.9 | -14.4 | -2.0 | -0.05 | 40.0 | no edge shown yet |
| follow_move | spread | 300-289 | 50.9 | 50.3 | 0.6 | -8.43 | -1.4 | -0.04 | 28.9 | no edge shown yet |
| follow_move | total | 385-359 | 51.7 | 50.0 | 1.8 | -6.97 | -0.9 | 0.21 | 43.0 | no edge shown yet |
| rlm_ratio | moneyline | 15-24 | 38.5 | 30.0 | 8.5 | +25.22 | 64.7 | -0.09 | 38.5 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 12-6 | 66.7 | 49.8 | 16.9 | +5.04 | 28.0 | 0.61 | 61.1 | keep collecting (18/30) |
| money_level | moneyline | 118-51 | 69.8 | 66.2 | 3.6 | -5.78 | -3.4 | -0.11 | 39.1 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.1 | -9.1 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 74-60 | 55.2 | 50.2 | 5.1 | +7.03 | 5.2 | -0.1 | 38.1 | no edge shown yet |
| sharp_gap | moneyline | 85-67 | 55.9 | 49.4 | 6.5 | +18.67 | 12.3 | -0.16 | 38.8 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 67-54 | 55.4 | 50.0 | 5.4 | +7.12 | 5.9 | 0.31 | 40.5 | no edge shown yet |
| money_moving | moneyline | 58-46 | 55.8 | 48.7 | 7.1 | +24.3 | 23.4 | 0.34 | 46.2 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 51-43 | 54.3 | 50.0 | 4.3 | +3.49 | 3.7 | 0.24 | 41.5 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.4 | -57.4 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.1 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.1 | 4.7 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 241-230 | 51.2 | 56.3 | -5.1 | -58.74 | -12.5 | 0.55 | 50.1 | DROP: below break-even |
| consensus_gap | spread | 124-103 | 54.6 | 49.4 | 5.3 | +4.03 | 1.8 | 0.28 | 39.6 | no edge shown yet |
| consensus_gap | total | 157-155 | 50.3 | 50.0 | 0.3 | -13.56 | -4.3 | 0.56 | 49.4 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.2 | 1.5 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-56 | 31.7 | 30.4 | 1.3 | +6.79 | 8.3 | 0.29 | 35.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-24 | 38.5 | 30.0 | 8.5 | +25.22 | 64.7 | -0.09 | 38.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 43-28 | 60.6 | 47.2 | 13.4 | +27.26 | 38.4 | 0.02 | 35.2 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 29.2 | 7.5 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 29.1 | 7.3 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-24 | 38.5 | 30.0 | 8.5 | +25.22 | 64.7 | -0.09 | 38.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 50-25 | 66.7 | 60.4 | 6.3 | +11.33 | 15.1 | 0.84 | 52.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.8 | 12.8 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.3 | 5.5 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 38-15 | 71.7 | 61.4 | 10.3 | +5.9 | 11.1 | 0.5 | 45.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 67-28 | 70.5 | 62.0 | 8.6 | +1.35 | 1.4 | -0.18 | 36.8 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 37-29 | 56.1 | 44.6 | 11.5 | +31.48 | 47.7 | 0.44 | 50.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 54-13 | 80.6 | 67.0 | 13.6 | +5.78 | 8.6 | 0.11 | 35.8 | no edge shown yet |
| follow_move+money_moving | moneyline | 29-21 | 58.0 | 46.4 | 11.6 | +28.37 | 56.7 | 0.46 | 40.0 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.9 | 5.6 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-10 | 54.5 | 29.7 | 24.8 | +31.89 | 145.0 | 0.95 | 54.5 | keep collecting (22/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 38.9 | -38.9 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.4 | -57.4 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-5 | 44.4 | 32.7 | 11.8 | +3.66 | 40.7 | 0.13 | 44.4 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 38.9 | -38.9 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 27.7 | -5.5 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 27.7 | -5.5 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 38.9 | 36.1 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.4 | -24.1 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.6 | -36.6 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.6 | -25.9 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 72.3 | -5.6 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 27.7 | 72.3 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 72.3 | -72.3 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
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
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.8 | 1.2 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 4-7 | 36.4 | 49.8 | -13.5 | -3.55 | -32.3 | 0.45 | 36.4 | keep collecting (11/30) |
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
| follow_move+sharp_gap | total | 33-23 | 58.9 | 50.0 | 9.0 | +7.28 | 13.0 | 0.57 | 51.8 | no edge shown yet |
| money_level+sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.0 | +9.09 | 12.8 | 0.11 | 40.8 | no edge shown yet |
| follow_move+money_moving | total | 21-16 | 56.8 | 50.0 | 6.8 | +3.22 | 8.7 | 0.62 | 54.1 | no edge shown yet |
| money_level+money_moving | total | 30-20 | 60.0 | 50.1 | 9.9 | +7.19 | 14.4 | 0.02 | 44.0 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.8 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 12-6 | 66.7 | 49.8 | 16.9 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.8 | 16.9 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.8 | 10.2 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 12-6 | 66.7 | 49.8 | 16.9 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.8 | 8.5 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.8 | 16.9 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 32-20 | 61.5 | 50.0 | 11.5 | +9.1 | 17.5 | 0.31 | 44.2 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 29-20 | 59.2 | 50.0 | 9.2 | +6.17 | 12.6 | 1.08 | 63.3 | no edge shown yet |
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
| money_level+pin_move | total | 2-4 | 33.3 | 50.2 | -16.9 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-3 | 70.0 | 50.2 | 19.8 | +3.25 | 32.5 | 0.5 | 40.0 | keep collecting (10/30) |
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
| rlm_quiet | both | 507-727 | 41.1 | 40.9 | 0.1 | -77.81 | -6.3 |  |  | no edge shown yet |
| pin_move | both | 1018-986 | 50.8 | 49.3 | 1.4 | +8.47 | 0.4 |  |  | no edge shown yet |
| money_delta | both | 554-692 | 44.5 | 43.4 | 1.0 | -50.1 | -4.0 |  |  | no edge shown yet |
| pin_rlm | both | 252-337 | 42.8 | 40.4 | 2.3 | -3.14 | -0.5 |  |  | no edge shown yet |
| follow_move | both | 1584-1549 | 50.6 | 49.7 | 0.9 | -130.21 | -4.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 352-486 | 42.0 | 41.4 | 0.6 | -45.24 | -5.4 |  |  | no edge shown yet |
| money_level | both | 2077-1583 | 56.7 | 55.9 | 0.9 | -168.94 | -4.6 |  |  | DROP: below break-even |
| sharp_gap | both | 1660-1829 | 47.6 | 48.1 | -0.5 | -261.33 | -7.5 |  |  | DROP: below break-even |
| money_moving | both | 1663-1828 | 47.6 | 48.3 | -0.6 | -264.6 | -7.6 |  |  | DROP: below break-even |
| pin_value | both | 705-646 | 52.2 | 49.2 | 3.0 | +21.61 | 1.6 |  |  | no edge shown yet |
| consensus_gap | both | 594-491 | 54.7 | 54.0 | 0.7 | -56.58 | -5.2 |  |  | no edge shown yet |
| follow_move+pin_move | both | 745-719 | 50.9 | 49.2 | 1.6 | +16.01 | 1.1 |  |  | no edge shown yet |
| money_delta+money_moving | both | 413-570 | 42.0 | 42.3 | -0.3 | -60.09 | -6.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 411-564 | 42.2 | 42.2 | -0.0 | -55.73 | -5.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1612-1784 | 47.5 | 48.1 | -0.6 | -250.68 | -7.4 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 416-237 | 63.7 | 61.6 | 2.1 | -8.83 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 507-727 | 41.1 | 40.9 | 0.1 | -77.81 | -6.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 263-300 | 46.7 | 42.3 | 4.5 | +41.12 | 7.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 196-139 | 58.5 | 55.5 | 3.0 | -2.91 | -0.9 |  |  | no edge shown yet |
| follow_move+money_level | both | 853-623 | 57.8 | 56.4 | 1.4 | -51.12 | -3.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1057-927 | 53.3 | 53.4 | -0.1 | -128.61 | -6.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1054-925 | 53.3 | 53.2 | 0.0 | -128.52 | -6.5 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 246-236 | 51.0 | 52.1 | -1.1 | -28.17 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 150-112 | 57.3 | 53.7 | 3.6 | +15.29 | 5.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 182-162 | 52.9 | 48.5 | 4.4 | +21.21 | 6.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 246-237 | 50.9 | 51.6 | -0.7 | -27.38 | -5.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 799-865 | 48.0 | 47.9 | 0.1 | -91.45 | -5.5 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 257-199 | 56.4 | 49.9 | 6.5 | +40.6 | 8.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 801-874 | 47.8 | 47.8 | 0.0 | -97.05 | -5.8 |  |  | DROP: below break-even |
| money_level+pin_move | both | 510-440 | 53.7 | 53.6 | 0.1 | -29.38 | -3.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 355-324 | 52.3 | 50.3 | 2.0 | -14.18 | -2.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 530-560 | 48.6 | 47.7 | 1.0 | -0.09 | -0.0 |  |  | no edge shown yet |
| money_moving+pin_value | both | 318-307 | 50.9 | 48.6 | 2.3 | +4.03 | 0.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 331-289 | 53.4 | 49.9 | 3.5 | +6.58 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 523-568 | 47.9 | 47.5 | 0.4 | -11.25 | -1.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 321-315 | 50.5 | 48.7 | 1.8 | -1.4 | -0.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 268-357 | 42.9 | 43.2 | -0.3 | -50.41 | -8.1 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 185-214 | 46.4 | 44.5 | 1.9 | -1.07 | -0.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 162-235 | 40.8 | 40.0 | 0.8 | -26.84 | -6.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 352-486 | 42.0 | 41.4 | 0.6 | -45.24 | -5.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 280-396 | 41.4 | 40.4 | 1.1 | -24.15 | -3.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 346-473 | 42.2 | 41.5 | 0.8 | -38.9 | -4.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 228-346 | 39.7 | 39.2 | 0.6 | -22.33 | -3.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 280-403 | 41.0 | 40.3 | 0.7 | -30.53 | -4.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 352-486 | 42.0 | 41.4 | 0.6 | -45.24 | -5.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 127-152 | 45.5 | 47.1 | -1.6 | -30.35 | -10.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 34-56 | 37.8 | 39.5 | -1.7 | -22.83 | -25.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 32-31 | 50.8 | 39.8 | 11.0 | +1.02 | 1.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 174-262 | 39.9 | 41.1 | -1.2 | -43.07 | -9.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 25-32 | 43.9 | 40.6 | 3.2 | -6.26 | -11.0 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 60-57 | 51.3 | 46.6 | 4.7 | -1.04 | -0.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 249-326 | 43.3 | 40.5 | 2.8 | +4.7 | 0.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 252-337 | 42.8 | 40.4 | 2.3 | -3.14 | -0.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 95-108 | 46.8 | 46.5 | 0.3 | -18.83 | -9.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 60-57 | 51.3 | 40.4 | 10.9 | +24.1 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 209-247 | 45.8 | 41.1 | 4.8 | +33.95 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 124-188 | 39.7 | 40.1 | -0.4 | -26.52 | -8.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 241-265 | 47.6 | 42.4 | 5.2 | +48.74 | 9.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 211-228 | 48.1 | 42.9 | 5.2 | +44.67 | 10.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 140-181 | 43.6 | 38.7 | 4.9 | +34.96 | 10.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 209-247 | 45.8 | 41.1 | 4.8 | +33.95 | 7.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 116-97 | 54.5 | 47.2 | 7.3 | +29.0 | 13.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 77-70 | 52.4 | 48.6 | 3.8 | +10.48 | 7.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 60-46 | 56.6 | 48.2 | 8.4 | +9.08 | 8.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 66-60 | 52.4 | 46.4 | 6.0 | +1.24 | 1.0 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 149-374 | 28.5 | 28.3 | 0.2 | -55.96 | -10.7 |  |  | no edge shown yet |
| rlm_quiet | spread | 118-120 | 49.6 | 51.0 | -1.5 | -10.33 | -4.3 |  |  | no edge shown yet |
| rlm_quiet | total | 240-233 | 50.7 | 49.8 | 0.9 | -11.52 | -2.4 |  |  | no edge shown yet |
| pin_move | moneyline | 241-257 | 48.4 | 47.0 | 1.4 | +30.35 | 6.1 |  |  | no edge shown yet |
| pin_move | spread | 376-363 | 50.9 | 50.3 | 0.6 | -20.31 | -2.7 |  |  | no edge shown yet |
| pin_move | total | 401-366 | 52.3 | 50.0 | 2.3 | -1.57 | -0.2 |  |  | no edge shown yet |
| money_delta | moneyline | 125-284 | 30.6 | 29.6 | 1.0 | -33.72 | -8.2 |  |  | no edge shown yet |
| money_delta | spread | 183-189 | 49.2 | 50.6 | -1.4 | -22.99 | -6.2 |  |  | no edge shown yet |
| money_delta | total | 246-219 | 52.9 | 49.9 | 3.0 | +6.6 | 1.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 74-197 | 27.3 | 29.2 | -1.9 | -26.19 | -9.7 |  |  | DROP: below break-even |
| pin_rlm | spread | 49-38 | 56.3 | 50.6 | 5.7 | +6.39 | 7.3 |  |  | no edge shown yet |
| pin_rlm | total | 129-102 | 55.8 | 49.8 | 6.0 | +16.66 | 7.2 |  |  | no edge shown yet |
| follow_move | moneyline | 548-555 | 49.7 | 48.9 | 0.8 | -83.76 | -7.6 |  |  | DROP: below break-even |
| follow_move | spread | 463-450 | 50.7 | 50.3 | 0.4 | -24.52 | -2.7 |  |  | no edge shown yet |
| follow_move | total | 573-544 | 51.3 | 50.0 | 1.3 | -21.93 | -2.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 96-246 | 28.1 | 28.9 | -0.8 | -40.0 | -11.7 |  |  | DROP: below break-even |
| rlm_ratio | spread | 60-64 | 48.4 | 50.6 | -2.2 | -9.28 | -7.5 |  |  | no edge shown yet |
| rlm_ratio | total | 196-176 | 52.7 | 49.8 | 2.8 | +4.04 | 1.1 |  |  | no edge shown yet |
| money_level | moneyline | 832-356 | 70.0 | 68.3 | 1.7 | -61.97 | -5.2 |  |  | DROP: below break-even |
| money_level | spread | 607-564 | 51.8 | 49.6 | 2.3 | -17.01 | -1.5 |  |  | no edge shown yet |
| money_level | total | 638-663 | 49.0 | 50.1 | -1.1 | -89.96 | -6.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 476-624 | 43.3 | 44.2 | -1.0 | -130.63 | -11.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 568-581 | 49.4 | 49.8 | -0.4 | -67.96 | -5.9 |  |  | DROP: below break-even |
| sharp_gap | total | 616-624 | 49.7 | 50.0 | -0.3 | -62.73 | -5.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 478-617 | 43.7 | 44.7 | -1.1 | -128.94 | -11.8 |  |  | DROP: below break-even |
| money_moving | spread | 572-577 | 49.8 | 49.8 | -0.1 | -60.29 | -5.2 |  |  | DROP: below break-even |
| money_moving | total | 613-634 | 49.2 | 50.0 | -0.8 | -75.37 | -6.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-64 | 29.7 | 38.0 | -8.3 | +4.28 | 4.7 |  |  | no edge shown yet |
| pin_value | spread | 312-276 | 53.1 | 50.0 | 3.1 | -4.94 | -0.8 |  |  | no edge shown yet |
| pin_value | total | 366-306 | 54.5 | 50.0 | 4.4 | +22.27 | 3.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 322-264 | 54.9 | 57.5 | -2.6 | -68.81 | -11.7 |  |  | no edge shown yet |
| consensus_gap | spread | 110-101 | 52.1 | 49.7 | 2.4 | -6.21 | -2.9 |  |  | no edge shown yet |
| consensus_gap | total | 162-126 | 56.2 | 50.1 | 6.2 | +18.44 | 6.4 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 272-109 | 71.4 | 70.1 | 1.3 | -6.67 | -1.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 194-204 | 48.7 | 46.8 | 2.0 | +27.83 | 7.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 149-374 | 28.5 | 28.3 | 0.2 | -55.96 | -10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 79-127 | 38.3 | 28.4 | 10.0 | +44.24 | 21.5 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 104-79 | 56.8 | 60.1 | -3.3 | -24.18 | -13.2 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 356-153 | 69.9 | 68.4 | 1.5 | -31.41 | -6.2 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 449-598 | 42.9 | 44.1 | -1.2 | -120.05 | -11.5 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 235-315 | 42.7 | 43.7 | -1.0 | -55.95 | -10.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 233-315 | 42.5 | 43.2 | -0.7 | -56.19 | -10.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 324-187 | 63.4 | 63.7 | -0.2 | -49.25 | -9.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 320-186 | 63.2 | 63.3 | -0.1 | -51.07 | -10.1 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 96-246 | 28.1 | 28.9 | -0.8 | -40.0 | -11.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 81-216 | 27.3 | 28.0 | -0.7 | -27.29 | -9.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 94-238 | 28.3 | 28.9 | -0.6 | -35.02 | -10.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 75-204 | 26.9 | 27.7 | -0.8 | -21.33 | -7.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 83-216 | 27.8 | 27.9 | -0.1 | -24.81 | -8.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 96-246 | 28.1 | 28.9 | -0.8 | -40.0 | -11.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 119-128 | 48.2 | 54.2 | -6.1 | -32.47 | -13.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-39 | 13.3 | 28.7 | -15.4 | -30.97 | -68.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 8-23 | 25.8 | 29.2 | -3.3 | -12.41 | -40.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 117-128 | 47.8 | 53.4 | -5.6 | -32.42 | -13.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 8-20 | 28.6 | 30.9 | -2.3 | -9.42 | -33.6 |  |  | keep collecting (28/30) |
| money_level+pin_rlm | moneyline | 12-20 | 37.5 | 37.5 | 0.0 | -7.75 | -24.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 73-189 | 27.9 | 29.1 | -1.2 | -19.5 | -7.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 74-197 | 27.3 | 29.2 | -1.9 | -26.19 | -9.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-27 | 35.7 | 38.3 | -2.6 | +9.79 | 23.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 16-32 | 33.3 | 35.1 | -1.8 | -14.66 | -30.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 62-37 | 62.6 | 59.7 | 2.9 | +12.84 | 13.0 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 123-78 | 61.2 | 67.0 | -5.8 | -16.14 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 18-39 | 31.6 | 30.1 | 1.5 | +4.55 | 8.0 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 65-162 | 28.6 | 30.9 | -2.2 | -41.59 | -18.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 65-132 | 33.0 | 29.3 | 3.7 | +16.78 | 8.5 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 108-262 | 29.2 | 29.3 | -0.1 | -30.25 | -8.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 37-81 | 31.4 | 30.7 | 0.6 | -2.9 | -2.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 37-116 | 24.2 | 29.8 | -5.6 | -34.2 | -22.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 52-134 | 28.0 | 28.4 | -0.5 | -27.18 | -14.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 49-143 | 25.5 | 29.8 | -4.3 | -38.71 | -20.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 109-259 | 29.6 | 29.2 | 0.5 | -26.21 | -7.1 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 104-156 | 40.0 | 40.1 | -0.1 | +17.14 | 6.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 63-125 | 33.5 | 29.6 | 3.9 | +25.68 | 13.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 55-100 | 35.5 | 29.7 | 5.8 | +29.72 | 19.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 101-161 | 38.5 | 39.5 | -0.9 | +12.58 | 4.8 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 52-111 | 31.9 | 27.7 | 4.2 | +23.99 | 14.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 65-132 | 33.0 | 29.3 | 3.7 | +16.78 | 8.5 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-14 | 26.3 | 44.1 | -17.8 | +0.94 | 4.9 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 27.7 | -0.4 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 22-35 | 38.6 | 35.5 | 3.1 | -8.33 | -14.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.2 | -25.8 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-18 | 30.8 | 44.9 | -14.1 | -9.13 | -35.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | moneyline | 7-22 | 24.1 | 27.7 | -3.6 | +6.38 | 22.0 |  |  | keep collecting (29/30) |
| money_moving+pin_value | moneyline | 14-37 | 27.5 | 33.8 | -6.4 | +4.99 | 9.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-39 | 26.4 | 35.3 | -8.9 | +2.99 | 5.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-18 | 14.3 | 27.7 | -13.4 | -13.36 | -63.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 27.7 | -5.5 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 249-233 | 51.7 | 50.4 | 1.3 | -4.73 | -1.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 566-575 | 49.6 | 49.8 | -0.2 | -63.7 | -5.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 118-120 | 49.6 | 51.0 | -1.5 | -10.33 | -4.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 442-426 | 50.9 | 49.6 | 1.3 | -27.36 | -3.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 443-431 | 50.7 | 49.6 | 1.1 | -31.52 | -3.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 64-67 | 48.9 | 51.1 | -2.2 | -7.68 | -5.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 79-65 | 54.9 | 49.8 | 5.1 | +3.16 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 208-187 | 52.7 | 49.9 | 2.8 | +2.8 | 0.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 221-209 | 51.4 | 50.2 | 1.2 | -7.31 | -1.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 219-213 | 50.7 | 50.2 | 0.5 | -13.13 | -3.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 183-164 | 52.7 | 49.9 | 2.8 | +1.44 | 0.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 194-180 | 51.9 | 50.2 | 1.7 | -4.48 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 192-181 | 51.5 | 50.1 | 1.3 | -7.3 | -2.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 58-61 | 48.7 | 50.3 | -1.5 | -8.86 | -7.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 117-129 | 47.6 | 50.5 | -2.9 | -23.4 | -9.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 114-127 | 47.3 | 50.5 | -3.2 | -24.09 | -10.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 50-46 | 52.1 | 49.2 | 2.8 | -2.9 | -3.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 49-51 | 49.0 | 49.6 | -0.6 | -8.59 | -8.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 50-51 | 49.5 | 49.5 | -0.0 | -7.76 | -7.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 145-126 | 53.5 | 49.5 | 4.0 | -0.69 | -0.3 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 140-134 | 51.1 | 49.9 | 1.2 | -12.6 | -4.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 141-135 | 51.1 | 49.8 | 1.3 | -12.77 | -4.6 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 75-74 | 50.3 | 50.9 | -0.6 | -5.14 | -3.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 60-64 | 48.4 | 50.6 | -2.2 | -9.28 | -7.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 25-31 | 44.6 | 50.9 | -6.2 | -8.31 | -14.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 60-64 | 48.4 | 50.6 | -2.2 | -9.28 | -7.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 60-64 | 48.4 | 50.6 | -2.2 | -9.28 | -7.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 93-64 | 59.2 | 50.3 | 8.9 | +17.7 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 140-122 | 53.4 | 50.3 | 3.1 | +0.44 | 0.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 37-34 | 52.1 | 50.1 | 2.0 | -1.89 | -2.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 28-17 | 62.2 | 50.0 | 12.3 | +7.29 | 16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-7 | 50.0 | 51.2 | -1.2 | -0.91 | -6.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.2 | -5.9 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 35-32 | 52.2 | 51.1 | 1.2 | +0.29 | 0.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 38-37 | 50.7 | 51.0 | -0.3 | -2.25 | -3.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 19-17 | 52.8 | 51.1 | 1.7 | +0.4 | 1.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 36-38 | 48.6 | 51.0 | -2.3 | -5.06 | -6.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-10 | 54.5 | 50.5 | 4.0 | +0.47 | 2.1 |  |  | keep collecting (22/30) |
| money_delta+pin_move | spread | 57-57 | 50.0 | 50.8 | -0.8 | -5.45 | -4.8 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 47-36 | 56.6 | 50.7 | 6.0 | +5.41 | 6.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 49-38 | 56.3 | 50.6 | 5.7 | +6.39 | 7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 49-38 | 56.3 | 50.6 | 5.7 | +6.39 | 7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 18-13 | 58.1 | 50.7 | 7.3 | +2.8 | 9.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 49-38 | 56.3 | 50.6 | 5.7 | +6.39 | 7.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.9 | 20.6 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 34-35 | 49.3 | 50.3 | -1.0 | -4.04 | -5.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 44-36 | 55.0 | 50.6 | 4.4 | +3.96 | 4.9 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 14-10 | 58.3 | 50.8 | 7.5 | +2.31 | 9.6 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | spread | 36-29 | 55.4 | 50.7 | 4.7 | +3.78 | 5.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 22-20 | 52.4 | 51.0 | 1.4 | -0.06 | -0.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 15-10 | 60.0 | 51.2 | 8.8 | +3.7 | 14.8 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_ratio | spread | 36-29 | 55.4 | 50.7 | 4.7 | +3.78 | 5.8 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 25-17 | 59.5 | 50.2 | 9.3 | +5.61 | 13.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 188-179 | 51.2 | 49.9 | 1.4 | -6.43 | -1.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 188-178 | 51.4 | 49.9 | 1.5 | -5.43 | -1.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 597-611 | 49.4 | 50.0 | -0.5 | -66.93 | -5.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 240-233 | 50.7 | 49.8 | 0.9 | -11.52 | -2.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 64-43 | 59.8 | 50.1 | 9.8 | +13.98 | 13.1 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 94-82 | 53.4 | 50.2 | 3.2 | +0.74 | 0.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 78-57 | 57.8 | 50.0 | 7.7 | +12.89 | 9.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 51-41 | 55.4 | 50.1 | 5.4 | +4.35 | 4.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 88-70 | 55.7 | 50.1 | 5.6 | +8.26 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 79-58 | 57.7 | 50.0 | 7.6 | +12.8 | 9.3 |  |  | no edge shown yet |
| follow_move+money_level | total | 289-283 | 50.5 | 50.1 | 0.4 | -22.51 | -3.9 |  |  | no edge shown yet |
| follow_move+money_moving | total | 343-341 | 50.1 | 50.0 | 0.2 | -28.18 | -4.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 302-282 | 51.7 | 50.0 | 1.7 | -7.08 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_value | total | 159-121 | 56.8 | 50.0 | 6.8 | +21.97 | 7.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 349-346 | 50.2 | 50.0 | 0.3 | -27.73 | -4.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 291-314 | 48.1 | 50.1 | -2.0 | -52.0 | -8.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 204-198 | 50.7 | 50.1 | 0.6 | -14.67 | -3.6 |  |  | no edge shown yet |
| money_level+pin_value | total | 202-184 | 52.3 | 50.2 | 2.2 | -4.42 | -1.1 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 291-308 | 48.6 | 50.1 | -1.5 | -45.92 | -7.7 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 232-224 | 50.9 | 50.0 | 0.9 | -12.75 | -2.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 164-136 | 54.7 | 50.0 | 4.7 | +11.64 | 3.9 |  |  | no edge shown yet |
| pin_move+pin_value | total | 183-149 | 55.1 | 50.0 | 5.1 | +15.27 | 4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 230-226 | 50.4 | 50.0 | 0.5 | -16.53 | -3.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 166-141 | 54.1 | 50.0 | 4.1 | +8.38 | 2.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 128-121 | 51.4 | 49.9 | 1.5 | -3.68 | -1.5 |  |  | no edge shown yet |
| money_delta+pin_move | total | 91-76 | 54.5 | 49.9 | 4.6 | +7.28 | 4.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 75-69 | 52.1 | 49.8 | 2.3 | +0.05 | 0.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 120-106 | 53.1 | 49.8 | 3.3 | +4.57 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 196-176 | 52.7 | 49.8 | 2.8 | +4.04 | 1.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 100-88 | 53.2 | 49.8 | 3.3 | +3.94 | 2.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 161-143 | 53.0 | 49.8 | 3.1 | +5.38 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 192-171 | 52.9 | 49.8 | 3.0 | +5.4 | 1.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 134-125 | 51.7 | 49.8 | 1.9 | -1.39 | -0.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 161-149 | 51.9 | 49.8 | 2.1 | -0.66 | -0.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 196-176 | 52.7 | 49.8 | 2.8 | +4.04 | 1.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 30-8 | 78.9 | 49.9 | 29.0 | +19.09 | 50.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.8 | 17.9 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 19-6 | 76.0 | 49.9 | 26.1 | +11.12 | 44.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | total | 62-39 | 61.4 | 49.9 | 11.5 | +17.21 | 17.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 55-39 | 58.5 | 49.8 | 8.7 | +11.11 | 11.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 44-29 | 60.3 | 49.9 | 10.4 | +10.77 | 14.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 108-86 | 55.7 | 49.8 | 5.8 | +13.39 | 6.9 |  |  | no edge shown yet |
| money_delta+money_level | total | 47-56 | 45.6 | 49.9 | -4.3 | -13.16 | -12.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 65-52 | 55.6 | 49.8 | 5.7 | +7.74 | 6.6 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 23-20 | 53.5 | 49.9 | 3.6 | +1.1 | 2.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 45-41 | 52.3 | 49.9 | 2.4 | -0.14 | -0.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 127-99 | 56.2 | 49.8 | 6.4 | +17.8 | 7.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 129-102 | 55.8 | 49.8 | 6.0 | +16.66 | 7.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 112-92 | 54.9 | 49.8 | 5.1 | +10.99 | 5.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 108-86 | 55.7 | 49.8 | 5.8 | +13.39 | 6.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 129-102 | 55.8 | 49.8 | 6.0 | +16.66 | 7.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 73-60 | 54.9 | 49.8 | 5.1 | +7.27 | 5.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-6 | 64.7 | 49.9 | 14.9 | +3.94 | 23.2 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | total | 45-29 | 60.8 | 49.8 | 11.0 | +11.8 | 15.9 |  |  | no edge shown yet |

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
| rlm_quiet | both | 75-97 | 43.6 | 36.7 | 6.9 | +24.26 | 14.1 | 0.36 | 41.9 | no edge shown yet |
| pin_move | both | 27-42 | 39.1 | 50.3 | -11.2 | -16.65 | -24.1 | 0.32 | 46.4 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.6 | 7.1 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.4 | -26.4 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1439-1297 | 52.6 | 50.3 | 2.3 | -67.71 | -2.5 | 0.08 | 39.1 | no edge shown yet |
| rlm_ratio | both | 50-42 | 54.3 | 37.0 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 296-190 | 60.9 | 58.9 | 2.0 | -18.4 | -3.8 | -0.2 | 37.9 | no edge shown yet |
| sharp_gap | both | 242-208 | 53.8 | 49.1 | 4.7 | +15.73 | 3.5 | 0.12 | 41.8 | no edge shown yet |
| money_moving | both | 171-154 | 52.6 | 50.1 | 2.5 | +10.87 | 3.3 | 0.29 | 44.3 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.8 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 696-709 | 49.5 | 51.4 | -1.8 | -116.07 | -8.3 | 0.46 | 46.9 | DROP: below break-even |
| consensus_gap+follow_move | both | 102-79 | 56.4 | 54.4 | 1.9 | +3.71 | 2.0 | 0.86 | 55.2 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.8 | -5.1 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.6 | -3.6 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.1 | -6.5 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 101-67 | 60.1 | 56.8 | 3.3 | +0.69 | 0.4 | 0.18 | 47.6 | no edge shown yet |
| money_level+sharp_gap | both | 166-102 | 61.9 | 56.4 | 5.6 | +1.16 | 0.4 | -0.07 | 39.9 | no edge shown yet |
| money_moving+sharp_gap | both | 103-89 | 53.6 | 47.7 | 5.9 | +28.96 | 15.1 | 0.39 | 48.4 | no edge shown yet |
| follow_move+money_level | both | 146-60 | 70.9 | 59.6 | 11.2 | +19.19 | 9.3 | 0.1 | 43.2 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.6 | 7.5 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 86-62 | 58.1 | 49.7 | 8.4 | +35.56 | 24.0 | 0.63 | 50.7 | no edge shown yet |
| follow_move+sharp_gap | both | 127-78 | 62.0 | 48.6 | 13.3 | +49.46 | 24.1 | 0.37 | 45.9 | !! CHECK: follow_move+sharp_gap early both all sits +13.3 pts from its base (48.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.5 | -4.0 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.2 | 5.6 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.2 | 6.3 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 75-97 | 43.6 | 36.7 | 6.9 | +24.26 | 14.1 | 0.36 | 41.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.7 | 9.7 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-38 | 51.3 | 36.6 | 14.6 | +33.8 | 43.3 | 0.13 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 50-42 | 54.3 | 37.0 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.4 | 19.5 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 50-42 | 54.3 | 37.0 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 25-18 | 58.1 | 36.3 | 21.8 | +39.38 | 91.6 | 0.82 | 55.8 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.0 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.6 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.4 | 23.6 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.4 | 40.4 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.3 | -27.3 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.4 | -26.4 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.1 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.5 | 24.2 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.1 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-14 | 48.1 | 39.2 | 8.9 | +4.16 | 15.4 | 1.31 | 74.1 | keep collecting (27/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.5 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.3 | 6.0 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.5 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.3 | 5.7 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.6 | 9.9 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.4 | 11.2 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.8 | -19.8 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-73 | 34.2 | 29.4 | 4.9 | +14.19 | 12.8 | 0.28 | 38.7 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.4 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.3 | 1.3 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 50.0 | 7.1 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.4 | -26.4 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 545-440 | 55.3 | 50.8 | 4.6 | -35.52 | -3.6 | 0.02 | 41.6 | no edge shown yet |
| follow_move | spread | 392-393 | 49.9 | 50.2 | -0.3 | -26.92 | -3.4 | -0.06 | 29.9 | no edge shown yet |
| follow_move | total | 502-464 | 52.0 | 50.0 | 2.0 | -5.28 | -0.5 | 0.25 | 43.9 | no edge shown yet |
| rlm_ratio | moneyline | 26-31 | 45.6 | 28.9 | 16.7 | +34.03 | 59.7 | 0.15 | 45.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 23-9 | 71.9 | 50.0 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-76 | 70.5 | 66.9 | 3.7 | -7.77 | -3.0 | -0.28 | 39.5 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.3 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-101 | 50.7 | 50.0 | 0.8 | -6.83 | -3.3 | -0.2 | 35.1 | no edge shown yet |
| sharp_gap | moneyline | 124-112 | 52.5 | 48.3 | 4.3 | +4.28 | 1.8 | -0.06 | 41.5 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 109-83 | 56.8 | 50.0 | 6.8 | +16.35 | 8.5 | 0.27 | 40.6 | no edge shown yet |
| money_moving | moneyline | 87-75 | 53.7 | 50.3 | 3.4 | +13.28 | 8.2 | 0.22 | 45.1 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 76-69 | 52.4 | 50.0 | 2.4 | +0.26 | 0.2 | 0.3 | 42.1 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.3 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.7 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 312-357 | 46.6 | 53.2 | -6.5 | -104.14 | -15.6 | 0.43 | 47.8 | DROP: below break-even |
| consensus_gap | spread | 171-149 | 53.4 | 49.4 | 4.1 | -0.66 | -0.2 | 0.28 | 39.7 | no edge shown yet |
| consensus_gap | total | 213-203 | 51.2 | 50.0 | 1.2 | -11.26 | -2.7 | 0.65 | 51.0 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 58-42 | 58.0 | 58.2 | -0.2 | +1.01 | 1.0 | 0.69 | 52.0 | no edge shown yet |
| follow_move+money_level | moneyline | 94-22 | 81.0 | 67.2 | 13.8 | +9.91 | 8.5 | -0.12 | 38.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.8 | -3.9 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.2 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-73 | 34.2 | 29.4 | 4.9 | +14.19 | 12.8 | 0.28 | 38.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-31 | 45.6 | 28.9 | 16.7 | +34.03 | 59.7 | 0.15 | 45.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 68-42 | 61.8 | 47.5 | 14.3 | +31.5 | 28.6 | 0.08 | 40.0 | no edge shown yet |
| money_level+money_moving | moneyline | 56-23 | 70.9 | 64.6 | 6.2 | +3.77 | 4.8 | 0.17 | 46.8 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.4 | 14.5 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.3 | 11.3 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-31 | 45.6 | 28.9 | 16.7 | +34.03 | 59.7 | 0.15 | 45.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 50-32 | 61.0 | 49.4 | 11.5 | +32.52 | 39.7 | 0.43 | 43.9 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.9 | 8.6 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-12 | 57.1 | 28.9 | 28.2 | +37.11 | 132.5 | 0.69 | 50.0 | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 49-46 | 51.6 | 45.5 | 6.1 | +22.79 | 24.0 | 0.28 | 48.4 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.8 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 97-43 | 69.3 | 62.3 | 7.0 | -2.43 | -1.7 | -0.24 | 39.3 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.7 | -13.7 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 33.0 | 17.0 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.3 | 32.7 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.3 | -27.3 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.4 | -26.4 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.5 | -14.5 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.8 | -3.9 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-7 | 53.3 | 30.3 | 23.0 | +6.53 | 43.5 | 0.89 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.3 | 6.0 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.3 | -11.7 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.3 | 22.7 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.3 | 1.3 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.3 | 15.5 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.3 | 29.8 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.3 | 3.5 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.3 | 6.0 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.3 | -27.3 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.7 | -72.7 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.3 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.1 | -3.7 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.1 | -12.8 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.0 | -7.8 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.6 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 5-13 | 27.8 | 49.4 | -21.6 | -8.57 | -47.6 | 0.61 | 44.4 | keep collecting (18/30) |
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
| money_moving+sharp_gap | total | 49-35 | 58.3 | 50.0 | 8.3 | +9.59 | 11.4 | 0.4 | 45.2 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.0 | -21.5 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.8 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 32-25 | 56.1 | 50.0 | 6.1 | +4.32 | 7.6 | 0.86 | 59.6 | no edge shown yet |
| follow_move+sharp_gap | total | 54-30 | 64.3 | 50.0 | 14.3 | +19.42 | 23.1 | 0.7 | 53.6 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 50.0 | 3.8 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 50.0 | 10.0 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 50.0 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.0 | 11.1 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 50.0 | 21.4 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 39-24 | 61.9 | 50.0 | 11.9 | +11.27 | 17.9 | 1.19 | 63.5 | no edge shown yet |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.7 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 23-9 | 71.9 | 50.0 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.3 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.0 | -0.0 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 23-9 | 71.9 | 50.0 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 8-5 | 61.5 | 50.0 | 11.5 | +2.36 | 18.1 | 1.0 | 69.2 | keep collecting (13/30) |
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
| rlm_quiet | both | 696-992 | 41.2 | 41.2 | 0.0 | -111.06 | -6.6 |  |  | DROP: below break-even |
| pin_move | both | 1519-1503 | 50.3 | 49.5 | 0.8 | -36.62 | -1.2 |  |  | DROP: below break-even |
| money_delta | both | 876-1124 | 43.8 | 43.6 | 0.2 | -109.56 | -5.5 |  |  | DROP: below break-even |
| pin_rlm | both | 393-504 | 43.8 | 41.0 | 2.8 | +19.98 | 2.2 |  |  | no edge shown yet |
| follow_move | both | 2456-2325 | 51.4 | 50.4 | 0.9 | -219.74 | -4.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 555-714 | 43.7 | 42.5 | 1.3 | -41.14 | -3.2 |  |  | no edge shown yet |
| money_level | both | 3178-2407 | 56.9 | 55.7 | 1.2 | -244.11 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | both | 2523-2823 | 47.2 | 47.9 | -0.7 | -381.63 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 2526-2823 | 47.2 | 48.1 | -0.9 | -394.41 | -7.4 |  |  | DROP: below break-even |
| pin_value | both | 1067-1012 | 51.3 | 48.7 | 2.6 | +25.57 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 928-947 | 49.5 | 51.2 | -1.7 | -149.13 | -8.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 325-266 | 55.0 | 53.7 | 1.3 | -16.35 | -2.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 396-481 | 45.2 | 48.6 | -3.5 | -61.36 | -7.0 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 234-200 | 53.9 | 52.5 | 1.4 | +16.02 | 3.7 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 48-74 | 39.3 | 38.7 | 0.6 | +0.77 | 0.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 320-310 | 50.8 | 47.2 | 3.6 | +28.17 | 4.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 57-74 | 43.5 | 39.8 | 3.7 | -0.64 | -0.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 395-486 | 44.8 | 48.1 | -3.3 | -61.55 | -7.0 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1267-1359 | 48.2 | 48.5 | -0.2 | -154.77 | -5.9 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1106-1083 | 50.5 | 49.6 | 1.0 | -20.16 | -0.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 318-364 | 46.6 | 42.1 | 4.5 | +37.36 | 5.5 |  |  | no edge shown yet |
| follow_move+pin_value | both | 384-321 | 54.5 | 49.5 | 4.9 | +31.73 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 555-714 | 43.7 | 42.5 | 1.3 | -41.14 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1274-1365 | 48.3 | 48.3 | -0.1 | -150.27 | -5.7 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 833-902 | 48.0 | 48.0 | 0.0 | -34.62 | -2.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 384-489 | 44.0 | 41.0 | 3.0 | +25.86 | 3.0 |  |  | no edge shown yet |
| money_moving+pin_value | both | 478-494 | 49.2 | 48.1 | 1.1 | -9.48 | -1.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 541-694 | 43.8 | 42.5 | 1.3 | -35.72 | -2.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2439-2739 | 47.1 | 47.9 | -0.8 | -363.48 | -7.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 371-404 | 47.9 | 43.0 | 4.8 | +67.07 | 8.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 491-450 | 52.2 | 49.6 | 2.6 | -0.81 | -0.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 328-344 | 48.8 | 43.8 | 5.0 | +55.76 | 8.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 833-910 | 47.8 | 47.9 | -0.1 | -39.54 | -2.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 106-102 | 51.0 | 46.1 | 4.8 | +12.83 | 6.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 318-364 | 46.6 | 42.1 | 4.5 | +37.36 | 5.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 393-504 | 43.8 | 41.0 | 2.8 | +19.98 | 2.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 98-79 | 55.4 | 48.4 | 6.9 | +10.82 | 6.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 483-503 | 49.0 | 48.2 | 0.8 | -14.11 | -1.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 555-714 | 43.7 | 42.5 | 1.3 | -41.14 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 421-538 | 43.9 | 44.2 | -0.3 | -73.77 | -7.7 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1661-1468 | 53.1 | 53.0 | 0.1 | -180.02 | -5.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1650-1457 | 53.1 | 52.9 | 0.2 | -171.56 | -5.5 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1424-1028 | 58.1 | 56.4 | 1.6 | -97.35 | -4.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 190-190 | 50.0 | 47.4 | 2.6 | -9.15 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 622-407 | 60.4 | 60.3 | 0.2 | -34.4 | -3.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 805-717 | 52.9 | 53.4 | -0.5 | -64.44 | -4.2 |  |  | DROP: below break-even |
| money_level+pin_value | both | 533-486 | 52.3 | 50.1 | 2.2 | -21.44 | -2.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 53-103 | 34.0 | 38.2 | -4.2 | -31.9 | -20.4 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 696-992 | 41.2 | 41.2 | 0.0 | -111.06 | -6.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 383-557 | 40.7 | 40.8 | -0.0 | -48.46 | -5.2 |  |  | no edge shown yet |
| money_delta+money_moving | both | 644-910 | 41.4 | 42.3 | -0.9 | -111.45 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 102-169 | 37.6 | 38.4 | -0.7 | -8.67 | -3.2 |  |  | no edge shown yet |
| money_delta+money_level | both | 245-267 | 47.9 | 47.0 | 0.8 | -21.88 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 186-170 | 52.2 | 47.1 | 5.1 | +23.25 | 6.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 639-899 | 41.5 | 42.3 | -0.8 | -105.27 | -6.8 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 310-470 | 39.7 | 39.5 | 0.3 | -30.01 | -3.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 375-548 | 40.6 | 40.8 | -0.1 | -45.99 | -5.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 212-325 | 39.5 | 40.7 | -1.2 | -57.43 | -10.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 353-413 | 46.1 | 42.8 | 3.3 | +32.66 | 4.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 183-247 | 42.6 | 39.2 | 3.4 | +24.32 | 5.7 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 304-359 | 45.9 | 45.2 | 0.6 | -16.09 | -2.4 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 123-103 | 54.4 | 46.6 | 7.8 | +15.2 | 6.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 206-288 | 41.7 | 40.9 | 0.8 | -20.09 | -4.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 285-381 | 42.8 | 42.5 | 0.3 | -42.97 | -6.5 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 101-107 | 48.6 | 48.2 | 0.3 | -4.09 | -2.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 203-484 | 29.5 | 28.0 | 1.6 | -58.38 | -8.5 |  |  | no edge shown yet |
| rlm_quiet | spread | 165-167 | 49.7 | 50.9 | -1.2 | -13.81 | -4.2 |  |  | no edge shown yet |
| rlm_quiet | total | 328-341 | 49.0 | 50.0 | -1.0 | -38.88 | -5.8 |  |  | DROP: below break-even |
| pin_move | moneyline | 345-363 | 48.7 | 47.5 | 1.2 | +34.18 | 4.8 |  |  | no edge shown yet |
| pin_move | spread | 571-579 | 49.7 | 50.2 | -0.6 | -58.62 | -5.1 |  |  | DROP: below break-even |
| pin_move | total | 603-561 | 51.8 | 50.0 | 1.8 | -12.18 | -1.0 |  |  | no edge shown yet |
| money_delta | moneyline | 175-453 | 27.9 | 29.1 | -1.2 | -78.44 | -12.5 |  |  | DROP: below break-even |
| money_delta | spread | 308-317 | 49.3 | 50.6 | -1.3 | -37.2 | -6.0 |  |  | DROP: below break-even |
| money_delta | total | 393-354 | 52.6 | 50.0 | 2.6 | +6.08 | 0.8 |  |  | no edge shown yet |
| pin_rlm | moneyline | 113-274 | 29.2 | 28.8 | 0.4 | -6.38 | -1.6 |  |  | no edge shown yet |
| pin_rlm | spread | 74-62 | 54.4 | 50.6 | 3.8 | +5.18 | 3.8 |  |  | no edge shown yet |
| pin_rlm | total | 206-168 | 55.1 | 50.0 | 5.0 | +21.19 | 5.7 |  |  | no edge shown yet |
| follow_move | moneyline | 869-760 | 53.3 | 51.3 | 2.1 | -103.88 | -6.4 |  |  | DROP: below break-even |
| follow_move | spread | 713-716 | 49.9 | 50.0 | -0.1 | -63.47 | -4.4 |  |  | DROP: below break-even |
| follow_move | total | 874-849 | 50.7 | 50.0 | 0.7 | -52.39 | -3.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 135-326 | 29.3 | 29.0 | 0.3 | -37.74 | -8.2 |  |  | no edge shown yet |
| rlm_ratio | spread | 102-108 | 48.6 | 50.4 | -1.8 | -15.14 | -7.2 |  |  | no edge shown yet |
| rlm_ratio | total | 318-280 | 53.2 | 50.0 | 3.1 | +11.73 | 2.0 |  |  | no edge shown yet |
| money_level | moneyline | 1255-516 | 70.9 | 68.6 | 2.3 | -86.74 | -4.9 |  |  | DROP: below break-even |
| money_level | spread | 927-899 | 50.8 | 49.5 | 1.3 | -63.45 | -3.5 |  |  | DROP: below break-even |
| money_level | total | 996-992 | 50.1 | 50.0 | 0.1 | -93.92 | -4.7 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 682-955 | 41.7 | 43.4 | -1.7 | -184.28 | -11.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 897-899 | 49.9 | 49.8 | 0.2 | -89.1 | -5.0 |  |  | DROP: below break-even |
| sharp_gap | total | 944-969 | 49.3 | 50.0 | -0.7 | -108.25 | -5.7 |  |  | DROP: below break-even |
| money_moving | moneyline | 692-938 | 42.5 | 44.0 | -1.6 | -173.54 | -10.6 |  |  | DROP: below break-even |
| money_moving | spread | 898-898 | 50.0 | 49.8 | 0.2 | -87.29 | -4.9 |  |  | DROP: below break-even |
| money_moving | total | 936-987 | 48.7 | 50.0 | -1.3 | -133.58 | -6.9 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-119 | 27.4 | 34.8 | -7.3 | +14.15 | 8.6 |  |  | no edge shown yet |
| pin_value | spread | 475-426 | 52.7 | 49.9 | 2.8 | -12.67 | -1.4 |  |  | no edge shown yet |
| pin_value | total | 547-467 | 53.9 | 50.0 | 4.0 | +24.09 | 2.4 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 463-543 | 46.0 | 52.4 | -6.4 | -152.75 | -15.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 196-176 | 52.7 | 49.5 | 3.2 | -7.91 | -2.1 |  |  | no edge shown yet |
| consensus_gap | total | 269-228 | 54.1 | 50.0 | 4.1 | +11.52 | 2.3 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 472-271 | 63.5 | 63.5 | 0.0 | -56.49 | -7.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 459-268 | 63.1 | 63.1 | 0.0 | -57.93 | -8.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 641-905 | 41.5 | 43.3 | -1.8 | -160.94 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 156-146 | 51.7 | 57.5 | -5.9 | -44.61 | -14.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-75 | 14.8 | 28.9 | -14.1 | -39.61 | -45.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 203-484 | 29.5 | 28.0 | 1.6 | -58.38 | -8.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 368-177 | 67.5 | 69.8 | -2.2 | -26.04 | -4.8 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 174-285 | 37.9 | 47.7 | -9.8 | -60.22 | -13.1 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 606-232 | 72.3 | 69.2 | 3.1 | -42.62 | -5.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 341-424 | 44.6 | 44.9 | -0.4 | -63.11 | -8.2 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 155-414 | 27.2 | 28.8 | -1.5 | -60.94 | -10.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 154-410 | 27.3 | 28.7 | -1.4 | -58.09 | -10.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 170-290 | 37.0 | 46.6 | -9.7 | -63.04 | -13.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 336-423 | 44.3 | 44.4 | -0.1 | -62.77 | -8.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 106-283 | 27.2 | 27.8 | -0.5 | -28.17 | -7.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 109-284 | 27.7 | 27.7 | 0.1 | -27.23 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 90-75 | 54.5 | 56.7 | -2.2 | +14.77 | 8.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 18-51 | 26.1 | 29.9 | -3.9 | -2.77 | -4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 12-53 | 18.5 | 29.4 | -11.0 | -19.44 | -29.9 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 278-272 | 50.5 | 47.9 | 2.6 | +35.02 | 6.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 90-172 | 34.4 | 29.2 | 5.1 | +20.09 | 7.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 135-326 | 29.3 | 29.0 | 0.3 | -37.74 | -8.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 151-222 | 40.5 | 40.6 | -0.1 | +25.67 | 6.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 111-264 | 29.6 | 28.8 | 0.8 | +0.92 | 0.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 132-314 | 29.6 | 29.0 | 0.5 | -30.16 | -6.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 91-174 | 34.3 | 29.2 | 5.1 | +40.71 | 15.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 103-160 | 39.2 | 28.2 | 11.0 | +54.95 | 20.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 77-131 | 37.0 | 29.7 | 7.3 | +38.84 | 18.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 148-228 | 39.4 | 40.0 | -0.6 | +19.93 | 5.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 67-144 | 31.8 | 27.7 | 4.0 | +20.64 | 9.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 90-172 | 34.4 | 29.2 | 5.1 | +20.09 | 7.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 113-274 | 29.2 | 28.8 | 0.4 | -6.38 | -1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 100-269 | 27.1 | 27.6 | -0.5 | -22.21 | -6.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 135-326 | 29.3 | 29.0 | 0.3 | -37.74 | -8.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 29-123 | 19.1 | 29.1 | -10.0 | -27.07 | -17.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-72 | 28.0 | 33.7 | -5.7 | +11.17 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 53-118 | 31.0 | 30.5 | 0.5 | -4.06 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 59-163 | 26.6 | 29.4 | -2.8 | -29.56 | -13.3 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-40 | 18.4 | 27.3 | -9.0 | -4.8 | -9.8 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-70 | 25.5 | 32.1 | -6.6 | +13.43 | 14.3 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-28 | 33.3 | 40.3 | -6.9 | -2.86 | -6.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-29 | 21.6 | 27.3 | -5.7 | -2.29 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-74 | 24.5 | 32.9 | -8.4 | +9.43 | 9.6 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 89-209 | 29.9 | 30.7 | -0.8 | -48.48 | -16.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 36-59 | 37.9 | 33.5 | 4.4 | -3.22 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 71-181 | 28.2 | 29.8 | -1.7 | -38.51 | -15.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 190-121 | 61.1 | 66.8 | -5.8 | -23.91 | -7.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-30 | 43.4 | 35.0 | 8.4 | -2.99 | -5.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 29-43 | 40.3 | 36.1 | 4.1 | -8.56 | -11.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 68-169 | 28.7 | 28.5 | 0.2 | -33.93 | -14.3 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.3 | -18.5 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-21 | 25.0 | 40.3 | -15.3 | -3.86 | -13.8 |  |  | keep collecting (28/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.3 | -5.1 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.3 | -4.2 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 62-44 | 58.5 | 49.3 | 9.2 | +9.2 | 8.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 97-93 | 51.1 | 49.4 | 1.7 | -9.73 | -5.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 62-62 | 50.0 | 49.8 | 0.2 | -8.62 | -7.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 140-110 | 56.0 | 49.6 | 6.4 | +9.94 | 4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 97-93 | 51.1 | 49.4 | 1.6 | -9.79 | -5.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 381-372 | 50.6 | 49.8 | 0.8 | -25.62 | -3.4 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 372-374 | 49.9 | 50.2 | -0.3 | -33.68 | -4.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 55-49 | 52.9 | 50.6 | 2.3 | +1.13 | 1.1 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 149-115 | 56.4 | 49.8 | 6.6 | +15.47 | 5.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 102-108 | 48.6 | 50.4 | -1.8 | -15.14 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 380-375 | 50.3 | 49.8 | 0.5 | -29.3 | -3.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 311-311 | 50.0 | 50.0 | -0.0 | -29.48 | -4.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 72-62 | 53.7 | 50.6 | 3.1 | +3.35 | 2.5 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 220-214 | 50.7 | 49.7 | 1.0 | -23.6 | -5.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 100-107 | 48.3 | 50.4 | -2.1 | -16.07 | -7.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 887-888 | 50.0 | 49.8 | 0.2 | -87.21 | -4.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 74-62 | 54.4 | 50.6 | 3.8 | +5.18 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 213-203 | 51.2 | 50.1 | 1.1 | -16.26 | -3.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 66-63 | 51.2 | 50.5 | 0.6 | -2.98 | -2.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 312-312 | 50.0 | 50.0 | -0.0 | -29.56 | -4.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 25-23 | 52.1 | 50.6 | 1.4 | -1.08 | -2.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 55-49 | 52.9 | 50.6 | 2.3 | +1.13 | 1.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 74-62 | 54.4 | 50.6 | 3.8 | +5.18 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 21-18 | 53.8 | 50.3 | 3.5 | +0.3 | 0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 221-215 | 50.7 | 49.7 | 1.0 | -23.83 | -5.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 102-108 | 48.6 | 50.4 | -1.8 | -15.14 | -7.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 361-353 | 50.6 | 49.6 | 1.0 | -24.93 | -3.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 55-63 | 46.6 | 50.1 | -3.5 | -13.17 | -11.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 694-680 | 50.5 | 49.5 | 1.0 | -54.42 | -4.0 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 107-93 | 53.5 | 49.1 | 4.4 | -1.18 | -0.6 |  |  | no edge shown yet |
| money_level+money_moving | spread | 692-676 | 50.6 | 49.5 | 1.1 | -52.17 | -3.8 |  |  | DROP: below break-even |
| money_level+pin_move | spread | 290-294 | 49.7 | 49.8 | -0.2 | -32.05 | -5.5 |  |  | no edge shown yet |
| money_level+pin_value | spread | 232-214 | 52.0 | 49.4 | 2.6 | -13.61 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-24 | 52.0 | 50.5 | 1.5 | -1.62 | -3.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 113-123 | 47.9 | 50.6 | -2.7 | -19.76 | -8.4 |  |  | no edge shown yet |
| money_delta+money_level | spread | 99-102 | 49.3 | 50.2 | -0.9 | -12.94 | -6.4 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 187-206 | 47.6 | 50.4 | -2.9 | -37.26 | -9.5 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 80-63 | 55.9 | 50.5 | 5.4 | +7.2 | 5.0 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 183-202 | 47.5 | 50.4 | -2.9 | -36.92 | -9.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 165-167 | 49.7 | 50.9 | -1.2 | -13.81 | -4.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 34-22 | 60.7 | 51.0 | 9.8 | +9.08 | 16.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 59-50 | 54.1 | 50.9 | 3.2 | +4.01 | 3.7 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 39-28 | 58.2 | 50.3 | 8.0 | +7.19 | 10.7 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 93-104 | 47.2 | 50.8 | -3.6 | -19.54 | -9.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 41-58 | 41.4 | 50.5 | -9.1 | -21.09 | -21.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 35-37 | 48.6 | 50.8 | -2.2 | -5.37 | -7.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 49-51 | 49.0 | 51.0 | -2.0 | -5.78 | -5.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 60-49 | 55.0 | 50.9 | 4.2 | +5.87 | 5.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 90-90 | 50.0 | 51.0 | -1.0 | -6.53 | -3.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 21-13 | 61.8 | 51.2 | 10.5 | +6.26 | 18.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-10 | 47.4 | 50.9 | -3.5 | -2.24 | -11.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.8 | -4.8 | -6.74 | -13.5 |  |  | no edge shown yet |
| follow_move+money_delta | total | 219-206 | 51.5 | 50.0 | 1.5 | -5.53 | -1.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 497-521 | 48.8 | 50.0 | -1.2 | -71.36 | -7.0 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 497-509 | 49.4 | 50.0 | -0.6 | -59.21 | -5.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 911-946 | 49.1 | 50.0 | -1.0 | -115.33 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 147-137 | 51.8 | 50.0 | 1.8 | -7.18 | -2.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 82-63 | 56.6 | 50.0 | 6.6 | +9.87 | 6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 152-128 | 54.3 | 50.0 | 4.3 | +7.06 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | total | 545-563 | 49.2 | 50.0 | -0.8 | -66.05 | -6.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 558-567 | 49.6 | 50.0 | -0.4 | -58.2 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | total | 325-302 | 51.8 | 50.0 | 1.9 | -8.48 | -1.4 |  |  | no edge shown yet |
| money_level+pin_value | total | 288-256 | 52.9 | 50.0 | 3.0 | +0.55 | 0.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 264-219 | 54.7 | 50.0 | 4.7 | +18.32 | 3.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 328-341 | 49.0 | 50.0 | -1.0 | -38.88 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 371-369 | 50.1 | 50.0 | 0.1 | -30.82 | -4.2 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 215-223 | 49.1 | 50.0 | -1.0 | -25.24 | -5.8 |  |  | no edge shown yet |
| money_delta+money_moving | total | 302-290 | 51.0 | 50.0 | 1.0 | -13.26 | -2.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 457-443 | 50.8 | 50.0 | 0.8 | -29.8 | -3.3 |  |  | no edge shown yet |
| follow_move+pin_value | total | 228-185 | 55.2 | 50.0 | 5.2 | +20.13 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_value | total | 234-210 | 52.7 | 50.0 | 2.7 | +0.69 | 0.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 238-214 | 52.7 | 50.0 | 2.7 | +0.29 | 0.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 125-103 | 54.8 | 50.0 | 4.8 | +8.59 | 3.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 128-103 | 55.4 | 50.0 | 5.4 | +11.28 | 4.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 107-76 | 58.5 | 50.0 | 8.5 | +19.06 | 10.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 47-22 | 68.1 | 50.0 | 18.1 | +20.02 | 29.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.2 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 95-105 | 47.5 | 50.0 | -2.5 | -17.71 | -8.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 302-287 | 51.3 | 50.0 | 1.2 | -10.26 | -1.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 209-216 | 49.2 | 50.0 | -0.9 | -23.69 | -5.6 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 110-106 | 50.9 | 50.0 | 0.9 | -5.72 | -2.6 |  |  | no edge shown yet |
| money_delta+pin_move | total | 158-137 | 53.6 | 50.0 | 3.5 | +7.51 | 2.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 373-370 | 50.2 | 50.0 | 0.2 | -29.91 | -4.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 456-437 | 51.1 | 50.0 | 1.1 | -21.5 | -2.4 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 74-66 | 52.9 | 50.0 | 2.8 | +1.53 | 1.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-14 | 60.0 | 50.0 | 10.0 | +4.81 | 13.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-15 | 70.6 | 50.0 | 20.6 | +17.16 | 33.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 173-143 | 54.7 | 50.0 | 4.7 | +16.14 | 5.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 318-280 | 53.2 | 50.0 | 3.1 | +11.73 | 2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 61-45 | 57.5 | 50.0 | 7.5 | +11.0 | 10.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 106-84 | 55.8 | 50.0 | 5.8 | +12.58 | 6.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 201-163 | 55.2 | 50.0 | 5.2 | +21.59 | 5.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 309-273 | 53.1 | 50.0 | 3.1 | +10.51 | 1.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 206-168 | 55.1 | 50.0 | 5.0 | +21.19 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 185-150 | 55.2 | 50.0 | 5.2 | +19.91 | 5.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 73-50 | 59.3 | 50.0 | 9.3 | +16.19 | 13.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 173-143 | 54.7 | 50.0 | 4.7 | +16.14 | 5.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 206-168 | 55.1 | 50.0 | 5.0 | +21.19 | 5.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 74-51 | 59.2 | 50.0 | 9.2 | +15.99 | 12.8 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 318-280 | 53.2 | 50.0 | 3.1 | +11.73 | 2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 112-88 | 56.0 | 50.0 | 6.0 | +14.85 | 7.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 173-142 | 54.9 | 50.0 | 4.9 | +16.62 | 5.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 97-67 | 59.1 | 50.0 | 9.1 | +20.85 | 12.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 160-163 | 49.5 | 50.0 | -0.5 | -15.75 | -4.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 95-90 | 51.4 | 50.0 | 1.3 | -2.59 | -1.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 176-179 | 49.6 | 50.0 | -0.5 | -16.89 | -4.8 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 412-616 | 40.1 | -0.9 | -8.5 |  |
| rlm_quiet | close | 3k+ bets | 175-246 | 41.6 | 0.0 | -8.7 |  |
| rlm_quiet | close | <1k bets | 109-130 | 45.6 | 3.9 | 5.2 |  |
| rlm_quiet | close | pin $1-2k | 224-301 | 42.7 | -0.9 | -4.9 |  |
| rlm_quiet | close | pin $2k+ | 193-267 | 42.0 | 5.4 | -0.2 |  |
| rlm_quiet | close | pin limit <$1k | 119-108 | 52.4 | 2.7 | 3.9 |  |
| pin_move | close | 1-3k bets | 941-894 | 51.3 | 2.1 | 0.9 |  |
| pin_move | close | 3k+ bets | 383-427 | 47.3 | -2.7 | -8.2 |  |
| pin_move | close | <1k bets | 195-179 | 52.1 | 2.2 | 4.4 |  |
| pin_move | close | pin $1-2k | 713-685 | 51.0 | 1.0 | 0.7 |  |
| pin_move | close | pin $2k+ | 554-587 | 48.6 | -0.2 | -4.9 |  |
| pin_move | close | pin limit <$1k | 252-231 | 52.2 | 2.3 | 2.0 |  |
| money_delta | close | 1-3k bets | 533-682 | 43.9 | -0.1 | -7.8 |  |
| money_delta | close | 3k+ bets | 236-298 | 44.2 | 1.0 | -2.5 |  |
| money_delta | close | <1k bets | 107-144 | 42.6 | -0.2 | -0.4 |  |
| money_delta | close | pin $1-2k | 317-345 | 47.9 | 2.5 | 1.7 |  |
| money_delta | close | pin $2k+ | 231-335 | 40.8 | 0.6 | -8.9 |  |
| money_delta | close | pin limit <$1k | 133-117 | 53.2 | 3.3 | 3.8 |  |
| pin_rlm | close | 1-3k bets | 243-305 | 44.3 | 3.3 | 4.1 |  |
| pin_rlm | close | 3k+ bets | 96-145 | 39.8 | -1.2 | -11.1 |  |
| pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| pin_rlm | close | pin $1-2k | 177-210 | 45.7 | 2.4 | 6.7 |  |
| pin_rlm | close | pin $2k+ | 122-225 | 35.2 | 0.8 | -11.4 |  |
| pin_rlm | close | pin limit <$1k | 94-69 | 57.7 | 8.2 | 20.5 |  |
| follow_move | close | 1-3k bets | 1515-1416 | 51.7 | 1.6 | -3.9 |  |
| follow_move | close | 3k+ bets | 569-592 | 49.0 | -1.9 | -8.3 |  |
| follow_move | close | <1k bets | 372-314 | 54.2 | 2.9 | -1.0 |  |
| follow_move | close | pin $1-2k | 790-797 | 49.8 | -0.4 | -4.9 |  |
| follow_move | close | pin $2k+ | 683-615 | 52.6 | 2.2 | -1.6 |  |
| follow_move | close | pin limit <$1k | 300-280 | 51.7 | 1.6 | -0.2 |  |
| rlm_ratio | close | 1-3k bets | 346-455 | 43.2 | 0.7 | -4.3 |  |
| rlm_ratio | close | 3k+ bets | 127-178 | 41.6 | -0.6 | -9.5 |  |
| rlm_ratio | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| rlm_ratio | close | pin $1-2k | 209-231 | 47.5 | 3.0 | 4.5 |  |
| rlm_ratio | close | pin $2k+ | 119-189 | 38.6 | 2.5 | -8.5 |  |
| rlm_ratio | close | pin limit <$1k | 112-89 | 55.7 | 6.0 | 10.8 |  |
| money_level | close | 1-3k bets | 1982-1432 | 58.1 | 2.3 | -2.7 |  |
| money_level | close | 3k+ bets | 742-632 | 54.0 | -1.4 | -6.4 |  |
| money_level | close | <1k bets | 454-338 | 57.3 | 1.0 | -7.4 |  |
| money_level | close | pin $1-2k | 948-851 | 52.7 | -1.2 | -6.9 |  |
| money_level | close | pin $2k+ | 879-667 | 56.9 | -1.2 | -5.8 |  |
| money_level | close | pin limit <$1k | 340-332 | 50.6 | 0.4 | -4.2 |  |
| sharp_gap | close | 1-3k bets | 1547-1716 | 47.4 | -0.5 | -7.4 |  |
| sharp_gap | close | 3k+ bets | 604-730 | 45.3 | -2.1 | -7.8 |  |
| sharp_gap | close | <1k bets | 372-373 | 49.9 | 1.2 | -4.1 |  |
| sharp_gap | close | pin $1-2k | 810-915 | 47.0 | -1.2 | -5.5 |  |
| sharp_gap | close | pin $2k+ | 664-825 | 44.6 | -1.4 | -8.0 |  |
| sharp_gap | close | pin limit <$1k | 331-310 | 51.6 | 1.8 | 1.2 |  |
| money_moving | close | 1-3k bets | 1555-1715 | 47.6 | -0.6 | -7.5 |  |
| money_moving | close | 3k+ bets | 607-731 | 45.4 | -2.5 | -8.8 |  |
| money_moving | close | <1k bets | 364-373 | 49.4 | 0.9 | -3.8 |  |
| money_moving | close | pin $1-2k | 811-918 | 46.9 | -1.5 | -5.7 |  |
| money_moving | close | pin $2k+ | 675-815 | 45.3 | -0.8 | -7.1 |  |
| money_moving | close | pin limit <$1k | 323-323 | 50.0 | 0.2 | -1.8 |  |
| pin_value | close | 1-3k bets | 674-616 | 52.2 | 3.6 | 3.2 |  |
| pin_value | close | 3k+ bets | 237-271 | 46.7 | -2.6 | -9.8 |  |
| pin_value | close | <1k bets | 154-124 | 55.4 | 7.0 | 11.4 |  |
| pin_value | close | pin $1-2k | 504-499 | 50.2 | 1.3 | -1.6 |  |
| pin_value | close | pin $2k+ | 301-318 | 48.6 | 1.0 | -0.5 |  |
| pin_value | close | pin limit <$1k | 262-195 | 57.3 | 7.4 | 9.7 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 562-560 | 50.1 | -1.0 | -9.0 |  |
| consensus_gap | close | 3k+ bets | 247-225 | 52.3 | -0.4 | 1.5 |  |
| consensus_gap | close | <1k bets | 118-159 | 42.6 | -6.7 | -19.1 |  |
| consensus_gap | close | pin $1-2k | 279-254 | 52.3 | 0.6 | 2.9 |  |
| consensus_gap | close | pin $2k+ | 285-245 | 53.8 | -1.1 | -0.8 |  |
| consensus_gap | close | pin limit <$1k | 100-86 | 53.8 | 3.8 | 3.4 |  |
| consensus_gap+follow_move | close | 1-3k bets | 188-162 | 53.7 | 1.7 | -2.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 388-219 | 63.9 | 3.5 | 2.4 |  |
| consensus_gap+money_moving | close | 1-3k bets | 242-284 | 46.0 | -2.4 | -8.8 |  |
| consensus_gap+pin_move | close | 1-3k bets | 141-114 | 55.3 | 4.0 | 8.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 200-192 | 51.0 | 4.1 | 3.7 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 242-288 | 45.7 | -2.3 | -9.2 |  |
| follow_move+money_level | close | 1-3k bets | 902-623 | 59.1 | 3.2 | -1.7 |  |
| follow_move+money_moving | close | 1-3k bets | 801-841 | 48.8 | 0.5 | -4.6 |  |
| follow_move+pin_move | close | 1-3k bets | 683-655 | 51.0 | 1.9 | -0.3 |  |
| follow_move+pin_value | close | 1-3k bets | 243-194 | 55.6 | 6.1 | 7.4 |  |
| follow_move+sharp_gap | close | 1-3k bets | 808-846 | 48.9 | 0.7 | -4.3 |  |
| money_level+money_moving | close | 1-3k bets | 1052-887 | 54.3 | 1.3 | -3.6 |  |
| money_level+pin_move | close | 1-3k bets | 514-431 | 54.4 | 1.5 | -1.1 |  |
| money_level+pin_value | close | 1-3k bets | 346-284 | 54.9 | 4.9 | 2.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 1039-882 | 54.1 | 1.3 | -3.6 |  |
| money_moving+pin_move | close | 1-3k bets | 539-543 | 49.8 | 2.0 | 1.4 |  |
| money_moving+pin_value | close | 1-3k bets | 305-297 | 50.7 | 2.6 | 1.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1501-1665 | 47.4 | -0.5 | -7.2 |  |
| pin_move+pin_value | close | 1-3k bets | 309-264 | 53.9 | 4.3 | 3.4 |  |
| pin_move+sharp_gap | close | 1-3k bets | 542-547 | 49.8 | 2.0 | 1.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 309-306 | 50.2 | 2.2 | 0.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 412-616 | 40.1 | -0.9 | -8.5 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 225-350 | 39.1 | -1.3 | -7.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 56-101 | 35.7 | -3.0 | -15.1 |  |
| follow_move+money_delta | close | 1-3k bets | 267-328 | 44.9 | 0.4 | -7.7 |  |
| money_delta+money_level | close | 1-3k bets | 164-163 | 50.2 | 2.3 | 0.4 |  |
| money_delta+money_moving | close | 1-3k bets | 389-558 | 41.1 | -1.5 | -11.0 |  |
| money_delta+pin_value | close | 1-3k bets | 116-101 | 53.5 | 6.4 | 8.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 388-554 | 41.2 | -1.4 | -10.7 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 195-211 | 48.0 | 2.7 | -0.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 33-49 | 40.2 | 1.9 | 3.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 83-62 | 57.2 | 9.6 | 10.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 230-244 | 48.5 | 5.6 | 9.7 |  |
| pin_rlm+pin_value | close | 1-3k bets | 67-63 | 51.5 | 5.7 | 9.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 243-305 | 44.3 | 3.3 | 4.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 125-175 | 41.7 | 0.7 | -6.4 |  |
| money_moving+pin_rlm | close | 1-3k bets | 238-297 | 44.5 | 3.4 | 4.8 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 39-52 | 42.9 | 3.1 | 0.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 346-455 | 43.2 | 0.7 | -4.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 175-244 | 41.8 | -1.0 | -11.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 131-124 | 51.4 | 3.4 | -0.5 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 338-443 | 43.3 | 0.7 | -3.8 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 201-210 | 48.9 | 5.0 | 7.4 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 62-50 | 55.4 | 7.1 | 5.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 346-455 | 43.2 | 0.7 | -4.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 30-68 | 30.6 | -6.3 | -23.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 190-225 | 45.8 | 3.7 | 2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 219-345 | 38.8 | -1.5 | -7.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 207-253 | 45.0 | 2.4 | 1.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 103-157 | 39.6 | 0.8 | -1.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 190-225 | 45.8 | 3.7 | 2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 179-300 | 37.4 | -1.8 | -7.5 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 124-202 | 38.0 | -2.8 | -16.3 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 58-61 | 48.7 | 1.1 | 1.9 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 99-74 | 57.2 | 1.1 | 0.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 106-124 | 46.1 | -3.5 | 3.6 |  |
| consensus_gap+pin_move | close | 3k+ bets | 74-63 | 54.0 | -0.4 | -1.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-18 | 37.9 | -3.7 | -14.9 |  |
| consensus_gap+pin_value | close | 3k+ bets | 86-80 | 51.8 | 3.5 | 4.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 8.7 | 11.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 106-124 | 46.1 | -2.8 | 5.2 |  |
| follow_move+money_moving | close | 3k+ bets | 286-361 | 44.2 | -4.4 | -14.0 |  |
| follow_move+pin_move | close | 3k+ bets | 293-304 | 49.1 | -1.1 | -4.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 85-103 | 45.2 | 2.9 | -0.2 |  |
| follow_move+pin_value | close | 3k+ bets | 86-96 | 47.3 | -2.6 | -10.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 127-178 | 41.6 | -0.6 | -9.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 284-361 | 44.0 | -4.0 | -13.1 |  |
| money_moving+pin_move | close | 3k+ bets | 198-261 | 43.1 | -5.3 | -14.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 92-138 | 40.0 | -0.9 | -10.4 |  |
| money_moving+pin_value | close | 3k+ bets | 108-148 | 42.2 | -6.3 | -15.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 121-172 | 41.3 | -1.0 | -10.2 |  |
| money_moving+sharp_gap | close | 3k+ bets | 583-705 | 45.3 | -2.3 | -8.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 91-119 | 43.3 | 0.3 | -4.0 |  |
| pin_move+pin_value | close | 3k+ bets | 110-131 | 45.6 | -4.0 | -13.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 85-100 | 45.9 | 2.2 | -0.4 |  |
| pin_move+sharp_gap | close | 3k+ bets | 195-265 | 42.4 | -5.7 | -14.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-32 | 42.9 | -4.6 | -18.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 85-103 | 45.2 | 2.9 | -0.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 96-145 | 39.8 | -1.2 | -11.1 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-25 | 47.9 | -0.8 | -8.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 110-149 | 42.5 | -6.1 | -14.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 127-178 | 41.6 | -0.6 | -9.5 |  |
| follow_move+money_delta | close | 3k+ bets | 101-148 | 40.6 | -2.9 | -12.8 |  |
| money_level+money_moving | close | 3k+ bets | 375-383 | 49.5 | -3.3 | -9.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 366-377 | 49.3 | -3.1 | -9.2 |  |
| follow_move+money_level | close | 3k+ bets | 314-277 | 53.1 | -3.6 | -10.3 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-42 | 46.2 | -0.4 | -7.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 156-122 | 56.1 | -4.0 | -7.9 |  |
| money_level+pin_move | close | 3k+ bets | 190-194 | 49.5 | -4.9 | -11.4 |  |
| money_level+pin_value | close | 3k+ bets | 117-138 | 45.9 | -4.6 | -14.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 21-26 | 44.7 | 3.7 | -4.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 175-246 | 41.6 | 0.0 | -8.7 |  |
| money_delta+money_moving | close | 3k+ bets | 178-238 | 42.8 | 0.5 | -2.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 77-120 | 39.1 | -0.7 | -10.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 95-148 | 39.1 | -2.0 | -13.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 91-146 | 38.4 | -2.8 | -14.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 35-39 | 47.3 | 8.0 | 27.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 55-85 | 39.3 | -1.0 | -10.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 174-231 | 43.0 | 0.8 | -1.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 102-122 | 45.5 | 2.8 | 0.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-71 | 41.3 | 1.4 | -3.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 26-36 | 41.9 | -7.1 | -20.4 |  |
| money_delta+money_level | close | 3k+ bets | 61-72 | 45.9 | 0.0 | -7.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-26 | 49.0 | 4.6 | 1.3 |  |
| money_delta+pin_value | close | 3k+ bets | 49-56 | 46.7 | -0.5 | -8.3 |  |
| money_delta+pin_move | close | 3k+ bets | 83-109 | 43.2 | -1.9 | -7.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 58-78 | 42.6 | 1.8 | -2.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 69-91 | 43.1 | 1.3 | -3.3 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 234-194 | 54.7 | 1.0 | -7.8 |  |
| money_level+sharp_gap | close | <1k bets | 245-194 | 55.8 | 1.7 | -7.1 |  |
| money_moving+sharp_gap | close | <1k bets | 355-365 | 49.3 | 0.9 | -3.8 |  |
| consensus_gap+money_level | close | <1k bets | 78-65 | 54.5 | -5.7 | -18.2 |  |
| consensus_gap+money_moving | close | <1k bets | 48-73 | 39.7 | -8.4 | -19.4 |  |
| consensus_gap+pin_move | close | <1k bets | 19-23 | 45.2 | -8.3 | -11.8 |  |
| consensus_gap+pin_value | close | <1k bets | 33-38 | 46.5 | 0.2 | 6.9 |  |
| consensus_gap+sharp_gap | close | <1k bets | 47-74 | 38.8 | -8.6 | -20.4 |  |
| money_level+pin_move | close | <1k bets | 101-89 | 53.2 | -0.3 | -4.1 |  |
| money_level+pin_value | close | <1k bets | 70-63 | 52.6 | 2.6 | -1.2 |  |
| money_moving+pin_move | close | <1k bets | 96-95 | 50.3 | 2.6 | 9.3 |  |
| money_moving+pin_value | close | <1k bets | 65-48 | 57.5 | 9.7 | 21.0 |  |
| pin_move+pin_value | close | <1k bets | 72-54 | 57.1 | 7.7 | 11.5 |  |
| pin_move+sharp_gap | close | <1k bets | 96-95 | 50.3 | 2.4 | 7.6 |  |
| pin_value+sharp_gap | close | <1k bets | 64-47 | 57.7 | 9.7 | 21.5 |  |
| follow_move+money_delta | close | <1k bets | 53-62 | 46.1 | 2.4 | 3.7 |  |
| follow_move+money_moving | close | <1k bets | 180-154 | 53.9 | 4.6 | 4.3 |  |
| follow_move+pin_move | close | <1k bets | 130-121 | 51.8 | 1.7 | 5.2 |  |
| follow_move+sharp_gap | close | <1k bets | 182-155 | 54.0 | 4.4 | 2.6 |  |
| money_delta+money_moving | close | <1k bets | 77-114 | 40.3 | -0.9 | 0.8 |  |
| money_delta+pin_move | close | <1k bets | 26-39 | 40.0 | -4.5 | -2.6 |  |
| money_delta+sharp_gap | close | <1k bets | 77-114 | 40.3 | -0.9 | 0.8 |  |
| follow_move+rlm_quiet | close | <1k bets | 109-130 | 45.6 | 3.9 | 5.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| money_delta+rlm_quiet | close | <1k bets | 33-38 | 46.5 | 5.7 | 13.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 41-46 | 47.1 | 4.8 | 10.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 65-57 | 53.3 | 11.6 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 82-79 | 50.9 | 8.3 | 15.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 54-50 | 51.9 | 11.7 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 63-59 | 51.6 | 9.9 | 21.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| follow_move+money_level | close | <1k bets | 208-125 | 62.5 | 4.2 | -2.4 |  |
| consensus_gap+money_delta | close | <1k bets | 11-29 | 27.5 | -8.2 | -13.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.0 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 23-35 | 39.7 | -0.5 | 3.7 |  |
| money_moving+pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| money_delta+pin_value | close | <1k bets | 21-13 | 61.8 | 14.8 | 38.1 |  |
| consensus_gap+follow_move | close | <1k bets | 38-30 | 55.9 | -0.5 | -12.0 |  |
| follow_move+pin_rlm | close | <1k bets | 43-36 | 54.4 | 12.5 | 34.3 |  |
| follow_move+pin_value | close | <1k bets | 55-30 | 64.7 | 15.4 | 23.7 |  |
| pin_move+pin_rlm | close | <1k bets | 50-41 | 54.9 | 11.5 | 32.5 |  |
| pin_move+rlm_quiet | close | <1k bets | 44-38 | 53.7 | 9.8 | 33.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 42-34 | 55.3 | 11.2 | 34.3 |  |
| pin_rlm+pin_value | close | <1k bets | 15-7 | 68.2 | 23.5 | 48.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 30-19 | 61.2 | 21.8 | 64.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 43-36 | 54.4 | 12.5 | 34.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 13.8 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 27.9 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 20-32 | 38.5 | -6.7 | -24.1 |  |
| money_level+pin_rlm | close | <1k bets | 15-15 | 50.0 | 4.8 | -2.6 |  |
| money_level+rlm_ratio | close | <1k bets | 23-24 | 48.9 | 3.0 | -4.6 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.3 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.5 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 109-84 | 56.5 | 2.3 | 1.7 |  |
| consensus_gap+money_moving | close | pin $1-2k | 118-128 | 48.0 | -1.6 | 2.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 108-90 | 54.5 | 1.4 | 7.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-25 | 46.8 | 5.0 | 22.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 145-145 | 50.0 | 2.6 | 1.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-19 | 55.8 | 10.7 | 16.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 116-125 | 48.1 | -0.6 | 4.0 |  |
| follow_move+money_moving | close | pin $1-2k | 442-482 | 47.8 | -0.9 | -4.2 |  |
| follow_move+pin_move | close | pin $1-2k | 512-515 | 49.9 | -0.1 | -1.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 148-166 | 47.1 | 2.6 | 7.0 |  |
| follow_move+pin_value | close | pin $1-2k | 187-173 | 51.9 | 2.1 | -1.8 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 209-231 | 47.5 | 3.0 | 4.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 446-483 | 48.0 | -0.6 | -3.9 |  |
| money_moving+pin_move | close | pin $1-2k | 390-420 | 48.1 | -0.7 | -0.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 172-201 | 46.1 | 2.4 | 7.9 |  |
| money_moving+pin_value | close | pin $1-2k | 212-236 | 47.3 | -1.2 | -6.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 205-221 | 48.1 | 3.3 | 5.9 |  |
| money_moving+sharp_gap | close | pin $1-2k | 785-890 | 46.9 | -1.4 | -5.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 171-181 | 48.6 | 3.7 | 12.0 |  |
| pin_move+pin_value | close | pin $1-2k | 232-228 | 50.4 | 0.6 | -3.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 159-162 | 49.5 | 3.7 | 10.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 393-425 | 48.0 | -0.5 | -1.0 |  |
| pin_rlm+pin_value | close | pin $1-2k | 44-53 | 45.4 | -2.2 | -9.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 148-166 | 47.1 | 2.6 | 7.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 177-210 | 45.7 | 2.4 | 6.7 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-44 | 49.4 | 0.2 | -6.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 214-234 | 47.8 | -0.7 | -5.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 209-231 | 47.5 | 3.0 | 4.5 |  |
| follow_move+money_level | close | pin $1-2k | 455-392 | 53.7 | -0.4 | -5.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 76-68 | 52.8 | 5.3 | 2.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 502-517 | 49.3 | -2.2 | -9.0 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-24 | 40.0 | -2.8 | -13.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 224-301 | 42.7 | -0.9 | -4.9 |  |
| money_level+money_moving | close | pin $1-2k | 506-521 | 49.3 | -2.4 | -9.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 176-135 | 56.6 | -1.0 | -3.9 |  |
| money_level+pin_value | close | pin $1-2k | 253-234 | 52.0 | 1.9 | -2.8 |  |
| money_level+pin_move | close | pin $1-2k | 380-350 | 52.1 | -0.6 | -4.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 134-167 | 44.5 | 1.0 | 4.7 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 150-184 | 44.9 | -0.0 | 2.4 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 81-110 | 42.4 | -0.4 | 7.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 107-142 | 43.0 | 0.6 | 5.1 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 134-171 | 43.9 | 0.7 | 3.0 |  |
| money_level+pin_rlm | close | pin $1-2k | 55-50 | 52.4 | 6.0 | 2.5 |  |
| follow_move+money_delta | close | pin $1-2k | 162-182 | 47.1 | 1.7 | -0.6 |  |
| money_delta+money_moving | close | pin $1-2k | 227-281 | 44.7 | 0.5 | -1.5 |  |
| money_delta+pin_move | close | pin $1-2k | 150-156 | 49.0 | 2.6 | 4.7 |  |
| money_delta+pin_rlm | close | pin $1-2k | 99-123 | 44.6 | 1.5 | 2.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 111-131 | 45.9 | 1.7 | 0.9 |  |
| money_delta+sharp_gap | close | pin $1-2k | 226-277 | 44.9 | 0.8 | -0.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 94-89 | 51.4 | 3.7 | -0.3 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-36 | 50.0 | 8.2 | 29.7 |  |
| money_delta+pin_value | close | pin $1-2k | 92-83 | 52.6 | 4.4 | 5.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 73-108 | 40.3 | -2.2 | -6.4 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-64 | 39.0 | -10.0 | -25.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 92-64 | 59.0 | 1.2 | -2.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-53 | 29.3 | -5.8 | -33.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 193-122 | 61.3 | -3.7 | -6.2 |  |
| consensus_gap+money_moving | close | pin $2k+ | 103-143 | 41.9 | -6.9 | -9.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 87-79 | 52.4 | -0.7 | -4.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 99-99 | 50.0 | 4.7 | 9.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.5 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 103-147 | 41.2 | -7.4 | -8.9 |  |
| follow_move+money_delta | close | pin $2k+ | 96-140 | 40.7 | 0.6 | -10.2 |  |
| follow_move+money_level | close | pin $2k+ | 380-252 | 60.1 | 0.4 | -3.0 |  |
| follow_move+money_moving | close | pin $2k+ | 308-354 | 46.5 | 0.3 | -6.8 |  |
| follow_move+pin_move | close | pin $2k+ | 421-402 | 51.2 | 2.2 | 0.1 |  |
| follow_move+pin_value | close | pin $2k+ | 88-77 | 53.3 | 4.9 | 6.9 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 119-189 | 38.6 | 2.5 | -8.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 302-356 | 45.9 | -0.1 | -7.4 |  |
| money_delta+money_level | close | pin $2k+ | 63-65 | 49.2 | 4.1 | -0.9 |  |
| money_delta+money_moving | close | pin $2k+ | 167-268 | 38.4 | 0.3 | -10.0 |  |
| money_delta+pin_move | close | pin $2k+ | 90-145 | 38.3 | -3.0 | -15.1 |  |
| money_delta+pin_value | close | pin $2k+ | 50-66 | 43.1 | -1.0 | -7.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 56-99 | 36.1 | -0.3 | -13.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 165-265 | 38.4 | 0.3 | -9.9 |  |
| money_level+money_moving | close | pin $2k+ | 455-428 | 51.5 | -1.6 | -6.2 |  |
| money_level+pin_move | close | pin $2k+ | 286-237 | 54.7 | -1.3 | -4.7 |  |
| money_level+pin_value | close | pin $2k+ | 137-139 | 49.6 | -0.7 | -8.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 40-42 | 48.8 | 3.6 | -2.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 449-433 | 50.9 | -2.1 | -6.8 |  |
| money_moving+pin_move | close | pin $2k+ | 284-336 | 45.8 | -0.2 | -6.4 |  |
| money_moving+pin_value | close | pin $2k+ | 144-171 | 45.7 | -0.8 | -2.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 119-187 | 38.9 | 2.8 | -7.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 656-807 | 44.8 | -1.1 | -7.5 |  |
| pin_move+pin_value | close | pin $2k+ | 133-134 | 49.8 | 1.0 | -4.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 95-126 | 43.0 | 5.5 | 1.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 280-340 | 45.2 | -0.8 | -7.1 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 16-18 | 47.1 | 3.4 | -7.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 144-175 | 45.1 | -1.5 | -3.2 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 119-189 | 38.6 | 2.5 | -8.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -8.8 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-25 | 32.4 | -1.2 | -30.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 97-145 | 40.1 | 5.0 | -2.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 193-267 | 42.0 | 5.4 | -0.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 122-222 | 35.5 | 1.2 | -10.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 93-151 | 38.1 | 4.5 | -6.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 107-154 | 41.0 | 4.6 | -1.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 137-173 | 44.2 | 6.4 | 4.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 61-111 | 35.5 | 4.1 | -5.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 97-145 | 40.1 | 5.0 | -2.5 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 122-225 | 35.2 | 0.8 | -11.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 71-130 | 35.3 | 3.9 | -7.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 92-152 | 37.7 | 3.9 | -7.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 58-127 | 31.4 | -2.8 | -19.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 39-29 | 57.4 | 13.5 | 14.7 |  |
| pin_rlm+pin_value | close | pin $2k+ | 23-33 | 41.1 | 0.8 | -3.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 56-92 | 37.8 | 1.9 | -11.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 19-25 | 43.2 | -0.7 | 6.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 71-72 | 49.7 | -0.3 | -4.6 |  |
| money_level+money_moving | close | pin limit <$1k | 168-171 | 49.6 | -0.4 | -5.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 168-162 | 50.9 | 0.8 | -3.1 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 307-294 | 51.1 | 1.3 | 0.4 |  |
| consensus_gap+money_level | close | pin limit <$1k | 55-53 | 50.9 | 0.6 | -5.1 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 39-31 | 55.7 | 6.4 | 11.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 76-66 | 53.5 | 3.9 | 4.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 181-175 | 50.8 | 1.0 | -0.6 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 191-176 | 52.0 | 2.1 | 1.4 |  |
| money_level+pin_move | close | pin limit <$1k | 139-130 | 51.7 | 1.6 | -1.7 |  |
| money_level+pin_value | close | pin limit <$1k | 143-113 | 55.9 | 5.9 | 5.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 126-88 | 58.9 | 8.9 | 13.8 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 41-24 | 63.1 | 13.3 | 17.8 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 49-45 | 52.1 | 2.9 | 3.5 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 51-47 | 52.0 | 2.8 | 3.2 |  |
| follow_move+money_level | close | pin limit <$1k | 155-147 | 51.3 | 1.0 | -2.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 173-166 | 51.0 | 1.1 | -0.3 |  |
| follow_move+pin_value | close | pin limit <$1k | 109-71 | 60.6 | 10.5 | 14.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 159-146 | 52.1 | 2.3 | 3.5 |  |
| money_moving+pin_value | close | pin limit <$1k | 122-87 | 58.4 | 8.5 | 12.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 160-145 | 52.5 | 2.6 | 4.1 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 125-94 | 57.1 | 7.2 | 10.4 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 119-108 | 52.4 | 2.7 | 3.9 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 81-66 | 55.1 | 5.5 | 10.7 |  |
| money_delta+money_moving | close | pin limit <$1k | 110-99 | 52.6 | 2.8 | 3.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 19-12 | 61.3 | 12.7 | 30.8 |  |
| money_delta+money_level | close | pin limit <$1k | 35-38 | 47.9 | -2.4 | -8.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 44-21 | 67.7 | 18.0 | 35.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 108-97 | 52.7 | 2.8 | 3.2 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 64-58 | 52.5 | 2.7 | 4.2 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 49-38 | 56.3 | 6.8 | 13.3 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 90-66 | 57.7 | 8.2 | 21.0 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 93-69 | 57.4 | 7.8 | 17.3 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 39-16 | 70.9 | 21.3 | 43.4 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 94-69 | 57.7 | 8.2 | 20.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 41-18 | 69.5 | 19.4 | 32.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 37-32 | 53.6 | 4.2 | 3.2 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 66-56 | 54.1 | 4.6 | 9.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 73-53 | 57.9 | 8.3 | 17.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 112-89 | 55.7 | 6.0 | 10.8 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 59-51 | 53.6 | 3.8 | 3.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 74-63 | 54.0 | 4.4 | 9.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 105-84 | 55.6 | 5.9 | 10.8 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 74-56 | 56.9 | 7.2 | 14.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 41-26 | 61.2 | 12.1 | 28.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 73-53 | 57.9 | 8.3 | 17.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 69-52 | 57.0 | 7.5 | 15.5 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 112-89 | 55.7 | 6.0 | 10.8 |  |
| money_level+pin_rlm | close | pin limit <$1k | 29-24 | 54.7 | 4.3 | 4.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 36-32 | 52.9 | 2.9 | 2.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 39-17 | 69.6 | 19.6 | 33.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-7 | 63.2 | 14.3 | 20.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.0 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.4 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-94 | 43.4 | 6.9 | 14.6 | 0.35 |
| rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.4 | -22.3 | -0.01 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.0 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.8 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.8 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 9.1 | 10.6 | 0.6 |
| money_delta | early | first seen late | 5-3 | 62.5 | 21.3 | 72.7 | 0.42 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.7 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.5 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.3 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.1 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1207-1076 | 52.9 | 2.5 | -1.9 | 0.08 |
| follow_move | early | first seen late | 159-134 | 54.3 | 2.0 | -6.8 | 0.2 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.1 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 47-40 | 54.0 | 17.0 | 50.6 | 0.4 |
| rlm_ratio | early | first seen late | 9-13 | 40.9 | 1.0 | 2.1 | 0.25 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.4 | 25.9 | 0.46 |
| money_level | early | <1k bets | 282-185 | 60.4 | 1.3 | -5.3 | -0.22 |
| money_level | early | first seen late | 90-50 | 64.3 | 6.8 | 5.9 | 0.36 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | -0.1 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.7 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.7 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 233-199 | 53.9 | 4.7 | 3.8 | 0.12 |
| sharp_gap | early | first seen late | 70-61 | 53.4 | 6.0 | 15.1 | 0.38 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.2 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.7 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 163-148 | 52.4 | 2.4 | 3.4 | 0.29 |
| money_moving | early | first seen late | 61-31 | 66.3 | 16.2 | 23.8 | -0.18 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.6 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 35-39 | 47.3 | -0.9 | -10.8 | 0.17 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.6 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 586-602 | 49.3 | -2.1 | -9.9 | 0.46 |
| consensus_gap | early | first seen late | 75-98 | 43.4 | -5.5 | -13.5 | 0.26 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.4 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.4 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.1 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 22.0 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.4 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.3 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.8 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.3 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.3 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.7 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.1 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 50.0 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.3 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.7 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 93-76 | 55.0 | 0.9 | 0.8 | 0.92 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.6 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.3 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.9 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 94-64 | 59.5 | 2.5 | -1.0 | 0.17 |
| money_level+sharp_gap | early | <1k bets | 159-99 | 61.6 | 5.0 | -0.9 | -0.09 |
| money_moving+sharp_gap | early | <1k bets | 98-86 | 53.3 | 5.5 | 14.7 | 0.37 |
| follow_move+money_level | early | <1k bets | 136-59 | 69.7 | 9.7 | 6.1 | 0.07 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.1 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 80-61 | 56.7 | 6.9 | 22.2 | 0.63 |
| follow_move+sharp_gap | early | <1k bets | 119-75 | 61.3 | 12.4 | 23.1 | 0.36 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -4.0 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.6 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 8.8 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.9 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 72-94 | 43.4 | 6.9 | 14.6 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.7 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-36 | 51.4 | 14.8 | 45.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 47-40 | 54.0 | 17.0 | 50.6 | 0.4 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.1 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 47-40 | 54.0 | 17.0 | 50.6 | 0.4 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.7 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.8 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.6 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.3 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.4 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.3 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.4 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.5 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.1 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.2 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 6.5 | 11.9 | 1.45 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.3 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.1 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.3 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.0 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.2 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 23-17 | 57.5 | 21.1 | 95.6 | 0.92 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 11.9 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 15.9 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 13.9 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.3 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.7 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 19-14 | 57.6 | -2.8 | -12.2 | 0.83 |
| consensus_gap+money_moving | early | first seen late | 13-10 | 56.5 | 13.8 | 18.0 | 0.04 |
| consensus_gap+pin_value | early | first seen late | 17-23 | 42.5 | -4.0 | -20.7 | 0.44 |
| follow_move+rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.4 | -22.3 | -0.01 |
| follow_move+rlm_ratio | early | first seen late | 9-13 | 40.9 | 1.0 | 2.1 | 0.25 |
| follow_move+sharp_gap | early | first seen late | 33-24 | 57.9 | 7.7 | 4.8 | 0.34 |
| money_level+money_moving | early | first seen late | 45-17 | 72.6 | 17.3 | 24.4 | -0.14 |
| money_level+pin_value | early | first seen late | 10-9 | 52.6 | 2.9 | -1.1 | 0.42 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-8 | 20.0 | -14.3 | -11.0 | 0.01 |
| rlm_quiet+sharp_gap | early | first seen late | 3-9 | 25.0 | -11.9 | -9.9 | 0.26 |
| rlm_ratio+sharp_gap | early | first seen late | 9-13 | 40.9 | 1.0 | 2.1 | 0.25 |
| money_level+sharp_gap | early | first seen late | 53-31 | 63.1 | 10.0 | 13.9 | 0.56 |
| money_moving+sharp_gap | early | first seen late | 37-21 | 63.8 | 17.0 | 29.1 | 0.07 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 5-3 | 62.5 | 21.3 | 72.7 | 0.42 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 4-3 | 57.1 | 16.9 | 71.1 | 0.49 |
| pin_value+sharp_gap | early | first seen late | 12-8 | 60.0 | 10.1 | 13.3 | 0.05 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.0 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 19-20 | 48.7 | -5.4 | -18.1 | 0.85 |
| consensus_gap+rlm_quiet | early | first seen late | 2-4 | 33.3 | -12.6 | -38.0 | 1.37 |
| follow_move+pin_value | early | first seen late | 15-17 | 46.9 | -1.9 | -12.3 | -0.03 |
| pin_value+rlm_quiet | early | first seen late | 1-5 | 16.7 | -29.5 | -69.5 | 0.17 |
| consensus_gap+sharp_gap | early | first seen late | 14-21 | 40.0 | -2.5 | 16.2 | 0.96 |
| follow_move+money_level | early | first seen late | 47-26 | 64.4 | 5.7 | -3.4 | 0.31 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.7 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 26-11 | 70.3 | 16.3 | 9.2 | -0.15 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.2 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 3-0 | 100.0 | 51.3 | 90.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 51.9 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-3 | 25.0 | -13.2 | -54.2 | 1.52 |
| money_moving+rlm_ratio | early | first seen late | 4-6 | 40.0 | 1.3 | -21.9 | 1.06 |
| consensus_gap+rlm_ratio | early | first seen late | 1-2 | 33.3 | -9.1 | -37.7 | 0.77 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -17.9 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.8 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.7 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.2 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.3 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.3 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 12.3 | 0.0 | -1.35 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 51.9 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 51.9 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.4 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.3 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -4.9 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.3 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.0 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.0 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.3 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.3 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.3 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.3 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 8.0 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.5 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.6 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.5 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.8 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.2 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.7 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.3 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.3 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.3 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.2 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-5 | 58.3 | 4.9 | 1.9 | -0.21 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 15.5 | 23.1 | 0.05 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | -0.03 |
| money_level+money_moving | early | pin limit <$1k | 16-7 | 69.6 | 18.7 | 29.9 | -0.03 |
| money_level+sharp_gap | early | pin limit <$1k | 17-12 | 58.6 | 12.1 | 13.6 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 19.2 | 30.1 | 0.08 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.6 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.0 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.4 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.0 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 4.0 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.0 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.8 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.0 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.6 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.7 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.0 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.7 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -26.0 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.0 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.3 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.1 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.0 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.3 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | -0.0 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -1.0 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.3 | -100.0 | 1.1 |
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
| rlm_quiet | close | 1-3k bets | 293-443 | 39.8 | -0.8 | -8.6 |  |
| rlm_quiet | close | 3k+ bets | 129-184 | 41.2 | -0.0 | -9.6 |  |
| rlm_quiet | close | <1k bets | 85-100 | 45.9 | 4.4 | 8.4 |  |
| rlm_quiet | close | pin $1-2k | 177-216 | 45.0 | 1.5 | -0.1 |  |
| rlm_quiet | close | pin $2k+ | 138-202 | 40.6 | 4.4 | 0.1 |  |
| rlm_quiet | close | pin limit <$1k | 82-71 | 53.6 | 4.0 | 7.8 |  |
| pin_move | close | 1-3k bets | 629-578 | 52.1 | 3.2 | 3.0 |  |
| pin_move | close | 3k+ bets | 261-298 | 46.7 | -3.4 | -9.1 |  |
| pin_move | close | <1k bets | 128-107 | 54.5 | 4.8 | 11.3 |  |
| pin_move | close | pin $1-2k | 478-447 | 51.7 | 1.9 | 2.4 |  |
| pin_move | close | pin $2k+ | 377-393 | 49.0 | 0.4 | -2.9 |  |
| pin_move | close | pin limit <$1k | 163-146 | 52.8 | 2.8 | 3.0 |  |
| money_delta | close | 1-3k bets | 331-422 | 44.0 | 0.4 | -8.1 |  |
| money_delta | close | 3k+ bets | 155-188 | 45.2 | 2.0 | -3.0 |  |
| money_delta | close | <1k bets | 68-82 | 45.3 | 2.3 | 14.1 |  |
| money_delta | close | pin $1-2k | 201-227 | 47.0 | 1.9 | 0.7 |  |
| money_delta | close | pin $2k+ | 148-218 | 40.4 | 0.7 | -7.5 |  |
| money_delta | close | pin limit <$1k | 83-63 | 56.8 | 7.0 | 9.0 |  |
| pin_rlm | close | 1-3k bets | 155-208 | 42.7 | 2.3 | -2.0 |  |
| pin_rlm | close | 3k+ bets | 64-97 | 39.8 | -0.6 | -10.4 |  |
| pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.8 | 32.0 |  |
| pin_rlm | close | pin $1-2k | 116-142 | 45.0 | 2.0 | 5.5 |  |
| pin_rlm | close | pin $2k+ | 83-155 | 34.9 | 0.7 | -14.0 |  |
| pin_rlm | close | pin limit <$1k | 53-40 | 57.0 | 7.4 | 17.2 |  |
| follow_move | close | 1-3k bets | 960-931 | 50.8 | 1.5 | -3.6 |  |
| follow_move | close | 3k+ bets | 376-412 | 47.7 | -2.7 | -10.0 |  |
| follow_move | close | <1k bets | 248-203 | 55.0 | 4.7 | 4.4 |  |
| follow_move | close | pin $1-2k | 528-508 | 51.0 | 1.4 | -1.5 |  |
| follow_move | close | pin $2k+ | 459-429 | 51.7 | 2.0 | -0.7 |  |
| follow_move | close | pin limit <$1k | 192-175 | 52.3 | 2.2 | 1.5 |  |
| rlm_ratio | close | 1-3k bets | 218-299 | 42.2 | 0.8 | -5.0 |  |
| rlm_ratio | close | 3k+ bets | 78-132 | 37.1 | -4.1 | -19.6 |  |
| rlm_ratio | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| rlm_ratio | close | pin $1-2k | 139-156 | 47.1 | 3.7 | 6.1 |  |
| rlm_ratio | close | pin $2k+ | 79-135 | 36.9 | 1.7 | -9.8 |  |
| rlm_ratio | close | pin limit <$1k | 68-55 | 55.3 | 5.6 | 12.0 |  |
| money_level | close | 1-3k bets | 1277-929 | 57.9 | 2.1 | -3.0 |  |
| money_level | close | 3k+ bets | 495-436 | 53.2 | -2.4 | -8.0 |  |
| money_level | close | <1k bets | 305-214 | 58.8 | 2.2 | -4.7 |  |
| money_level | close | pin $1-2k | 623-568 | 52.3 | -1.5 | -7.9 |  |
| money_level | close | pin $2k+ | 594-445 | 57.2 | -1.1 | -5.1 |  |
| money_level | close | pin limit <$1k | 213-210 | 50.4 | -0.1 | -4.8 |  |
| sharp_gap | close | 1-3k bets | 1015-1086 | 48.3 | 0.1 | -7.0 |  |
| sharp_gap | close | 3k+ bets | 390-510 | 43.3 | -4.1 | -13.6 |  |
| sharp_gap | close | <1k bets | 255-230 | 52.6 | 3.6 | 2.2 |  |
| sharp_gap | close | pin $1-2k | 529-606 | 46.6 | -1.3 | -5.7 |  |
| sharp_gap | close | pin $2k+ | 437-562 | 43.7 | -2.2 | -10.3 |  |
| sharp_gap | close | pin limit <$1k | 212-188 | 53.0 | 3.1 | 2.9 |  |
| money_moving | close | 1-3k bets | 1020-1086 | 48.4 | 0.2 | -6.8 |  |
| money_moving | close | 3k+ bets | 394-509 | 43.6 | -4.4 | -14.4 |  |
| money_moving | close | <1k bets | 249-230 | 52.0 | 3.2 | 2.2 |  |
| money_moving | close | pin $1-2k | 534-604 | 46.9 | -1.2 | -5.4 |  |
| money_moving | close | pin $2k+ | 447-554 | 44.7 | -1.4 | -8.9 |  |
| money_moving | close | pin limit <$1k | 210-194 | 52.0 | 2.1 | 1.1 |  |
| pin_value | close | 1-3k bets | 452-381 | 54.3 | 5.1 | 5.2 |  |
| pin_value | close | 3k+ bets | 153-185 | 45.3 | -4.3 | -13.0 |  |
| pin_value | close | <1k bets | 98-79 | 55.4 | 6.4 | 11.6 |  |
| pin_value | close | pin $1-2k | 337-311 | 52.0 | 2.7 | 0.2 |  |
| pin_value | close | pin $2k+ | 200-204 | 49.5 | 1.0 | 0.1 |  |
| pin_value | close | pin limit <$1k | 168-131 | 56.2 | 6.1 | 6.5 |  |
| consensus_gap | close | 1-3k bets | 350-280 | 55.6 | 2.1 | -6.0 |  |
| consensus_gap | close | 3k+ bets | 165-128 | 56.3 | 0.5 | -0.3 |  |
| consensus_gap | close | <1k bets | 78-81 | 49.1 | -4.3 | -10.4 |  |
| consensus_gap | close | pin $1-2k | 168-133 | 55.8 | 2.0 | 5.8 |  |
| consensus_gap | close | pin $2k+ | 201-136 | 59.6 | 1.6 | 3.5 |  |
| consensus_gap | close | pin limit <$1k | 49-43 | 53.3 | 3.7 | 1.0 |  |
| follow_move+pin_move | close | 1-3k bets | 457-429 | 51.6 | 2.8 | 2.0 |  |
| money_delta+money_moving | close | 1-3k bets | 247-348 | 41.5 | -0.8 | -10.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 247-346 | 41.7 | -0.6 | -10.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 993-1064 | 48.3 | 0.1 | -6.7 |  |
| consensus_gap+money_level | close | 1-3k bets | 246-122 | 66.8 | 5.3 | 2.8 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 293-443 | 39.8 | -0.8 | -8.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 153-183 | 45.5 | 3.4 | 3.7 |  |
| consensus_gap+follow_move | close | 1-3k bets | 99-82 | 54.7 | 2.6 | -4.3 |  |
| follow_move+money_level | close | 1-3k bets | 528-369 | 58.9 | 3.1 | -0.9 |  |
| money_level+money_moving | close | 1-3k bets | 669-550 | 54.9 | 1.6 | -3.7 |  |
| money_level+sharp_gap | close | 1-3k bets | 666-551 | 54.7 | 1.5 | -3.9 |  |
| consensus_gap+money_moving | close | 1-3k bets | 143-131 | 52.2 | 0.8 | -7.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 86-58 | 59.7 | 8.1 | 14.5 |  |
| consensus_gap+pin_value | close | 1-3k bets | 112-91 | 55.2 | 7.3 | 8.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 145-132 | 52.3 | 1.0 | -7.0 |  |
| follow_move+money_moving | close | 1-3k bets | 494-520 | 48.7 | 1.2 | -3.4 |  |
| follow_move+pin_value | close | 1-3k bets | 168-117 | 58.9 | 9.0 | 14.8 |  |
| follow_move+sharp_gap | close | 1-3k bets | 500-527 | 48.7 | 1.1 | -3.8 |  |
| money_level+pin_move | close | 1-3k bets | 320-254 | 55.7 | 2.6 | 1.2 |  |
| money_level+pin_value | close | 1-3k bets | 234-183 | 56.1 | 5.9 | 5.0 |  |
| money_moving+pin_move | close | 1-3k bets | 344-330 | 51.0 | 3.8 | 4.3 |  |
| money_moving+pin_value | close | 1-3k bets | 203-175 | 53.7 | 5.3 | 5.1 |  |
| pin_move+pin_value | close | 1-3k bets | 208-163 | 56.1 | 6.1 | 6.0 |  |
| pin_move+sharp_gap | close | 1-3k bets | 340-335 | 50.4 | 3.2 | 3.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 205-181 | 53.1 | 4.6 | 3.9 |  |
| follow_move+money_delta | close | 1-3k bets | 171-216 | 44.2 | 1.0 | -7.4 |  |
| money_delta+pin_move | close | 1-3k bets | 124-127 | 49.4 | 5.2 | 1.1 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 93-147 | 38.8 | -1.2 | -13.8 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 218-299 | 42.2 | 0.8 | -5.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 162-239 | 40.4 | 0.6 | -4.5 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 216-292 | 42.5 | 1.2 | -4.1 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 127-212 | 37.5 | -1.3 | -7.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 161-244 | 39.8 | -0.1 | -6.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 218-299 | 42.2 | 0.8 | -5.0 |  |
| money_delta+money_level | close | 1-3k bets | 89-88 | 50.3 | 2.5 | -2.2 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 18-38 | 32.1 | -5.6 | -35.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 20-22 | 47.6 | 8.8 | -3.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 109-166 | 39.6 | -1.4 | -13.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 16-20 | 44.4 | 5.0 | -6.2 |  |
| money_level+pin_rlm | close | 1-3k bets | 44-32 | 57.9 | 10.7 | 12.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 155-203 | 43.3 | 2.8 | -0.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 155-208 | 42.7 | 2.3 | -2.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 72-67 | 51.8 | 5.2 | 0.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 30-33 | 47.6 | 7.2 | 0.3 |  |
| follow_move+pin_rlm | close | 1-3k bets | 127-153 | 45.4 | 4.3 | 5.1 |  |
| money_delta+pin_rlm | close | 1-3k bets | 76-118 | 39.2 | -0.7 | -15.9 |  |
| pin_move+pin_rlm | close | 1-3k bets | 150-164 | 47.8 | 5.6 | 8.6 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 133-142 | 48.4 | 5.5 | 9.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 78-115 | 40.4 | 1.9 | 3.2 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 127-153 | 45.4 | 4.3 | 5.1 |  |
| money_delta+pin_value | close | 1-3k bets | 71-55 | 56.3 | 9.6 | 15.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 44-40 | 52.4 | 4.0 | 11.9 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 37-28 | 56.9 | 8.4 | 8.5 |  |
| pin_rlm+pin_value | close | 1-3k bets | 38-39 | 49.4 | 3.8 | -4.8 |  |
| money_level+money_moving | close | 3k+ bets | 232-262 | 47.0 | -6.1 | -15.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 224-259 | 46.4 | -6.2 | -15.1 |  |
| money_moving+sharp_gap | close | 3k+ bets | 377-493 | 43.3 | -4.3 | -14.1 |  |
| follow_move+money_delta | close | 3k+ bets | 62-100 | 38.3 | -4.4 | -17.3 |  |
| follow_move+money_level | close | 3k+ bets | 194-186 | 51.1 | -5.9 | -14.1 |  |
| follow_move+money_moving | close | 3k+ bets | 182-253 | 41.8 | -6.6 | -19.6 |  |
| follow_move+pin_move | close | 3k+ bets | 200-211 | 48.7 | -1.5 | -5.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 55-70 | 44.0 | 2.9 | -2.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 78-132 | 37.1 | -4.1 | -19.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 178-254 | 41.2 | -6.6 | -19.3 |  |
| money_delta+money_level | close | 3k+ bets | 30-50 | 37.5 | -8.3 | -25.4 |  |
| money_delta+money_moving | close | 3k+ bets | 116-154 | 43.0 | 0.5 | -5.3 |  |
| money_delta+pin_move | close | 3k+ bets | 48-66 | 42.1 | -2.9 | -6.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 37-50 | 42.5 | 2.2 | 1.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 40-66 | 37.7 | -2.9 | -14.4 |  |
| money_delta+sharp_gap | close | 3k+ bets | 114-150 | 43.2 | 0.9 | -4.5 |  |
| money_level+pin_move | close | 3k+ bets | 123-132 | 48.2 | -6.6 | -14.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-17 | 37.0 | -7.2 | -28.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-30 | 30.2 | -16.0 | -41.8 |  |
| money_moving+pin_move | close | 3k+ bets | 126-176 | 41.7 | -6.9 | -16.6 |  |
| money_moving+pin_rlm | close | 3k+ bets | 61-91 | 40.1 | -0.1 | -9.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 74-128 | 36.6 | -4.7 | -20.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 60-77 | 43.8 | 1.2 | -2.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 52-66 | 44.1 | 1.4 | -4.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 123-180 | 40.6 | -7.6 | -17.7 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 55-70 | 44.0 | 2.9 | -2.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 64-97 | 39.8 | -0.6 | -10.4 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 78-132 | 37.1 | -4.1 | -19.6 |  |
| consensus_gap+money_level | close | 3k+ bets | 111-76 | 59.4 | -2.4 | -4.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 72-72 | 50.0 | -2.8 | -3.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 71-72 | 49.7 | -2.1 | -2.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 129-184 | 41.2 | -0.0 | -9.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 76-90 | 45.8 | 3.6 | 1.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 44-60 | 42.3 | 2.7 | -4.3 |  |
| money_level+pin_value | close | 3k+ bets | 69-95 | 42.1 | -8.6 | -21.2 |  |
| money_moving+pin_value | close | 3k+ bets | 67-99 | 40.4 | -8.7 | -20.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 69-101 | 40.6 | -8.6 | -19.6 |  |
| consensus_gap+follow_move | close | 3k+ bets | 68-47 | 59.1 | -0.0 | -1.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 50-47 | 51.5 | 2.0 | 3.3 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 68-113 | 37.6 | -3.4 | -18.3 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 70-114 | 38.0 | -2.7 | -16.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-52 | 42.9 | 3.7 | -1.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 57-94 | 37.7 | -1.6 | -15.3 |  |
| pin_move+pin_value | close | 3k+ bets | 76-91 | 45.5 | -4.3 | -14.1 |  |
| follow_move+pin_value | close | 3k+ bets | 52-63 | 45.2 | -4.6 | -14.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-16 | 59.0 | 19.0 | 36.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 51-44 | 53.7 | -2.5 | -5.9 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 14-14 | 50.0 | 7.0 | -3.3 |  |
| money_delta+pin_value | close | 3k+ bets | 31-37 | 45.6 | -2.3 | -8.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | -4.5 | -16.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -2.4 | -24.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-8 | 55.6 | 14.1 | 8.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-17 | 51.4 | 3.3 | -2.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 0.7 | -8.1 |  |
| consensus_gap+money_level | close | <1k bets | 59-38 | 60.8 | -1.4 | -9.6 |  |
| consensus_gap+money_moving | close | <1k bets | 31-33 | 48.4 | -5.1 | -5.7 |  |
| consensus_gap+pin_value | close | <1k bets | 19-24 | 44.2 | -4.8 | 1.3 |  |
| consensus_gap+sharp_gap | close | <1k bets | 30-33 | 47.6 | -5.2 | -6.0 |  |
| follow_move+pin_move | close | <1k bets | 88-76 | 53.7 | 4.2 | 13.5 |  |
| follow_move+rlm_quiet | close | <1k bets | 85-100 | 45.9 | 4.4 | 8.4 |  |
| money_level+money_moving | close | <1k bets | 156-112 | 58.2 | 3.9 | -2.4 |  |
| money_level+pin_value | close | <1k bets | 52-45 | 53.6 | 3.6 | 0.9 |  |
| money_level+sharp_gap | close | <1k bets | 164-112 | 59.4 | 4.7 | -1.7 |  |
| money_moving+pin_value | close | <1k bets | 48-32 | 60.0 | 11.3 | 23.5 |  |
| money_moving+sharp_gap | close | <1k bets | 242-224 | 51.9 | 3.3 | 3.0 |  |
| pin_move+rlm_quiet | close | <1k bets | 34-27 | 55.7 | 12.5 | 42.9 |  |
| pin_value+sharp_gap | close | <1k bets | 47-32 | 59.5 | 10.8 | 22.7 |  |
| follow_move+money_moving | close | <1k bets | 123-89 | 58.0 | 9.2 | 14.8 |  |
| follow_move+sharp_gap | close | <1k bets | 123-90 | 57.7 | 8.8 | 13.5 |  |
| money_level+pin_move | close | <1k bets | 67-51 | 56.8 | 3.6 | 3.9 |  |
| money_moving+rlm_quiet | close | <1k bets | 50-44 | 53.2 | 11.5 | 28.8 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 49-45 | 52.1 | 10.7 | 26.8 |  |
| follow_move+money_delta | close | <1k bets | 35-41 | 46.1 | 1.9 | 8.6 |  |
| follow_move+pin_rlm | close | <1k bets | 27-24 | 52.9 | 11.7 | 45.9 |  |
| follow_move+pin_value | close | <1k bets | 37-18 | 67.3 | 17.8 | 29.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| money_delta+money_moving | close | <1k bets | 50-68 | 42.4 | 0.7 | 15.5 |  |
| money_delta+pin_move | close | <1k bets | 13-21 | 38.2 | -6.5 | 11.6 |  |
| money_delta+pin_rlm | close | <1k bets | 11-20 | 35.5 | -5.7 | 10.2 |  |
| money_delta+pin_value | close | <1k bets | 14-5 | 73.7 | 26.4 | 77.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-28 | 47.2 | 6.0 | 20.1 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-30 | 45.5 | 2.9 | 15.1 |  |
| money_delta+sharp_gap | close | <1k bets | 50-68 | 42.4 | 0.7 | 15.5 |  |
| money_moving+pin_move | close | <1k bets | 60-51 | 54.1 | 6.5 | 21.6 |  |
| money_moving+pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.8 | 32.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 56-53 | 51.4 | 9.0 | 21.8 |  |
| pin_move+pin_rlm | close | <1k bets | 31-24 | 56.4 | 13.0 | 46.0 |  |
| pin_move+pin_value | close | <1k bets | 47-34 | 58.0 | 8.0 | 10.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 26-20 | 56.5 | 13.3 | 53.9 |  |
| pin_move+sharp_gap | close | <1k bets | 60-50 | 54.5 | 7.0 | 22.7 |  |
| pin_rlm+pin_value | close | <1k bets | 10-4 | 71.4 | 24.9 | 41.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 23-14 | 62.2 | 23.6 | 80.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 27-24 | 52.9 | 11.7 | 45.9 |  |
| pin_rlm+sharp_gap | close | <1k bets | 33-32 | 50.8 | 9.8 | 32.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.2 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 26.8 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-40 | 52.4 | 12.0 | 30.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-10 | 74.4 | 13.5 | 17.3 |  |
| consensus_gap+pin_move | close | <1k bets | 13-10 | 56.5 | 0.1 | 0.3 |  |
| follow_move+money_level | close | <1k bets | 131-65 | 66.8 | 8.7 | 6.6 |  |
| money_delta+money_level | close | <1k bets | 8-14 | 36.4 | -10.6 | -27.6 |  |
| money_level+pin_rlm | close | <1k bets | 6-8 | 42.9 | -4.9 | -18.7 |  |
| money_level+rlm_ratio | close | <1k bets | 10-11 | 47.6 | 1.0 | -8.0 |  |
| consensus_gap+money_delta | close | <1k bets | 7-8 | 46.7 | 5.7 | 65.5 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.2 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.8 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 147-186 | 44.1 | 0.1 | -1.8 |  |
| money_delta+sharp_gap | close | pin $1-2k | 146-184 | 44.2 | 0.3 | -1.4 |  |
| money_moving+sharp_gap | close | pin $1-2k | 516-589 | 46.7 | -1.2 | -5.1 |  |
| consensus_gap+follow_move | close | pin $1-2k | 67-38 | 63.8 | 8.0 | 10.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 111-78 | 58.7 | 0.5 | -2.9 |  |
| consensus_gap+money_moving | close | pin $1-2k | 63-63 | 50.0 | -0.6 | 7.5 |  |
| consensus_gap+pin_move | close | pin $1-2k | 64-46 | 58.2 | 4.5 | 9.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 78-74 | 51.3 | 2.8 | 4.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 63-62 | 50.4 | 0.3 | 9.2 |  |
| follow_move+money_level | close | pin $1-2k | 274-221 | 55.4 | 1.4 | -2.6 |  |
| follow_move+money_moving | close | pin $1-2k | 287-292 | 49.6 | 1.6 | 0.5 |  |
| follow_move+pin_move | close | pin $1-2k | 346-338 | 50.6 | 1.0 | 0.7 |  |
| follow_move+pin_value | close | pin $1-2k | 130-105 | 55.3 | 5.3 | 4.7 |  |
| follow_move+sharp_gap | close | pin $1-2k | 288-296 | 49.3 | 1.5 | 0.1 |  |
| money_level+money_moving | close | pin $1-2k | 307-323 | 48.7 | -2.8 | -10.7 |  |
| money_level+pin_move | close | pin $1-2k | 237-213 | 52.7 | 0.0 | -3.6 |  |
| money_level+pin_value | close | pin $1-2k | 177-156 | 53.2 | 3.0 | -0.5 |  |
| money_level+sharp_gap | close | pin $1-2k | 302-323 | 48.3 | -3.0 | -11.1 |  |
| money_moving+pin_move | close | pin $1-2k | 244-253 | 49.1 | 0.6 | 2.1 |  |
| money_moving+pin_value | close | pin $1-2k | 145-138 | 51.2 | 2.4 | 1.3 |  |
| pin_move+pin_value | close | pin $1-2k | 160-137 | 53.9 | 3.8 | 2.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 244-259 | 48.5 | 0.3 | 1.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 147-139 | 51.4 | 2.6 | 1.5 |  |
| follow_move+money_delta | close | pin $1-2k | 107-123 | 46.5 | 1.6 | -0.7 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 177-216 | 45.0 | 1.5 | -0.1 |  |
| money_delta+pin_move | close | pin $1-2k | 91-91 | 50.0 | 4.2 | 7.2 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 61-82 | 42.7 | 0.2 | -2.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 116-135 | 46.2 | 1.5 | 5.5 |  |
| follow_move+pin_rlm | close | pin $1-2k | 99-114 | 46.5 | 2.7 | 9.2 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 139-156 | 47.1 | 3.7 | 6.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 113-119 | 48.7 | 4.1 | 13.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 102-106 | 49.0 | 3.9 | 13.1 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 66-83 | 44.3 | 2.0 | 13.3 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 99-114 | 46.5 | 2.7 | 9.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 116-142 | 45.0 | 2.0 | 5.5 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 87-109 | 44.4 | 2.3 | 8.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 110-129 | 46.0 | 3.0 | 7.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 139-156 | 47.1 | 3.7 | 6.1 |  |
| money_delta+money_level | close | pin $1-2k | 52-51 | 50.5 | 3.1 | -2.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 62-80 | 43.7 | 1.0 | -0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 69-89 | 43.7 | 0.5 | -1.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 26-26 | 50.0 | 3.9 | -2.7 |  |
| money_level+rlm_ratio | close | pin $1-2k | 36-34 | 51.4 | 5.3 | -0.7 |  |
| money_moving+pin_rlm | close | pin $1-2k | 114-135 | 45.8 | 2.5 | 7.6 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 137-149 | 47.9 | 4.1 | 8.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 111-126 | 46.8 | 3.6 | 8.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-13 | 50.0 | 6.7 | -3.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-41 | 44.6 | -4.3 | -14.4 |  |
| money_delta+pin_value | close | pin $1-2k | 53-40 | 57.0 | 9.2 | 18.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-10 | 65.5 | 22.8 | 85.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-5 | 66.7 | 22.5 | 30.4 |  |
| pin_rlm+pin_value | close | pin $1-2k | 29-28 | 50.9 | 3.9 | -1.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-23 | 52.1 | 3.3 | -0.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-7 | 56.2 | 13.1 | 15.1 |  |
| follow_move+pin_move | close | pin $2k+ | 287-275 | 51.1 | 2.5 | 1.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 138-74 | 65.1 | -1.0 | -1.1 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 138-202 | 40.6 | 4.4 | 0.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 101-130 | 43.7 | 6.6 | 5.5 |  |
| money_level+money_moving | close | pin $2k+ | 303-291 | 51.0 | -2.3 | -7.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 297-295 | 50.2 | -3.0 | -7.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 434-550 | 44.1 | -1.8 | -9.5 |  |
| consensus_gap+pin_value | close | pin $2k+ | 65-53 | 55.1 | 7.4 | 12.1 |  |
| follow_move+money_level | close | pin $2k+ | 240-163 | 59.6 | -0.3 | -3.4 |  |
| follow_move+money_moving | close | pin $2k+ | 198-247 | 44.5 | -0.9 | -8.6 |  |
| follow_move+sharp_gap | close | pin $2k+ | 191-248 | 43.5 | -1.6 | -9.8 |  |
| money_level+pin_move | close | pin $2k+ | 185-145 | 56.1 | -0.6 | -3.0 |  |
| money_moving+pin_move | close | pin $2k+ | 187-223 | 45.6 | -0.0 | -5.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 183-226 | 44.7 | -0.8 | -7.0 |  |
| money_delta+money_level | close | pin $2k+ | 38-43 | 46.9 | 1.1 | -5.7 |  |
| money_delta+money_moving | close | pin $2k+ | 110-183 | 37.5 | -0.3 | -9.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 110-181 | 37.8 | 0.0 | -9.0 |  |
| consensus_gap+money_moving | close | pin $2k+ | 72-80 | 47.4 | -5.1 | -7.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 70-81 | 46.4 | -5.7 | -8.3 |  |
| money_level+pin_value | close | pin $2k+ | 82-88 | 48.2 | -2.4 | -10.4 |  |
| money_moving+pin_value | close | pin $2k+ | 88-107 | 45.1 | -2.2 | -7.2 |  |
| pin_value+sharp_gap | close | pin $2k+ | 88-110 | 44.4 | -3.1 | -8.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -4.9 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 24-19 | 55.8 | 10.8 | 7.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 83-152 | 35.3 | 1.3 | -12.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 83-155 | 34.9 | 0.7 | -14.0 |  |
| follow_move+money_delta | close | pin $2k+ | 65-100 | 39.4 | 0.3 | -10.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 79-135 | 36.9 | 1.7 | -9.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 37-74 | 33.3 | -2.0 | -16.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 79-134 | 37.1 | 2.0 | -9.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 79-135 | 36.9 | 1.7 | -9.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 26-29 | 47.3 | 2.7 | -7.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 65-36 | 64.4 | 3.1 | 4.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 63-45 | 58.3 | 2.9 | 5.1 |  |
| follow_move+pin_value | close | pin $2k+ | 55-46 | 54.5 | 5.3 | 12.7 |  |
| pin_move+pin_value | close | pin $2k+ | 87-89 | 49.4 | 0.1 | -6.9 |  |
| follow_move+pin_rlm | close | pin $2k+ | 69-102 | 40.4 | 6.2 | 0.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 69-102 | 40.4 | 6.2 | 0.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-18 | 45.5 | -0.7 | 17.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 65-113 | 36.5 | 3.5 | -6.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 64-113 | 36.2 | 2.9 | -7.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-70 | 36.4 | 1.5 | -10.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 49-96 | 33.8 | 2.8 | -7.9 |  |
| money_delta+pin_move | close | pin $2k+ | 59-95 | 38.3 | -2.4 | -11.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 37-87 | 29.8 | -3.8 | -22.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 75-106 | 41.4 | 5.5 | 0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 67-88 | 43.2 | 6.6 | 3.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 47-82 | 36.4 | 5.2 | -0.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-25 | 37.5 | 0.0 | -9.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-12 | 40.0 | 1.8 | -14.2 |  |
| money_delta+pin_value | close | pin $2k+ | 32-44 | 42.1 | -2.7 | -4.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.5 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-11 | 52.2 | 7.7 | 1.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 17-20 | 45.9 | 3.5 | -11.4 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 22-14 | 61.1 | 11.6 | 15.8 |  |
| consensus_gap+money_level | close | pin limit <$1k | 26-28 | 48.1 | -2.0 | -9.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 26-28 | 48.1 | -1.1 | -8.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 39-35 | 52.7 | 2.9 | -0.4 |  |
| follow_move+money_level | close | pin limit <$1k | 100-93 | 51.8 | 1.3 | -2.3 |  |
| follow_move+money_moving | close | pin limit <$1k | 114-101 | 53.0 | 3.1 | 4.8 |  |
| follow_move+pin_value | close | pin limit <$1k | 72-48 | 60.0 | 9.7 | 13.9 |  |
| money_level+money_moving | close | pin limit <$1k | 98-94 | 51.0 | 0.8 | -3.0 |  |
| money_level+pin_value | close | pin limit <$1k | 96-80 | 54.5 | 4.3 | 3.0 |  |
| money_moving+pin_value | close | pin limit <$1k | 85-62 | 57.8 | 7.8 | 9.8 |  |
| follow_move+pin_move | close | pin limit <$1k | 112-106 | 51.4 | 1.4 | 1.5 |  |
| money_level+pin_move | close | pin limit <$1k | 88-82 | 51.8 | 1.4 | -1.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 201-181 | 52.6 | 2.7 | 2.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 84-63 | 57.1 | 7.0 | 8.4 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 82-71 | 53.6 | 4.0 | 7.8 |  |
| money_moving+pin_move | close | pin limit <$1k | 99-84 | 54.1 | 4.2 | 7.3 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.6 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 23-21 | 52.3 | 2.7 | -0.9 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.7 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-4 | 63.6 | 15.8 | 22.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 26-29 | 47.3 | -1.9 | -10.0 |  |
| follow_move+money_delta | close | pin limit <$1k | 40-35 | 53.3 | 3.5 | 2.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 41-31 | 56.9 | 7.4 | 19.3 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 68-55 | 55.3 | 5.6 | 12.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 119-103 | 53.6 | 3.5 | 5.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 67-54 | 55.4 | 5.5 | 6.4 |  |
| money_delta+pin_move | close | pin limit <$1k | 35-28 | 55.6 | 5.7 | 6.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 25-21 | 54.3 | 4.5 | 4.7 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 28-15 | 65.1 | 15.8 | 25.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 34-30 | 53.1 | 3.3 | 2.3 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 66-54 | 55.0 | 5.1 | 5.7 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 52-39 | 57.1 | 7.6 | 17.7 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 54-37 | 59.3 | 10.0 | 22.0 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 65-52 | 55.6 | 5.9 | 12.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 53-40 | 57.0 | 7.4 | 17.2 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 46-35 | 56.8 | 7.5 | 18.1 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 42-34 | 55.3 | 5.7 | 15.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 96-83 | 53.6 | 3.7 | 6.5 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 27-16 | 62.8 | 14.0 | 37.5 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 41-31 | 56.9 | 7.4 | 19.3 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 53-40 | 57.0 | 7.4 | 17.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 48-34 | 58.5 | 9.3 | 21.3 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 55-40 | 57.9 | 8.5 | 18.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 68-55 | 55.3 | 5.6 | 12.0 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-13 | 70.5 | 20.5 | 34.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-11 | 72.5 | 22.6 | 38.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 23-12 | 65.7 | 15.9 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 86-66 | 56.6 | 6.6 | 7.5 |  |
| money_level+sharp_gap | close | pin limit <$1k | 98-91 | 51.9 | 1.4 | -1.9 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 20-12 | 62.5 | 12.7 | 19.3 |  |
| money_delta+money_level | close | pin limit <$1k | 10-19 | 34.5 | -16.2 | -33.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 10-12 | 45.5 | -5.3 | -13.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 15-18 | 45.5 | -5.1 | -13.1 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.1 | 8.8 | 0.33 |
| rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.7 | -45.8 | 1.11 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.5 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.7 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.3 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -20.1 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.1 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.1 | 1.6 | 1.51 |
| money_delta | early | first seen late | 2-1 | 66.7 | 32.2 | 173.3 | -0.53 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.9 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.7 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.9 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 908-820 | 52.5 | 2.6 | -0.7 | 0.05 |
| follow_move | early | first seen late | 38-32 | 54.3 | 4.0 | -6.5 | 0.45 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.5 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 25-30 | 45.5 | 8.8 | 51.4 | 0.23 |
| rlm_ratio | early | first seen late | 2-5 | 28.6 | -8.5 | -44.7 | 1.51 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.9 | 29.9 | 0.29 |
| money_level | early | <1k bets | 185-116 | 61.5 | 2.6 | -2.8 | -0.1 |
| money_level | early | first seen late | 15-8 | 65.2 | 11.4 | 21.8 | 0.17 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -6.1 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.1 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 148-124 | 54.4 | 4.5 | 7.0 | 0.09 |
| sharp_gap | early | first seen late | 10-13 | 43.5 | 3.2 | 0.8 | 0.14 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -16.9 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.7 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 107-91 | 54.0 | 4.9 | 12.7 | 0.34 |
| money_moving | early | first seen late | 15-5 | 75.0 | 27.4 | 51.0 | -0.07 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 5-8 | 38.5 | -11.1 | -27.9 | 0.08 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.4 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.1 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 447-422 | 51.4 | -1.3 | -7.8 | 0.5 |
| consensus_gap | early | first seen late | 24-26 | 48.0 | -6.6 | -21.4 | 0.02 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.2 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 6.0 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 13.0 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.5 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.6 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 41.0 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.6 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.8 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 30.0 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.3 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.3 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.2 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.1 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.1 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.2 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.3 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.2 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.3 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.7 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.7 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.7 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 82-34 | 70.7 | 11.0 | 9.6 | 0.21 |
| follow_move+sharp_gap | early | <1k bets | 72-53 | 57.6 | 8.8 | 23.0 | 0.32 |
| money_level+sharp_gap | early | <1k bets | 106-63 | 62.7 | 6.0 | 0.9 | -0.02 |
| follow_move+money_moving | early | <1k bets | 48-39 | 55.2 | 7.2 | 32.4 | 0.6 |
| money_level+money_moving | early | <1k bets | 63-37 | 63.0 | 7.4 | 7.6 | 0.34 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -5.0 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.1 | 8.8 | 0.33 |
| follow_move+rlm_ratio | early | <1k bets | 25-30 | 45.5 | 8.8 | 51.4 | 0.23 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.6 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-28 | 45.1 | 8.2 | 46.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 25-30 | 45.5 | 8.8 | 51.4 | 0.23 |
| consensus_gap+follow_move | early | <1k bets | 75-51 | 59.5 | 4.0 | 8.3 | 0.96 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.5 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 15-12 | 55.6 | 21.2 | 120.2 | 1.27 |
| money_moving+sharp_gap | early | <1k bets | 67-53 | 55.8 | 8.8 | 28.9 | 0.44 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.2 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.5 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-9 | 40.0 | -1.3 | 9.1 | 1.16 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.5 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.8 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.1 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 8.8 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 3.9 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.5 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.6 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.5 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.6 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.6 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.6 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.2 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.6 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.6 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -38.9 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.4 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.2 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 36.1 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -27.7 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -27.7 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.0 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.7 | -45.8 | 1.11 |
| money_level+money_moving | early | first seen late | 11-3 | 78.6 | 27.2 | 55.5 | 0.04 |
| money_level+sharp_gap | early | first seen late | 8-6 | 57.1 | 12.0 | 33.2 | 0.28 |
| money_moving+sharp_gap | early | first seen late | 8-5 | 61.5 | 22.0 | 49.2 | 0.01 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.3 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 2-2 | 50.0 | 0.4 | -7.1 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 5-7 | 41.7 | -2.3 | -28.1 | 0.97 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.1 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.2 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 0-1 | 0.0 | -50.2 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.4 | -7.1 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-3 | 0.0 | -35.2 | -100.0 | 2.3 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-1 | 66.7 | 17.3 | 2.7 | -0.5 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.7 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 2-2 | 50.0 | 11.6 | -7.1 | 0.27 |
| follow_move+money_level | early | first seen late | 9-5 | 64.3 | 8.3 | -2.7 | 0.84 |
| money_delta+money_moving | early | first seen late | 2-1 | 66.7 | 32.2 | 173.3 | -0.53 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 2-1 | 66.7 | 32.2 | 173.3 | -0.53 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| consensus_gap+follow_move | early | first seen late | 6-5 | 54.5 | -3.4 | -11.5 | 1.12 |
| consensus_gap+money_level | early | first seen late | 4-1 | 80.0 | 17.0 | 25.1 | -0.2 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.9 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 3-5 | 37.5 | -11.5 | -30.6 | 0.5 |
| follow_move+money_moving | early | first seen late | 6-3 | 66.7 | 14.6 | -3.7 | 1.02 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.9 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 2-1 | 66.7 | 17.2 | 23.9 | 0.0 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.0 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.0 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | first seen late | 2-5 | 28.6 | -8.5 | -44.7 | 1.51 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.8 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 2-5 | 28.6 | -8.5 | -44.7 | 1.51 |
| follow_move+money_delta | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.2 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 1-3 | 25.0 | -7.8 | -50.0 | 2.62 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 1-0 | 100.0 | 27.7 | 88.5 | 1.9 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-2 | 0.0 | -27.7 | -100.0 | 3.45 |
| money_moving+rlm_quiet | early | first seen late | 0-1 | 0.0 | -27.7 | -100.0 | 7.8 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.5 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -18.1 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.5 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.8 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.2 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.8 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -28.1 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.3 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.5 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 18.5 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 16.6 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.1 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.6 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -72.3 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.8 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.1 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.3 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.7 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.4 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.6 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.5 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.5 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.8 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 34.8 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.2 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.7 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.7 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.7 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.4 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.5 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.8 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.2 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.1 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.2 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.7 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.7 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.7 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.7 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.7 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
