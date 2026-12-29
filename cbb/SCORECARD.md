# CBB scorecard

Generated 2026-12-29 18:19 UTC. 2025 graded games (5 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1326 on or after it (forward).**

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
sample ran **48.1% favourites** (n=2022) and **49.9% overs** (n=2025) and **72.8% moneyline favourites** (n=1797).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1326 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-77 | 40.3 | 37.4 | 2.9 | +9.83 | 7.6 | 0.33 | 39.5 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.4 | -12.0 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.3 | 2.9 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1079-984 | 52.3 | 49.7 | 2.6 | -29.8 | -1.4 | 0.04 | 37.9 | no edge shown yet |
| rlm_ratio | both | 27-32 | 45.8 | 36.7 | 9.1 | +28.26 | 47.9 | 0.21 | 45.8 | no edge shown yet |
| money_level | both | 198-120 | 62.3 | 58.7 | 3.6 | -2.22 | -0.7 | -0.09 | 38.1 | no edge shown yet |
| sharp_gap | both | 155-133 | 53.8 | 49.7 | 4.2 | +16.47 | 5.7 | 0.09 | 39.9 | no edge shown yet |
| money_moving | both | 113-97 | 53.8 | 49.4 | 4.4 | +23.45 | 11.2 | 0.32 | 43.8 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.1 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 522-488 | 51.7 | 52.8 | -1.1 | -68.27 | -6.8 | 0.49 | 47.5 | DROP: below break-even |
| follow_move+money_level | both | 91-35 | 72.2 | 59.1 | 13.1 | +17.49 | 13.9 | 0.22 | 42.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 78-56 | 58.2 | 48.5 | 9.7 | +31.31 | 23.4 | 0.31 | 42.5 | no edge shown yet |
| money_level+sharp_gap | both | 112-66 | 62.9 | 56.4 | 6.5 | +4.13 | 2.3 | -0.01 | 38.2 | no edge shown yet |
| follow_move+money_moving | both | 52-40 | 56.5 | 48.1 | 8.4 | +30.46 | 33.1 | 0.57 | 45.7 | no edge shown yet |
| money_level+money_moving | both | 69-40 | 63.3 | 55.6 | 7.7 | +9.0 | 8.3 | 0.31 | 45.0 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 64.1 | -2.4 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 52-77 | 40.3 | 37.4 | 2.9 | +9.83 | 7.6 | 0.33 | 39.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 27-32 | 45.8 | 36.7 | 9.1 | +28.26 | 47.9 | 0.21 | 45.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-23 | 45.2 | 35.0 | 10.2 | +24.87 | 59.2 | -0.04 | 40.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-30 | 44.4 | 37.1 | 7.3 | +22.64 | 41.9 | 0.2 | 40.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 27-32 | 45.8 | 36.7 | 9.1 | +28.26 | 47.9 | 0.21 | 45.8 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 83-52 | 61.5 | 55.8 | 5.7 | +13.95 | 10.3 | 0.9 | 54.8 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 38.8 | 6.2 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-13 | 55.2 | 34.6 | 20.6 | +32.53 | 112.2 | 1.1 | 58.6 | keep collecting (29/30) |
| money_moving+sharp_gap | both | 70-56 | 55.6 | 47.2 | 8.4 | +34.49 | 27.4 | 0.43 | 48.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.4 | 6.8 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 57.1 | -2.1 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-9 | 43.8 | 40.4 | 3.4 | +2.43 | 15.2 | 0.95 | 62.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.6 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 39.1 | 10.9 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 38.7 | -13.7 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.3 | 2.9 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 35.9 | 1.6 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 35.5 | 0.2 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.1 | 7.8 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.6 | 3.4 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.8 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.1 | -15.8 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.6 | 1.8 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.6 | 7.4 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 35.0 | 65.0 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.8 | 50.2 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 38.8 | -38.8 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 38.8 | -38.8 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 45.8 | -35.8 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.2 | 8.6 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 38.8 | 36.2 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 36.5 | -36.5 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 27.6 | -27.6 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.9 | -19.9 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 27.6 | -27.6 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-56 | 31.7 | 30.3 | 1.4 | +6.79 | 8.3 | 0.29 | 35.4 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-20 | 54.5 | 49.9 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.6 | -18.1 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.0 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 27.6 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 394-336 | 54.0 | 49.0 | 5.0 | -14.4 | -2.0 | -0.05 | 40.0 | no edge shown yet |
| follow_move | spread | 300-289 | 50.9 | 50.3 | 0.6 | -8.43 | -1.4 | -0.04 | 28.9 | no edge shown yet |
| follow_move | total | 385-359 | 51.7 | 50.0 | 1.8 | -6.97 | -0.9 | 0.21 | 43.0 | no edge shown yet |
| rlm_ratio | moneyline | 15-24 | 38.5 | 29.9 | 8.6 | +25.22 | 64.7 | -0.09 | 38.5 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 12-6 | 66.7 | 49.8 | 16.8 | +5.04 | 28.0 | 0.61 | 61.1 | keep collecting (18/30) |
| money_level | moneyline | 118-51 | 69.8 | 66.3 | 3.5 | -5.78 | -3.4 | -0.11 | 39.1 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.0 | -9.0 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 74-60 | 55.2 | 50.1 | 5.1 | +7.03 | 5.2 | -0.1 | 38.1 | no edge shown yet |
| sharp_gap | moneyline | 85-67 | 55.9 | 49.4 | 6.5 | +18.67 | 12.3 | -0.16 | 38.8 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 67-54 | 55.4 | 50.0 | 5.4 | +7.12 | 5.9 | 0.31 | 40.5 | no edge shown yet |
| money_moving | moneyline | 58-46 | 55.8 | 48.7 | 7.1 | +24.3 | 23.4 | 0.34 | 46.2 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.3 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 51-43 | 54.3 | 50.0 | 4.3 | +3.49 | 3.7 | 0.24 | 41.5 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.1 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.1 | 4.7 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.8 | -49.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 241-230 | 51.2 | 56.3 | -5.2 | -58.74 | -12.5 | 0.55 | 50.1 | DROP: below break-even |
| consensus_gap | spread | 124-103 | 54.6 | 49.4 | 5.3 | +4.03 | 1.8 | 0.28 | 39.6 | no edge shown yet |
| consensus_gap | total | 157-155 | 50.3 | 50.0 | 0.3 | -13.56 | -4.3 | 0.56 | 49.4 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 68.4 | 1.3 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-56 | 31.7 | 30.3 | 1.4 | +6.79 | 8.3 | 0.29 | 35.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-24 | 38.5 | 29.9 | 8.6 | +25.22 | 64.7 | -0.09 | 38.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 43-28 | 60.6 | 47.2 | 13.4 | +27.26 | 38.4 | 0.02 | 35.2 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+rlm_ratio | moneyline | 11-19 | 36.7 | 29.0 | 7.6 | +21.56 | 71.9 | -0.15 | 36.7 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 12-21 | 36.4 | 28.9 | 7.5 | +20.6 | 62.4 | -0.07 | 36.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-24 | 38.5 | 29.9 | 8.6 | +25.22 | 64.7 | -0.09 | 38.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 50-25 | 66.7 | 60.5 | 6.2 | +11.33 | 15.1 | 0.84 | 52.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.8 | 12.7 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.4 | 5.5 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 38-15 | 71.7 | 61.4 | 10.3 | +5.9 | 11.1 | 0.5 | 45.3 | no edge shown yet |
| money_level+sharp_gap | moneyline | 67-28 | 70.5 | 62.1 | 8.5 | +1.35 | 1.4 | -0.18 | 36.8 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 37-29 | 56.1 | 44.6 | 11.5 | +31.48 | 47.7 | 0.44 | 50.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 54-13 | 80.6 | 67.1 | 13.5 | +5.78 | 8.6 | 0.11 | 35.8 | no edge shown yet |
| follow_move+money_moving | moneyline | 29-21 | 58.0 | 46.4 | 11.6 | +28.37 | 56.7 | 0.46 | 40.0 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 32.7 | 5.7 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-10 | 54.5 | 29.6 | 25.0 | +31.89 | 145.0 | 0.95 | 54.5 | keep collecting (22/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 38.8 | -38.8 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.5 | -57.5 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-5 | 44.4 | 32.5 | 11.9 | +3.66 | 40.7 | 0.13 | 44.4 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 38.8 | -38.8 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.4 | -40.4 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 27.6 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 27.6 | -5.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 27.6 | -27.6 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 27.6 | 12.4 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 27.6 | 12.4 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 27.6 | 12.4 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 38.8 | 36.2 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.5 | -24.1 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 36.5 | -36.5 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 27.6 | -27.6 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.5 | -25.9 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 72.4 | -5.8 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 27.6 | 72.4 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.6 | -27.6 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 27.6 | -27.6 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 27.6 | -27.6 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 72.4 | -72.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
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
| money_level+sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.1 | +9.09 | 12.8 | 0.11 | 40.8 | no edge shown yet |
| follow_move+money_moving | total | 21-16 | 56.8 | 50.0 | 6.8 | +3.22 | 8.7 | 0.62 | 54.1 | no edge shown yet |
| money_level+money_moving | total | 30-20 | 60.0 | 50.1 | 9.9 | +7.19 | 14.4 | 0.02 | 44.0 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-20 | 54.5 | 49.9 | 4.7 | +2.12 | 4.8 | 0.41 | 47.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 12-6 | 66.7 | 49.8 | 16.8 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.8 | 16.8 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.8 | 10.2 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 12-6 | 66.7 | 49.8 | 16.8 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.8 | 8.5 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.8 | 16.8 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 32-20 | 61.5 | 50.0 | 11.5 | +9.1 | 17.5 | 0.31 | 44.2 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 29-20 | 59.2 | 50.0 | 9.2 | +6.17 | 12.6 | 1.08 | 63.3 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.1 | -11.2 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.0 | -14.8 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.8 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.8 | 0.2 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.8 | 0.2 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.8 | -16.5 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.0 | 14.2 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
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
| rlm_quiet | both | 513-735 | 41.1 | 40.9 | 0.2 | -80.17 | -6.4 |  |  | no edge shown yet |
| pin_move | both | 1026-992 | 50.8 | 49.3 | 1.5 | +8.87 | 0.4 |  |  | no edge shown yet |
| money_delta | both | 558-698 | 44.4 | 43.4 | 1.0 | -52.47 | -4.2 |  |  | no edge shown yet |
| pin_rlm | both | 256-339 | 43.0 | 40.5 | 2.6 | -1.44 | -0.2 |  |  | no edge shown yet |
| follow_move | both | 1598-1560 | 50.6 | 49.7 | 0.9 | -130.18 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 356-490 | 42.1 | 41.4 | 0.7 | -45.5 | -5.4 |  |  | no edge shown yet |
| money_level | both | 2096-1593 | 56.8 | 55.9 | 0.9 | -167.5 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | both | 1675-1842 | 47.6 | 48.1 | -0.5 | -263.29 | -7.5 |  |  | DROP: below break-even |
| money_moving | both | 1680-1840 | 47.7 | 48.3 | -0.6 | -265.16 | -7.5 |  |  | DROP: below break-even |
| pin_value | both | 710-648 | 52.3 | 49.2 | 3.1 | +24.04 | 1.8 |  |  | no edge shown yet |
| book_lag | both | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | both | 598-499 | 54.5 | 54.0 | 0.5 | -62.33 | -5.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 751-725 | 50.9 | 49.2 | 1.7 | +14.59 | 1.0 |  |  | no edge shown yet |
| money_delta+money_moving | both | 417-575 | 42.0 | 42.3 | -0.3 | -61.45 | -6.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 414-569 | 42.1 | 42.2 | -0.1 | -58.01 | -5.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1624-1792 | 47.5 | 48.1 | -0.6 | -250.46 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 419-242 | 63.4 | 61.6 | 1.7 | -12.49 | -1.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 513-735 | 41.1 | 40.9 | 0.2 | -80.17 | -6.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 265-304 | 46.6 | 42.2 | 4.4 | +38.98 | 6.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 197-141 | 58.3 | 55.5 | 2.8 | -4.04 | -1.2 |  |  | no edge shown yet |
| follow_move+money_level | both | 861-626 | 57.9 | 56.4 | 1.5 | -48.72 | -3.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 1068-931 | 53.4 | 53.4 | 0.0 | -126.72 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1063-929 | 53.4 | 53.3 | 0.1 | -127.06 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 249-239 | 51.0 | 52.2 | -1.1 | -29.84 | -6.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 150-113 | 57.0 | 53.7 | 3.3 | +14.29 | 5.4 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 183-163 | 52.9 | 48.5 | 4.4 | +21.08 | 6.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 246-239 | 50.7 | 51.6 | -0.9 | -29.38 | -6.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 808-871 | 48.1 | 48.0 | 0.2 | -90.15 | -5.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 260-200 | 56.5 | 49.9 | 6.6 | +42.21 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 810-881 | 47.9 | 47.8 | 0.1 | -96.68 | -5.7 |  |  | DROP: below break-even |
| money_level+pin_move | both | 515-442 | 53.8 | 53.6 | 0.2 | -27.75 | -2.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 360-326 | 52.5 | 50.3 | 2.2 | -11.75 | -1.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 535-564 | 48.7 | 47.7 | 1.0 | +0.39 | 0.0 |  |  | no edge shown yet |
| money_moving+pin_value | both | 322-308 | 51.1 | 48.6 | 2.5 | +6.55 | 1.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 334-290 | 53.5 | 49.9 | 3.6 | +8.23 | 1.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 529-573 | 48.0 | 47.5 | 0.5 | -10.81 | -1.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 324-316 | 50.6 | 48.7 | 1.9 | +0.25 | 0.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 270-360 | 42.9 | 43.2 | -0.4 | -51.59 | -8.2 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 187-215 | 46.5 | 44.5 | 2.0 | -0.25 | -0.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 163-238 | 40.6 | 40.1 | 0.6 | -28.93 | -7.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 356-490 | 42.1 | 41.4 | 0.7 | -45.5 | -5.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 284-400 | 41.5 | 40.4 | 1.1 | -24.42 | -3.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 349-476 | 42.3 | 41.5 | 0.8 | -39.11 | -4.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 231-350 | 39.8 | 39.2 | 0.6 | -23.51 | -4.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 284-408 | 41.0 | 40.3 | 0.7 | -31.77 | -4.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 356-490 | 42.1 | 41.4 | 0.7 | -45.5 | -5.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 128-152 | 45.7 | 47.1 | -1.4 | -29.44 | -10.5 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 34-57 | 37.4 | 39.3 | -1.9 | -23.83 | -26.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 32-31 | 50.8 | 39.7 | 11.1 | +1.02 | 1.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 174-265 | 39.6 | 41.2 | -1.5 | -46.07 | -10.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 25-32 | 43.9 | 40.6 | 3.3 | -6.26 | -11.0 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 61-57 | 51.7 | 46.6 | 5.1 | -0.12 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 252-327 | 43.5 | 40.5 | 3.0 | +6.44 | 1.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 256-339 | 43.0 | 40.5 | 2.6 | -1.44 | -0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 96-108 | 47.1 | 46.6 | 0.5 | -17.91 | -8.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 60-57 | 51.3 | 40.3 | 11.0 | +24.1 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 212-249 | 46.0 | 41.1 | 4.9 | +34.74 | 7.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 125-189 | 39.8 | 40.1 | -0.3 | -26.61 | -8.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 245-267 | 47.9 | 42.5 | 5.4 | +50.43 | 9.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 214-230 | 48.2 | 42.9 | 5.3 | +45.46 | 10.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 142-183 | 43.7 | 38.7 | 5.0 | +34.82 | 10.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 212-249 | 46.0 | 41.1 | 4.9 | +34.74 | 7.5 |  |  | no edge shown yet |
| money_delta+pin_value | both | 117-97 | 54.7 | 47.2 | 7.5 | +29.91 | 14.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 77-70 | 52.4 | 48.6 | 3.8 | +10.48 | 7.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 60-46 | 56.6 | 48.2 | 8.4 | +9.08 | 8.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 66-60 | 52.4 | 46.4 | 6.0 | +1.24 | 1.0 |  |  | no edge shown yet |
| book_lag+money_delta | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | both | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 149-378 | 28.3 | 28.1 | 0.1 | -59.96 | -11.4 |  |  | no edge shown yet |
| rlm_quiet | spread | 121-120 | 50.2 | 51.1 | -0.8 | -7.55 | -3.1 |  |  | no edge shown yet |
| rlm_quiet | total | 243-237 | 50.6 | 49.9 | 0.8 | -12.66 | -2.6 |  |  | no edge shown yet |
| pin_move | moneyline | 242-260 | 48.2 | 46.9 | 1.3 | +27.4 | 5.5 |  |  | no edge shown yet |
| pin_move | spread | 380-363 | 51.1 | 50.3 | 0.8 | -16.73 | -2.3 |  |  | no edge shown yet |
| pin_move | total | 404-369 | 52.3 | 50.0 | 2.3 | -1.8 | -0.2 |  |  | no edge shown yet |
| money_delta | moneyline | 125-285 | 30.5 | 29.4 | 1.1 | -34.72 | -8.5 |  |  | no edge shown yet |
| money_delta | spread | 186-191 | 49.3 | 50.6 | -1.3 | -22.26 | -5.9 |  |  | no edge shown yet |
| money_delta | total | 247-222 | 52.7 | 49.9 | 2.8 | +4.51 | 1.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 74-198 | 27.2 | 29.0 | -1.8 | -27.19 | -10.0 |  |  | DROP: below break-even |
| pin_rlm | spread | 51-38 | 57.3 | 50.6 | 6.7 | +8.23 | 9.2 |  |  | no edge shown yet |
| pin_rlm | total | 131-103 | 56.0 | 49.9 | 6.1 | +17.53 | 7.5 |  |  | no edge shown yet |
| follow_move | moneyline | 550-559 | 49.6 | 48.8 | 0.7 | -87.68 | -7.9 |  |  | DROP: below break-even |
| follow_move | spread | 471-451 | 51.1 | 50.3 | 0.8 | -18.29 | -2.0 |  |  | no edge shown yet |
| follow_move | total | 577-550 | 51.2 | 50.0 | 1.2 | -24.21 | -2.1 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 96-247 | 28.0 | 28.7 | -0.7 | -41.0 | -12.0 |  |  | DROP: below break-even |
| rlm_ratio | spread | 62-64 | 49.2 | 50.6 | -1.4 | -7.45 | -5.9 |  |  | no edge shown yet |
| rlm_ratio | total | 198-179 | 52.5 | 49.9 | 2.6 | +2.95 | 0.8 |  |  | no edge shown yet |
| money_level | moneyline | 839-356 | 70.2 | 68.5 | 1.7 | -61.27 | -5.1 |  |  | DROP: below break-even |
| money_level | spread | 614-568 | 51.9 | 49.5 | 2.4 | -14.74 | -1.2 |  |  | no edge shown yet |
| money_level | total | 643-669 | 49.0 | 50.1 | -1.1 | -91.49 | -7.0 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 479-627 | 43.3 | 44.2 | -0.9 | -133.57 | -12.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 575-585 | 49.6 | 49.8 | -0.2 | -65.66 | -5.7 |  |  | DROP: below break-even |
| sharp_gap | total | 621-630 | 49.6 | 50.0 | -0.3 | -64.06 | -5.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 483-619 | 43.8 | 44.8 | -1.0 | -130.41 | -11.8 |  |  | DROP: below break-even |
| money_moving | spread | 580-580 | 50.0 | 49.8 | 0.2 | -56.02 | -4.8 |  |  | DROP: below break-even |
| money_moving | total | 617-641 | 49.0 | 50.0 | -0.9 | -78.73 | -6.3 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-64 | 29.7 | 37.9 | -8.2 | +4.28 | 4.7 |  |  | no edge shown yet |
| pin_value | spread | 314-277 | 53.1 | 50.0 | 3.1 | -4.2 | -0.7 |  |  | no edge shown yet |
| pin_value | total | 369-307 | 54.6 | 50.0 | 4.5 | +23.96 | 3.5 |  |  | no edge shown yet |
| book_lag | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 324-267 | 54.8 | 57.5 | -2.7 | -71.34 | -12.1 |  |  | no edge shown yet |
| consensus_gap | spread | 110-102 | 51.9 | 49.7 | 2.2 | -7.21 | -3.4 |  |  | no edge shown yet |
| consensus_gap | total | 164-130 | 55.8 | 50.1 | 5.7 | +16.22 | 5.5 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 274-109 | 71.5 | 70.2 | 1.3 | -6.2 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 195-207 | 48.5 | 46.6 | 1.9 | +24.88 | 6.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 149-378 | 28.3 | 28.1 | 0.1 | -59.96 | -11.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 79-130 | 37.8 | 28.2 | 9.6 | +41.24 | 19.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 104-80 | 56.5 | 60.0 | -3.5 | -25.18 | -13.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 358-153 | 70.1 | 68.6 | 1.5 | -31.33 | -6.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 452-599 | 43.0 | 44.1 | -1.1 | -120.99 | -11.5 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 236-316 | 42.8 | 43.7 | -0.9 | -56.92 | -10.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 234-317 | 42.5 | 43.2 | -0.7 | -58.17 | -10.6 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 329-187 | 63.8 | 63.8 | -0.1 | -48.72 | -9.4 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 323-186 | 63.5 | 63.5 | 0.0 | -51.01 | -10.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 96-247 | 28.0 | 28.7 | -0.7 | -41.0 | -12.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 81-217 | 27.2 | 27.9 | -0.7 | -28.29 | -9.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 94-238 | 28.3 | 28.8 | -0.5 | -35.02 | -10.5 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 75-205 | 26.8 | 27.6 | -0.8 | -22.33 | -8.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 83-218 | 27.6 | 27.7 | -0.1 | -26.81 | -8.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 96-247 | 28.0 | 28.7 | -0.7 | -41.0 | -12.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 121-128 | 48.6 | 54.4 | -5.8 | -32.01 | -12.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-40 | 13.0 | 28.5 | -15.5 | -31.97 | -69.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 8-23 | 25.8 | 29.0 | -3.2 | -12.41 | -40.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 117-128 | 47.8 | 53.4 | -5.6 | -32.42 | -13.2 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 8-20 | 28.6 | 30.8 | -2.2 | -9.42 | -33.6 |  |  | keep collecting (28/30) |
| money_level+pin_rlm | moneyline | 12-20 | 37.5 | 37.4 | 0.1 | -7.75 | -24.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 73-189 | 27.9 | 28.9 | -1.1 | -19.5 | -7.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 74-198 | 27.2 | 29.0 | -1.8 | -27.19 | -10.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-27 | 35.7 | 38.2 | -2.5 | +9.79 | 23.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 16-32 | 33.3 | 35.0 | -1.7 | -14.66 | -30.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 62-37 | 62.6 | 59.8 | 2.9 | +12.84 | 13.0 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 124-78 | 61.4 | 67.1 | -5.7 | -16.09 | -8.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | moneyline | 18-39 | 31.6 | 29.9 | 1.7 | +4.55 | 8.0 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 65-162 | 28.6 | 30.7 | -2.1 | -41.59 | -18.3 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 65-133 | 32.8 | 29.1 | 3.7 | +15.78 | 8.0 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 108-263 | 29.1 | 29.1 | -0.0 | -31.25 | -8.4 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 37-81 | 31.4 | 30.6 | 0.8 | -2.9 | -2.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 37-116 | 24.2 | 29.6 | -5.4 | -34.2 | -22.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 52-134 | 28.0 | 28.3 | -0.3 | -27.18 | -14.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 49-143 | 25.5 | 29.7 | -4.1 | -38.71 | -20.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 109-260 | 29.5 | 29.0 | 0.5 | -27.21 | -7.4 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 104-157 | 39.8 | 39.9 | -0.1 | +16.14 | 6.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 63-126 | 33.3 | 29.5 | 3.9 | +24.68 | 13.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 55-101 | 35.3 | 29.6 | 5.7 | +28.72 | 18.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 101-163 | 38.3 | 39.3 | -1.0 | +10.58 | 4.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 52-112 | 31.7 | 27.6 | 4.2 | +22.99 | 14.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 65-133 | 32.8 | 29.1 | 3.7 | +15.78 | 8.0 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-14 | 26.3 | 44.1 | -17.8 | +0.94 | 4.9 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 27.6 | -0.3 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 22-35 | 38.6 | 35.4 | 3.2 | -8.33 | -14.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 62.2 | -25.9 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-18 | 30.8 | 44.8 | -14.1 | -9.13 | -35.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | moneyline | 7-22 | 24.1 | 27.6 | -3.4 | +6.38 | 22.0 |  |  | keep collecting (29/30) |
| money_moving+pin_value | moneyline | 14-37 | 27.5 | 33.7 | -6.3 | +4.99 | 9.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-39 | 26.4 | 35.2 | -8.8 | +2.99 | 5.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-18 | 14.3 | 27.6 | -13.3 | -13.36 | -63.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 27.6 | -5.3 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 253-233 | 52.1 | 50.4 | 1.7 | -1.16 | -0.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 572-577 | 49.8 | 49.8 | -0.0 | -60.31 | -5.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 121-120 | 50.2 | 51.1 | -0.8 | -7.55 | -3.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 446-426 | 51.1 | 49.6 | 1.6 | -23.78 | -2.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 448-433 | 50.9 | 49.6 | 1.3 | -29.04 | -3.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 65-67 | 49.2 | 51.1 | -1.8 | -6.77 | -5.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 79-65 | 54.9 | 49.8 | 5.1 | +3.16 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | spread | 213-188 | 53.1 | 49.9 | 3.2 | +6.25 | 1.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 227-209 | 52.1 | 50.2 | 1.9 | -1.87 | -0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 224-213 | 51.3 | 50.2 | 1.1 | -8.65 | -2.0 |  |  | no edge shown yet |
| money_level+pin_move | spread | 186-164 | 53.1 | 49.9 | 3.2 | +4.1 | 1.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 198-180 | 52.4 | 50.2 | 2.2 | -0.9 | -0.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 196-181 | 52.0 | 50.2 | 1.8 | -3.72 | -1.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 59-61 | 49.2 | 50.3 | -1.1 | -7.95 | -6.6 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 120-130 | 48.0 | 50.5 | -2.5 | -21.68 | -8.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 116-128 | 47.5 | 50.5 | -3.0 | -23.27 | -9.5 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 50-47 | 51.5 | 49.2 | 2.3 | -3.9 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 49-51 | 49.0 | 49.6 | -0.6 | -8.59 | -8.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 50-52 | 49.0 | 49.5 | -0.5 | -8.76 | -8.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 147-127 | 53.6 | 49.5 | 4.1 | +0.05 | 0.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 142-134 | 51.4 | 49.9 | 1.6 | -10.86 | -3.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 143-135 | 51.4 | 49.8 | 1.6 | -11.03 | -4.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 77-74 | 51.0 | 50.9 | 0.1 | -3.32 | -2.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 62-64 | 49.2 | 50.6 | -1.4 | -7.45 | -5.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 25-31 | 44.6 | 50.9 | -6.2 | -8.31 | -14.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 62-64 | 49.2 | 50.6 | -1.4 | -7.45 | -5.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 62-64 | 49.2 | 50.6 | -1.4 | -7.45 | -5.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 95-64 | 59.7 | 50.3 | 9.5 | +19.44 | 12.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 142-122 | 53.8 | 50.3 | 3.5 | +2.18 | 0.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 37-34 | 52.1 | 50.1 | 2.0 | -1.89 | -2.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 28-17 | 62.2 | 50.0 | 12.3 | +7.29 | 16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-7 | 50.0 | 51.2 | -1.2 | -0.91 | -6.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | spread | 19-23 | 45.2 | 51.2 | -5.9 | -6.22 | -14.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 36-32 | 52.9 | 51.1 | 1.9 | +1.2 | 1.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 41-37 | 52.6 | 51.0 | 1.5 | +0.53 | 0.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 20-17 | 54.1 | 51.2 | 2.9 | +1.31 | 3.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 37-38 | 49.3 | 51.0 | -1.7 | -4.15 | -5.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-10 | 54.5 | 50.6 | 4.0 | +0.47 | 2.1 |  |  | keep collecting (22/30) |
| money_delta+pin_move | spread | 58-57 | 50.4 | 50.9 | -0.4 | -4.54 | -3.9 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 48-36 | 57.1 | 50.7 | 6.5 | +6.32 | 7.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 51-38 | 57.3 | 50.6 | 6.7 | +8.23 | 9.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 51-38 | 57.3 | 50.6 | 6.7 | +8.23 | 9.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 18-13 | 58.1 | 50.7 | 7.3 | +2.8 | 9.0 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 51-38 | 57.3 | 50.6 | 6.7 | +8.23 | 9.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.9 | 20.6 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 35-35 | 50.0 | 50.3 | -0.3 | -3.12 | -4.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 46-36 | 56.1 | 50.6 | 5.5 | +5.79 | 7.1 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 14-10 | 58.3 | 50.8 | 7.5 | +2.31 | 9.6 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | spread | 38-29 | 56.7 | 50.7 | 6.0 | +5.61 | 8.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 22-20 | 52.4 | 51.0 | 1.4 | -0.06 | -0.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 16-10 | 61.5 | 51.3 | 10.3 | +4.61 | 17.7 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_ratio | spread | 38-29 | 56.7 | 50.7 | 6.0 | +5.61 | 8.4 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 26-17 | 60.5 | 50.2 | 10.2 | +6.54 | 15.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.3 | -0.3 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| book_lag+money_delta | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 189-182 | 50.9 | 49.9 | 1.1 | -8.53 | -2.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 189-181 | 51.1 | 49.9 | 1.2 | -7.53 | -2.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 600-616 | 49.3 | 50.0 | -0.6 | -69.16 | -5.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 243-237 | 50.6 | 49.9 | 0.8 | -12.66 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 65-44 | 59.6 | 50.1 | 9.6 | +13.85 | 12.7 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 95-86 | 52.5 | 50.1 | 2.3 | -2.39 | -1.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 79-60 | 56.8 | 50.0 | 6.8 | +10.76 | 7.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 51-42 | 54.8 | 50.0 | 4.8 | +3.35 | 3.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 89-71 | 55.6 | 50.0 | 5.6 | +8.13 | 5.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 79-59 | 57.2 | 50.0 | 7.2 | +11.8 | 8.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 290-285 | 50.4 | 50.1 | 0.3 | -23.64 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 345-346 | 49.9 | 50.0 | -0.0 | -31.36 | -4.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 303-285 | 51.5 | 50.0 | 1.5 | -9.13 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_value | total | 160-122 | 56.7 | 50.0 | 6.7 | +21.84 | 7.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 352-351 | 50.1 | 50.0 | 0.1 | -29.87 | -4.2 |  |  | no edge shown yet |
| money_level+money_moving | total | 293-318 | 48.0 | 50.1 | -2.1 | -54.22 | -8.9 |  |  | DROP: below break-even |
| money_level+pin_move | total | 205-200 | 50.6 | 50.1 | 0.5 | -15.76 | -3.9 |  |  | no edge shown yet |
| money_level+pin_value | total | 205-185 | 52.6 | 50.1 | 2.4 | -2.73 | -0.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 292-310 | 48.5 | 50.1 | -1.6 | -47.01 | -7.8 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 233-227 | 50.7 | 50.0 | 0.7 | -14.85 | -3.2 |  |  | no edge shown yet |
| money_moving+pin_value | total | 166-137 | 54.8 | 50.0 | 4.8 | +12.42 | 4.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 184-150 | 55.1 | 50.0 | 5.1 | +15.18 | 4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 232-229 | 50.3 | 50.0 | 0.4 | -17.67 | -3.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 167-142 | 54.0 | 50.0 | 4.0 | +8.29 | 2.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 128-124 | 50.8 | 49.9 | 0.9 | -6.68 | -2.7 |  |  | no edge shown yet |
| money_delta+pin_move | total | 92-77 | 54.4 | 49.9 | 4.5 | +7.19 | 4.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 75-72 | 51.0 | 49.9 | 1.2 | -2.95 | -2.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 121-107 | 53.1 | 49.9 | 3.2 | +4.52 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 198-179 | 52.5 | 49.9 | 2.6 | +2.95 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 100-91 | 52.4 | 49.9 | 2.5 | +0.94 | 0.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 162-146 | 52.6 | 49.9 | 2.7 | +3.34 | 1.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 193-174 | 52.6 | 49.9 | 2.7 | +3.36 | 0.9 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 136-128 | 51.5 | 49.9 | 1.7 | -2.49 | -0.9 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 164-152 | 51.9 | 49.9 | 2.0 | -0.8 | -0.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 198-179 | 52.5 | 49.9 | 2.6 | +2.95 | 0.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 30-8 | 78.9 | 49.9 | 29.0 | +19.09 | 50.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 21-10 | 67.7 | 49.9 | 17.9 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_ratio | total | 19-6 | 76.0 | 49.9 | 26.1 | +11.12 | 44.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | total | 62-39 | 61.4 | 49.9 | 11.5 | +17.21 | 17.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 55-39 | 58.5 | 49.9 | 8.6 | +11.11 | 11.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 44-29 | 60.3 | 49.9 | 10.4 | +10.77 | 14.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 109-87 | 55.6 | 49.9 | 5.7 | +13.34 | 6.8 |  |  | no edge shown yet |
| money_delta+money_level | total | 47-56 | 45.6 | 49.9 | -4.3 | -13.16 | -12.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 66-53 | 55.5 | 49.9 | 5.6 | +7.65 | 6.4 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 23-20 | 53.5 | 49.9 | 3.6 | +1.1 | 2.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 45-41 | 52.3 | 49.9 | 2.4 | -0.14 | -0.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 128-100 | 56.1 | 49.9 | 6.3 | +17.71 | 7.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 131-103 | 56.0 | 49.9 | 6.1 | +17.53 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 113-93 | 54.9 | 49.9 | 5.0 | +10.94 | 5.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 109-87 | 55.6 | 49.9 | 5.7 | +13.34 | 6.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 131-103 | 56.0 | 49.9 | 6.1 | +17.53 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 74-61 | 54.8 | 49.9 | 5.0 | +7.22 | 5.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-6 | 64.7 | 49.9 | 14.8 | +3.94 | 23.2 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | total | 45-29 | 60.8 | 49.9 | 10.9 | +11.8 | 15.9 |  |  | no edge shown yet |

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
| money_delta | both | 14-16 | 46.7 | 39.5 | 7.1 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1439-1297 | 52.6 | 50.3 | 2.3 | -67.71 | -2.5 | 0.08 | 39.1 | no edge shown yet |
| rlm_ratio | both | 50-42 | 54.3 | 36.9 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 296-190 | 60.9 | 58.9 | 2.0 | -18.4 | -3.8 | -0.2 | 37.9 | no edge shown yet |
| sharp_gap | both | 242-208 | 53.8 | 49.0 | 4.7 | +15.73 | 3.5 | 0.12 | 41.8 | no edge shown yet |
| money_moving | both | 171-154 | 52.6 | 50.1 | 2.5 | +10.87 | 3.3 | 0.29 | 44.3 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.8 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.2 | -31.2 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 696-709 | 49.5 | 51.4 | -1.8 | -116.07 | -8.3 | 0.46 | 46.9 | DROP: below break-even |
| consensus_gap+follow_move | both | 102-79 | 56.4 | 54.5 | 1.9 | +3.71 | 2.0 | 0.86 | 55.2 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.9 | -5.2 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.6 | -3.6 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.1 | -6.5 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 101-67 | 60.1 | 56.8 | 3.3 | +0.69 | 0.4 | 0.18 | 47.6 | no edge shown yet |
| money_level+sharp_gap | both | 166-102 | 61.9 | 56.4 | 5.6 | +1.16 | 0.4 | -0.07 | 39.9 | no edge shown yet |
| money_moving+sharp_gap | both | 103-89 | 53.6 | 47.7 | 5.9 | +28.96 | 15.1 | 0.39 | 48.4 | no edge shown yet |
| follow_move+money_level | both | 146-60 | 70.9 | 59.7 | 11.2 | +19.19 | 9.3 | 0.1 | 43.2 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.5 | 7.5 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 86-62 | 58.1 | 49.7 | 8.4 | +35.56 | 24.0 | 0.63 | 50.7 | no edge shown yet |
| follow_move+sharp_gap | both | 127-78 | 62.0 | 48.6 | 13.3 | +49.46 | 24.1 | 0.37 | 45.9 | !! CHECK: follow_move+sharp_gap early both all sits +13.3 pts from its base (48.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.5 | -4.0 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.2 | 5.7 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.1 | 6.3 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 49.9 | 12.2 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 75-97 | 43.6 | 36.6 | 7.0 | +24.26 | 14.1 | 0.36 | 41.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 37.7 | 9.8 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-38 | 51.3 | 36.6 | 14.7 | +33.8 | 43.3 | 0.13 | 42.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 50-42 | 54.3 | 36.9 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-28 | 54.8 | 35.3 | 19.5 | +38.13 | 61.5 | 0.03 | 43.5 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 50-42 | 54.3 | 36.9 | 17.4 | +45.1 | 49.0 | 0.38 | 51.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 25-18 | 58.1 | 36.2 | 21.9 | +39.38 | 91.6 | 0.82 | 55.8 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.0 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.6 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.3 | 23.7 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.4 | 40.4 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.2 | -27.2 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.4 | -9.1 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.5 | 24.2 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.1 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-14 | 48.1 | 39.2 | 9.0 | +4.16 | 15.4 | 1.31 | 74.1 | keep collecting (27/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.0 | -11.5 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.2 | 6.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.4 | -27.8 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.3 | 5.7 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.5 | 9.9 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 50.1 | 49.9 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.4 | 11.2 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 53.0 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 44.8 | -19.8 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 51.9 | 48.1 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-73 | 34.2 | 29.3 | 5.0 | +14.19 | 12.8 | 0.28 | 38.7 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-23 | 59.6 | 50.1 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | no edge shown yet |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.4 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.2 | 1.4 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 51.9 | 48.1 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 50.1 | 7.1 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.3 | -26.3 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 545-440 | 55.3 | 50.8 | 4.6 | -35.52 | -3.6 | 0.02 | 41.6 | no edge shown yet |
| follow_move | spread | 392-393 | 49.9 | 50.2 | -0.3 | -26.92 | -3.4 | -0.06 | 29.9 | no edge shown yet |
| follow_move | total | 502-464 | 52.0 | 50.0 | 2.0 | -5.28 | -0.5 | 0.25 | 43.9 | no edge shown yet |
| rlm_ratio | moneyline | 26-31 | 45.6 | 28.8 | 16.8 | +34.03 | 59.7 | 0.15 | 45.6 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 23-9 | 71.9 | 50.1 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 182-76 | 70.5 | 67.0 | 3.6 | -7.77 | -3.0 | -0.28 | 39.5 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.2 | -5.8 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 104-101 | 50.7 | 49.9 | 0.8 | -6.83 | -3.3 | -0.2 | 35.1 | no edge shown yet |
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
| book_lag | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 312-357 | 46.6 | 53.2 | -6.5 | -104.14 | -15.6 | 0.43 | 47.8 | DROP: below break-even |
| consensus_gap | spread | 171-149 | 53.4 | 49.4 | 4.1 | -0.66 | -0.2 | 0.28 | 39.7 | no edge shown yet |
| consensus_gap | total | 213-203 | 51.2 | 50.0 | 1.2 | -11.26 | -2.7 | 0.65 | 51.0 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 58-42 | 58.0 | 58.2 | -0.2 | +1.01 | 1.0 | 0.69 | 52.0 | no edge shown yet |
| follow_move+money_level | moneyline | 94-22 | 81.0 | 67.3 | 13.7 | +9.91 | 8.5 | -0.12 | 38.8 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.9 | -4.0 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.3 | -4.0 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-73 | 34.2 | 29.3 | 5.0 | +14.19 | 12.8 | 0.28 | 38.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-31 | 45.6 | 28.8 | 16.8 | +34.03 | 59.7 | 0.15 | 45.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 68-42 | 61.8 | 47.5 | 14.3 | +31.5 | 28.6 | 0.08 | 40.0 | no edge shown yet |
| money_level+money_moving | moneyline | 56-23 | 70.9 | 64.7 | 6.2 | +3.77 | 4.8 | 0.17 | 46.8 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-24 | 42.9 | 28.3 | 14.6 | +27.5 | 65.5 | -0.12 | 40.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-29 | 39.6 | 28.2 | 11.4 | +23.54 | 49.0 | -0.14 | 39.6 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-31 | 45.6 | 28.8 | 16.8 | +34.03 | 59.7 | 0.15 | 45.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 50-32 | 61.0 | 49.4 | 11.5 | +32.52 | 39.7 | 0.43 | 43.9 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 30.8 | 8.7 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-12 | 57.1 | 28.8 | 28.3 | +37.11 | 132.5 | 0.69 | 50.0 | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 49-46 | 51.6 | 45.4 | 6.1 | +22.79 | 24.0 | 0.28 | 48.4 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.2 | -6.8 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 97-43 | 69.3 | 62.4 | 6.9 | -2.43 | -1.7 | -0.24 | 39.3 | no edge shown yet |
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
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.7 | -3.9 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-7 | 53.3 | 30.3 | 23.1 | +6.53 | 43.5 | 0.89 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 34.8 | -18.1 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.2 | 6.1 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.2 | -11.7 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.2 | 22.8 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.2 | 1.4 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.2 | 15.6 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.2 | 29.9 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.2 | 3.6 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.2 | 6.1 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.2 | -27.2 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.8 | -72.8 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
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
| consensus_gap+money_level | total | 9-12 | 42.9 | 49.9 | -7.1 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.1 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 41-37 | 52.6 | 50.0 | 2.6 | +0.25 | 0.3 | 0.03 | 44.9 | no edge shown yet |
| money_level+sharp_gap | total | 62-49 | 55.9 | 50.0 | 5.9 | +7.23 | 6.5 | 0.01 | 39.6 | no edge shown yet |
| money_moving+sharp_gap | total | 49-35 | 58.3 | 50.0 | 8.3 | +9.59 | 11.4 | 0.4 | 45.2 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 50.1 | -21.5 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 46-31 | 59.7 | 50.0 | 9.8 | +10.75 | 14.0 | 0.38 | 50.6 | no edge shown yet |
| follow_move+money_moving | total | 32-25 | 56.1 | 50.0 | 6.1 | +4.32 | 7.6 | 0.86 | 59.6 | no edge shown yet |
| follow_move+sharp_gap | total | 54-30 | 64.3 | 50.0 | 14.3 | +19.42 | 23.1 | 0.7 | 53.6 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 50.0 | -10.0 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 50.1 | 3.8 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 50.1 | 9.9 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-23 | 59.6 | 50.1 | 9.6 | +8.25 | 14.5 | 0.54 | 49.1 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 50.1 | 11.0 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 50.1 | 21.4 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.0 | 6.0 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 39-24 | 61.9 | 50.0 | 11.9 | +11.27 | 17.9 | 1.19 | 63.5 | no edge shown yet |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.7 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 50.1 | -50.1 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 23-9 | 71.9 | 50.1 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.0 | 19.3 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 50.1 | -0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.1 | 49.9 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.2 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 23-9 | 71.9 | 50.1 | 21.8 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 8-5 | 61.5 | 50.1 | 11.5 | +2.36 | 18.1 | 1.0 | 69.2 | keep collecting (13/30) |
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
| rlm_quiet | both | 702-1000 | 41.2 | 41.2 | 0.0 | -113.43 | -6.7 |  |  | DROP: below break-even |
| pin_move | both | 1527-1509 | 50.3 | 49.5 | 0.8 | -36.22 | -1.2 |  |  | no edge shown yet |
| money_delta | both | 880-1130 | 43.8 | 43.6 | 0.1 | -111.93 | -5.6 |  |  | DROP: below break-even |
| pin_rlm | both | 397-506 | 44.0 | 41.0 | 3.0 | +21.68 | 2.4 |  |  | no edge shown yet |
| follow_move | both | 2470-2336 | 51.4 | 50.4 | 1.0 | -219.7 | -4.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 559-718 | 43.8 | 42.5 | 1.3 | -41.4 | -3.2 |  |  | no edge shown yet |
| money_level | both | 3197-2417 | 56.9 | 55.7 | 1.2 | -242.67 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | both | 2538-2836 | 47.2 | 47.9 | -0.7 | -383.59 | -7.1 |  |  | DROP: below break-even |
| money_moving | both | 2543-2835 | 47.3 | 48.1 | -0.8 | -394.98 | -7.3 |  |  | DROP: below break-even |
| pin_value | both | 1072-1014 | 51.4 | 48.7 | 2.6 | +28.0 | 1.3 |  |  | no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 51.2 | -11.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| consensus_gap | both | 932-955 | 49.4 | 51.2 | -1.8 | -154.89 | -8.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 326-268 | 54.9 | 53.7 | 1.2 | -17.48 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 399-484 | 45.2 | 48.7 | -3.5 | -63.03 | -7.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 234-201 | 53.8 | 52.5 | 1.3 | +15.02 | 3.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 48-74 | 39.3 | 38.6 | 0.7 | +0.77 | 0.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 321-311 | 50.8 | 47.2 | 3.6 | +28.04 | 4.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 57-74 | 43.5 | 39.8 | 3.7 | -0.64 | -0.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 395-488 | 44.7 | 48.1 | -3.4 | -63.55 | -7.2 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1276-1365 | 48.3 | 48.5 | -0.2 | -153.47 | -5.8 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1112-1089 | 50.5 | 49.5 | 1.0 | -21.58 | -1.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 321-366 | 46.7 | 42.1 | 4.6 | +38.15 | 5.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 387-322 | 54.6 | 49.5 | 5.0 | +33.35 | 4.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 559-718 | 43.8 | 42.5 | 1.3 | -41.4 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1283-1372 | 48.3 | 48.3 | -0.0 | -149.9 | -5.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 838-906 | 48.1 | 48.0 | 0.1 | -34.14 | -2.0 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 387-490 | 44.1 | 41.0 | 3.1 | +27.6 | 3.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 482-495 | 49.3 | 48.1 | 1.2 | -6.96 | -0.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 544-697 | 43.8 | 42.5 | 1.3 | -35.93 | -2.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2451-2747 | 47.2 | 47.9 | -0.8 | -363.25 | -7.0 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 375-406 | 48.0 | 43.0 | 5.0 | +68.77 | 8.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 494-451 | 52.3 | 49.6 | 2.7 | +0.84 | 0.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 331-346 | 48.9 | 43.8 | 5.0 | +56.55 | 8.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 839-915 | 47.8 | 47.8 | -0.0 | -39.1 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 106-102 | 51.0 | 46.1 | 4.8 | +12.83 | 6.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 321-366 | 46.7 | 42.1 | 4.6 | +38.15 | 5.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 397-506 | 44.0 | 41.0 | 3.0 | +21.68 | 2.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 98-79 | 55.4 | 48.4 | 6.9 | +10.82 | 6.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 486-504 | 49.1 | 48.2 | 0.9 | -12.46 | -1.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 559-718 | 43.8 | 42.5 | 1.3 | -41.4 | -3.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 423-541 | 43.9 | 44.2 | -0.3 | -74.95 | -7.8 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1672-1472 | 53.2 | 53.0 | 0.2 | -178.13 | -5.7 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1659-1461 | 53.2 | 52.9 | 0.3 | -170.11 | -5.5 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1432-1031 | 58.1 | 56.5 | 1.7 | -94.95 | -3.9 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 191-190 | 50.1 | 47.4 | 2.7 | -8.22 | -2.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 625-412 | 60.3 | 60.3 | -0.0 | -38.06 | -3.7 |  |  | DROP: below break-even |
| money_level+pin_move | both | 810-719 | 53.0 | 53.4 | -0.4 | -62.81 | -4.1 |  |  | DROP: below break-even |
| money_level+pin_value | both | 538-488 | 52.4 | 50.1 | 2.3 | -19.01 | -1.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 53-104 | 33.8 | 38.1 | -4.3 | -32.9 | -21.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 702-1000 | 41.2 | 41.2 | 0.0 | -113.43 | -6.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 387-562 | 40.8 | 40.8 | -0.0 | -49.7 | -5.2 |  |  | no edge shown yet |
| money_delta+money_moving | both | 648-915 | 41.5 | 42.4 | -0.9 | -112.82 | -7.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 102-169 | 37.6 | 38.3 | -0.7 | -8.67 | -3.2 |  |  | no edge shown yet |
| money_delta+money_level | both | 246-267 | 48.0 | 47.0 | 0.9 | -20.97 | -4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 187-170 | 52.4 | 47.1 | 5.3 | +24.16 | 6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 642-904 | 41.5 | 42.3 | -0.8 | -107.54 | -7.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 313-474 | 39.8 | 39.5 | 0.3 | -31.2 | -4.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 379-552 | 40.7 | 40.8 | -0.1 | -46.25 | -5.0 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 213-328 | 39.4 | 40.7 | -1.4 | -59.52 | -11.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 355-417 | 46.0 | 42.7 | 3.3 | +30.52 | 4.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 185-249 | 42.6 | 39.2 | 3.4 | +24.18 | 5.6 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| book_lag+sharp_gap | both | 1-2 | 33.3 | 50.6 | -17.3 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_delta+pin_move | both | 306-360 | 45.9 | 45.2 | 0.7 | -15.27 | -2.3 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 124-103 | 54.6 | 46.6 | 8.0 | +16.13 | 7.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 207-289 | 41.7 | 40.9 | 0.9 | -20.18 | -4.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 285-384 | 42.6 | 42.5 | 0.1 | -45.97 | -6.9 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 101-107 | 48.6 | 48.3 | 0.3 | -4.09 | -2.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 203-488 | 29.4 | 27.9 | 1.5 | -62.38 | -9.0 |  |  | no edge shown yet |
| rlm_quiet | spread | 168-167 | 50.1 | 50.9 | -0.7 | -11.03 | -3.3 |  |  | no edge shown yet |
| rlm_quiet | total | 331-345 | 49.0 | 50.1 | -1.1 | -40.02 | -5.9 |  |  | DROP: below break-even |
| pin_move | moneyline | 346-366 | 48.6 | 47.4 | 1.2 | +31.23 | 4.4 |  |  | no edge shown yet |
| pin_move | spread | 575-579 | 49.8 | 50.2 | -0.4 | -55.04 | -4.8 |  |  | DROP: below break-even |
| pin_move | total | 606-564 | 51.8 | 50.0 | 1.8 | -12.41 | -1.1 |  |  | no edge shown yet |
| money_delta | moneyline | 175-454 | 27.8 | 29.0 | -1.1 | -79.44 | -12.6 |  |  | DROP: below break-even |
| money_delta | spread | 311-319 | 49.4 | 50.6 | -1.3 | -36.47 | -5.8 |  |  | no edge shown yet |
| money_delta | total | 394-357 | 52.5 | 50.1 | 2.4 | +3.99 | 0.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 113-275 | 29.1 | 28.7 | 0.4 | -7.38 | -1.9 |  |  | no edge shown yet |
| pin_rlm | spread | 76-62 | 55.1 | 50.7 | 4.4 | +7.01 | 5.1 |  |  | no edge shown yet |
| pin_rlm | total | 208-169 | 55.2 | 50.1 | 5.1 | +22.05 | 5.8 |  |  | no edge shown yet |
| follow_move | moneyline | 871-764 | 53.3 | 51.2 | 2.0 | -107.8 | -6.6 |  |  | DROP: below break-even |
| follow_move | spread | 721-717 | 50.1 | 50.0 | 0.1 | -57.24 | -4.0 |  |  | DROP: below break-even |
| follow_move | total | 878-855 | 50.7 | 50.0 | 0.7 | -54.66 | -3.2 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 135-327 | 29.2 | 28.9 | 0.3 | -38.74 | -8.4 |  |  | no edge shown yet |
| rlm_ratio | spread | 104-108 | 49.1 | 50.4 | -1.4 | -13.3 | -6.3 |  |  | no edge shown yet |
| rlm_ratio | total | 320-283 | 53.1 | 50.1 | 3.0 | +10.64 | 1.8 |  |  | no edge shown yet |
| money_level | moneyline | 1262-516 | 71.0 | 68.7 | 2.3 | -86.04 | -4.8 |  |  | DROP: below break-even |
| money_level | spread | 934-903 | 50.8 | 49.5 | 1.3 | -61.19 | -3.3 |  |  | DROP: below break-even |
| money_level | total | 1001-998 | 50.1 | 50.0 | 0.1 | -95.45 | -4.8 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 685-958 | 41.7 | 43.4 | -1.7 | -187.22 | -11.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 904-903 | 50.0 | 49.8 | 0.3 | -86.79 | -4.8 |  |  | DROP: below break-even |
| sharp_gap | total | 949-975 | 49.3 | 50.0 | -0.7 | -109.57 | -5.7 |  |  | DROP: below break-even |
| money_moving | moneyline | 697-940 | 42.6 | 44.1 | -1.5 | -175.01 | -10.7 |  |  | DROP: below break-even |
| money_moving | spread | 906-901 | 50.1 | 49.8 | 0.4 | -83.03 | -4.6 |  |  | DROP: below break-even |
| money_moving | total | 940-994 | 48.6 | 50.0 | -1.4 | -136.94 | -7.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-119 | 27.4 | 34.7 | -7.3 | +14.15 | 8.6 |  |  | no edge shown yet |
| pin_value | spread | 477-427 | 52.8 | 49.9 | 2.9 | -11.93 | -1.3 |  |  | no edge shown yet |
| pin_value | total | 550-468 | 54.0 | 50.0 | 4.0 | +25.78 | 2.5 |  |  | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.9 | -18.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 465-546 | 46.0 | 52.4 | -6.4 | -155.28 | -15.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 196-177 | 52.5 | 49.5 | 3.0 | -8.91 | -2.4 |  |  | no edge shown yet |
| consensus_gap | total | 271-232 | 53.9 | 50.0 | 3.9 | +9.3 | 1.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 477-271 | 63.8 | 63.6 | 0.1 | -55.97 | -7.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 462-268 | 63.3 | 63.2 | 0.1 | -57.87 | -7.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 644-906 | 41.5 | 43.3 | -1.7 | -161.88 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 156-147 | 51.5 | 57.4 | -6.0 | -45.61 | -15.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-76 | 14.6 | 28.7 | -14.1 | -40.61 | -45.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 203-488 | 29.4 | 27.9 | 1.5 | -62.38 | -9.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 370-177 | 67.6 | 69.9 | -2.2 | -25.57 | -4.7 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 176-285 | 38.2 | 47.8 | -9.6 | -59.76 | -13.0 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 608-232 | 72.4 | 69.3 | 3.1 | -42.54 | -5.1 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 342-425 | 44.6 | 44.9 | -0.3 | -64.08 | -8.4 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 155-415 | 27.2 | 28.7 | -1.5 | -61.94 | -10.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 154-411 | 27.3 | 28.6 | -1.3 | -59.09 | -10.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 170-290 | 37.0 | 46.6 | -9.7 | -63.04 | -13.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 337-425 | 44.2 | 44.3 | -0.1 | -64.74 | -8.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 106-284 | 27.2 | 27.7 | -0.5 | -29.17 | -7.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 109-286 | 27.6 | 27.6 | 0.0 | -29.23 | -7.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 90-75 | 54.5 | 56.8 | -2.2 | +14.77 | 8.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 18-51 | 26.1 | 29.9 | -3.8 | -2.77 | -4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 12-53 | 18.5 | 29.3 | -10.9 | -19.44 | -29.9 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 279-275 | 50.4 | 47.9 | 2.5 | +32.07 | 5.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 90-173 | 34.2 | 29.1 | 5.1 | +19.09 | 7.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 135-327 | 29.2 | 28.9 | 0.3 | -38.74 | -8.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 151-223 | 40.4 | 40.5 | -0.1 | +24.67 | 6.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 111-264 | 29.6 | 28.7 | 0.9 | +0.92 | 0.2 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 132-314 | 29.6 | 28.9 | 0.6 | -30.16 | -6.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 91-175 | 34.2 | 29.1 | 5.1 | +39.71 | 14.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 103-163 | 38.7 | 28.1 | 10.7 | +51.95 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 77-132 | 36.8 | 29.6 | 7.2 | +37.84 | 18.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 148-230 | 39.2 | 39.9 | -0.7 | +17.93 | 4.7 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 67-145 | 31.6 | 27.6 | 4.0 | +19.64 | 9.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 90-173 | 34.2 | 29.1 | 5.1 | +19.09 | 7.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 113-275 | 29.1 | 28.7 | 0.4 | -7.38 | -1.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 100-270 | 27.0 | 27.5 | -0.4 | -23.21 | -6.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 135-327 | 29.2 | 28.9 | 0.3 | -38.74 | -8.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 29-123 | 19.1 | 29.0 | -9.9 | -27.07 | -17.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-72 | 28.0 | 33.6 | -5.6 | +11.17 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 53-118 | 31.0 | 30.4 | 0.6 | -4.06 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 59-163 | 26.6 | 29.3 | -2.7 | -29.56 | -13.3 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-40 | 18.4 | 27.2 | -8.8 | -4.8 | -9.8 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-70 | 25.5 | 32.1 | -6.5 | +13.43 | 14.3 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-28 | 33.3 | 40.2 | -6.9 | -2.86 | -6.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-29 | 21.6 | 27.2 | -5.6 | -2.29 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-74 | 24.5 | 32.8 | -8.3 | +9.43 | 9.6 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 89-209 | 29.9 | 30.6 | -0.7 | -48.48 | -16.3 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 36-59 | 37.9 | 33.4 | 4.4 | -3.22 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 71-181 | 28.2 | 29.7 | -1.6 | -38.51 | -15.3 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 191-121 | 61.2 | 66.9 | -5.7 | -23.86 | -7.6 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 23-30 | 43.4 | 35.0 | 8.4 | -2.99 | -5.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 29-43 | 40.3 | 36.1 | 4.2 | -8.56 | -11.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 68-169 | 28.7 | 28.4 | 0.3 | -33.93 | -14.3 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.4 | -18.5 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-21 | 25.0 | 40.2 | -15.2 | -3.86 | -13.8 |  |  | keep collecting (28/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.2 | -5.0 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.2 | -4.1 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 62-44 | 58.5 | 49.3 | 9.2 | +9.2 | 8.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 97-93 | 51.1 | 49.4 | 1.7 | -9.73 | -5.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 62-62 | 50.0 | 49.8 | 0.2 | -8.62 | -7.0 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 140-110 | 56.0 | 49.6 | 6.4 | +9.94 | 4.0 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 97-94 | 50.8 | 49.4 | 1.4 | -10.79 | -5.6 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 387-372 | 51.0 | 49.8 | 1.1 | -20.17 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 376-374 | 50.1 | 50.2 | -0.1 | -30.1 | -4.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 57-49 | 53.8 | 50.7 | 3.1 | +2.97 | 2.8 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 151-115 | 56.8 | 49.8 | 6.9 | +17.21 | 6.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 104-108 | 49.1 | 50.4 | -1.4 | -13.3 | -6.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 385-375 | 50.7 | 49.8 | 0.8 | -24.81 | -3.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 315-311 | 50.3 | 50.0 | 0.3 | -25.9 | -4.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 74-62 | 54.4 | 50.7 | 3.8 | +5.19 | 3.8 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 222-214 | 50.9 | 49.7 | 1.2 | -21.86 | -5.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 102-107 | 48.8 | 50.4 | -1.6 | -14.23 | -6.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 893-890 | 50.1 | 49.8 | 0.3 | -83.82 | -4.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 76-62 | 55.1 | 50.7 | 4.4 | +7.01 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 215-203 | 51.4 | 50.1 | 1.4 | -14.52 | -3.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 68-63 | 51.9 | 50.6 | 1.3 | -1.15 | -0.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 316-312 | 50.3 | 50.0 | 0.3 | -25.99 | -4.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 25-23 | 52.1 | 50.6 | 1.4 | -1.08 | -2.2 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 57-49 | 53.8 | 50.7 | 3.1 | +2.97 | 2.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 76-62 | 55.1 | 50.7 | 4.4 | +7.01 | 5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 21-18 | 53.8 | 50.3 | 3.5 | +0.3 | 0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 223-215 | 50.9 | 49.7 | 1.2 | -22.09 | -5.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 104-108 | 49.1 | 50.4 | -1.4 | -13.3 | -6.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 366-354 | 50.8 | 49.6 | 1.3 | -21.49 | -3.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 56-63 | 47.1 | 50.1 | -3.1 | -12.24 | -10.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 699-682 | 50.6 | 49.5 | 1.1 | -51.93 | -3.8 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 107-94 | 53.2 | 49.1 | 4.1 | -2.18 | -1.1 |  |  | no edge shown yet |
| money_level+money_moving | spread | 696-676 | 50.7 | 49.5 | 1.2 | -48.59 | -3.5 |  |  | no edge shown yet |
| money_level+pin_move | spread | 293-294 | 49.9 | 49.8 | 0.1 | -29.38 | -5.0 |  |  | no edge shown yet |
| money_level+pin_value | spread | 234-215 | 52.1 | 49.4 | 2.7 | -12.87 | -2.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-24 | 52.0 | 50.5 | 1.5 | -1.62 | -3.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 115-123 | 48.3 | 50.6 | -2.3 | -17.94 | -7.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 100-102 | 49.5 | 50.2 | -0.7 | -12.03 | -6.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 190-207 | 47.9 | 50.5 | -2.6 | -35.53 | -8.9 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 81-63 | 56.2 | 50.6 | 5.7 | +8.11 | 5.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 185-203 | 47.7 | 50.4 | -2.7 | -36.11 | -9.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 168-167 | 50.1 | 50.9 | -0.7 | -11.03 | -3.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 35-22 | 61.4 | 51.0 | 10.4 | +9.99 | 17.5 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 60-50 | 54.5 | 50.9 | 3.6 | +4.92 | 4.5 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 40-28 | 58.8 | 50.3 | 8.5 | +8.11 | 11.9 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 94-104 | 47.5 | 50.8 | -3.3 | -18.63 | -9.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 41-58 | 41.4 | 50.5 | -9.1 | -21.09 | -21.3 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.9 | 48.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | spread | 35-37 | 48.6 | 50.8 | -2.2 | -5.37 | -7.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 50-51 | 49.5 | 51.0 | -1.5 | -4.87 | -4.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 63-49 | 56.2 | 50.9 | 5.3 | +8.65 | 7.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 91-90 | 50.3 | 51.0 | -0.7 | -5.62 | -3.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 22-13 | 62.9 | 51.3 | 11.6 | +7.17 | 20.5 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-10 | 47.4 | 50.9 | -3.5 | -2.24 | -11.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | spread | 23-27 | 46.0 | 50.8 | -4.8 | -6.74 | -13.5 |  |  | no edge shown yet |
| book_lag+money_delta | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_delta | total | 219-209 | 51.2 | 50.0 | 1.1 | -8.53 | -2.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 499-525 | 48.7 | 50.0 | -1.2 | -73.58 | -7.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 498-511 | 49.4 | 50.0 | -0.6 | -60.3 | -6.0 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 914-951 | 49.0 | 50.0 | -1.0 | -117.56 | -6.3 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 148-141 | 51.2 | 49.9 | 1.3 | -10.31 | -3.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 82-64 | 56.2 | 50.0 | 6.2 | +8.87 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 153-129 | 54.3 | 50.0 | 4.3 | +6.93 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | total | 547-568 | 49.1 | 50.0 | -1.0 | -69.23 | -6.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 561-572 | 49.5 | 50.0 | -0.5 | -60.34 | -5.3 |  |  | DROP: below break-even |
| money_level+pin_move | total | 326-304 | 51.7 | 50.0 | 1.8 | -9.57 | -1.5 |  |  | no edge shown yet |
| money_level+pin_value | total | 291-257 | 53.1 | 49.9 | 3.2 | +2.24 | 0.4 |  |  | no edge shown yet |
| pin_move+pin_value | total | 265-220 | 54.6 | 50.0 | 4.6 | +18.22 | 3.8 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 331-345 | 49.0 | 50.1 | -1.1 | -40.02 | -5.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 372-372 | 50.0 | 50.0 | -0.0 | -32.91 | -4.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 218-226 | 49.1 | 50.1 | -1.0 | -25.39 | -5.7 |  |  | no edge shown yet |
| money_delta+money_moving | total | 303-293 | 50.8 | 50.0 | 0.8 | -15.35 | -2.6 |  |  | no edge shown yet |
| follow_move+money_level | total | 458-445 | 50.7 | 50.0 | 0.8 | -30.93 | -3.4 |  |  | no edge shown yet |
| follow_move+pin_value | total | 229-186 | 55.2 | 50.0 | 5.2 | +20.0 | 4.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 236-211 | 52.8 | 50.0 | 2.8 | +1.47 | 0.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 239-215 | 52.6 | 50.0 | 2.6 | +0.2 | 0.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 126-106 | 54.3 | 50.0 | 4.3 | +6.46 | 2.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 128-104 | 55.2 | 50.0 | 5.2 | +10.28 | 4.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 108-77 | 58.4 | 50.0 | 8.4 | +18.93 | 10.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 47-22 | 68.1 | 50.0 | 18.1 | +20.02 | 29.0 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 31-18 | 63.3 | 50.0 | 13.2 | +9.95 | 20.3 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 95-108 | 46.8 | 50.1 | -3.3 | -20.71 | -10.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 303-290 | 51.1 | 50.1 | 1.0 | -12.35 | -2.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 210-219 | 49.0 | 50.1 | -1.1 | -25.74 | -6.0 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 110-106 | 50.9 | 50.0 | 0.9 | -5.72 | -2.6 |  |  | no edge shown yet |
| money_delta+pin_move | total | 159-138 | 53.5 | 50.1 | 3.5 | +7.42 | 2.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 375-373 | 50.1 | 50.0 | 0.1 | -31.05 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_move | total | 457-440 | 50.9 | 50.0 | 0.9 | -23.55 | -2.6 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 74-66 | 52.9 | 50.1 | 2.8 | +1.53 | 1.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-14 | 60.0 | 50.0 | 10.0 | +4.81 | 13.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-15 | 70.6 | 50.0 | 20.6 | +17.16 | 33.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 174-144 | 54.7 | 50.1 | 4.7 | +16.09 | 5.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 320-283 | 53.1 | 50.1 | 3.0 | +10.64 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 61-45 | 57.5 | 50.1 | 7.5 | +11.0 | 10.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 106-84 | 55.8 | 50.0 | 5.8 | +12.58 | 6.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 202-164 | 55.2 | 50.1 | 5.1 | +21.5 | 5.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 310-276 | 52.9 | 50.1 | 2.8 | +8.46 | 1.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 208-169 | 55.2 | 50.1 | 5.1 | +22.05 | 5.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 186-151 | 55.2 | 50.1 | 5.1 | +19.86 | 5.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 73-50 | 59.3 | 50.1 | 9.3 | +16.19 | 13.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 174-144 | 54.7 | 50.1 | 4.7 | +16.09 | 5.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 208-169 | 55.2 | 50.1 | 5.1 | +22.05 | 5.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 74-51 | 59.2 | 50.0 | 9.2 | +15.99 | 12.8 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 320-283 | 53.1 | 50.1 | 3.0 | +10.64 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 113-89 | 55.9 | 50.1 | 5.9 | +14.76 | 7.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 173-145 | 54.4 | 50.1 | 4.3 | +13.62 | 4.3 |  |  | no edge shown yet |
| money_delta+pin_value | total | 97-67 | 59.1 | 50.0 | 9.1 | +20.85 | 12.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 161-164 | 49.5 | 50.1 | -0.5 | -15.8 | -4.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 96-91 | 51.3 | 50.1 | 1.3 | -2.64 | -1.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 178-182 | 49.4 | 50.1 | -0.6 | -17.98 | -5.0 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.1 | 49.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 417-618 | 40.3 | -0.7 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 176-252 | 41.1 | -0.4 | -9.7 |  |
| rlm_quiet | close | <1k bets | 109-130 | 45.6 | 3.9 | 5.2 |  |
| rlm_quiet | close | pin $1-2k | 227-305 | 42.7 | -0.8 | -5.0 |  |
| rlm_quiet | close | pin $2k+ | 193-267 | 42.0 | 5.5 | -0.2 |  |
| rlm_quiet | close | pin limit <$1k | 120-110 | 52.2 | 2.4 | 3.4 |  |
| pin_move | close | 1-3k bets | 944-896 | 51.3 | 2.1 | 0.9 |  |
| pin_move | close | 3k+ bets | 388-431 | 47.4 | -2.6 | -8.1 |  |
| pin_move | close | <1k bets | 195-179 | 52.1 | 2.2 | 4.4 |  |
| pin_move | close | pin $1-2k | 716-689 | 51.0 | 1.0 | 0.6 |  |
| pin_move | close | pin $2k+ | 556-587 | 48.6 | -0.1 | -4.8 |  |
| pin_move | close | pin limit <$1k | 255-233 | 52.3 | 2.4 | 2.2 |  |
| money_delta | close | 1-3k bets | 536-682 | 44.0 | 0.0 | -7.6 |  |
| money_delta | close | 3k+ bets | 237-304 | 43.8 | 0.6 | -3.4 |  |
| money_delta | close | <1k bets | 107-144 | 42.6 | -0.2 | -0.4 |  |
| money_delta | close | pin $1-2k | 319-345 | 48.0 | 2.6 | 1.9 |  |
| money_delta | close | pin $2k+ | 231-337 | 40.7 | 0.5 | -9.2 |  |
| money_delta | close | pin limit <$1k | 134-119 | 53.0 | 3.1 | 3.3 |  |
| pin_rlm | close | 1-3k bets | 246-305 | 44.6 | 3.6 | 4.6 |  |
| pin_rlm | close | 3k+ bets | 97-147 | 39.8 | -1.2 | -11.4 |  |
| pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| pin_rlm | close | pin $1-2k | 179-211 | 45.9 | 2.6 | 6.9 |  |
| pin_rlm | close | pin $2k+ | 122-225 | 35.2 | 0.8 | -11.4 |  |
| pin_rlm | close | pin limit <$1k | 96-70 | 57.8 | 8.3 | 20.7 |  |
| follow_move | close | 1-3k bets | 1522-1420 | 51.7 | 1.7 | -3.8 |  |
| follow_move | close | 3k+ bets | 576-599 | 49.0 | -1.8 | -8.3 |  |
| follow_move | close | <1k bets | 372-314 | 54.2 | 2.9 | -1.0 |  |
| follow_move | close | pin $1-2k | 796-802 | 49.8 | -0.3 | -4.9 |  |
| follow_move | close | pin $2k+ | 686-615 | 52.7 | 2.3 | -1.5 |  |
| follow_move | close | pin limit <$1k | 302-283 | 51.6 | 1.5 | -0.4 |  |
| rlm_ratio | close | 1-3k bets | 348-455 | 43.3 | 0.8 | -4.0 |  |
| rlm_ratio | close | 3k+ bets | 129-182 | 41.5 | -0.8 | -10.0 |  |
| rlm_ratio | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| rlm_ratio | close | pin $1-2k | 211-232 | 47.6 | 3.1 | 4.6 |  |
| rlm_ratio | close | pin $2k+ | 119-189 | 38.6 | 2.6 | -8.5 |  |
| rlm_ratio | close | pin limit <$1k | 113-91 | 55.4 | 5.7 | 10.1 |  |
| money_level | close | 1-3k bets | 1987-1440 | 58.0 | 2.2 | -2.9 |  |
| money_level | close | 3k+ bets | 756-634 | 54.4 | -1.0 | -5.8 |  |
| money_level | close | <1k bets | 454-338 | 57.3 | 1.0 | -7.4 |  |
| money_level | close | pin $1-2k | 955-855 | 52.8 | -1.1 | -6.8 |  |
| money_level | close | pin $2k+ | 882-667 | 56.9 | -1.1 | -5.7 |  |
| money_level | close | pin limit <$1k | 343-335 | 50.6 | 0.4 | -4.2 |  |
| sharp_gap | close | 1-3k bets | 1555-1720 | 47.5 | -0.5 | -7.4 |  |
| sharp_gap | close | 3k+ bets | 611-739 | 45.3 | -2.1 | -8.0 |  |
| sharp_gap | close | <1k bets | 372-373 | 49.9 | 1.2 | -4.1 |  |
| sharp_gap | close | pin $1-2k | 815-920 | 47.0 | -1.2 | -5.5 |  |
| sharp_gap | close | pin $2k+ | 665-827 | 44.6 | -1.4 | -8.1 |  |
| sharp_gap | close | pin limit <$1k | 333-314 | 51.5 | 1.6 | 0.8 |  |
| money_moving | close | 1-3k bets | 1563-1720 | 47.6 | -0.5 | -7.4 |  |
| money_moving | close | 3k+ bets | 616-738 | 45.5 | -2.5 | -8.8 |  |
| money_moving | close | <1k bets | 364-373 | 49.4 | 0.9 | -3.8 |  |
| money_moving | close | pin $1-2k | 819-921 | 47.1 | -1.4 | -5.5 |  |
| money_moving | close | pin $2k+ | 676-817 | 45.3 | -0.8 | -7.2 |  |
| money_moving | close | pin limit <$1k | 325-327 | 49.8 | 0.0 | -2.2 |  |
| pin_value | close | 1-3k bets | 675-618 | 52.2 | 3.6 | 3.2 |  |
| pin_value | close | 3k+ bets | 241-271 | 47.1 | -2.2 | -9.0 |  |
| pin_value | close | <1k bets | 154-124 | 55.4 | 7.0 | 11.4 |  |
| pin_value | close | pin $1-2k | 506-500 | 50.3 | 1.4 | -1.5 |  |
| pin_value | close | pin $2k+ | 302-318 | 48.7 | 1.1 | -0.3 |  |
| pin_value | close | pin limit <$1k | 264-196 | 57.4 | 7.5 | 9.8 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-2 | 33.3 | -18.6 | -37.4 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 562-566 | 49.8 | -1.2 | -9.5 |  |
| consensus_gap | close | 3k+ bets | 251-227 | 52.5 | -0.3 | 1.5 |  |
| consensus_gap | close | <1k bets | 118-159 | 42.6 | -6.6 | -19.1 |  |
| consensus_gap | close | pin $1-2k | 282-255 | 52.5 | 0.7 | 3.0 |  |
| consensus_gap | close | pin $2k+ | 285-245 | 53.8 | -1.1 | -0.8 |  |
| consensus_gap | close | pin limit <$1k | 101-88 | 53.4 | 3.5 | 2.8 |  |
| consensus_gap+follow_move | close | 1-3k bets | 188-163 | 53.6 | 1.6 | -2.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 388-223 | 63.5 | 3.1 | 1.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 242-287 | 45.7 | -2.6 | -9.3 |  |
| consensus_gap+pin_move | close | 1-3k bets | 141-115 | 55.1 | 3.8 | 8.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 200-193 | 50.9 | 4.0 | 3.4 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 242-290 | 45.5 | -2.5 | -9.6 |  |
| follow_move+money_level | close | 1-3k bets | 904-625 | 59.1 | 3.2 | -1.7 |  |
| follow_move+money_moving | close | 1-3k bets | 805-843 | 48.8 | 0.6 | -4.5 |  |
| follow_move+pin_move | close | 1-3k bets | 685-657 | 51.0 | 1.9 | -0.3 |  |
| follow_move+pin_value | close | 1-3k bets | 243-195 | 55.5 | 6.0 | 7.2 |  |
| follow_move+sharp_gap | close | 1-3k bets | 812-847 | 48.9 | 0.8 | -4.2 |  |
| money_level+money_moving | close | 1-3k bets | 1055-890 | 54.2 | 1.3 | -3.7 |  |
| money_level+pin_move | close | 1-3k bets | 514-432 | 54.3 | 1.4 | -1.2 |  |
| money_level+pin_value | close | 1-3k bets | 347-286 | 54.8 | 4.9 | 2.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 1042-885 | 54.1 | 1.3 | -3.7 |  |
| money_moving+pin_move | close | 1-3k bets | 541-545 | 49.8 | 2.0 | 1.3 |  |
| money_moving+pin_value | close | 1-3k bets | 306-298 | 50.7 | 2.6 | 1.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1507-1667 | 47.5 | -0.5 | -7.1 |  |
| pin_move+pin_value | close | 1-3k bets | 309-265 | 53.8 | 4.2 | 3.2 |  |
| pin_move+sharp_gap | close | 1-3k bets | 545-548 | 49.9 | 2.1 | 1.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 310-307 | 50.2 | 2.3 | 0.2 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 417-618 | 40.3 | -0.7 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 228-350 | 39.4 | -1.0 | -6.8 |  |
| consensus_gap+money_delta | close | 1-3k bets | 56-101 | 35.7 | -2.9 | -15.1 |  |
| follow_move+money_delta | close | 1-3k bets | 268-328 | 45.0 | 0.5 | -7.6 |  |
| money_delta+money_level | close | 1-3k bets | 164-163 | 50.2 | 2.4 | 0.4 |  |
| money_delta+money_moving | close | 1-3k bets | 392-558 | 41.3 | -1.3 | -10.6 |  |
| money_delta+pin_value | close | 1-3k bets | 116-101 | 53.5 | 6.4 | 8.8 |  |
| money_delta+sharp_gap | close | 1-3k bets | 390-554 | 41.3 | -1.3 | -10.5 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 196-211 | 48.2 | 2.8 | 0.1 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 33-49 | 40.2 | 1.9 | 3.7 |  |
| money_level+pin_rlm | close | 1-3k bets | 83-62 | 57.2 | 9.6 | 10.6 |  |
| pin_move+pin_rlm | close | 1-3k bets | 233-244 | 48.8 | 5.9 | 10.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 67-63 | 51.5 | 5.7 | 9.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 246-305 | 44.6 | 3.6 | 4.6 |  |
| money_delta+pin_rlm | close | 1-3k bets | 126-175 | 41.9 | 0.9 | -6.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 240-297 | 44.7 | 3.6 | 5.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 39-52 | 42.9 | 3.1 | 0.7 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 348-455 | 43.3 | 0.8 | -4.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 175-244 | 41.8 | -0.9 | -11.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 131-124 | 51.4 | 3.4 | -0.5 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 339-443 | 43.4 | 0.8 | -3.7 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 203-210 | 49.2 | 5.3 | 7.8 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 62-50 | 55.4 | 7.1 | 5.9 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 348-455 | 43.3 | 0.8 | -4.0 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 30-68 | 30.6 | -6.3 | -23.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 192-225 | 46.0 | 3.9 | 3.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 222-346 | 39.1 | -1.3 | -7.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 209-254 | 45.1 | 2.6 | 1.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 105-157 | 40.1 | 1.2 | -0.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 192-225 | 46.0 | 3.9 | 3.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 181-300 | 37.6 | -1.5 | -7.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 125-202 | 38.2 | -2.6 | -16.0 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 58-61 | 48.7 | 1.1 | 1.9 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 100-75 | 57.1 | 1.2 | 0.4 |  |
| consensus_gap+money_moving | close | 3k+ bets | 109-124 | 46.8 | -3.0 | 4.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 74-63 | 54.0 | -0.5 | -1.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-18 | 37.9 | -3.7 | -14.9 |  |
| consensus_gap+pin_value | close | 3k+ bets | 87-80 | 52.1 | 3.8 | 5.2 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 8.7 | 11.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 106-124 | 46.1 | -2.8 | 5.2 |  |
| follow_move+money_moving | close | 3k+ bets | 291-365 | 44.4 | -4.3 | -13.8 |  |
| follow_move+pin_move | close | 3k+ bets | 297-308 | 49.1 | -1.0 | -4.6 |  |
| follow_move+pin_rlm | close | 3k+ bets | 86-105 | 45.0 | 2.8 | -0.8 |  |
| follow_move+pin_value | close | 3k+ bets | 89-96 | 48.1 | -1.8 | -9.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 129-182 | 41.5 | -0.8 | -10.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 289-367 | 44.1 | -4.0 | -13.1 |  |
| money_moving+pin_move | close | 3k+ bets | 201-263 | 43.3 | -5.1 | -13.7 |  |
| money_moving+pin_rlm | close | 3k+ bets | 93-139 | 40.1 | -0.8 | -10.4 |  |
| money_moving+pin_value | close | 3k+ bets | 111-148 | 42.9 | -5.7 | -14.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 123-175 | 41.3 | -1.1 | -10.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 589-711 | 45.3 | -2.3 | -8.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 92-121 | 43.2 | 0.2 | -4.5 |  |
| pin_move+pin_value | close | 3k+ bets | 113-131 | 46.3 | -3.3 | -12.7 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 86-102 | 45.7 | 2.0 | -0.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 198-269 | 42.4 | -5.6 | -14.5 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-32 | 42.9 | -4.6 | -18.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 86-105 | 45.0 | 2.8 | -0.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 97-147 | 39.8 | -1.2 | -11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-25 | 47.9 | -0.8 | -8.9 |  |
| pin_value+sharp_gap | close | 3k+ bets | 112-149 | 42.9 | -5.7 | -14.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 129-182 | 41.5 | -0.8 | -10.0 |  |
| follow_move+money_delta | close | 3k+ bets | 102-151 | 40.3 | -3.3 | -13.5 |  |
| money_level+money_moving | close | 3k+ bets | 383-384 | 49.9 | -2.9 | -9.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 372-378 | 49.6 | -2.7 | -8.6 |  |
| follow_move+money_level | close | 3k+ bets | 320-278 | 53.5 | -3.2 | -9.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 37-42 | 46.8 | 0.2 | -6.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 159-123 | 56.4 | -3.8 | -7.6 |  |
| money_level+pin_move | close | 3k+ bets | 195-195 | 50.0 | -4.4 | -10.5 |  |
| money_level+pin_value | close | 3k+ bets | 121-138 | 46.7 | -3.7 | -12.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 21-27 | 43.8 | 3.1 | -6.2 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 176-252 | 41.1 | -0.4 | -9.7 |  |
| money_delta+money_moving | close | 3k+ bets | 179-243 | 42.4 | 0.0 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 78-124 | 38.6 | -1.3 | -11.9 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 96-153 | 38.6 | -2.5 | -14.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 92-149 | 38.2 | -3.2 | -15.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 35-39 | 47.3 | 8.1 | 27.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 55-88 | 38.5 | -2.0 | -12.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 175-236 | 42.6 | 0.4 | -2.5 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 102-125 | 44.9 | 2.4 | -0.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 50-73 | 40.7 | 0.8 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 26-36 | 41.9 | -7.2 | -20.4 |  |
| money_delta+money_level | close | 3k+ bets | 62-72 | 46.3 | 0.4 | -7.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 26-26 | 50.0 | 5.4 | 3.0 |  |
| money_delta+pin_value | close | 3k+ bets | 50-56 | 47.2 | -0.1 | -7.4 |  |
| money_delta+pin_move | close | 3k+ bets | 84-110 | 43.3 | -1.9 | -7.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 58-79 | 42.3 | 1.4 | -3.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 69-94 | 42.3 | 0.4 | -5.1 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.1 | 87.7 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -51.9 | -100.0 |  |
| money_level+money_moving | close | <1k bets | 234-194 | 54.7 | 1.0 | -7.8 |  |
| money_level+sharp_gap | close | <1k bets | 245-194 | 55.8 | 1.7 | -7.1 |  |
| money_moving+sharp_gap | close | <1k bets | 355-365 | 49.3 | 1.0 | -3.8 |  |
| consensus_gap+money_level | close | <1k bets | 78-65 | 54.5 | -5.7 | -18.2 |  |
| consensus_gap+money_moving | close | <1k bets | 48-73 | 39.7 | -8.3 | -19.4 |  |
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
| money_delta+money_moving | close | <1k bets | 77-114 | 40.3 | -0.8 | 0.8 |  |
| money_delta+pin_move | close | <1k bets | 26-39 | 40.0 | -4.5 | -2.6 |  |
| money_delta+sharp_gap | close | <1k bets | 77-114 | 40.3 | -0.8 | 0.8 |  |
| follow_move+rlm_quiet | close | <1k bets | 109-130 | 45.6 | 3.9 | 5.2 |  |
| follow_move+rlm_ratio | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| money_delta+rlm_quiet | close | <1k bets | 33-38 | 46.5 | 5.7 | 13.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 41-46 | 47.1 | 4.8 | 10.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 65-57 | 53.3 | 11.6 | 26.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 82-79 | 50.9 | 8.3 | 15.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 54-50 | 51.9 | 11.7 | 25.7 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 63-59 | 51.6 | 10.0 | 21.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 82-81 | 50.3 | 7.9 | 13.6 |  |
| follow_move+money_level | close | <1k bets | 208-125 | 62.5 | 4.2 | -2.4 |  |
| consensus_gap+money_delta | close | <1k bets | 11-29 | 27.5 | -8.1 | -13.9 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 3.1 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 23-35 | 39.7 | -0.5 | 3.7 |  |
| money_moving+pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 54-54 | 50.0 | 9.1 | 22.6 |  |
| money_delta+pin_value | close | <1k bets | 21-13 | 61.8 | 14.8 | 38.1 |  |
| consensus_gap+follow_move | close | <1k bets | 38-30 | 55.9 | -0.6 | -12.0 |  |
| follow_move+pin_rlm | close | <1k bets | 43-36 | 54.4 | 12.5 | 34.3 |  |
| follow_move+pin_value | close | <1k bets | 55-30 | 64.7 | 15.4 | 23.7 |  |
| pin_move+pin_rlm | close | <1k bets | 50-41 | 54.9 | 11.5 | 32.5 |  |
| pin_move+rlm_quiet | close | <1k bets | 44-38 | 53.7 | 9.9 | 33.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 42-34 | 55.3 | 11.3 | 34.3 |  |
| pin_rlm+pin_value | close | <1k bets | 15-7 | 68.2 | 23.5 | 48.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 30-19 | 61.2 | 21.8 | 64.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 43-36 | 54.4 | 12.5 | 34.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 13.8 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 27.9 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 20-32 | 38.5 | -6.7 | -24.1 |  |
| money_level+pin_rlm | close | <1k bets | 15-15 | 50.0 | 4.8 | -2.6 |  |
| money_level+rlm_ratio | close | <1k bets | 23-24 | 48.9 | 3.0 | -4.6 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.2 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-9 | 18.2 | -19.4 | -65.6 |  |
| consensus_gap+follow_move | close | pin $1-2k | 109-84 | 56.5 | 2.3 | 1.7 |  |
| consensus_gap+money_moving | close | pin $1-2k | 120-128 | 48.4 | -1.3 | 2.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 108-90 | 54.5 | 1.4 | 7.5 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 22-25 | 46.8 | 5.0 | 22.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 145-145 | 50.0 | 2.6 | 1.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 24-19 | 55.8 | 10.7 | 16.5 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 116-126 | 47.9 | -0.8 | 3.6 |  |
| follow_move+money_moving | close | pin $1-2k | 447-484 | 48.0 | -0.7 | -3.9 |  |
| follow_move+pin_move | close | pin $1-2k | 515-519 | 49.8 | -0.1 | -2.0 |  |
| follow_move+pin_rlm | close | pin $1-2k | 150-167 | 47.3 | 2.8 | 7.2 |  |
| follow_move+pin_value | close | pin $1-2k | 188-173 | 52.1 | 2.3 | -1.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 211-232 | 47.6 | 3.1 | 4.6 |  |
| follow_move+sharp_gap | close | pin $1-2k | 450-486 | 48.1 | -0.5 | -3.8 |  |
| money_moving+pin_move | close | pin $1-2k | 393-422 | 48.2 | -0.6 | -0.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 174-201 | 46.4 | 2.7 | 8.4 |  |
| money_moving+pin_value | close | pin $1-2k | 214-236 | 47.6 | -0.9 | -6.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 207-221 | 48.4 | 3.5 | 6.3 |  |
| money_moving+sharp_gap | close | pin $1-2k | 789-891 | 47.0 | -1.3 | -5.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 173-182 | 48.7 | 3.8 | 12.2 |  |
| pin_move+pin_value | close | pin $1-2k | 233-228 | 50.5 | 0.7 | -3.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 161-163 | 49.7 | 3.9 | 10.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 396-428 | 48.1 | -0.4 | -1.0 |  |
| pin_rlm+pin_value | close | pin $1-2k | 44-53 | 45.4 | -2.2 | -9.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 150-167 | 47.3 | 2.8 | 7.2 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 179-211 | 45.9 | 2.6 | 6.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-44 | 49.4 | 0.2 | -6.0 |  |
| pin_value+sharp_gap | close | pin $1-2k | 216-234 | 48.0 | -0.4 | -5.5 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 211-232 | 47.6 | 3.1 | 4.6 |  |
| follow_move+money_level | close | pin $1-2k | 458-393 | 53.8 | -0.3 | -5.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 77-68 | 53.1 | 5.6 | 3.1 |  |
| money_level+sharp_gap | close | pin $1-2k | 506-520 | 49.3 | -2.2 | -8.9 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 16-24 | 40.0 | -2.8 | -13.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 227-305 | 42.7 | -0.8 | -5.0 |  |
| money_level+money_moving | close | pin $1-2k | 511-522 | 49.5 | -2.3 | -9.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 178-136 | 56.7 | -1.0 | -4.1 |  |
| money_level+pin_value | close | pin $1-2k | 255-235 | 52.0 | 2.0 | -2.6 |  |
| money_level+pin_move | close | pin $1-2k | 382-351 | 52.1 | -0.6 | -4.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 137-168 | 44.9 | 1.4 | 5.2 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 151-187 | 44.7 | -0.1 | 1.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 82-111 | 42.5 | -0.2 | 7.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 108-143 | 43.0 | 0.7 | 5.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 135-173 | 43.8 | 0.6 | 2.6 |  |
| money_level+pin_rlm | close | pin $1-2k | 56-50 | 52.8 | 6.4 | 3.4 |  |
| follow_move+money_delta | close | pin $1-2k | 164-182 | 47.4 | 2.0 | -0.1 |  |
| money_delta+money_moving | close | pin $1-2k | 229-281 | 44.9 | 0.7 | -1.2 |  |
| money_delta+pin_move | close | pin $1-2k | 151-156 | 49.2 | 2.7 | 4.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 99-123 | 44.6 | 1.6 | 2.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 111-131 | 45.9 | 1.7 | 0.9 |  |
| money_delta+sharp_gap | close | pin $1-2k | 227-277 | 45.0 | 0.9 | -0.7 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.1 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 95-89 | 51.6 | 4.0 | 0.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 36-36 | 50.0 | 8.3 | 29.7 |  |
| money_delta+pin_value | close | pin $1-2k | 93-83 | 52.8 | 4.7 | 5.5 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 74-108 | 40.7 | -1.9 | -5.8 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 41-64 | 39.0 | -10.0 | -25.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 92-64 | 59.0 | 1.1 | -2.9 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-53 | 29.3 | -5.7 | -33.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 193-122 | 61.3 | -3.8 | -6.2 |  |
| consensus_gap+money_moving | close | pin $2k+ | 103-143 | 41.9 | -6.9 | -9.0 |  |
| consensus_gap+pin_move | close | pin $2k+ | 87-79 | 52.4 | -0.7 | -4.1 |  |
| consensus_gap+pin_value | close | pin $2k+ | 99-99 | 50.0 | 4.7 | 9.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.4 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 103-147 | 41.2 | -7.4 | -8.9 |  |
| follow_move+money_delta | close | pin $2k+ | 96-140 | 40.7 | 0.7 | -10.2 |  |
| follow_move+money_level | close | pin $2k+ | 383-252 | 60.3 | 0.6 | -2.7 |  |
| follow_move+money_moving | close | pin $2k+ | 309-354 | 46.6 | 0.4 | -6.6 |  |
| follow_move+pin_move | close | pin $2k+ | 423-402 | 51.3 | 2.3 | 0.2 |  |
| follow_move+pin_value | close | pin $2k+ | 89-77 | 53.6 | 5.2 | 7.3 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 119-189 | 38.6 | 2.6 | -8.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 303-356 | 46.0 | -0.0 | -7.3 |  |
| money_delta+money_level | close | pin $2k+ | 63-65 | 49.2 | 4.1 | -0.9 |  |
| money_delta+money_moving | close | pin $2k+ | 167-269 | 38.3 | 0.3 | -10.2 |  |
| money_delta+pin_move | close | pin $2k+ | 90-145 | 38.3 | -2.9 | -15.1 |  |
| money_delta+pin_value | close | pin $2k+ | 50-66 | 43.1 | -0.9 | -7.5 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 56-99 | 36.1 | -0.2 | -13.6 |  |
| money_delta+sharp_gap | close | pin $2k+ | 165-266 | 38.3 | 0.3 | -10.1 |  |
| money_level+money_moving | close | pin $2k+ | 456-428 | 51.6 | -1.6 | -6.1 |  |
| money_level+pin_move | close | pin $2k+ | 288-237 | 54.9 | -1.2 | -4.5 |  |
| money_level+pin_value | close | pin $2k+ | 138-139 | 49.8 | -0.5 | -7.6 |  |
| money_level+rlm_ratio | close | pin $2k+ | 40-42 | 48.8 | 3.6 | -2.1 |  |
| money_level+sharp_gap | close | pin $2k+ | 450-433 | 51.0 | -2.1 | -6.7 |  |
| money_moving+pin_move | close | pin $2k+ | 285-336 | 45.9 | -0.1 | -6.2 |  |
| money_moving+pin_value | close | pin $2k+ | 145-171 | 45.9 | -0.6 | -1.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 119-187 | 38.9 | 2.8 | -7.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 657-809 | 44.8 | -1.1 | -7.6 |  |
| pin_move+pin_value | close | pin $2k+ | 134-134 | 50.0 | 1.2 | -4.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 95-126 | 43.0 | 5.6 | 1.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 281-340 | 45.2 | -0.7 | -7.0 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 16-18 | 47.1 | 3.4 | -7.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 145-175 | 45.3 | -1.3 | -3.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 119-189 | 38.6 | 2.6 | -8.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -8.7 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-25 | 32.4 | -1.2 | -30.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 97-145 | 40.1 | 5.1 | -2.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 193-267 | 42.0 | 5.5 | -0.2 |  |
| money_moving+pin_rlm | close | pin $2k+ | 122-222 | 35.5 | 1.3 | -10.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 93-151 | 38.1 | 4.6 | -6.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 107-154 | 41.0 | 4.7 | -1.3 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 137-173 | 44.2 | 6.5 | 4.0 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 61-111 | 35.5 | 4.2 | -5.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 97-145 | 40.1 | 5.1 | -2.5 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 122-225 | 35.2 | 0.8 | -11.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 71-130 | 35.3 | 3.9 | -7.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 92-152 | 37.7 | 3.9 | -7.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 58-127 | 31.4 | -2.7 | -19.8 |  |
| money_level+pin_rlm | close | pin $2k+ | 39-29 | 57.4 | 13.5 | 14.7 |  |
| pin_rlm+pin_value | close | pin $2k+ | 23-33 | 41.1 | 0.9 | -3.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 56-92 | 37.8 | 2.0 | -11.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 19-25 | 43.2 | -0.7 | 6.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 71-74 | 49.0 | -1.0 | -5.9 |  |
| money_level+money_moving | close | pin limit <$1k | 169-173 | 49.4 | -0.6 | -5.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 168-163 | 50.8 | 0.7 | -3.4 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 308-297 | 50.9 | 1.1 | 0.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 56-55 | 50.5 | 0.2 | -6.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 39-32 | 54.9 | 5.7 | 9.9 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 77-67 | 53.5 | 3.9 | 3.9 |  |
| follow_move+money_moving | close | pin limit <$1k | 182-178 | 50.6 | 0.7 | -1.1 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 192-179 | 51.8 | 1.8 | 0.8 |  |
| money_level+pin_move | close | pin limit <$1k | 140-131 | 51.7 | 1.6 | -1.7 |  |
| money_level+pin_value | close | pin limit <$1k | 145-114 | 56.0 | 6.0 | 5.8 |  |
| pin_move+pin_value | close | pin limit <$1k | 127-89 | 58.8 | 8.8 | 13.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 42-25 | 62.7 | 12.9 | 17.1 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 50-47 | 51.5 | 2.4 | 2.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 51-48 | 51.5 | 2.3 | 2.1 |  |
| follow_move+money_level | close | pin limit <$1k | 156-148 | 51.3 | 1.0 | -2.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 174-168 | 50.9 | 1.0 | -0.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 110-72 | 60.4 | 10.4 | 14.7 |  |
| money_moving+pin_move | close | pin limit <$1k | 160-148 | 51.9 | 2.1 | 3.1 |  |
| money_moving+pin_value | close | pin limit <$1k | 123-88 | 58.3 | 8.5 | 12.8 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 162-147 | 52.4 | 2.6 | 4.0 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 125-95 | 56.8 | 7.0 | 9.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 120-110 | 52.2 | 2.4 | 3.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 82-68 | 54.7 | 5.0 | 9.8 |  |
| money_delta+money_moving | close | pin limit <$1k | 111-101 | 52.4 | 2.5 | 2.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 19-12 | 61.3 | 12.7 | 30.8 |  |
| money_delta+money_level | close | pin limit <$1k | 35-38 | 47.9 | -2.4 | -8.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 44-21 | 67.7 | 18.0 | 35.7 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 109-99 | 52.4 | 2.6 | 2.6 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 65-59 | 52.4 | 2.7 | 4.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-6 | 66.7 | 19.2 | 51.6 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 50-39 | 56.2 | 6.6 | 12.9 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 91-67 | 57.6 | 8.1 | 20.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 95-70 | 57.6 | 7.9 | 17.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 39-16 | 70.9 | 21.3 | 43.4 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 96-70 | 57.8 | 8.3 | 20.7 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 41-18 | 69.5 | 19.4 | 32.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 37-34 | 52.1 | 2.6 | 0.3 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 67-57 | 54.0 | 4.5 | 9.6 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 74-54 | 57.8 | 8.1 | 16.7 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 113-91 | 55.4 | 5.7 | 10.1 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 59-53 | 52.7 | 2.8 | 1.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 74-65 | 53.2 | 3.6 | 7.5 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 105-86 | 55.0 | 5.3 | 9.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 75-57 | 56.8 | 7.1 | 14.6 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 42-27 | 60.9 | 11.8 | 27.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 74-54 | 57.8 | 8.1 | 16.7 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 70-54 | 56.5 | 6.9 | 14.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 113-91 | 55.4 | 5.7 | 10.1 |  |
| money_level+pin_rlm | close | pin limit <$1k | 29-24 | 54.7 | 4.3 | 4.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 36-32 | 52.9 | 2.9 | 2.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 39-17 | 69.6 | 19.6 | 33.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-7 | 63.2 | 14.3 | 20.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.9 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-94 | 43.4 | 6.9 | 14.6 | 0.35 |
| rlm_quiet | early | first seen late | 14-27 | 34.1 | -7.5 | -20.7 | 0.13 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.1 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.9 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.8 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 9.1 | 10.6 | 0.6 |
| money_delta | early | first seen late | 7-4 | 63.6 | 19.9 | 60.7 | 0.58 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.6 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -0.8 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.4 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.2 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.1 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1207-1076 | 52.9 | 2.5 | -1.9 | 0.08 |
| follow_move | early | first seen late | 175-140 | 55.6 | 3.4 | -4.4 | 0.21 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.1 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 47-40 | 54.0 | 17.1 | 50.6 | 0.4 |
| rlm_ratio | early | first seen late | 10-17 | 37.0 | -3.1 | -9.7 | 0.44 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.4 | 25.9 | 0.46 |
| money_level | early | <1k bets | 282-185 | 60.4 | 1.3 | -5.3 | -0.22 |
| money_level | early | first seen late | 109-58 | 65.3 | 8.1 | 7.1 | 0.25 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | -0.1 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.7 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.8 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 233-199 | 53.9 | 4.7 | 3.8 | 0.12 |
| sharp_gap | early | first seen late | 80-79 | 50.3 | 3.0 | 5.7 | 0.35 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.2 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.7 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 163-148 | 52.4 | 2.4 | 3.4 | 0.29 |
| money_moving | early | first seen late | 66-38 | 63.5 | 13.5 | 18.7 | -0.09 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.6 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 37-40 | 48.1 | -0.1 | -9.5 | 0.14 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.6 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 586-602 | 49.3 | -2.1 | -9.9 | 0.46 |
| consensus_gap | early | first seen late | 82-104 | 44.1 | -4.8 | -13.6 | 0.25 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 39.0 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.5 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.4 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.1 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 22.0 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.5 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.8 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.4 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.6 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.3 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.4 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.4 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.4 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.9 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.6 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -51.9 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.8 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.8 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.4 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.1 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.8 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.4 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.8 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 93-76 | 55.0 | 0.9 | 0.8 | 0.92 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.6 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.4 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.9 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 94-64 | 59.5 | 2.5 | -1.0 | 0.17 |
| money_level+sharp_gap | early | <1k bets | 159-99 | 61.6 | 5.0 | -0.9 | -0.09 |
| money_moving+sharp_gap | early | <1k bets | 98-86 | 53.3 | 5.5 | 14.7 | 0.37 |
| follow_move+money_level | early | <1k bets | 136-59 | 69.7 | 9.6 | 6.1 | 0.07 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 11.1 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 80-61 | 56.7 | 6.9 | 22.2 | 0.63 |
| follow_move+sharp_gap | early | <1k bets | 119-75 | 61.3 | 12.4 | 23.1 | 0.36 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -4.0 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.7 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 8.9 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.9 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 72-94 | 43.4 | 6.9 | 14.6 | 0.35 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.7 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-36 | 51.4 | 14.9 | 45.7 | 0.1 |
| follow_move+rlm_ratio | early | <1k bets | 47-40 | 54.0 | 17.1 | 50.6 | 0.4 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-26 | 55.2 | 20.1 | 65.8 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 47-40 | 54.0 | 17.1 | 50.6 | 0.4 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.7 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.7 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.7 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.4 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.2 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.3 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.4 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.1 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.2 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.7 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 6.5 | 11.9 | 1.45 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.3 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.1 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.2 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.1 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.1 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 23-17 | 57.5 | 21.2 | 95.6 | 0.92 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 11.9 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 15.9 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 13.9 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.2 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.7 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.1 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 25-15 | 62.5 | 2.2 | -4.7 | 0.58 |
| consensus_gap+money_moving | early | first seen late | 13-13 | 50.0 | 7.5 | 4.4 | 0.08 |
| consensus_gap+pin_value | early | first seen late | 18-23 | 43.9 | -2.7 | -18.2 | 0.46 |
| follow_move+rlm_quiet | early | first seen late | 14-27 | 34.1 | -7.5 | -20.7 | 0.13 |
| follow_move+rlm_ratio | early | first seen late | 10-17 | 37.0 | -3.1 | -9.7 | 0.44 |
| follow_move+sharp_gap | early | first seen late | 40-29 | 58.0 | 8.3 | 4.7 | 0.36 |
| money_level+money_moving | early | first seen late | 46-20 | 69.7 | 14.7 | 19.8 | -0.1 |
| money_level+pin_value | early | first seen late | 11-9 | 55.0 | 5.4 | 3.2 | 0.45 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 3-12 | 20.0 | -16.5 | -27.9 | 0.43 |
| rlm_quiet+sharp_gap | early | first seen late | 5-13 | 27.8 | -11.0 | -18.5 | 0.58 |
| rlm_ratio+sharp_gap | early | first seen late | 10-17 | 37.0 | -3.1 | -9.7 | 0.44 |
| money_level+sharp_gap | early | first seen late | 60-37 | 61.9 | 8.9 | 10.6 | 0.47 |
| money_moving+sharp_gap | early | first seen late | 39-24 | 61.9 | 14.9 | 24.9 | 0.18 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.7 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 6-4 | 60.0 | 16.8 | 57.2 | 0.54 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.7 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 6-3 | 66.7 | 24.3 | 76.0 | 0.71 |
| pin_value+sharp_gap | early | first seen late | 13-8 | 61.9 | 12.1 | 16.6 | 0.1 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -49.9 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 22-21 | 51.2 | -3.1 | -14.5 | 0.95 |
| consensus_gap+rlm_quiet | early | first seen late | 3-5 | 37.5 | -9.4 | -29.7 | 1.52 |
| follow_move+pin_value | early | first seen late | 17-18 | 48.6 | -0.3 | -9.2 | -0.09 |
| pin_value+rlm_quiet | early | first seen late | 2-6 | 25.0 | -22.2 | -53.2 | -0.25 |
| consensus_gap+sharp_gap | early | first seen late | 16-24 | 40.0 | -2.7 | 11.1 | 0.92 |
| follow_move+money_level | early | first seen late | 56-27 | 67.5 | 9.1 | 2.5 | 0.28 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.7 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 28-11 | 71.8 | 18.1 | 13.5 | -0.12 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.2 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 4-0 | 100.0 | 51.0 | 91.4 | 0.25 |
| money_delta+rlm_quiet | early | first seen late | 2-0 | 100.0 | 50.9 | 89.2 | 0.5 |
| money_moving+rlm_quiet | early | first seen late | 1-3 | 25.0 | -13.1 | -54.2 | 1.52 |
| money_moving+rlm_ratio | early | first seen late | 4-6 | 40.0 | 1.4 | -21.9 | 1.06 |
| consensus_gap+rlm_ratio | early | first seen late | 2-3 | 40.0 | -5.5 | -24.4 | 1.26 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -18.0 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.9 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.7 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.2 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.4 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.2 | -100.0 | -2.7 |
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
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -1.4 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.4 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -5.0 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.1 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.4 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -2.0 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.6 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 3.1 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -44.8 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.4 | -23.3 | 0.99 |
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
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.5 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.8 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.3 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.9 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.8 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.4 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.4 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.4 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.2 | -100.0 | 0.0 |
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
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 19.1 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.4 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.2 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 4.0 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.5 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 28.0 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.7 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.9 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.5 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.8 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.8 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -25.9 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 6.1 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.2 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.2 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 49.9 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.6 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.5 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 39.1 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.6 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 49.9 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.4 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.0 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | -0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.6 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -1.0 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.2 | -100.0 | 1.1 |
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
| rlm_quiet | close | 1-3k bets | 298-445 | 40.1 | -0.6 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 130-190 | 40.6 | -0.5 | -11.0 |  |
| rlm_quiet | close | <1k bets | 85-100 | 45.9 | 4.4 | 8.4 |  |
| rlm_quiet | close | pin $1-2k | 180-220 | 45.0 | 1.5 | -0.4 |  |
| rlm_quiet | close | pin $2k+ | 138-202 | 40.6 | 4.5 | 0.1 |  |
| rlm_quiet | close | pin limit <$1k | 83-73 | 53.2 | 3.6 | 7.0 |  |
| pin_move | close | 1-3k bets | 632-580 | 52.1 | 3.3 | 3.0 |  |
| pin_move | close | 3k+ bets | 266-302 | 46.8 | -3.3 | -9.0 |  |
| pin_move | close | <1k bets | 128-107 | 54.5 | 4.8 | 11.3 |  |
| pin_move | close | pin $1-2k | 481-451 | 51.6 | 1.9 | 2.2 |  |
| pin_move | close | pin $2k+ | 379-393 | 49.1 | 0.5 | -2.8 |  |
| pin_move | close | pin limit <$1k | 166-148 | 52.9 | 2.9 | 3.2 |  |
| money_delta | close | 1-3k bets | 334-422 | 44.2 | 0.6 | -7.7 |  |
| money_delta | close | 3k+ bets | 156-194 | 44.6 | 1.3 | -4.4 |  |
| money_delta | close | <1k bets | 68-82 | 45.3 | 2.3 | 14.1 |  |
| money_delta | close | pin $1-2k | 203-227 | 47.2 | 2.1 | 1.1 |  |
| money_delta | close | pin $2k+ | 148-220 | 40.2 | 0.6 | -8.0 |  |
| money_delta | close | pin limit <$1k | 84-65 | 56.4 | 6.5 | 8.1 |  |
| pin_rlm | close | 1-3k bets | 158-208 | 43.2 | 2.8 | -1.2 |  |
| pin_rlm | close | 3k+ bets | 65-99 | 39.6 | -0.7 | -10.9 |  |
| pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.9 | 32.0 |  |
| pin_rlm | close | pin $1-2k | 118-143 | 45.2 | 2.3 | 5.8 |  |
| pin_rlm | close | pin $2k+ | 83-155 | 34.9 | 0.8 | -14.0 |  |
| pin_rlm | close | pin limit <$1k | 55-41 | 57.3 | 7.7 | 17.6 |  |
| follow_move | close | 1-3k bets | 967-935 | 50.8 | 1.6 | -3.5 |  |
| follow_move | close | 3k+ bets | 383-419 | 47.8 | -2.6 | -10.1 |  |
| follow_move | close | <1k bets | 248-203 | 55.0 | 4.6 | 4.4 |  |
| follow_move | close | pin $1-2k | 534-513 | 51.0 | 1.5 | -1.4 |  |
| follow_move | close | pin $2k+ | 462-429 | 51.9 | 2.2 | -0.5 |  |
| follow_move | close | pin limit <$1k | 194-178 | 52.2 | 2.0 | 1.2 |  |
| rlm_ratio | close | 1-3k bets | 220-299 | 42.4 | 1.1 | -4.6 |  |
| rlm_ratio | close | 3k+ bets | 80-136 | 37.0 | -4.3 | -20.0 |  |
| rlm_ratio | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| rlm_ratio | close | pin $1-2k | 141-157 | 47.3 | 3.9 | 6.3 |  |
| rlm_ratio | close | pin $2k+ | 79-135 | 36.9 | 1.8 | -9.8 |  |
| rlm_ratio | close | pin limit <$1k | 69-57 | 54.8 | 5.1 | 10.8 |  |
| money_level | close | 1-3k bets | 1282-937 | 57.8 | 1.9 | -3.3 |  |
| money_level | close | 3k+ bets | 509-438 | 53.7 | -1.9 | -7.0 |  |
| money_level | close | <1k bets | 305-214 | 58.8 | 2.1 | -4.7 |  |
| money_level | close | pin $1-2k | 630-572 | 52.4 | -1.5 | -7.8 |  |
| money_level | close | pin $2k+ | 597-445 | 57.3 | -1.1 | -4.9 |  |
| money_level | close | pin limit <$1k | 216-213 | 50.3 | -0.1 | -4.8 |  |
| sharp_gap | close | 1-3k bets | 1023-1090 | 48.4 | 0.2 | -6.9 |  |
| sharp_gap | close | 3k+ bets | 397-519 | 43.3 | -4.0 | -13.8 |  |
| sharp_gap | close | <1k bets | 255-230 | 52.6 | 3.6 | 2.2 |  |
| sharp_gap | close | pin $1-2k | 534-611 | 46.6 | -1.2 | -5.7 |  |
| sharp_gap | close | pin $2k+ | 438-564 | 43.7 | -2.2 | -10.3 |  |
| sharp_gap | close | pin limit <$1k | 214-192 | 52.7 | 2.8 | 2.3 |  |
| money_moving | close | 1-3k bets | 1028-1091 | 48.5 | 0.2 | -6.7 |  |
| money_moving | close | 3k+ bets | 403-516 | 43.9 | -4.2 | -14.2 |  |
| money_moving | close | <1k bets | 249-230 | 52.0 | 3.2 | 2.2 |  |
| money_moving | close | pin $1-2k | 542-607 | 47.2 | -1.0 | -5.1 |  |
| money_moving | close | pin $2k+ | 448-556 | 44.6 | -1.4 | -9.0 |  |
| money_moving | close | pin limit <$1k | 212-198 | 51.7 | 1.8 | 0.6 |  |
| pin_value | close | 1-3k bets | 453-383 | 54.2 | 5.1 | 5.1 |  |
| pin_value | close | 3k+ bets | 157-185 | 45.9 | -3.7 | -11.8 |  |
| pin_value | close | <1k bets | 98-79 | 55.4 | 6.4 | 11.6 |  |
| pin_value | close | pin $1-2k | 339-312 | 52.1 | 2.8 | 0.4 |  |
| pin_value | close | pin $2k+ | 201-204 | 49.6 | 1.2 | 0.3 |  |
| pin_value | close | pin limit <$1k | 170-132 | 56.3 | 6.2 | 6.7 |  |
| book_lag | close | 3k+ bets | 0-2 | 0.0 | -52.0 | -100.0 |  |
| consensus_gap | close | 1-3k bets | 350-286 | 55.0 | 1.7 | -6.9 |  |
| consensus_gap | close | 3k+ bets | 169-130 | 56.5 | 0.7 | -0.2 |  |
| consensus_gap | close | <1k bets | 78-81 | 49.1 | -4.3 | -10.4 |  |
| consensus_gap | close | pin $1-2k | 171-134 | 56.1 | 2.1 | 5.8 |  |
| consensus_gap | close | pin $2k+ | 201-136 | 59.6 | 1.5 | 3.5 |  |
| consensus_gap | close | pin limit <$1k | 50-45 | 52.6 | 3.1 | -0.2 |  |
| follow_move+pin_move | close | 1-3k bets | 459-431 | 51.6 | 2.9 | 2.0 |  |
| money_delta+money_moving | close | 1-3k bets | 250-348 | 41.8 | -0.5 | -10.3 |  |
| money_delta+sharp_gap | close | 1-3k bets | 249-346 | 41.8 | -0.4 | -10.1 |  |
| money_moving+sharp_gap | close | 1-3k bets | 999-1066 | 48.4 | 0.2 | -6.6 |  |
| consensus_gap+money_level | close | 1-3k bets | 246-126 | 66.1 | 4.6 | 1.7 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 298-445 | 40.1 | -0.6 | -8.1 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 155-184 | 45.7 | 3.6 | 3.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 99-83 | 54.4 | 2.3 | -4.8 |  |
| follow_move+money_level | close | 1-3k bets | 530-371 | 58.8 | 3.1 | -1.0 |  |
| money_level+money_moving | close | 1-3k bets | 672-553 | 54.9 | 1.6 | -3.8 |  |
| money_level+sharp_gap | close | 1-3k bets | 669-554 | 54.7 | 1.5 | -4.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 143-134 | 51.6 | 0.2 | -8.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 86-59 | 59.3 | 7.7 | 13.7 |  |
| consensus_gap+pin_value | close | 1-3k bets | 112-92 | 54.9 | 7.0 | 7.6 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 145-134 | 52.0 | 0.7 | -7.7 |  |
| follow_move+money_moving | close | 1-3k bets | 498-522 | 48.8 | 1.3 | -3.3 |  |
| follow_move+pin_value | close | 1-3k bets | 168-118 | 58.7 | 8.8 | 14.4 |  |
| follow_move+sharp_gap | close | 1-3k bets | 504-528 | 48.8 | 1.2 | -3.7 |  |
| money_level+pin_move | close | 1-3k bets | 320-255 | 55.7 | 2.5 | 1.0 |  |
| money_level+pin_value | close | 1-3k bets | 235-185 | 56.0 | 5.7 | 4.7 |  |
| money_moving+pin_move | close | 1-3k bets | 346-332 | 51.0 | 3.8 | 4.3 |  |
| money_moving+pin_value | close | 1-3k bets | 204-176 | 53.7 | 5.3 | 5.1 |  |
| pin_move+pin_value | close | 1-3k bets | 208-164 | 55.9 | 5.9 | 5.8 |  |
| pin_move+sharp_gap | close | 1-3k bets | 343-336 | 50.5 | 3.4 | 3.3 |  |
| pin_value+sharp_gap | close | 1-3k bets | 206-182 | 53.1 | 4.6 | 3.8 |  |
| follow_move+money_delta | close | 1-3k bets | 172-216 | 44.3 | 1.1 | -7.2 |  |
| money_delta+pin_move | close | 1-3k bets | 125-127 | 49.6 | 5.4 | 1.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 94-147 | 39.0 | -0.9 | -13.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 220-299 | 42.4 | 1.1 | -4.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 165-240 | 40.7 | 0.9 | -4.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 217-292 | 42.6 | 1.3 | -3.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 129-212 | 37.8 | -0.9 | -6.7 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 164-244 | 40.2 | 0.3 | -5.4 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 220-299 | 42.4 | 1.1 | -4.6 |  |
| money_delta+money_level | close | 1-3k bets | 89-88 | 50.3 | 2.5 | -2.2 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 18-38 | 32.1 | -5.5 | -35.1 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 20-22 | 47.6 | 8.8 | -3.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 109-166 | 39.6 | -1.4 | -13.2 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 16-20 | 44.4 | 5.1 | -6.2 |  |
| money_level+pin_rlm | close | 1-3k bets | 44-32 | 57.9 | 10.7 | 12.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 157-203 | 43.6 | 3.1 | -0.1 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 158-208 | 43.2 | 2.8 | -1.2 |  |
| money_level+rlm_ratio | close | 1-3k bets | 72-67 | 51.8 | 5.2 | 0.6 |  |
| consensus_gap+money_delta | close | 1-3k bets | 30-33 | 47.6 | 7.2 | 0.3 |  |
| follow_move+pin_rlm | close | 1-3k bets | 129-153 | 45.7 | 4.7 | 5.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 77-118 | 39.5 | -0.4 | -15.3 |  |
| pin_move+pin_rlm | close | 1-3k bets | 153-164 | 48.3 | 6.0 | 9.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 135-142 | 48.7 | 5.8 | 9.8 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 80-115 | 41.0 | 2.5 | 4.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 129-153 | 45.7 | 4.7 | 5.7 |  |
| money_delta+pin_value | close | 1-3k bets | 71-55 | 56.3 | 9.6 | 15.8 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 44-40 | 52.4 | 4.0 | 11.9 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 37-28 | 56.9 | 8.4 | 8.5 |  |
| pin_rlm+pin_value | close | 1-3k bets | 38-39 | 49.4 | 3.8 | -4.8 |  |
| money_level+money_moving | close | 3k+ bets | 240-263 | 47.7 | -5.5 | -14.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 230-260 | 46.9 | -5.6 | -14.2 |  |
| money_moving+sharp_gap | close | 3k+ bets | 383-499 | 43.4 | -4.2 | -14.1 |  |
| follow_move+money_delta | close | 3k+ bets | 63-103 | 38.0 | -4.9 | -18.2 |  |
| follow_move+money_level | close | 3k+ bets | 200-187 | 51.7 | -5.3 | -12.9 |  |
| follow_move+money_moving | close | 3k+ bets | 187-257 | 42.1 | -6.3 | -19.1 |  |
| follow_move+pin_move | close | 3k+ bets | 204-215 | 48.7 | -1.4 | -5.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 56-72 | 43.8 | 2.6 | -3.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 80-136 | 37.0 | -4.3 | -20.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 183-260 | 41.3 | -6.4 | -19.1 |  |
| money_delta+money_level | close | 3k+ bets | 31-50 | 38.3 | -7.6 | -24.0 |  |
| money_delta+money_moving | close | 3k+ bets | 117-159 | 42.4 | -0.1 | -6.6 |  |
| money_delta+pin_move | close | 3k+ bets | 49-67 | 42.2 | -2.9 | -6.7 |  |
| money_delta+pin_rlm | close | 3k+ bets | 37-51 | 42.0 | 1.7 | 0.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 40-69 | 36.7 | -4.2 | -16.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 115-155 | 42.6 | 0.3 | -6.0 |  |
| money_level+pin_move | close | 3k+ bets | 128-133 | 49.0 | -5.8 | -13.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -5.2 | -24.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 14-30 | 31.8 | -14.5 | -38.7 |  |
| money_moving+pin_move | close | 3k+ bets | 129-178 | 42.0 | -6.6 | -16.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 62-92 | 40.3 | -0.1 | -9.1 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 76-131 | 36.7 | -4.8 | -20.8 |  |
| pin_move+pin_rlm | close | 3k+ bets | 61-79 | 43.6 | 1.0 | -3.2 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 53-68 | 43.8 | 1.1 | -5.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 126-184 | 40.6 | -7.5 | -17.8 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 56-72 | 43.8 | 2.6 | -3.7 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 65-99 | 39.6 | -0.7 | -10.9 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 80-136 | 37.0 | -4.3 | -20.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 114-77 | 59.7 | -2.1 | -4.6 |  |
| consensus_gap+money_moving | close | 3k+ bets | 75-72 | 51.0 | -2.0 | -2.4 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 71-72 | 49.7 | -2.1 | -2.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 130-190 | 40.6 | -0.5 | -11.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 76-93 | 45.0 | 2.9 | -0.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 44-63 | 41.1 | 1.3 | -7.0 |  |
| money_level+pin_value | close | 3k+ bets | 73-95 | 43.5 | -7.2 | -18.6 |  |
| money_moving+pin_value | close | 3k+ bets | 70-99 | 41.4 | -7.6 | -18.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 71-101 | 41.3 | -7.9 | -18.4 |  |
| consensus_gap+follow_move | close | 3k+ bets | 69-48 | 59.0 | 0.1 | -1.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 51-47 | 52.0 | 2.5 | 4.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 69-116 | 37.3 | -3.8 | -19.0 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 71-119 | 37.4 | -3.4 | -18.5 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 39-54 | 41.9 | 2.9 | -3.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 58-98 | 37.2 | -2.3 | -16.8 |  |
| pin_move+pin_value | close | 3k+ bets | 79-91 | 46.5 | -3.3 | -12.3 |  |
| follow_move+pin_value | close | 3k+ bets | 55-63 | 46.6 | -3.3 | -11.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 23-16 | 59.0 | 19.1 | 36.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 51-44 | 53.7 | -2.5 | -5.9 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 14-15 | 48.3 | 5.9 | -6.7 |  |
| money_delta+pin_value | close | 3k+ bets | 32-37 | 46.4 | -1.6 | -6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | -4.5 | -16.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-12 | 40.0 | -2.4 | -24.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-8 | 55.6 | 14.1 | 8.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-17 | 51.4 | 3.3 | -2.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-15 | 48.3 | 0.7 | -8.1 |  |
| book_lag+money_delta | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
| book_lag+money_moving | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
| book_lag+sharp_gap | close | 3k+ bets | 0-1 | 0.0 | -52.0 | -100.0 |  |
| consensus_gap+money_level | close | <1k bets | 59-38 | 60.8 | -1.5 | -9.6 |  |
| consensus_gap+money_moving | close | <1k bets | 31-33 | 48.4 | -5.1 | -5.7 |  |
| consensus_gap+pin_value | close | <1k bets | 19-24 | 44.2 | -4.7 | 1.3 |  |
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
| follow_move+pin_rlm | close | <1k bets | 27-24 | 52.9 | 11.8 | 45.9 |  |
| follow_move+pin_value | close | <1k bets | 37-18 | 67.3 | 17.8 | 29.0 |  |
| follow_move+rlm_ratio | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| money_delta+money_moving | close | <1k bets | 50-68 | 42.4 | 0.8 | 15.5 |  |
| money_delta+pin_move | close | <1k bets | 13-21 | 38.2 | -6.5 | 11.6 |  |
| money_delta+pin_rlm | close | <1k bets | 11-20 | 35.5 | -5.7 | 10.2 |  |
| money_delta+pin_value | close | <1k bets | 14-5 | 73.7 | 26.4 | 77.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-28 | 47.2 | 6.0 | 20.1 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-30 | 45.5 | 3.0 | 15.1 |  |
| money_delta+sharp_gap | close | <1k bets | 50-68 | 42.4 | 0.8 | 15.5 |  |
| money_moving+pin_move | close | <1k bets | 60-51 | 54.1 | 6.5 | 21.6 |  |
| money_moving+pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.9 | 32.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 56-53 | 51.4 | 9.0 | 21.8 |  |
| pin_move+pin_rlm | close | <1k bets | 31-24 | 56.4 | 13.0 | 46.0 |  |
| pin_move+pin_value | close | <1k bets | 47-34 | 58.0 | 8.0 | 10.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 26-20 | 56.5 | 13.3 | 53.9 |  |
| pin_move+sharp_gap | close | <1k bets | 60-50 | 54.5 | 7.1 | 22.7 |  |
| pin_rlm+pin_value | close | <1k bets | 10-4 | 71.4 | 24.9 | 41.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 23-14 | 62.2 | 23.6 | 80.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 27-24 | 52.9 | 11.8 | 45.9 |  |
| pin_rlm+sharp_gap | close | <1k bets | 33-32 | 50.8 | 9.9 | 32.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.1 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 26.8 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 44-40 | 52.4 | 12.0 | 30.4 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 56-55 | 50.5 | 8.4 | 19.6 |  |
| consensus_gap+follow_move | close | <1k bets | 29-10 | 74.4 | 13.4 | 17.3 |  |
| consensus_gap+pin_move | close | <1k bets | 13-10 | 56.5 | 0.0 | 0.3 |  |
| follow_move+money_level | close | <1k bets | 131-65 | 66.8 | 8.6 | 6.6 |  |
| money_delta+money_level | close | <1k bets | 8-14 | 36.4 | -10.6 | -27.6 |  |
| money_level+pin_rlm | close | <1k bets | 6-8 | 42.9 | -4.9 | -18.7 |  |
| money_level+rlm_ratio | close | <1k bets | 10-11 | 47.6 | 1.1 | -8.0 |  |
| consensus_gap+money_delta | close | <1k bets | 7-8 | 46.7 | 5.8 | 65.5 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.2 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-4 | 33.3 | -5.7 | -37.0 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.0 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 149-186 | 44.5 | 0.4 | -1.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 147-184 | 44.4 | 0.5 | -1.1 |  |
| money_moving+sharp_gap | close | pin $1-2k | 520-590 | 46.8 | -1.1 | -4.8 |  |
| consensus_gap+follow_move | close | pin $1-2k | 67-38 | 63.8 | 8.0 | 10.3 |  |
| consensus_gap+money_level | close | pin $1-2k | 113-79 | 58.9 | 0.5 | -3.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 65-63 | 50.8 | -0.2 | 7.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 64-46 | 58.2 | 4.5 | 9.3 |  |
| consensus_gap+pin_value | close | pin $1-2k | 78-74 | 51.3 | 2.8 | 4.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 63-63 | 50.0 | -0.1 | 8.4 |  |
| follow_move+money_level | close | pin $1-2k | 277-222 | 55.5 | 1.5 | -2.2 |  |
| follow_move+money_moving | close | pin $1-2k | 292-294 | 49.8 | 1.9 | 1.0 |  |
| follow_move+pin_move | close | pin $1-2k | 349-342 | 50.5 | 1.0 | 0.5 |  |
| follow_move+pin_value | close | pin $1-2k | 131-105 | 55.5 | 5.5 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 292-299 | 49.4 | 1.6 | 0.2 |  |
| money_level+money_moving | close | pin $1-2k | 312-324 | 49.1 | -2.6 | -10.2 |  |
| money_level+pin_move | close | pin $1-2k | 239-214 | 52.8 | 0.1 | -3.4 |  |
| money_level+pin_value | close | pin $1-2k | 179-157 | 53.3 | 3.1 | -0.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 306-326 | 48.4 | -2.9 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 247-255 | 49.2 | 0.7 | 2.2 |  |
| money_moving+pin_value | close | pin $1-2k | 147-138 | 51.6 | 2.8 | 1.9 |  |
| pin_move+pin_value | close | pin $1-2k | 161-137 | 54.0 | 3.9 | 2.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 247-262 | 48.5 | 0.4 | 1.1 |  |
| pin_value+sharp_gap | close | pin $1-2k | 149-139 | 51.7 | 2.9 | 2.1 |  |
| follow_move+money_delta | close | pin $1-2k | 109-123 | 47.0 | 2.0 | 0.1 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 180-220 | 45.0 | 1.5 | -0.4 |  |
| money_delta+pin_move | close | pin $1-2k | 92-91 | 50.3 | 4.4 | 7.7 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 62-82 | 43.1 | 0.6 | -1.6 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 117-138 | 45.9 | 1.4 | 4.6 |  |
| follow_move+pin_rlm | close | pin $1-2k | 101-115 | 46.8 | 3.0 | 9.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 141-157 | 47.3 | 3.9 | 6.3 |  |
| pin_move+pin_rlm | close | pin $1-2k | 115-120 | 48.9 | 4.3 | 13.8 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 104-107 | 49.3 | 4.2 | 13.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 67-84 | 44.4 | 2.2 | 13.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 101-115 | 46.8 | 3.0 | 9.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 118-143 | 45.2 | 2.3 | 5.8 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 88-110 | 44.4 | 2.4 | 8.2 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 111-131 | 45.9 | 3.0 | 6.8 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 141-157 | 47.3 | 3.9 | 6.3 |  |
| money_delta+money_level | close | pin $1-2k | 53-51 | 51.0 | 3.5 | -1.4 |  |
| money_delta+pin_rlm | close | pin $1-2k | 62-80 | 43.7 | 1.0 | -0.6 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 69-89 | 43.7 | 0.6 | -1.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 27-26 | 50.9 | 4.7 | -0.9 |  |
| money_level+rlm_ratio | close | pin $1-2k | 37-34 | 52.1 | 5.9 | 0.6 |  |
| money_moving+pin_rlm | close | pin $1-2k | 116-135 | 46.2 | 2.9 | 8.3 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 139-149 | 48.3 | 4.4 | 8.5 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 114-127 | 47.3 | 4.0 | 9.4 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-13 | 50.0 | 6.7 | -3.5 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 33-41 | 44.6 | -4.3 | -14.4 |  |
| money_delta+pin_value | close | pin $1-2k | 54-40 | 57.4 | 9.6 | 19.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 19-10 | 65.5 | 22.8 | 85.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 10-5 | 66.7 | 22.6 | 30.4 |  |
| pin_rlm+pin_value | close | pin $1-2k | 29-28 | 50.9 | 3.9 | -1.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-23 | 52.1 | 3.3 | -0.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 9-7 | 56.2 | 13.2 | 15.1 |  |
| follow_move+pin_move | close | pin $2k+ | 289-275 | 51.2 | 2.7 | 1.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 138-74 | 65.1 | -1.2 | -1.1 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 138-202 | 40.6 | 4.5 | 0.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 101-130 | 43.7 | 6.7 | 5.5 |  |
| money_level+money_moving | close | pin $2k+ | 304-291 | 51.1 | -2.2 | -6.8 |  |
| money_level+sharp_gap | close | pin $2k+ | 298-295 | 50.3 | -2.9 | -7.7 |  |
| money_moving+sharp_gap | close | pin $2k+ | 435-552 | 44.1 | -1.8 | -9.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 65-53 | 55.1 | 7.4 | 12.1 |  |
| follow_move+money_level | close | pin $2k+ | 243-163 | 59.9 | -0.1 | -2.9 |  |
| follow_move+money_moving | close | pin $2k+ | 199-247 | 44.6 | -0.7 | -8.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 192-248 | 43.6 | -1.4 | -9.6 |  |
| money_level+pin_move | close | pin $2k+ | 187-145 | 56.3 | -0.4 | -2.8 |  |
| money_moving+pin_move | close | pin $2k+ | 188-223 | 45.7 | 0.1 | -5.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 184-226 | 44.9 | -0.7 | -6.8 |  |
| money_delta+money_level | close | pin $2k+ | 38-43 | 46.9 | 1.1 | -5.7 |  |
| money_delta+money_moving | close | pin $2k+ | 110-184 | 37.4 | -0.3 | -9.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 110-182 | 37.7 | -0.0 | -9.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 72-80 | 47.4 | -5.1 | -7.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 70-81 | 46.4 | -5.7 | -8.3 |  |
| money_level+pin_value | close | pin $2k+ | 83-88 | 48.5 | -2.1 | -9.9 |  |
| money_moving+pin_value | close | pin $2k+ | 89-107 | 45.4 | -1.9 | -6.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 89-110 | 44.7 | -2.8 | -8.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -4.8 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 24-19 | 55.8 | 10.8 | 7.6 |  |
| money_moving+pin_rlm | close | pin $2k+ | 83-152 | 35.3 | 1.5 | -12.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 83-155 | 34.9 | 0.8 | -14.0 |  |
| follow_move+money_delta | close | pin $2k+ | 65-100 | 39.4 | 0.4 | -10.6 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 79-135 | 36.9 | 1.8 | -9.8 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 37-74 | 33.3 | -1.9 | -16.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 79-134 | 37.1 | 2.1 | -9.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 79-135 | 36.9 | 1.8 | -9.8 |  |
| money_level+rlm_ratio | close | pin $2k+ | 26-29 | 47.3 | 2.8 | -7.5 |  |
| consensus_gap+follow_move | close | pin $2k+ | 65-36 | 64.4 | 3.0 | 4.8 |  |
| consensus_gap+pin_move | close | pin $2k+ | 63-45 | 58.3 | 2.9 | 5.1 |  |
| follow_move+pin_value | close | pin $2k+ | 56-46 | 54.9 | 5.8 | 13.4 |  |
| pin_move+pin_value | close | pin $2k+ | 88-89 | 49.7 | 0.4 | -6.4 |  |
| follow_move+pin_rlm | close | pin $2k+ | 69-102 | 40.4 | 6.3 | 0.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 69-102 | 40.4 | 6.3 | 0.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 15-18 | 45.5 | -0.7 | 17.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 65-113 | 36.5 | 3.7 | -6.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 64-113 | 36.2 | 3.0 | -7.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 40-70 | 36.4 | 1.6 | -10.5 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 49-96 | 33.8 | 3.0 | -7.9 |  |
| money_delta+pin_move | close | pin $2k+ | 59-95 | 38.3 | -2.3 | -11.9 |  |
| money_delta+pin_rlm | close | pin $2k+ | 37-87 | 29.8 | -3.7 | -22.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 75-106 | 41.4 | 5.6 | 0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 67-88 | 43.2 | 6.7 | 3.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 47-82 | 36.4 | 5.3 | -0.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-25 | 37.5 | 0.1 | -9.8 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-12 | 40.0 | 1.9 | -14.2 |  |
| money_delta+pin_value | close | pin $2k+ | 32-44 | 42.1 | -2.7 | -4.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.6 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 12-11 | 52.2 | 7.7 | 1.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 17-20 | 45.9 | 3.6 | -11.4 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 23-15 | 60.5 | 11.0 | 14.6 |  |
| consensus_gap+money_level | close | pin limit <$1k | 27-30 | 47.4 | -2.7 | -11.0 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 27-30 | 47.4 | -1.9 | -9.9 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 40-36 | 52.6 | 2.9 | -0.5 |  |
| follow_move+money_level | close | pin limit <$1k | 101-94 | 51.8 | 1.3 | -2.4 |  |
| follow_move+money_moving | close | pin limit <$1k | 115-104 | 52.5 | 2.5 | 3.7 |  |
| follow_move+pin_value | close | pin limit <$1k | 73-49 | 59.8 | 9.6 | 13.6 |  |
| money_level+money_moving | close | pin limit <$1k | 99-96 | 50.8 | 0.5 | -3.5 |  |
| money_level+pin_value | close | pin limit <$1k | 98-81 | 54.7 | 4.5 | 3.4 |  |
| money_moving+pin_value | close | pin limit <$1k | 86-63 | 57.7 | 7.7 | 9.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 113-108 | 51.1 | 1.1 | 1.0 |  |
| money_level+pin_move | close | pin limit <$1k | 89-83 | 51.7 | 1.4 | -1.8 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 202-184 | 52.3 | 2.4 | 1.9 |  |
| pin_move+pin_value | close | pin limit <$1k | 85-64 | 57.0 | 6.9 | 8.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 83-73 | 53.2 | 3.6 | 7.0 |  |
| money_moving+pin_move | close | pin limit <$1k | 100-86 | 53.8 | 3.8 | 6.6 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.6 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 23-22 | 51.1 | 1.6 | -3.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-4 | 60.0 | 12.4 | 15.5 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.7 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-4 | 63.6 | 15.8 | 22.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 26-30 | 46.4 | -2.8 | -11.6 |  |
| follow_move+money_delta | close | pin limit <$1k | 40-37 | 51.9 | 2.0 | -0.1 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 42-32 | 56.8 | 7.2 | 18.7 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 69-57 | 54.8 | 5.1 | 10.8 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 120-106 | 53.1 | 3.0 | 4.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 68-56 | 54.8 | 4.9 | 5.3 |  |
| money_delta+pin_move | close | pin limit <$1k | 36-29 | 55.4 | 5.5 | 6.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 26-22 | 54.2 | 4.3 | 4.3 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 28-17 | 62.2 | 12.8 | 20.0 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 34-32 | 51.5 | 1.6 | -0.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 67-56 | 54.5 | 4.6 | 4.6 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 53-40 | 57.0 | 7.4 | 17.2 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 54-39 | 58.1 | 8.7 | 19.4 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 65-54 | 54.6 | 5.0 | 10.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 55-41 | 57.3 | 7.7 | 17.6 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 47-36 | 56.6 | 7.3 | 17.6 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 43-35 | 55.1 | 5.6 | 15.1 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 98-85 | 53.6 | 3.6 | 6.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 28-17 | 62.2 | 13.4 | 35.7 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 42-32 | 56.8 | 7.2 | 18.7 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 55-41 | 57.3 | 7.7 | 17.6 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 49-36 | 57.6 | 8.3 | 19.4 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 56-42 | 57.1 | 7.7 | 17.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 69-57 | 54.8 | 5.1 | 10.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-13 | 70.5 | 20.5 | 34.4 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 29-11 | 72.5 | 22.6 | 38.5 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 23-12 | 65.7 | 15.8 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 86-67 | 56.2 | 6.2 | 6.8 |  |
| money_level+sharp_gap | close | pin limit <$1k | 98-92 | 51.6 | 1.2 | -2.4 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 20-12 | 62.5 | 12.6 | 19.3 |  |
| money_delta+money_level | close | pin limit <$1k | 10-19 | 34.5 | -16.2 | -33.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 10-12 | 45.5 | -5.4 | -13.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 15-18 | 45.5 | -5.1 | -13.1 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.2 | 8.8 | 0.33 |
| rlm_quiet | early | first seen late | 6-10 | 37.5 | -8.1 | -28.3 | 0.82 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.6 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.7 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.3 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -20.1 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.1 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 6.2 | 1.6 | 1.51 |
| money_delta | early | first seen late | 4-2 | 66.7 | 24.2 | 101.0 | 0.23 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -38.8 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -27.6 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.9 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 908-820 | 52.5 | 2.6 | -0.7 | 0.05 |
| follow_move | early | first seen late | 54-38 | 58.7 | 8.3 | 1.5 | 0.41 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.5 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 25-30 | 45.5 | 8.9 | 51.4 | 0.23 |
| rlm_ratio | early | first seen late | 3-9 | 25.0 | -13.6 | -51.8 | 1.42 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 18.9 | 29.9 | 0.29 |
| money_level | early | <1k bets | 185-116 | 61.5 | 2.5 | -2.8 | -0.1 |
| money_level | early | first seen late | 34-16 | 68.0 | 13.4 | 17.2 | -0.09 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -6.2 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.1 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.1 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 148-124 | 54.4 | 4.5 | 7.0 | 0.09 |
| sharp_gap | early | first seen late | 20-31 | 39.2 | -4.7 | -20.6 | 0.2 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -16.9 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.7 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -9.0 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 107-91 | 54.0 | 4.9 | 12.7 | 0.34 |
| money_moving | early | first seen late | 20-12 | 62.5 | 14.6 | 24.3 | 0.19 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 7-9 | 43.8 | -5.8 | -18.1 | -0.06 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.2 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.4 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.0 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 447-422 | 51.4 | -1.3 | -7.8 | 0.5 |
| consensus_gap | early | first seen late | 31-32 | 49.2 | -4.4 | -20.1 | 0.04 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.1 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 6.0 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.3 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 13.0 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.4 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.5 | 61.8 | 1.33 |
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
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.4 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.4 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.5 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.8 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.3 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.1 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.1 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.3 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.4 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.3 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.4 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.6 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.6 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.6 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 82-34 | 70.7 | 11.0 | 9.6 | 0.21 |
| follow_move+sharp_gap | early | <1k bets | 72-53 | 57.6 | 8.8 | 23.0 | 0.32 |
| money_level+sharp_gap | early | <1k bets | 106-63 | 62.7 | 6.0 | 0.9 | -0.02 |
| follow_move+money_moving | early | <1k bets | 48-39 | 55.2 | 7.2 | 32.4 | 0.6 |
| money_level+money_moving | early | <1k bets | 63-37 | 63.0 | 7.4 | 7.6 | 0.34 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -5.1 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 50-74 | 40.3 | 3.2 | 8.8 | 0.33 |
| follow_move+rlm_ratio | early | <1k bets | 25-30 | 45.5 | 8.9 | 51.4 | 0.23 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-21 | 46.2 | 11.7 | 66.6 | -0.09 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-28 | 45.1 | 8.3 | 46.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 25-30 | 45.5 | 8.9 | 51.4 | 0.23 |
| consensus_gap+follow_move | early | <1k bets | 75-51 | 59.5 | 4.0 | 8.3 | 0.96 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.6 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 15-12 | 55.6 | 21.3 | 120.2 | 1.27 |
| money_moving+sharp_gap | early | <1k bets | 67-53 | 55.8 | 8.8 | 28.9 | 0.44 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.2 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.5 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-9 | 40.0 | -1.2 | 9.1 | 1.16 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.6 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -13.7 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 6.2 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 8.9 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 4.0 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.4 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.6 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.4 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.6 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.5 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.7 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.3 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.5 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -38.8 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.4 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 18.4 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 36.2 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -27.6 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -27.6 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.9 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.8 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 6-10 | 37.5 | -8.1 | -28.3 | 0.82 |
| money_level+money_moving | early | first seen late | 12-6 | 66.7 | 15.6 | 31.7 | 0.14 |
| money_level+sharp_gap | early | first seen late | 15-12 | 55.6 | 7.0 | 11.8 | 0.09 |
| money_moving+sharp_gap | early | first seen late | 10-8 | 55.6 | 13.3 | 29.2 | 0.39 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.3 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 4-3 | 57.1 | 7.7 | 6.6 | -0.29 |
| follow_move+sharp_gap | early | first seen late | 12-12 | 50.0 | 4.4 | -11.8 | 0.69 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.1 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.3 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.9 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 1-2 | 33.3 | -16.6 | -36.4 | -1.0 |
| pin_value+sharp_gap | early | first seen late | 3-2 | 60.0 | 10.7 | 11.0 | 0.2 |
| rlm_quiet+sharp_gap | early | first seen late | 2-7 | 22.2 | -17.8 | -57.1 | 1.59 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -27.6 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-4 | 33.3 | -12.3 | -48.7 | -0.03 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.6 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 4-5 | 44.4 | 2.6 | -17.1 | 0.5 |
| follow_move+money_level | early | first seen late | 18-6 | 75.0 | 19.2 | 17.6 | 0.51 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 19.0 | 102.2 | 0.08 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 4-1 | 80.0 | 39.4 | 141.2 | 0.28 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.2 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-2 | 33.3 | -1.0 | -33.3 | -1.9 |
| consensus_gap+follow_move | early | first seen late | 9-6 | 60.0 | 2.8 | -2.9 | 1.33 |
| consensus_gap+money_level | early | first seen late | 10-2 | 83.3 | 22.4 | 28.3 | -0.42 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 39.8 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 4-5 | 44.4 | -4.5 | -18.0 | 0.56 |
| follow_move+money_moving | early | first seen late | 8-3 | 72.7 | 21.1 | 13.8 | 0.93 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 18.0 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 3-1 | 75.0 | 25.9 | 38.8 | 0.25 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.0 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.0 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.7 | 26.0 | 1.33 |
| follow_move+rlm_ratio | early | first seen late | 3-9 | 25.0 | -13.6 | -51.8 | 1.42 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -0.7 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.8 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 3-9 | 25.0 | -13.6 | -51.8 | 1.42 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 97.6 | 0.5 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 62.2 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 1-3 | 25.0 | -7.7 | -50.0 | 2.62 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 2-1 | 66.7 | 9.3 | 26.5 | 1.97 |
| rlm_quiet+rlm_ratio | early | first seen late | 1-6 | 14.3 | -22.8 | -72.7 | 1.9 |
| money_moving+rlm_quiet | early | first seen late | 0-1 | 0.0 | -27.6 | -100.0 | 7.8 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 50.2 | 95.2 | 1.0 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.6 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -18.1 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.6 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.9 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.8 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.2 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.9 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -28.2 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.4 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.2 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.5 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 18.4 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 16.5 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.2 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.7 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.5 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.6 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -72.4 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.7 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.6 | 23.6 | -0.53 |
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
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.8 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 34.8 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.3 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.6 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.7 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.2 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.7 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.5 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.6 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.8 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.3 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.2 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.0 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.7 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.1 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.6 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -27.6 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -27.6 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -27.6 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -27.6 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -27.6 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.6 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
