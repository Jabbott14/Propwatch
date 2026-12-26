# NCAAF scorecard

Generated 2026-12-26 21:59 UTC. 100 graded games (8 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 100 on or after it (forward).**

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
sample ran **53.0% favourites** (n=100) and **59.0% overs** (n=100) and **74.7% moneyline favourites** (n=99).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=100 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.4 | 11.6 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 91-83 | 52.3 | 52.2 | 0.1 | -4.44 | -2.6 | 0.23 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.5 | -10.5 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.6 | 4.2 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.1 | -46.1 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.8 | 0.4 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.5 | 8.2 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.4 | 11.6 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.2 | -6.9 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.3 | 24.7 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 43-32 | 57.3 | 55.6 | 1.7 | +2.6 | 3.5 | 0.3 | 50.7 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.4 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.1 | -16.0 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.5 | 3.0 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.8 | -41.8 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.0 | -59.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 39.2 | -0.8 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.2 | -24.9 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.4 | 3.5 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.3 | 12.2 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.7 | -11.2 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.3 | 24.7 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.0 | 32.3 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.0 | 41.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.0 | 41.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.4 | 6.6 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 103-88 | 53.9 | 51.3 | 2.6 | +2.22 | 1.2 |  |  | no edge shown yet |
| money_delta | both | 46-71 | 39.3 | 40.8 | -1.5 | -16.54 | -14.1 |  |  | DROP: below break-even |
| pin_rlm | both | 12-34 | 26.1 | 35.1 | -9.0 | -12.06 | -26.2 |  |  | DROP: below break-even |
| follow_move | both | 143-121 | 54.2 | 53.3 | 0.9 | -11.21 | -4.2 |  |  | no edge shown yet |
| rlm_ratio | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | DROP: below break-even |
| money_level | both | 178-116 | 60.5 | 58.6 | 1.9 | +12.15 | 4.1 |  |  | no edge shown yet |
| sharp_gap | both | 128-165 | 43.7 | 45.3 | -1.6 | -32.08 | -10.9 |  |  | no edge shown yet |
| money_moving | both | 132-162 | 44.9 | 46.7 | -1.8 | -33.48 | -11.4 |  |  | no edge shown yet |
| pin_value | both | 46-57 | 44.7 | 47.1 | -2.5 | -5.72 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 49-50 | 49.5 | 51.2 | -1.7 | -7.96 | -8.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-17 | 48.5 | 56.5 | -8.0 | -8.03 | -24.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 21-10 | 67.7 | 54.6 | 13.1 | +5.37 | 17.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 18-21 | 46.2 | 46.4 | -0.3 | +2.21 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 74-57 | 56.5 | 53.2 | 3.3 | +1.38 | 1.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-19 | 44.1 | 50.5 | -6.3 | -5.64 | -16.6 |  |  | no edge shown yet |
| money_level+money_moving | both | 93-80 | 53.8 | 54.2 | -0.4 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 89-78 | 53.3 | 53.2 | 0.1 | +1.76 | 1.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 125-158 | 44.2 | 45.8 | -1.6 | -31.9 | -11.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-26 | 51.9 | 49.7 | 2.2 | +2.41 | 4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 97-61 | 61.4 | 60.2 | 1.2 | +0.21 | 0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 64-75 | 46.0 | 47.7 | -1.7 | -10.94 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-54 | 41.3 | 39.6 | 1.7 | -6.71 | -7.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 67-45 | 59.8 | 57.5 | 2.3 | +2.38 | 2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 56-62 | 47.5 | 47.8 | -0.3 | -1.38 | -1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 33-19 | 63.5 | 62.3 | 1.2 | +0.98 | 1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 22-29 | 43.1 | 47.7 | -4.5 | -12.22 | -24.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 66-74 | 47.1 | 49.3 | -2.2 | -11.32 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 56-61 | 47.9 | 48.4 | -0.5 | -4.62 | -3.9 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-27 | 48.1 | 43.2 | 4.9 | +1.27 | 2.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-21 | 44.7 | 47.3 | -2.6 | -3.72 | -9.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-18 | 40.0 | 39.2 | 0.8 | -1.55 | -5.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 37-54 | 40.7 | 39.6 | 1.0 | -7.6 | -8.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-17 | 19.0 | 45.1 | -26.1 | -13.37 | -63.7 |  |  | keep collecting (21/30) |
| money_moving+rlm_ratio | both | 18-38 | 32.1 | 39.3 | -7.1 | -14.75 | -26.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.4 | 6.6 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 32.1 | 6.6 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 34.2 | 6.9 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 38.0 | -26.9 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 19-29 | 39.6 | 44.9 | -5.4 | -12.96 | -27.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.4 | -8.4 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.9 | 6.8 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 53.7 | -7.2 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-33 | 37.7 | 46.4 | -8.7 | -15.1 | -28.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 22-33 | 40.0 | 46.0 | -6.0 | -9.96 | -18.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.9 | 10.4 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 43.2 | -17.1 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-21 | 25.0 | 37.0 | -12.0 | -10.21 | -36.4 |  |  | keep collecting (28/30) |
| money_delta+pin_move | both | 18-27 | 40.0 | 41.1 | -1.1 | -3.02 | -6.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-18 | 33.3 | 35.1 | -1.7 | -2.37 | -8.8 |  |  | keep collecting (27/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.5 | 33.5 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-33 | 25.0 | 35.5 | -10.5 | -15.36 | -34.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-28 | 30.0 | 36.5 | -6.5 | -6.07 | -15.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-22 | 24.1 | 38.6 | -14.5 | -11.21 | -38.6 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.3 | 9.7 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-21 | 25.0 | 37.0 | -12.0 | -10.21 | -36.4 |  |  | keep collecting (28/30) |
| pin_rlm+sharp_gap | both | 12-34 | 26.1 | 35.1 | -9.0 | -12.06 | -26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.0 | -16.8 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-10 | 0.0 | 42.9 | -42.9 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.6 | -2.3 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-8 | 42.9 | 38.2 | 4.6 | +0.96 | 6.8 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.2 | 15.0 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-4 | 33.3 | 42.4 | -9.0 | -1.98 | -33.1 |  |  | keep collecting (6/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.3 | 8.1 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.7 | 6.5 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 34-21 | 61.8 | 53.1 | 8.7 | +6.7 | 12.2 |  |  | no edge shown yet |
| pin_move | spread | 37-32 | 53.6 | 50.9 | 2.7 | +1.22 | 1.8 |  |  | no edge shown yet |
| pin_move | total | 32-35 | 47.8 | 50.1 | -2.4 | -5.7 | -8.5 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.8 | 0.4 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-19 | 52.5 | 48.8 | 3.7 | -0.13 | -0.3 |  |  | no edge shown yet |
| money_delta | total | 14-24 | 36.8 | 45.7 | -8.9 | -11.22 | -29.5 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | keep collecting (12/30) |
| follow_move | moneyline | 59-37 | 61.5 | 58.8 | 2.7 | -3.67 | -3.8 |  |  | no edge shown yet |
| follow_move | spread | 44-36 | 55.0 | 50.9 | 4.1 | +3.85 | 4.8 |  |  | no edge shown yet |
| follow_move | total | 40-48 | 45.5 | 49.4 | -3.9 | -11.39 | -12.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | keep collecting (16/30) |
| money_level | moneyline | 71-27 | 72.4 | 68.7 | 3.8 | +3.62 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 53-43 | 55.2 | 50.8 | 4.4 | +5.29 | 5.5 |  |  | no edge shown yet |
| money_level | total | 54-46 | 54.0 | 56.3 | -2.3 | +3.25 | 3.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 29-66 | 30.5 | 32.0 | -1.5 | -22.84 | -24.0 |  |  | no edge shown yet |
| sharp_gap | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | no edge shown yet |
| sharp_gap | total | 47-52 | 47.5 | 53.4 | -5.9 | -9.35 | -9.4 |  |  | no edge shown yet |
| money_moving | moneyline | 33-63 | 34.4 | 36.6 | -2.2 | -24.3 | -25.3 |  |  | no edge shown yet |
| money_moving | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | no edge shown yet |
| money_moving | total | 47-52 | 47.5 | 53.4 | -5.9 | -9.29 | -9.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-10 | 23.1 | 32.9 | -9.8 | +3.54 | 27.2 |  |  | keep collecting (13/30) |
| pin_value | spread | 24-24 | 50.0 | 50.0 | 0.0 | -3.32 | -6.9 |  |  | no edge shown yet |
| pin_value | total | 19-23 | 45.2 | 48.3 | -3.0 | -5.95 | -14.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-28 | 48.1 | 51.8 | -3.7 | -6.16 | -11.4 |  |  | no edge shown yet |
| consensus_gap | spread | 18-13 | 58.1 | 49.5 | 8.5 | +2.62 | 8.5 |  |  | no edge shown yet |
| consensus_gap | total | 5-9 | 35.7 | 52.6 | -16.9 | -4.42 | -31.6 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.9 | 0.1 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.4 | -0.6 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-18 | 37.9 | 44.0 | -6.1 | -10.92 | -37.7 |  |  | keep collecting (29/30) |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.2 | 6.3 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 47-15 | 75.8 | 70.8 | 5.1 | +0.73 | 1.2 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 17-21 | 44.7 | 43.5 | 1.2 | -2.83 | -7.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 28-15 | 65.1 | 58.6 | 6.5 | +1.61 | 3.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 18-13 | 58.1 | 57.2 | 0.9 | -1.21 | -3.9 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 24-7 | 77.4 | 68.4 | 9.1 | +1.38 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 12-15 | 44.4 | 38.1 | 6.4 | +1.57 | 5.8 |  |  | keep collecting (27/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.3 | 8.1 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-21 | 40.0 | 36.6 | 3.4 | -2.29 | -6.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.3 | 16.9 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.3 | 14.7 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.3 | -5.3 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-18 | 30.8 | 38.6 | -7.8 | -11.66 | -44.8 |  |  | keep collecting (26/30) |
| money_level+sharp_gap | moneyline | 13-10 | 56.5 | 51.1 | 5.4 | +0.75 | 3.3 |  |  | keep collecting (23/30) |
| money_moving+sharp_gap | moneyline | 27-60 | 31.0 | 32.6 | -1.6 | -22.82 | -26.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.3 | 10.5 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.4 | -0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.3 | 37.2 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.1 | 17.1 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.2 | -3.2 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.3 | 15.9 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.2 | 6.8 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.6 | 5.7 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.3 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.8 | 6.9 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 11-15 | 42.3 | 34.8 | 7.5 | +4.98 | 19.1 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.3 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.2 | -30.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 31.4 | -6.4 | +3.24 | 40.5 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.3 | 10.5 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.3 | -25.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.8 | -11.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.3 | -18.0 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.2 | -35.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.2 | -24.9 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.7 | -74.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.3 | 74.7 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.3 | 74.7 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 8-3 | 72.7 | 50.8 | 21.9 | +3.92 | 35.7 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 13-8 | 61.9 | 49.6 | 12.3 | +3.15 | 15.0 |  |  | keep collecting (21/30) |
| follow_move+pin_move | spread | 27-18 | 60.0 | 51.1 | 8.9 | +6.44 | 14.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.0 | -1.0 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 39-32 | 54.9 | 50.4 | 4.5 | +3.4 | 4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 39-32 | 54.9 | 50.4 | 4.5 | +3.4 | 4.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.4 | 2.5 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 29-20 | 59.2 | 51.3 | 7.9 | +6.32 | 12.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 28-23 | 54.9 | 50.8 | 4.1 | +2.29 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-23 | 54.9 | 50.8 | 4.1 | +2.29 | 4.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-8 | 50.0 | 49.6 | 0.4 | -0.67 | -4.2 |  |  | keep collecting (16/30) |
| money_delta+money_moving | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 9-5 | 64.3 | 50.4 | 13.9 | +2.79 | 19.9 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 7-6 | 53.8 | 49.3 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 7-6 | 53.8 | 49.3 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.0 | -22.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.0 | 1.4 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 23-19 | 54.8 | 51.6 | 3.2 | +1.72 | 4.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 25-20 | 55.6 | 50.7 | 4.8 | +2.41 | 5.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 25-20 | 55.6 | 50.7 | 4.8 | +2.41 | 5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.0 | 53.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.6 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.0 | 53.0 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.8 | -8.8 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.0 | 28.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.0 | -15.7 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.2 | 31.8 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.0 | 3.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.7 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-26 | 44.7 | 55.6 | -10.9 | -6.84 | -14.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-24 | 44.2 | 49.8 | -5.6 | -6.67 | -15.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-31 | 41.5 | 52.2 | -10.7 | -10.94 | -20.6 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 11-15 | 42.3 | 47.9 | -5.6 | -5.0 | -19.2 |  |  | keep collecting (26/30) |
| money_level+pin_move | total | 20-19 | 51.3 | 55.3 | -4.0 | -0.72 | -1.8 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-36 | 50.7 | 56.5 | -5.8 | -2.4 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-27 | 42.6 | 52.1 | -9.6 | -8.77 | -18.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.7 | 6.5 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-35 | 50.7 | 56.7 | -6.0 | -2.23 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-51 | 47.4 | 53.4 | -6.0 | -9.18 | -9.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.0 | -16.1 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.0 | -12.6 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.0 | -12.6 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-12 | 36.8 | 44.8 | -7.9 | -5.54 | -29.1 |  |  | keep collecting (19/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.8 | -31.8 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 3-7 | 30.0 | 51.8 | -21.8 | -4.18 | -41.8 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 21-30 | 41.2 | 52.3 | -11.1 | -10.77 | -21.1 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-8 | 38.5 | 47.9 | -9.5 | -3.63 | -27.9 |  |  | keep collecting (13/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.5 | -9.5 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-15 | 34.8 | 50.4 | -15.6 | -7.74 | -33.7 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | total | 9-15 | 37.5 | 50.0 | -12.5 | -6.91 | -28.8 |  |  | keep collecting (24/30) |
| money_delta+money_level | total | 6-9 | 40.0 | 51.8 | -11.8 | -3.6 | -24.0 |  |  | keep collecting (15/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 45.0 | -22.8 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-15 | 40.0 | 48.2 | -8.2 | -5.89 | -23.6 |  |  | keep collecting (25/30) |
| money_delta+pin_move | total | 2-10 | 16.7 | 42.5 | -25.8 | -8.21 | -68.5 |  |  | keep collecting (12/30) |
| money_moving+pin_move | total | 19-26 | 42.2 | 52.2 | -10.0 | -8.6 | -19.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.8 | 7.2 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| follow_move+rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-7 | 0.0 | 43.6 | -43.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 2-7 | 22.2 | 45.0 | -22.8 | -5.11 | -56.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-9 | 0.0 | 47.0 | -47.0 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-12 | 50.0 | 47.8 | 2.2 | -1.18 | -4.9 |  |  | keep collecting (24/30) |
| pin_rlm+pin_value | total | 1-5 | 16.7 | 41.0 | -24.3 | -4.14 | -69.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.0 | -7.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 41.0 | 30.4 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 42.3 | 7.7 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 41.0 | -3.5 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 42.3 | 7.7 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.0 | 16.0 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=0 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|

# Pooled (fit + forward together)

Kept for continuity. **Contaminated** — it mixes the games the engine was built
on with the games testing it. Use the forward table for any decision.

## EARLY  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.4 | 11.6 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 91-83 | 52.3 | 52.2 | 0.1 | -4.44 | -2.6 | 0.23 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.5 | -10.5 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.6 | 4.2 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.1 | -46.1 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.8 | 0.4 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.5 | 8.2 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.4 | 11.6 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.2 | -6.9 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.3 | 24.7 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 43-32 | 57.3 | 55.6 | 1.7 | +2.6 | 3.5 | 0.3 | 50.7 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.4 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.1 | -16.0 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.5 | 3.0 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.8 | -41.8 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.0 | -59.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 39.2 | -0.8 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.2 | -24.9 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.4 | 3.5 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.3 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.3 | -0.3 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.3 | 12.2 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.7 | -11.2 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.3 | 24.7 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.3 | -25.3 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.7 | -74.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.3 | -25.3 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.0 | 32.3 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.0 | 41.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.0 | 41.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.4 | 6.6 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 103-88 | 53.9 | 51.3 | 2.6 | +2.22 | 1.2 |  |  | no edge shown yet |
| money_delta | both | 46-71 | 39.3 | 40.8 | -1.5 | -16.54 | -14.1 |  |  | DROP: below break-even |
| pin_rlm | both | 12-34 | 26.1 | 35.1 | -9.0 | -12.06 | -26.2 |  |  | DROP: below break-even |
| follow_move | both | 143-121 | 54.2 | 53.3 | 0.9 | -11.21 | -4.2 |  |  | no edge shown yet |
| rlm_ratio | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | DROP: below break-even |
| money_level | both | 178-116 | 60.5 | 58.6 | 1.9 | +12.15 | 4.1 |  |  | no edge shown yet |
| sharp_gap | both | 128-165 | 43.7 | 45.3 | -1.6 | -32.08 | -10.9 |  |  | no edge shown yet |
| money_moving | both | 132-162 | 44.9 | 46.7 | -1.8 | -33.48 | -11.4 |  |  | no edge shown yet |
| pin_value | both | 46-57 | 44.7 | 47.1 | -2.5 | -5.72 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 49-50 | 49.5 | 51.2 | -1.7 | -7.96 | -8.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-17 | 48.5 | 56.5 | -8.0 | -8.03 | -24.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 21-10 | 67.7 | 54.6 | 13.1 | +5.37 | 17.3 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 18-21 | 46.2 | 46.4 | -0.3 | +2.21 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 74-57 | 56.5 | 53.2 | 3.3 | +1.38 | 1.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-19 | 44.1 | 50.5 | -6.3 | -5.64 | -16.6 |  |  | no edge shown yet |
| money_level+money_moving | both | 93-80 | 53.8 | 54.2 | -0.4 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 89-78 | 53.3 | 53.2 | 0.1 | +1.76 | 1.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 125-158 | 44.2 | 45.8 | -1.6 | -31.9 | -11.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-26 | 51.9 | 49.7 | 2.2 | +2.41 | 4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 97-61 | 61.4 | 60.2 | 1.2 | +0.21 | 0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 64-75 | 46.0 | 47.7 | -1.7 | -10.94 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-54 | 41.3 | 39.6 | 1.7 | -6.71 | -7.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 67-45 | 59.8 | 57.5 | 2.3 | +2.38 | 2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 56-62 | 47.5 | 47.8 | -0.3 | -1.38 | -1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 33-19 | 63.5 | 62.3 | 1.2 | +0.98 | 1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 22-29 | 43.1 | 47.7 | -4.5 | -12.22 | -24.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 66-74 | 47.1 | 49.3 | -2.2 | -11.32 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 56-61 | 47.9 | 48.4 | -0.5 | -4.62 | -3.9 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-27 | 48.1 | 43.2 | 4.9 | +1.27 | 2.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-21 | 44.7 | 47.3 | -2.6 | -3.72 | -9.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-18 | 40.0 | 39.2 | 0.8 | -1.55 | -5.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 37-54 | 40.7 | 39.6 | 1.0 | -7.6 | -8.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-17 | 19.0 | 45.1 | -26.1 | -13.37 | -63.7 |  |  | keep collecting (21/30) |
| money_moving+rlm_ratio | both | 18-38 | 32.1 | 39.3 | -7.1 | -14.75 | -26.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-40 | 32.2 | 38.6 | -6.4 | -15.07 | -25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.4 | 6.6 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 32.1 | 6.6 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 34.2 | 6.9 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 38.0 | -26.9 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 19-29 | 39.6 | 44.9 | -5.4 | -12.96 | -27.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.4 | -8.4 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.9 | 6.8 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 53.7 | -7.2 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-33 | 37.7 | 46.4 | -8.7 | -15.1 | -28.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 22-33 | 40.0 | 46.0 | -6.0 | -9.96 | -18.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.9 | 10.4 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 43.2 | -17.1 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-21 | 25.0 | 37.0 | -12.0 | -10.21 | -36.4 |  |  | keep collecting (28/30) |
| money_delta+pin_move | both | 18-27 | 40.0 | 41.1 | -1.1 | -3.02 | -6.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-18 | 33.3 | 35.1 | -1.7 | -2.37 | -8.8 |  |  | keep collecting (27/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.5 | 33.5 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-33 | 25.0 | 35.5 | -10.5 | -15.36 | -34.9 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-28 | 30.0 | 36.5 | -6.5 | -6.07 | -15.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-22 | 24.1 | 38.6 | -14.5 | -11.21 | -38.6 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.3 | 9.7 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-21 | 25.0 | 37.0 | -12.0 | -10.21 | -36.4 |  |  | keep collecting (28/30) |
| pin_rlm+sharp_gap | both | 12-34 | 26.1 | 35.1 | -9.0 | -12.06 | -26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.0 | -16.8 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-10 | 0.0 | 42.9 | -42.9 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.6 | -2.3 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-8 | 42.9 | 38.2 | 4.6 | +0.96 | 6.8 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.2 | 15.0 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-4 | 33.3 | 42.4 | -9.0 | -1.98 | -33.1 |  |  | keep collecting (6/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.3 | 8.1 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.7 | 6.5 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 34-21 | 61.8 | 53.1 | 8.7 | +6.7 | 12.2 |  |  | no edge shown yet |
| pin_move | spread | 37-32 | 53.6 | 50.9 | 2.7 | +1.22 | 1.8 |  |  | no edge shown yet |
| pin_move | total | 32-35 | 47.8 | 50.1 | -2.4 | -5.7 | -8.5 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.8 | 0.4 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-19 | 52.5 | 48.8 | 3.7 | -0.13 | -0.3 |  |  | no edge shown yet |
| money_delta | total | 14-24 | 36.8 | 45.7 | -8.9 | -11.22 | -29.5 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | keep collecting (12/30) |
| follow_move | moneyline | 59-37 | 61.5 | 58.8 | 2.7 | -3.67 | -3.8 |  |  | no edge shown yet |
| follow_move | spread | 44-36 | 55.0 | 50.9 | 4.1 | +3.85 | 4.8 |  |  | no edge shown yet |
| follow_move | total | 40-48 | 45.5 | 49.4 | -3.9 | -11.39 | -12.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | keep collecting (16/30) |
| money_level | moneyline | 71-27 | 72.4 | 68.7 | 3.8 | +3.62 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 53-43 | 55.2 | 50.8 | 4.4 | +5.29 | 5.5 |  |  | no edge shown yet |
| money_level | total | 54-46 | 54.0 | 56.3 | -2.3 | +3.25 | 3.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 29-66 | 30.5 | 32.0 | -1.5 | -22.84 | -24.0 |  |  | no edge shown yet |
| sharp_gap | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | no edge shown yet |
| sharp_gap | total | 47-52 | 47.5 | 53.4 | -5.9 | -9.35 | -9.4 |  |  | no edge shown yet |
| money_moving | moneyline | 33-63 | 34.4 | 36.6 | -2.2 | -24.3 | -25.3 |  |  | no edge shown yet |
| money_moving | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | no edge shown yet |
| money_moving | total | 47-52 | 47.5 | 53.4 | -5.9 | -9.29 | -9.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-10 | 23.1 | 32.9 | -9.8 | +3.54 | 27.2 |  |  | keep collecting (13/30) |
| pin_value | spread | 24-24 | 50.0 | 50.0 | 0.0 | -3.32 | -6.9 |  |  | no edge shown yet |
| pin_value | total | 19-23 | 45.2 | 48.3 | -3.0 | -5.95 | -14.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-28 | 48.1 | 51.8 | -3.7 | -6.16 | -11.4 |  |  | no edge shown yet |
| consensus_gap | spread | 18-13 | 58.1 | 49.5 | 8.5 | +2.62 | 8.5 |  |  | no edge shown yet |
| consensus_gap | total | 5-9 | 35.7 | 52.6 | -16.9 | -4.42 | -31.6 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.9 | 0.1 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.4 | -0.6 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-18 | 37.9 | 44.0 | -6.1 | -10.92 | -37.7 |  |  | keep collecting (29/30) |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.2 | 6.3 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 47-15 | 75.8 | 70.8 | 5.1 | +0.73 | 1.2 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 17-21 | 44.7 | 43.5 | 1.2 | -2.83 | -7.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 28-15 | 65.1 | 58.6 | 6.5 | +1.61 | 3.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 18-13 | 58.1 | 57.2 | 0.9 | -1.21 | -3.9 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 24-7 | 77.4 | 68.4 | 9.1 | +1.38 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 12-15 | 44.4 | 38.1 | 6.4 | +1.57 | 5.8 |  |  | keep collecting (27/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.3 | 8.1 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-21 | 40.0 | 36.6 | 3.4 | -2.29 | -6.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.3 | 16.9 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.3 | 14.7 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.3 | -5.3 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-18 | 30.8 | 38.6 | -7.8 | -11.66 | -44.8 |  |  | keep collecting (26/30) |
| money_level+sharp_gap | moneyline | 13-10 | 56.5 | 51.1 | 5.4 | +0.75 | 3.3 |  |  | keep collecting (23/30) |
| money_moving+sharp_gap | moneyline | 27-60 | 31.0 | 32.6 | -1.6 | -22.82 | -26.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.3 | 10.5 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.4 | -0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.3 | 37.2 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.1 | 17.1 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.2 | -3.2 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.3 | 15.9 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.2 | 6.8 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.6 | 5.7 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.3 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.8 | 6.9 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 11-15 | 42.3 | 34.8 | 7.5 | +4.98 | 19.1 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.3 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.2 | -30.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 31.4 | -6.4 | +3.24 | 40.5 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.3 | 10.5 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.3 | -25.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.8 | -11.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.3 | -18.0 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.2 | -35.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.2 | -24.9 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.7 | -74.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.3 | 24.7 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.3 | 74.7 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.3 | 74.7 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 8-3 | 72.7 | 50.8 | 21.9 | +3.92 | 35.7 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 13-8 | 61.9 | 49.6 | 12.3 | +3.15 | 15.0 |  |  | keep collecting (21/30) |
| follow_move+pin_move | spread | 27-18 | 60.0 | 51.1 | 8.9 | +6.44 | 14.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.0 | -1.0 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 39-32 | 54.9 | 50.4 | 4.5 | +3.4 | 4.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 39-32 | 54.9 | 50.4 | 4.5 | +3.4 | 4.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 52-47 | 52.5 | 49.8 | 2.7 | +0.1 | 0.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.4 | 2.5 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 29-20 | 59.2 | 51.3 | 7.9 | +6.32 | 12.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 28-23 | 54.9 | 50.8 | 4.1 | +2.29 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-23 | 54.9 | 50.8 | 4.1 | +2.29 | 4.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-8 | 50.0 | 49.6 | 0.4 | -0.67 | -4.2 |  |  | keep collecting (16/30) |
| money_delta+money_moving | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 9-5 | 64.3 | 50.4 | 13.9 | +2.79 | 19.9 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 7-6 | 53.8 | 49.3 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 7-6 | 53.8 | 49.3 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.0 | -22.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.0 | 1.4 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 23-19 | 54.8 | 51.6 | 3.2 | +1.72 | 4.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 25-20 | 55.6 | 50.7 | 4.8 | +2.41 | 5.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 25-20 | 55.6 | 50.7 | 4.8 | +2.41 | 5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.0 | 53.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.6 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.0 | 53.0 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.8 | -8.8 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.0 | 28.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.9 | 9.3 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.0 | -15.7 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.2 | 31.8 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.0 | 3.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.7 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-26 | 44.7 | 55.6 | -10.9 | -6.84 | -14.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-24 | 44.2 | 49.8 | -5.6 | -6.67 | -15.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-31 | 41.5 | 52.2 | -10.7 | -10.94 | -20.6 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 11-15 | 42.3 | 47.9 | -5.6 | -5.0 | -19.2 |  |  | keep collecting (26/30) |
| money_level+pin_move | total | 20-19 | 51.3 | 55.3 | -4.0 | -0.72 | -1.8 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-36 | 50.7 | 56.5 | -5.8 | -2.4 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-27 | 42.6 | 52.1 | -9.6 | -8.77 | -18.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.7 | 6.5 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-35 | 50.7 | 56.7 | -6.0 | -2.23 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-51 | 47.4 | 53.4 | -6.0 | -9.18 | -9.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.0 | -16.1 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.0 | -12.6 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.0 | -12.6 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-12 | 36.8 | 44.8 | -7.9 | -5.54 | -29.1 |  |  | keep collecting (19/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.8 | -31.8 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 3-7 | 30.0 | 51.8 | -21.8 | -4.18 | -41.8 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 21-30 | 41.2 | 52.3 | -11.1 | -10.77 | -21.1 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-8 | 38.5 | 47.9 | -9.5 | -3.63 | -27.9 |  |  | keep collecting (13/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.5 | -9.5 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-15 | 34.8 | 50.4 | -15.6 | -7.74 | -33.7 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | total | 9-15 | 37.5 | 50.0 | -12.5 | -6.91 | -28.8 |  |  | keep collecting (24/30) |
| money_delta+money_level | total | 6-9 | 40.0 | 51.8 | -11.8 | -3.6 | -24.0 |  |  | keep collecting (15/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 45.0 | -22.8 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-15 | 40.0 | 48.2 | -8.2 | -5.89 | -23.6 |  |  | keep collecting (25/30) |
| money_delta+pin_move | total | 2-10 | 16.7 | 42.5 | -25.8 | -8.21 | -68.5 |  |  | keep collecting (12/30) |
| money_moving+pin_move | total | 19-26 | 42.2 | 52.2 | -10.0 | -8.6 | -19.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.8 | 7.2 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| follow_move+rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-7 | 0.0 | 43.6 | -43.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 2-7 | 22.2 | 45.0 | -22.8 | -5.11 | -56.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-9 | 0.0 | 47.0 | -47.0 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 0-7 | 0.0 | 48.7 | -48.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | total | 1-11 | 8.3 | 45.5 | -37.2 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-13 | 18.8 | 45.5 | -26.8 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-12 | 50.0 | 47.8 | 2.2 | -1.18 | -4.9 |  |  | keep collecting (24/30) |
| pin_rlm+pin_value | total | 1-5 | 16.7 | 41.0 | -24.3 | -4.14 | -69.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.0 | -7.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 41.0 | 30.4 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 42.3 | 7.7 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 41.0 | -3.5 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 42.3 | 7.7 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.0 | 16.0 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.7 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.2 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.9 | 55.5 |  |
| pin_move | close | 3k+ bets | 100-87 | 53.5 | 2.0 | -0.0 |  |
| pin_move | close | pin $2k+ | 103-88 | 53.9 | 2.6 | 1.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.2 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-68 | 39.3 | -1.9 | -14.1 |  |
| money_delta | close | pin $2k+ | 37-62 | 37.4 | -2.7 | -16.3 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-33 | 25.0 | -10.5 | -28.2 |  |
| pin_rlm | close | pin $2k+ | 12-34 | 26.1 | -9.0 | -26.2 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.3 | 60.8 |  |
| follow_move | close | 3k+ bets | 136-120 | 53.1 | -0.1 | -6.3 |  |
| follow_move | close | pin $2k+ | 114-90 | 55.9 | 2.1 | -1.7 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| rlm_ratio | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.1 | 16.3 |  |
| money_level | close | 3k+ bets | 172-113 | 60.4 | 1.8 | 3.8 |  |
| money_level | close | pin $2k+ | 140-92 | 60.3 | 1.7 | 3.5 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 124-160 | 43.7 | -1.6 | -11.0 |  |
| sharp_gap | close | pin $2k+ | 95-136 | 41.1 | -3.9 | -15.3 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 128-157 | 44.9 | -1.9 | -11.4 |  |
| money_moving | close | pin $2k+ | 98-133 | 42.4 | -3.6 | -15.2 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 45-54 | 45.5 | -1.6 | -3.6 |  |
| pin_value | close | pin $2k+ | 46-57 | 44.7 | -2.5 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 49-49 | 50.0 | -1.5 | -7.1 |  |
| consensus_gap | close | pin $2k+ | 41-39 | 51.2 | -0.6 | -2.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.9 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.1 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.9 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.0 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.3 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.9 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.3 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 16-17 | 48.5 | -8.0 | -24.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 21-10 | 67.7 | 13.1 | 17.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 18-21 | 46.2 | -0.3 | 5.7 |  |
| follow_move+pin_move | close | 3k+ bets | 71-56 | 55.9 | 2.4 | -0.7 |  |
| follow_move+pin_value | close | 3k+ bets | 15-19 | 44.1 | -6.3 | -16.6 |  |
| money_level+money_moving | close | 3k+ bets | 90-78 | 53.6 | -0.6 | -0.5 |  |
| money_level+sharp_gap | close | 3k+ bets | 86-76 | 53.1 | -0.0 | 0.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 121-153 | 44.2 | -1.7 | -11.3 |  |
| pin_move+pin_value | close | 3k+ bets | 28-26 | 51.9 | 2.2 | 4.5 |  |
| follow_move+money_level | close | 3k+ bets | 92-60 | 60.5 | 0.4 | -1.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 60-74 | 44.8 | -2.9 | -10.5 |  |
| money_delta+money_moving | close | 3k+ bets | 36-52 | 40.9 | 0.9 | -7.9 |  |
| money_level+pin_move | close | 3k+ bets | 66-44 | 60.0 | 2.4 | 2.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 54-61 | 47.0 | -0.9 | -2.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 33-19 | 63.5 | 1.2 | 1.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 22-28 | 44.0 | -4.1 | -22.4 |  |
| follow_move+money_moving | close | 3k+ bets | 62-73 | 45.9 | -3.4 | -10.7 |  |
| money_moving+pin_move | close | 3k+ bets | 54-60 | 47.4 | -1.1 | -5.2 |  |
| follow_move+money_delta | close | 3k+ bets | 23-27 | 46.0 | 2.6 | -2.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| money_delta+money_level | close | 3k+ bets | 16-21 | 43.2 | -4.1 | -12.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-18 | 37.9 | -1.8 | -10.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-52 | 40.2 | 0.2 | -9.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-17 | 19.0 | -26.1 | -63.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-38 | 30.9 | -8.6 | -29.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.7 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.3 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.1 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -26.9 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 19-28 | 40.4 | -4.9 | -25.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.4 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 4.8 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.0 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-32 | 38.5 | -7.7 | -27.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-32 | 40.7 | -5.0 | -16.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.2 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -17.1 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-21 | 22.2 | -15.2 | -42.8 |  |
| money_delta+pin_move | close | 3k+ bets | 16-27 | 37.2 | -4.1 | -12.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-17 | 32.0 | -3.8 | -10.9 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.3 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-32 | 23.8 | -12.2 | -37.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-28 | 28.2 | -8.6 | -19.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-22 | 21.4 | -17.7 | -44.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.1 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-21 | 22.2 | -15.2 | -42.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-33 | 25.0 | -10.5 | -28.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.3 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-10 | 0.0 | -42.9 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.3 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-8 | 42.9 | 4.6 | 6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.0 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-4 | 33.3 | -9.0 | -33.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 12-11 | 52.2 | -6.4 | -13.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 21-10 | 67.7 | 13.1 | 17.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 18-21 | 46.2 | -0.3 | 5.7 |  |
| follow_move+pin_move | close | pin $2k+ | 74-57 | 56.5 | 3.3 | 1.1 |  |
| follow_move+pin_value | close | pin $2k+ | 15-19 | 44.1 | -6.3 | -16.6 |  |
| money_level+money_moving | close | pin $2k+ | 70-66 | 51.5 | -2.2 | -3.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 68-66 | 50.7 | -2.2 | -3.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 93-131 | 41.5 | -3.9 | -15.8 |  |
| pin_move+pin_value | close | pin $2k+ | 28-26 | 51.9 | 2.2 | 4.5 |  |
| follow_move+money_level | close | pin $2k+ | 78-46 | 62.9 | 2.3 | 2.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 49-60 | 45.0 | -3.0 | -10.1 |  |
| money_delta+money_moving | close | pin $2k+ | 30-46 | 39.5 | 0.9 | -8.5 |  |
| money_level+pin_move | close | pin $2k+ | 67-45 | 59.8 | 2.3 | 2.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 56-62 | 47.5 | -0.3 | -1.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 26-15 | 63.4 | 1.0 | 3.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 17-22 | 43.6 | -4.1 | -24.1 |  |
| follow_move+money_moving | close | pin $2k+ | 51-59 | 46.4 | -2.8 | -8.9 |  |
| money_moving+pin_move | close | pin $2k+ | 56-61 | 47.9 | -0.5 | -3.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.2 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.4 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -15.6 | -44.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 0.7 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.2 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 15-22 | 40.5 | -5.6 | -27.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.2 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-33 | 37.7 | -8.7 | -28.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-33 | 40.0 | -6.0 | -18.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.4 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-17 | 41.4 | -5.3 | -16.3 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -17.1 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-46 | 38.7 | 0.1 | -9.8 |  |
| follow_move+money_delta | close | pin $2k+ | 20-23 | 46.5 | 4.3 | 1.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-21 | 25.0 | -12.0 | -36.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-27 | 40.0 | -1.1 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-18 | 33.3 | -1.7 | -8.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.5 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | -4.2 | -13.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-33 | 25.0 | -10.5 | -34.9 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-28 | 30.0 | -6.5 | -15.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-22 | 24.1 | -14.5 | -38.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 9.7 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-21 | 25.0 | -12.0 | -36.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-34 | 26.1 | -9.0 | -26.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.5 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.6 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-10 | 0.0 | -42.9 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-14 | 6.7 | -38.4 | -87.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.3 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-8 | 42.9 | 4.6 | 6.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.0 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.4 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -9.0 | -33.1 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.6 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.1 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.9 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.9 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.7 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.8 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.2 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.4 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.0 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.2 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.9 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.7 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.8 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.6 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.5 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.2 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.7 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.7 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.7 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.0 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.3 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.7 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.2 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.9 | 55.5 |  |
| pin_move | close | 3k+ bets | 100-87 | 53.5 | 2.0 | -0.0 |  |
| pin_move | close | pin $2k+ | 103-88 | 53.9 | 2.6 | 1.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.2 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-68 | 39.3 | -1.9 | -14.1 |  |
| money_delta | close | pin $2k+ | 37-62 | 37.4 | -2.7 | -16.3 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-33 | 25.0 | -10.5 | -28.2 |  |
| pin_rlm | close | pin $2k+ | 12-34 | 26.1 | -9.0 | -26.2 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.3 | 60.8 |  |
| follow_move | close | 3k+ bets | 136-120 | 53.1 | -0.1 | -6.3 |  |
| follow_move | close | pin $2k+ | 114-90 | 55.9 | 2.1 | -1.7 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| rlm_ratio | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.1 | 16.3 |  |
| money_level | close | 3k+ bets | 172-113 | 60.4 | 1.8 | 3.8 |  |
| money_level | close | pin $2k+ | 140-92 | 60.3 | 1.7 | 3.5 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 124-160 | 43.7 | -1.6 | -11.0 |  |
| sharp_gap | close | pin $2k+ | 95-136 | 41.1 | -3.9 | -15.3 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 128-157 | 44.9 | -1.9 | -11.4 |  |
| money_moving | close | pin $2k+ | 98-133 | 42.4 | -3.6 | -15.2 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 45-54 | 45.5 | -1.6 | -3.6 |  |
| pin_value | close | pin $2k+ | 46-57 | 44.7 | -2.5 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 49-49 | 50.0 | -1.5 | -7.1 |  |
| consensus_gap | close | pin $2k+ | 41-39 | 51.2 | -0.6 | -2.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.9 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.1 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.9 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.0 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.3 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.9 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.3 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.9 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.7 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.7 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 16-17 | 48.5 | -8.0 | -24.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 21-10 | 67.7 | 13.1 | 17.3 |  |
| consensus_gap+pin_value | close | 3k+ bets | 18-21 | 46.2 | -0.3 | 5.7 |  |
| follow_move+pin_move | close | 3k+ bets | 71-56 | 55.9 | 2.4 | -0.7 |  |
| follow_move+pin_value | close | 3k+ bets | 15-19 | 44.1 | -6.3 | -16.6 |  |
| money_level+money_moving | close | 3k+ bets | 90-78 | 53.6 | -0.6 | -0.5 |  |
| money_level+sharp_gap | close | 3k+ bets | 86-76 | 53.1 | -0.0 | 0.6 |  |
| money_moving+sharp_gap | close | 3k+ bets | 121-153 | 44.2 | -1.7 | -11.3 |  |
| pin_move+pin_value | close | 3k+ bets | 28-26 | 51.9 | 2.2 | 4.5 |  |
| follow_move+money_level | close | 3k+ bets | 92-60 | 60.5 | 0.4 | -1.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 60-74 | 44.8 | -2.9 | -10.5 |  |
| money_delta+money_moving | close | 3k+ bets | 36-52 | 40.9 | 0.9 | -7.9 |  |
| money_level+pin_move | close | 3k+ bets | 66-44 | 60.0 | 2.4 | 2.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 54-61 | 47.0 | -0.9 | -2.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 33-19 | 63.5 | 1.2 | 1.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 22-28 | 44.0 | -4.1 | -22.4 |  |
| follow_move+money_moving | close | 3k+ bets | 62-73 | 45.9 | -3.4 | -10.7 |  |
| money_moving+pin_move | close | 3k+ bets | 54-60 | 47.4 | -1.1 | -5.2 |  |
| follow_move+money_delta | close | 3k+ bets | 23-27 | 46.0 | 2.6 | -2.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| money_delta+money_level | close | 3k+ bets | 16-21 | 43.2 | -4.1 | -12.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-18 | 37.9 | -1.8 | -10.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-52 | 40.2 | 0.2 | -9.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-17 | 19.0 | -26.1 | -63.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-38 | 30.9 | -8.6 | -29.3 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-40 | 31.0 | -7.8 | -28.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.7 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.3 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.1 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -26.9 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 19-28 | 40.4 | -4.9 | -25.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.4 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 4.8 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.0 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-32 | 38.5 | -7.7 | -27.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-32 | 40.7 | -5.0 | -16.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.2 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -17.1 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-21 | 22.2 | -15.2 | -42.8 |  |
| money_delta+pin_move | close | 3k+ bets | 16-27 | 37.2 | -4.1 | -12.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-17 | 32.0 | -3.8 | -10.9 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.3 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-32 | 23.8 | -12.2 | -37.4 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-28 | 28.2 | -8.6 | -19.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-22 | 21.4 | -17.7 | -44.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.1 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-21 | 22.2 | -15.2 | -42.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-33 | 25.0 | -10.5 | -28.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.3 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-10 | 0.0 | -42.9 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.3 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-8 | 42.9 | 4.6 | 6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.0 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-4 | 33.3 | -9.0 | -33.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 12-11 | 52.2 | -6.4 | -13.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 21-10 | 67.7 | 13.1 | 17.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 18-21 | 46.2 | -0.3 | 5.7 |  |
| follow_move+pin_move | close | pin $2k+ | 74-57 | 56.5 | 3.3 | 1.1 |  |
| follow_move+pin_value | close | pin $2k+ | 15-19 | 44.1 | -6.3 | -16.6 |  |
| money_level+money_moving | close | pin $2k+ | 70-66 | 51.5 | -2.2 | -3.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 68-66 | 50.7 | -2.2 | -3.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 93-131 | 41.5 | -3.9 | -15.8 |  |
| pin_move+pin_value | close | pin $2k+ | 28-26 | 51.9 | 2.2 | 4.5 |  |
| follow_move+money_level | close | pin $2k+ | 78-46 | 62.9 | 2.3 | 2.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 49-60 | 45.0 | -3.0 | -10.1 |  |
| money_delta+money_moving | close | pin $2k+ | 30-46 | 39.5 | 0.9 | -8.5 |  |
| money_level+pin_move | close | pin $2k+ | 67-45 | 59.8 | 2.3 | 2.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 56-62 | 47.5 | -0.3 | -1.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 26-15 | 63.4 | 1.0 | 3.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 17-22 | 43.6 | -4.1 | -24.1 |  |
| follow_move+money_moving | close | pin $2k+ | 51-59 | 46.4 | -2.8 | -8.9 |  |
| money_moving+pin_move | close | pin $2k+ | 56-61 | 47.9 | -0.5 | -3.9 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.2 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.4 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -15.6 | -44.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 0.7 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.2 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-33 | 21.4 | -15.8 | -45.4 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 15-22 | 40.5 | -5.6 | -27.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.2 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-33 | 37.7 | -8.7 | -28.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-33 | 40.0 | -6.0 | -18.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.4 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-17 | 41.4 | -5.3 | -16.3 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -17.1 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-46 | 38.7 | 0.1 | -9.8 |  |
| follow_move+money_delta | close | pin $2k+ | 20-23 | 46.5 | 4.3 | 1.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-21 | 25.0 | -12.0 | -36.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-27 | 40.0 | -1.1 | -6.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-18 | 33.3 | -1.7 | -8.8 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.5 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | -4.2 | -13.4 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-33 | 25.0 | -10.5 | -34.9 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-28 | 30.0 | -6.5 | -15.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-22 | 24.1 | -14.5 | -38.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 9.7 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-21 | 25.0 | -12.0 | -36.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-34 | 26.1 | -9.0 | -26.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.5 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.6 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-10 | 0.0 | -42.9 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-14 | 6.7 | -38.4 | -87.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.3 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-8 | 42.9 | 4.6 | 6.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.0 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.4 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -9.0 | -33.1 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.6 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.1 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.9 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.9 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.7 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.8 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.2 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.4 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.0 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.2 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.9 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.7 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.8 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.6 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.5 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.3 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.2 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.7 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.7 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.7 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.3 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.0 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.3 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
