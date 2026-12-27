# NCAAF scorecard

Generated 2026-12-27 01:35 UTC. 102 graded games (8 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 102 on or after it (forward).**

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
sample ran **52.9% favourites** (n=102) and **59.8% overs** (n=102) and **74.3% moneyline favourites** (n=101).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=102 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.6 | 11.4 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 92-83 | 52.6 | 52.0 | 0.6 | -3.4 | -1.9 | 0.1 | 45.7 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.4 | -10.4 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.9 | 3.9 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.4 | -46.4 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.9 | 0.3 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.8 | 7.8 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.6 | 11.4 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.0 | -6.6 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.7 | 24.3 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 44-32 | 57.9 | 55.1 | 2.8 | +3.64 | 4.8 | 0.01 | 50.0 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.4 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.8 | -15.8 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.8 | 2.7 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.9 | -41.9 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 39.4 | -1.0 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.6 | 3.3 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.7 | 11.8 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.4 | -10.9 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.7 | 24.3 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.0 | 32.4 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.8 | 40.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.8 | 40.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.2 | 6.7 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 105-92 | 53.3 | 51.4 | 1.9 | -0.71 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 46-72 | 39.0 | 40.8 | -1.8 | -17.54 | -14.9 |  |  | DROP: below break-even |
| pin_rlm | both | 12-36 | 25.0 | 35.4 | -10.4 | -14.06 | -29.3 |  |  | DROP: below break-even |
| follow_move | both | 145-125 | 53.7 | 53.2 | 0.5 | -14.14 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | DROP: below break-even |
| money_level | both | 181-119 | 60.3 | 58.7 | 1.6 | +11.1 | 3.7 |  |  | no edge shown yet |
| sharp_gap | both | 131-168 | 43.8 | 45.5 | -1.7 | -31.31 | -10.5 |  |  | no edge shown yet |
| money_moving | both | 135-165 | 45.0 | 46.9 | -1.9 | -32.71 | -10.9 |  |  | no edge shown yet |
| pin_value | both | 48-59 | 44.9 | 47.0 | -2.1 | -5.98 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 52-51 | 50.5 | 51.0 | -0.6 | -6.35 | -6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 17-17 | 50.0 | 56.3 | -6.3 | -7.17 | -21.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 22-10 | 68.8 | 54.6 | 14.1 | +6.23 | 19.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 20-22 | 47.6 | 46.4 | 1.2 | +2.95 | 7.0 |  |  | no edge shown yet |
| follow_move+pin_move | both | 76-61 | 55.5 | 53.2 | 2.3 | -1.55 | -1.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-20 | 42.9 | 50.1 | -7.2 | -6.64 | -19.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 95-82 | 53.7 | 54.4 | -0.8 | -0.97 | -0.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 91-80 | 53.2 | 53.5 | -0.2 | +0.83 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 128-161 | 44.3 | 46.0 | -1.7 | -31.13 | -10.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-27 | 50.9 | 49.4 | 1.5 | +1.41 | 2.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 99-64 | 60.7 | 60.1 | 0.6 | -1.72 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 66-78 | 45.8 | 48.0 | -2.2 | -12.87 | -8.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-55 | 40.9 | 39.8 | 1.1 | -7.71 | -8.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 69-48 | 59.0 | 57.6 | 1.3 | +0.45 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 58-65 | 47.2 | 48.1 | -0.9 | -3.31 | -2.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 34-19 | 64.2 | 62.0 | 2.2 | +1.85 | 3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 23-29 | 44.2 | 47.9 | -3.7 | -11.36 | -21.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 68-77 | 46.9 | 49.5 | -2.6 | -13.25 | -9.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 58-64 | 47.5 | 48.7 | -1.1 | -6.55 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 43.0 | 4.1 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-22 | 43.6 | 47.2 | -3.7 | -4.72 | -12.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.3 | -0.6 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 37-55 | 40.2 | 39.8 | 0.4 | -8.6 | -9.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-18 | 18.2 | 45.0 | -26.8 | -14.37 | -65.3 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | both | 18-40 | 31.0 | 39.4 | -8.3 | -16.75 | -28.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.2 | 6.7 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 32.2 | 6.5 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 34.2 | 6.9 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 38.1 | -27.0 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 20-29 | 40.8 | 45.3 | -4.5 | -12.09 | -24.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.6 | -8.6 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.9 | 6.8 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 53.9 | -7.4 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-34 | 37.0 | 46.4 | -9.4 | -16.1 | -29.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 22-34 | 39.3 | 45.9 | -6.6 | -10.96 | -19.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.9 | 10.4 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 43.1 | -17.1 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-23 | 23.3 | 37.4 | -14.1 | -12.21 | -40.7 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 18-28 | 39.1 | 41.0 | -1.9 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.4 | -3.2 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.4 | 33.6 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-35 | 23.9 | 35.8 | -11.9 | -17.36 | -37.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-30 | 28.6 | 36.8 | -8.2 | -8.07 | -19.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-24 | 22.6 | 38.8 | -16.3 | -13.21 | -42.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.5 | 9.5 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-23 | 23.3 | 37.4 | -14.1 | -12.21 | -40.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-36 | 25.0 | 35.4 | -10.4 | -14.06 | -29.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.2 | -17.0 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-11 | 0.0 | 42.8 | -42.8 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.9 | -2.5 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-9 | 40.0 | 38.2 | 1.8 | -0.04 | -0.3 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.9 | 15.2 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 41.9 | -13.3 | -2.98 | -42.6 |  |  | keep collecting (7/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.7 | 7.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 35-22 | 61.4 | 53.8 | 7.6 | +5.91 | 10.4 |  |  | no edge shown yet |
| pin_move | spread | 38-33 | 53.5 | 51.0 | 2.6 | +1.08 | 1.5 |  |  | no edge shown yet |
| pin_move | total | 32-37 | 46.4 | 49.9 | -3.5 | -7.7 | -11.2 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 28.2 | -0.0 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-19 | 52.5 | 48.8 | 3.7 | -0.13 | -0.3 |  |  | no edge shown yet |
| money_delta | total | 14-25 | 35.9 | 45.2 | -9.3 | -12.22 | -31.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.5 | -1.6 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | keep collecting (14/30) |
| follow_move | moneyline | 60-38 | 61.2 | 58.9 | 2.3 | -4.46 | -4.6 |  |  | no edge shown yet |
| follow_move | spread | 45-37 | 54.9 | 50.9 | 3.9 | +3.72 | 4.5 |  |  | no edge shown yet |
| follow_move | total | 40-50 | 44.4 | 49.1 | -4.7 | -13.39 | -14.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | keep collecting (18/30) |
| money_level | moneyline | 72-28 | 72.0 | 68.4 | 3.6 | +2.82 | 2.8 |  |  | no edge shown yet |
| money_level | spread | 54-44 | 55.1 | 50.8 | 4.3 | +5.15 | 5.3 |  |  | no edge shown yet |
| money_level | total | 55-47 | 53.9 | 56.7 | -2.8 | +3.13 | 3.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 31-66 | 32.0 | 32.7 | -0.8 | -19.93 | -20.5 |  |  | no edge shown yet |
| sharp_gap | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | no edge shown yet |
| sharp_gap | total | 47-54 | 46.5 | 53.4 | -6.9 | -11.35 | -11.2 |  |  | no edge shown yet |
| money_moving | moneyline | 35-63 | 35.7 | 37.1 | -1.4 | -21.39 | -21.8 |  |  | no edge shown yet |
| money_moving | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_moving | total | 47-54 | 46.5 | 53.4 | -6.9 | -11.29 | -11.2 |  |  | no edge shown yet |
| pin_value | moneyline | 3-11 | 21.4 | 32.7 | -11.2 | +2.54 | 18.1 |  |  | keep collecting (14/30) |
| pin_value | spread | 25-24 | 51.0 | 49.9 | 1.1 | -2.44 | -5.0 |  |  | no edge shown yet |
| pin_value | total | 20-24 | 45.5 | 48.2 | -2.8 | -6.08 | -13.8 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-29 | 47.3 | 51.3 | -4.1 | -7.16 | -13.0 |  |  | no edge shown yet |
| consensus_gap | spread | 20-13 | 60.6 | 49.6 | 11.1 | +4.36 | 13.2 |  |  | no edge shown yet |
| consensus_gap | total | 6-9 | 40.0 | 53.3 | -13.3 | -3.55 | -23.7 |  |  | keep collecting (15/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.7 | 0.3 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.0 | -0.3 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-18 | 37.9 | 44.1 | -6.2 | -10.92 | -37.7 |  |  | keep collecting (29/30) |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.1 | 6.4 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 48-16 | 75.0 | 70.5 | 4.5 | -0.07 | -0.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-21 | 46.2 | 44.4 | 1.8 | -2.62 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 29-16 | 64.4 | 59.2 | 5.3 | +0.82 | 1.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 19-13 | 59.4 | 57.6 | 1.8 | -1.0 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 25-8 | 75.8 | 68.4 | 7.4 | +0.59 | 1.8 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 13-15 | 46.4 | 39.6 | 6.8 | +1.77 | 6.3 |  |  | keep collecting (28/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.7 | 7.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 15-21 | 41.7 | 37.9 | 3.8 | -2.08 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.7 | 16.4 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.7 | 14.3 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.7 | -5.7 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.2 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-18 | 30.8 | 38.8 | -8.0 | -11.66 | -44.8 |  |  | keep collecting (26/30) |
| money_level+sharp_gap | moneyline | 14-10 | 58.3 | 52.0 | 6.3 | +0.96 | 4.0 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 29-60 | 32.6 | 33.4 | -0.8 | -19.91 | -22.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.7 | 10.2 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 27.1 | 2.7 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.8 | -0.6 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.7 | 36.8 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.5 | 16.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 27.1 | 2.7 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.7 | -3.7 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.7 | 15.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.6 | 6.4 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 28.1 | 5.3 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.7 | 19.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 29.2 | 6.5 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 12-15 | 44.4 | 36.5 | 7.9 | +5.18 | 19.2 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.7 | 19.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.5 | -1.6 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.6 | -30.6 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.1 | -8.9 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.7 | 10.2 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.7 | -25.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.6 | -20.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.2 | -12.0 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.7 | -18.4 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.4 | -35.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.3 | -74.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.2 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.7 | 74.3 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.7 | 74.3 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 4-5 | 44.4 | 51.0 | -6.5 | -1.5 | -16.7 |  |  | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 9-3 | 75.0 | 51.0 | 24.0 | +4.79 | 39.9 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | spread | 14-8 | 63.6 | 49.5 | 14.2 | +4.03 | 18.3 |  |  | keep collecting (22/30) |
| follow_move+pin_move | spread | 28-19 | 59.6 | 51.2 | 8.4 | +6.3 | 13.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.0 | -1.0 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 40-33 | 54.8 | 50.4 | 4.4 | +3.26 | 4.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 40-33 | 54.8 | 50.4 | 4.4 | +3.26 | 4.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.4 | 2.5 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 30-21 | 58.8 | 51.3 | 7.5 | +6.18 | 12.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 29-24 | 54.7 | 50.8 | 3.9 | +2.15 | 4.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 29-24 | 54.7 | 50.8 | 3.9 | +2.15 | 4.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-8 | 50.0 | 49.6 | 0.4 | -0.67 | -4.2 |  |  | keep collecting (16/30) |
| money_delta+money_moving | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.7 | -13.2 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 10-5 | 66.7 | 50.6 | 16.1 | +3.65 | 24.3 |  |  | keep collecting (15/30) |
| consensus_gap+money_moving | spread | 8-6 | 57.1 | 49.6 | 7.6 | +0.89 | 6.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 8-6 | 57.1 | 49.6 | 7.6 | +0.89 | 6.4 |  |  | keep collecting (14/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.1 | -27.1 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.1 | -22.1 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.1 | -27.1 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.0 | 1.4 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 24-20 | 54.5 | 51.6 | 2.9 | +1.58 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 26-21 | 55.3 | 50.8 | 4.5 | +2.27 | 4.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 26-21 | 55.3 | 50.8 | 4.5 | +2.27 | 4.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.6 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.1 | 52.9 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.8 | -8.8 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.1 | 27.9 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.6 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.0 | -15.7 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.2 | 31.8 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.1 | 2.9 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.7 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-27 | 43.8 | 55.7 | -12.0 | -7.84 | -16.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-26 | 42.2 | 49.3 | -7.1 | -8.67 | -19.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-33 | 40.0 | 52.0 | -12.0 | -12.94 | -23.5 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 11-16 | 40.7 | 47.5 | -6.7 | -6.0 | -22.2 |  |  | keep collecting (27/30) |
| money_level+pin_move | total | 20-20 | 50.0 | 55.4 | -5.4 | -1.72 | -4.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-37 | 50.0 | 56.9 | -6.9 | -3.4 | -4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-29 | 40.8 | 51.8 | -11.0 | -10.77 | -22.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-36 | 50.0 | 57.1 | -7.1 | -3.23 | -4.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-53 | 46.5 | 53.5 | -7.0 | -11.18 | -11.3 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.8 | -16.9 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.6 | -13.2 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.6 | -13.2 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.1 | -9.1 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 52.0 | -32.0 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 4-7 | 36.4 | 52.7 | -16.3 | -3.31 | -30.1 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 21-32 | 39.6 | 52.0 | -12.4 | -12.77 | -24.1 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-9 | 35.7 | 47.2 | -11.5 | -4.63 | -33.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.9 | -9.9 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-16 | 33.3 | 50.0 | -16.7 | -8.74 | -36.4 |  |  | keep collecting (24/30) |
| pin_value+sharp_gap | total | 9-16 | 36.0 | 49.6 | -13.6 | -7.91 | -31.6 |  |  | keep collecting (25/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.6 | -22.3 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-16 | 38.5 | 47.7 | -9.3 | -6.89 | -26.5 |  |  | keep collecting (26/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.7 | -26.3 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-28 | 40.4 | 51.9 | -11.5 | -10.6 | -22.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.2 | 7.8 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| follow_move+rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.6 | -42.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-5 | 0.0 | 48.0 | -48.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | total | 0-8 | 0.0 | 47.5 | -47.5 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-13 | 48.0 | 47.3 | 0.7 | -2.18 | -8.7 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | total | 1-6 | 14.3 | 40.2 | -25.9 | -5.14 | -73.4 |  |  | keep collecting (7/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.2 | 31.2 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.2 | -2.7 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-3 | 0.0 | 40.2 | -40.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.8 | 15.2 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 28.6 | 11.4 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 92-83 | 52.6 | 52.0 | 0.6 | -3.4 | -1.9 | 0.1 | 45.7 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.4 | -10.4 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.9 | 3.9 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.4 | -46.4 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.9 | 0.3 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.8 | 7.8 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.6 | 11.4 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.0 | -6.6 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.7 | 24.3 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 44-32 | 57.9 | 55.1 | 2.8 | +3.64 | 4.8 | 0.01 | 50.0 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.4 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.8 | -15.8 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.8 | 2.7 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.9 | -41.9 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 39.4 | -1.0 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.6 | 3.3 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.7 | 7.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.7 | -0.7 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.7 | 11.8 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.4 | -10.9 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.7 | 24.3 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.7 | -25.7 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.3 | -74.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.7 | -25.7 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.0 | 32.4 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.8 | 40.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.8 | 40.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.2 | 6.7 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 105-92 | 53.3 | 51.4 | 1.9 | -0.71 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 46-72 | 39.0 | 40.8 | -1.8 | -17.54 | -14.9 |  |  | DROP: below break-even |
| pin_rlm | both | 12-36 | 25.0 | 35.4 | -10.4 | -14.06 | -29.3 |  |  | DROP: below break-even |
| follow_move | both | 145-125 | 53.7 | 53.2 | 0.5 | -14.14 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | DROP: below break-even |
| money_level | both | 181-119 | 60.3 | 58.7 | 1.6 | +11.1 | 3.7 |  |  | no edge shown yet |
| sharp_gap | both | 131-168 | 43.8 | 45.5 | -1.7 | -31.31 | -10.5 |  |  | no edge shown yet |
| money_moving | both | 135-165 | 45.0 | 46.9 | -1.9 | -32.71 | -10.9 |  |  | no edge shown yet |
| pin_value | both | 48-59 | 44.9 | 47.0 | -2.1 | -5.98 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 52-51 | 50.5 | 51.0 | -0.6 | -6.35 | -6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 17-17 | 50.0 | 56.3 | -6.3 | -7.17 | -21.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 22-10 | 68.8 | 54.6 | 14.1 | +6.23 | 19.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 20-22 | 47.6 | 46.4 | 1.2 | +2.95 | 7.0 |  |  | no edge shown yet |
| follow_move+pin_move | both | 76-61 | 55.5 | 53.2 | 2.3 | -1.55 | -1.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-20 | 42.9 | 50.1 | -7.2 | -6.64 | -19.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 95-82 | 53.7 | 54.4 | -0.8 | -0.97 | -0.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 91-80 | 53.2 | 53.5 | -0.2 | +0.83 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 128-161 | 44.3 | 46.0 | -1.7 | -31.13 | -10.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-27 | 50.9 | 49.4 | 1.5 | +1.41 | 2.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 99-64 | 60.7 | 60.1 | 0.6 | -1.72 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 66-78 | 45.8 | 48.0 | -2.2 | -12.87 | -8.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-55 | 40.9 | 39.8 | 1.1 | -7.71 | -8.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 69-48 | 59.0 | 57.6 | 1.3 | +0.45 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 58-65 | 47.2 | 48.1 | -0.9 | -3.31 | -2.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 34-19 | 64.2 | 62.0 | 2.2 | +1.85 | 3.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 23-29 | 44.2 | 47.9 | -3.7 | -11.36 | -21.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 68-77 | 46.9 | 49.5 | -2.6 | -13.25 | -9.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 58-64 | 47.5 | 48.7 | -1.1 | -6.55 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 43.0 | 4.1 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-22 | 43.6 | 47.2 | -3.7 | -4.72 | -12.1 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.3 | -0.6 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 37-55 | 40.2 | 39.8 | 0.4 | -8.6 | -9.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-18 | 18.2 | 45.0 | -26.8 | -14.37 | -65.3 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | both | 18-40 | 31.0 | 39.4 | -8.3 | -16.75 | -28.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-42 | 31.1 | 38.7 | -7.6 | -17.07 | -28.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.2 | 6.7 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 32.2 | 6.5 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 34.2 | 6.9 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 38.1 | -27.0 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 20-29 | 40.8 | 45.3 | -4.5 | -12.09 | -24.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.6 | -8.6 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.9 | 6.8 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 53.9 | -7.4 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-34 | 37.0 | 46.4 | -9.4 | -16.1 | -29.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 22-34 | 39.3 | 45.9 | -6.6 | -10.96 | -19.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.9 | 10.4 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 43.1 | -17.1 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-23 | 23.3 | 37.4 | -14.1 | -12.21 | -40.7 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 18-28 | 39.1 | 41.0 | -1.9 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.4 | -3.2 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.4 | 33.6 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-35 | 23.9 | 35.8 | -11.9 | -17.36 | -37.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-30 | 28.6 | 36.8 | -8.2 | -8.07 | -19.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-24 | 22.6 | 38.8 | -16.3 | -13.21 | -42.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.5 | 9.5 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-23 | 23.3 | 37.4 | -14.1 | -12.21 | -40.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-36 | 25.0 | 35.4 | -10.4 | -14.06 | -29.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.2 | -17.0 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-11 | 0.0 | 42.8 | -42.8 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.9 | -2.5 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-9 | 40.0 | 38.2 | 1.8 | -0.04 | -0.3 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.9 | 15.2 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 41.9 | -13.3 | -2.98 | -42.6 |  |  | keep collecting (7/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.7 | 7.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 35-22 | 61.4 | 53.8 | 7.6 | +5.91 | 10.4 |  |  | no edge shown yet |
| pin_move | spread | 38-33 | 53.5 | 51.0 | 2.6 | +1.08 | 1.5 |  |  | no edge shown yet |
| pin_move | total | 32-37 | 46.4 | 49.9 | -3.5 | -7.7 | -11.2 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 28.2 | -0.0 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-19 | 52.5 | 48.8 | 3.7 | -0.13 | -0.3 |  |  | no edge shown yet |
| money_delta | total | 14-25 | 35.9 | 45.2 | -9.3 | -12.22 | -31.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.5 | -1.6 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | keep collecting (14/30) |
| follow_move | moneyline | 60-38 | 61.2 | 58.9 | 2.3 | -4.46 | -4.6 |  |  | no edge shown yet |
| follow_move | spread | 45-37 | 54.9 | 50.9 | 3.9 | +3.72 | 4.5 |  |  | no edge shown yet |
| follow_move | total | 40-50 | 44.4 | 49.1 | -4.7 | -13.39 | -14.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | keep collecting (18/30) |
| money_level | moneyline | 72-28 | 72.0 | 68.4 | 3.6 | +2.82 | 2.8 |  |  | no edge shown yet |
| money_level | spread | 54-44 | 55.1 | 50.8 | 4.3 | +5.15 | 5.3 |  |  | no edge shown yet |
| money_level | total | 55-47 | 53.9 | 56.7 | -2.8 | +3.13 | 3.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 31-66 | 32.0 | 32.7 | -0.8 | -19.93 | -20.5 |  |  | no edge shown yet |
| sharp_gap | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | no edge shown yet |
| sharp_gap | total | 47-54 | 46.5 | 53.4 | -6.9 | -11.35 | -11.2 |  |  | no edge shown yet |
| money_moving | moneyline | 35-63 | 35.7 | 37.1 | -1.4 | -21.39 | -21.8 |  |  | no edge shown yet |
| money_moving | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_moving | total | 47-54 | 46.5 | 53.4 | -6.9 | -11.29 | -11.2 |  |  | no edge shown yet |
| pin_value | moneyline | 3-11 | 21.4 | 32.7 | -11.2 | +2.54 | 18.1 |  |  | keep collecting (14/30) |
| pin_value | spread | 25-24 | 51.0 | 49.9 | 1.1 | -2.44 | -5.0 |  |  | no edge shown yet |
| pin_value | total | 20-24 | 45.5 | 48.2 | -2.8 | -6.08 | -13.8 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-29 | 47.3 | 51.3 | -4.1 | -7.16 | -13.0 |  |  | no edge shown yet |
| consensus_gap | spread | 20-13 | 60.6 | 49.6 | 11.1 | +4.36 | 13.2 |  |  | no edge shown yet |
| consensus_gap | total | 6-9 | 40.0 | 53.3 | -13.3 | -3.55 | -23.7 |  |  | keep collecting (15/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.7 | 0.3 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.0 | -0.3 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-18 | 37.9 | 44.1 | -6.2 | -10.92 | -37.7 |  |  | keep collecting (29/30) |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.1 | 6.4 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 48-16 | 75.0 | 70.5 | 4.5 | -0.07 | -0.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-21 | 46.2 | 44.4 | 1.8 | -2.62 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 29-16 | 64.4 | 59.2 | 5.3 | +0.82 | 1.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 19-13 | 59.4 | 57.6 | 1.8 | -1.0 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 25-8 | 75.8 | 68.4 | 7.4 | +0.59 | 1.8 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 13-15 | 46.4 | 39.6 | 6.8 | +1.77 | 6.3 |  |  | keep collecting (28/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.7 | 7.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 15-21 | 41.7 | 37.9 | 3.8 | -2.08 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.7 | 16.4 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.7 | 14.3 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 29.2 | 6.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.7 | -5.7 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.2 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-18 | 30.8 | 38.8 | -8.0 | -11.66 | -44.8 |  |  | keep collecting (26/30) |
| money_level+sharp_gap | moneyline | 14-10 | 58.3 | 52.0 | 6.3 | +0.96 | 4.0 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 29-60 | 32.6 | 33.4 | -0.8 | -19.91 | -22.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.7 | 10.2 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 27.1 | 2.7 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.8 | -0.6 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.7 | 36.8 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.5 | 16.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 27.1 | 2.7 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.7 | -3.7 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.7 | 15.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.6 | 6.4 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 28.1 | 5.3 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.7 | 19.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 29.2 | 6.5 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 12-15 | 44.4 | 36.5 | 7.9 | +5.18 | 19.2 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.7 | 19.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.8 | 2.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.5 | -1.6 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.6 | -30.6 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.1 | -8.9 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.7 | 10.2 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.7 | -25.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.6 | -20.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.2 | -12.0 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.7 | -18.4 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.4 | -35.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.3 | -74.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.2 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.7 | 24.3 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.7 | 74.3 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.7 | 74.3 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 4-5 | 44.4 | 51.0 | -6.5 | -1.5 | -16.7 |  |  | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 9-3 | 75.0 | 51.0 | 24.0 | +4.79 | 39.9 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | spread | 14-8 | 63.6 | 49.5 | 14.2 | +4.03 | 18.3 |  |  | keep collecting (22/30) |
| follow_move+pin_move | spread | 28-19 | 59.6 | 51.2 | 8.4 | +6.3 | 13.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.0 | -1.0 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 40-33 | 54.8 | 50.4 | 4.4 | +3.26 | 4.5 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 40-33 | 54.8 | 50.4 | 4.4 | +3.26 | 4.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 53-48 | 52.5 | 49.9 | 2.6 | -0.04 | -0.0 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.4 | 2.5 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 30-21 | 58.8 | 51.3 | 7.5 | +6.18 | 12.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 29-24 | 54.7 | 50.8 | 3.9 | +2.15 | 4.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 29-24 | 54.7 | 50.8 | 3.9 | +2.15 | 4.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-8 | 50.0 | 49.6 | 0.4 | -0.67 | -4.2 |  |  | keep collecting (16/30) |
| money_delta+money_moving | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-13 | 55.2 | 48.9 | 6.3 | +1.48 | 5.1 |  |  | keep collecting (29/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.7 | -13.2 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 10-5 | 66.7 | 50.6 | 16.1 | +3.65 | 24.3 |  |  | keep collecting (15/30) |
| consensus_gap+money_moving | spread | 8-6 | 57.1 | 49.6 | 7.6 | +0.89 | 6.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 8-6 | 57.1 | 49.6 | 7.6 | +0.89 | 6.4 |  |  | keep collecting (14/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.0 | 4.3 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.1 | -27.1 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.1 | -22.1 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.1 | -27.1 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.0 | 1.4 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 24-20 | 54.5 | 51.6 | 2.9 | +1.58 | 3.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 26-21 | 55.3 | 50.8 | 4.5 | +2.27 | 4.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 26-21 | 55.3 | 50.8 | 4.5 | +2.27 | 4.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.1 | 52.9 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.6 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.1 | 52.9 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.8 | -8.8 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.1 | 27.9 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.9 | 9.2 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.6 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.0 | -15.7 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.2 | -8.2 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.2 | 31.8 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.1 | 2.9 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.7 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 52.9 | -52.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-27 | 43.8 | 55.7 | -12.0 | -7.84 | -16.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-26 | 42.2 | 49.3 | -7.1 | -8.67 | -19.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-33 | 40.0 | 52.0 | -12.0 | -12.94 | -23.5 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 11-16 | 40.7 | 47.5 | -6.7 | -6.0 | -22.2 |  |  | keep collecting (27/30) |
| money_level+pin_move | total | 20-20 | 50.0 | 55.4 | -5.4 | -1.72 | -4.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-37 | 50.0 | 56.9 | -6.9 | -3.4 | -4.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-29 | 40.8 | 51.8 | -11.0 | -10.77 | -22.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-36 | 50.0 | 57.1 | -7.1 | -3.23 | -4.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-53 | 46.5 | 53.5 | -7.0 | -11.18 | -11.3 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.8 | -16.9 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.6 | -13.2 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.6 | -13.2 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.1 | -9.1 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 52.0 | -32.0 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 4-7 | 36.4 | 52.7 | -16.3 | -3.31 | -30.1 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 21-32 | 39.6 | 52.0 | -12.4 | -12.77 | -24.1 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-9 | 35.7 | 47.2 | -11.5 | -4.63 | -33.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.9 | -9.9 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-16 | 33.3 | 50.0 | -16.7 | -8.74 | -36.4 |  |  | keep collecting (24/30) |
| pin_value+sharp_gap | total | 9-16 | 36.0 | 49.6 | -13.6 | -7.91 | -31.6 |  |  | keep collecting (25/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.6 | -22.3 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-16 | 38.5 | 47.7 | -9.3 | -6.89 | -26.5 |  |  | keep collecting (26/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.7 | -26.3 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-28 | 40.4 | 51.9 | -11.5 | -10.6 | -22.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.2 | 7.8 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| follow_move+rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.6 | -42.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-5 | 0.0 | 48.0 | -48.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | total | 0-8 | 0.0 | 47.5 | -47.5 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | total | 1-13 | 7.1 | 44.4 | -37.3 | -12.14 | -86.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-15 | 16.7 | 44.6 | -27.9 | -12.25 | -68.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-13 | 48.0 | 47.3 | 0.7 | -2.18 | -8.7 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | total | 1-6 | 14.3 | 40.2 | -25.9 | -5.14 | -73.4 |  |  | keep collecting (7/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.2 | 31.2 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.2 | -2.7 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-3 | 0.0 | 40.2 | -40.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.8 | 15.2 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.8 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.3 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| pin_move | close | 3k+ bets | 102-91 | 52.8 | 1.3 | -1.5 |  |
| pin_move | close | pin $2k+ | 105-92 | 53.3 | 1.9 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.1 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-69 | 38.9 | -2.2 | -14.9 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -3.1 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-35 | 23.9 | -11.9 | -31.4 |  |
| pin_rlm | close | pin $2k+ | 12-36 | 25.0 | -10.4 | -29.3 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 138-124 | 52.7 | -0.5 | -7.3 |  |
| follow_move | close | pin $2k+ | 116-94 | 55.2 | 1.5 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.0 | 16.3 |  |
| money_level | close | 3k+ bets | 175-116 | 60.1 | 1.5 | 3.3 |  |
| money_level | close | pin $2k+ | 143-95 | 60.1 | 1.3 | 3.0 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 127-163 | 43.8 | -1.7 | -10.5 |  |
| sharp_gap | close | pin $2k+ | 98-139 | 41.4 | -3.9 | -14.6 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| money_moving | close | 3k+ bets | 131-160 | 45.0 | -2.0 | -10.9 |  |
| money_moving | close | pin $2k+ | 101-136 | 42.6 | -3.7 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 47-56 | 45.6 | -1.2 | -3.7 |  |
| pin_value | close | pin $2k+ | 48-59 | 44.9 | -2.1 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 52-50 | 51.0 | -0.3 | -5.2 |  |
| consensus_gap | close | pin $2k+ | 44-40 | 52.4 | 0.7 | -0.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.0 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 30.9 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 30.9 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.9 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.4 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.5 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.5 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 17-17 | 50.0 | -6.3 | -21.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 22-10 | 68.8 | 14.1 | 19.5 |  |
| consensus_gap+pin_value | close | 3k+ bets | 20-22 | 47.6 | 1.2 | 7.0 |  |
| follow_move+pin_move | close | 3k+ bets | 73-60 | 54.9 | 1.4 | -2.8 |  |
| follow_move+pin_value | close | 3k+ bets | 15-20 | 42.9 | -7.2 | -19.0 |  |
| money_level+money_moving | close | 3k+ bets | 92-80 | 53.5 | -0.9 | -1.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 88-78 | 53.0 | -0.4 | 0.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 124-156 | 44.3 | -1.8 | -10.8 |  |
| pin_move+pin_value | close | 3k+ bets | 28-27 | 50.9 | 1.5 | 2.6 |  |
| follow_move+money_level | close | 3k+ bets | 94-63 | 59.9 | -0.2 | -2.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 62-77 | 44.6 | -3.4 | -11.5 |  |
| money_delta+money_moving | close | 3k+ bets | 36-53 | 40.4 | 0.3 | -9.0 |  |
| money_level+pin_move | close | 3k+ bets | 68-47 | 59.1 | 1.4 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 56-64 | 46.7 | -1.5 | -3.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 34-19 | 64.2 | 2.2 | 3.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 23-28 | 45.1 | -3.3 | -20.3 |  |
| follow_move+money_moving | close | 3k+ bets | 64-76 | 45.7 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 56-63 | 47.1 | -1.7 | -6.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.8 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| money_delta+money_level | close | 3k+ bets | 16-22 | 42.1 | -5.1 | -14.8 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -3.1 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-53 | 39.8 | -0.4 | -10.1 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-18 | 18.2 | -26.8 | -65.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-40 | 29.8 | -9.8 | -31.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.8 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.2 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.1 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -27.0 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 20-28 | 41.7 | -4.1 | -23.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.6 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 4.9 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.1 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-33 | 37.7 | -8.4 | -28.5 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-33 | 40.0 | -5.7 | -18.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.2 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -17.1 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-23 | 20.7 | -17.1 | -46.8 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.9 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.3 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.4 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-34 | 22.7 | -13.6 | -40.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-30 | 26.8 | -10.2 | -23.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-24 | 20.0 | -19.3 | -48.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 4.9 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-23 | 20.7 | -17.1 | -46.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-35 | 23.9 | -11.9 | -31.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.5 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-11 | 0.0 | -42.8 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.5 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-9 | 40.0 | 1.8 | -0.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.2 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-5 | 28.6 | -13.3 | -42.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 13-11 | 54.2 | -4.1 | -9.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 22-10 | 68.8 | 14.1 | 19.5 |  |
| consensus_gap+pin_value | close | pin $2k+ | 20-22 | 47.6 | 1.2 | 7.0 |  |
| follow_move+pin_move | close | pin $2k+ | 76-61 | 55.5 | 2.3 | -1.1 |  |
| follow_move+pin_value | close | pin $2k+ | 15-20 | 42.9 | -7.2 | -19.0 |  |
| money_level+money_moving | close | pin $2k+ | 72-68 | 51.4 | -2.5 | -4.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 70-68 | 50.7 | -2.5 | -4.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 96-134 | 41.7 | -3.9 | -15.1 |  |
| pin_move+pin_value | close | pin $2k+ | 28-27 | 50.9 | 1.5 | 2.6 |  |
| follow_move+money_level | close | pin $2k+ | 80-49 | 62.0 | 1.5 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 51-63 | 44.7 | -3.6 | -11.4 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.3 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 69-48 | 59.0 | 1.3 | 0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 58-65 | 47.2 | -0.9 | -2.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 27-15 | 64.3 | 2.2 | 5.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 18-22 | 45.0 | -3.0 | -21.4 |  |
| follow_move+money_moving | close | pin $2k+ | 53-62 | 46.1 | -3.3 | -10.2 |  |
| money_moving+pin_move | close | pin $2k+ | 58-64 | 47.5 | -1.1 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.3 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.3 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-34 | 20.9 | -16.8 | -46.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 0.5 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.2 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 16-22 | 42.1 | -4.5 | -24.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.4 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-34 | 37.0 | -9.4 | -29.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-34 | 39.3 | -6.6 | -19.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.4 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.5 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -17.1 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.5 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.3 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-23 | 23.3 | -14.1 | -40.7 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.9 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -3.2 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.5 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.8 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-35 | 23.9 | -11.9 | -37.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-30 | 28.6 | -8.2 | -19.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-24 | 22.6 | -16.3 | -42.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 9.5 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-23 | 23.3 | -14.1 | -40.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-36 | 25.0 | -10.4 | -29.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.7 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.9 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-11 | 0.0 | -42.8 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-15 | 6.2 | -38.5 | -88.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.5 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-9 | 40.0 | 1.8 | -0.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.2 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.1 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-5 | 28.6 | -13.3 | -42.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.4 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.6 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.2 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.5 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.0 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.6 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.6 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.6 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.3 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.8 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.2 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.5 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.3 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.6 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.4 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.3 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.9 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.3 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.3 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.3 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.6 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.9 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.6 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.2 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.2 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.7 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.8 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.3 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| pin_move | close | 3k+ bets | 102-91 | 52.8 | 1.3 | -1.5 |  |
| pin_move | close | pin $2k+ | 105-92 | 53.3 | 1.9 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.1 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-69 | 38.9 | -2.2 | -14.9 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -3.1 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-35 | 23.9 | -11.9 | -31.4 |  |
| pin_rlm | close | pin $2k+ | 12-36 | 25.0 | -10.4 | -29.3 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 138-124 | 52.7 | -0.5 | -7.3 |  |
| follow_move | close | pin $2k+ | 116-94 | 55.2 | 1.5 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.0 | 16.3 |  |
| money_level | close | 3k+ bets | 175-116 | 60.1 | 1.5 | 3.3 |  |
| money_level | close | pin $2k+ | 143-95 | 60.1 | 1.3 | 3.0 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 127-163 | 43.8 | -1.7 | -10.5 |  |
| sharp_gap | close | pin $2k+ | 98-139 | 41.4 | -3.9 | -14.6 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| money_moving | close | 3k+ bets | 131-160 | 45.0 | -2.0 | -10.9 |  |
| money_moving | close | pin $2k+ | 101-136 | 42.6 | -3.7 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 47-56 | 45.6 | -1.2 | -3.7 |  |
| pin_value | close | pin $2k+ | 48-59 | 44.9 | -2.1 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 52-50 | 51.0 | -0.3 | -5.2 |  |
| consensus_gap | close | pin $2k+ | 44-40 | 52.4 | 0.7 | -0.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.0 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 30.9 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 30.9 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.9 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.4 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.5 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.5 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.0 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.3 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.3 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 17-17 | 50.0 | -6.3 | -21.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 22-10 | 68.8 | 14.1 | 19.5 |  |
| consensus_gap+pin_value | close | 3k+ bets | 20-22 | 47.6 | 1.2 | 7.0 |  |
| follow_move+pin_move | close | 3k+ bets | 73-60 | 54.9 | 1.4 | -2.8 |  |
| follow_move+pin_value | close | 3k+ bets | 15-20 | 42.9 | -7.2 | -19.0 |  |
| money_level+money_moving | close | 3k+ bets | 92-80 | 53.5 | -0.9 | -1.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 88-78 | 53.0 | -0.4 | 0.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 124-156 | 44.3 | -1.8 | -10.8 |  |
| pin_move+pin_value | close | 3k+ bets | 28-27 | 50.9 | 1.5 | 2.6 |  |
| follow_move+money_level | close | 3k+ bets | 94-63 | 59.9 | -0.2 | -2.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 62-77 | 44.6 | -3.4 | -11.5 |  |
| money_delta+money_moving | close | 3k+ bets | 36-53 | 40.4 | 0.3 | -9.0 |  |
| money_level+pin_move | close | 3k+ bets | 68-47 | 59.1 | 1.4 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 56-64 | 46.7 | -1.5 | -3.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 34-19 | 64.2 | 2.2 | 3.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 23-28 | 45.1 | -3.3 | -20.3 |  |
| follow_move+money_moving | close | 3k+ bets | 64-76 | 45.7 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 56-63 | 47.1 | -1.7 | -6.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.8 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| money_delta+money_level | close | 3k+ bets | 16-22 | 42.1 | -5.1 | -14.8 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -3.1 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-53 | 39.8 | -0.4 | -10.1 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-18 | 18.2 | -26.8 | -65.3 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-40 | 29.8 | -9.8 | -31.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-42 | 30.0 | -8.9 | -30.7 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 4.8 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.2 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.1 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -27.0 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 20-28 | 41.7 | -4.1 | -23.1 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.6 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 4.9 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.1 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-33 | 37.7 | -8.4 | -28.5 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-33 | 40.0 | -5.7 | -18.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.2 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -17.1 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-23 | 20.7 | -17.1 | -46.8 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.9 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.3 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.4 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-34 | 22.7 | -13.6 | -40.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-30 | 26.8 | -10.2 | -23.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-24 | 20.0 | -19.3 | -48.6 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 4.9 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-23 | 20.7 | -17.1 | -46.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-35 | 23.9 | -11.9 | -31.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.5 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-11 | 0.0 | -42.8 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.5 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-9 | 40.0 | 1.8 | -0.3 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.2 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-5 | 28.6 | -13.3 | -42.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 13-11 | 54.2 | -4.1 | -9.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 22-10 | 68.8 | 14.1 | 19.5 |  |
| consensus_gap+pin_value | close | pin $2k+ | 20-22 | 47.6 | 1.2 | 7.0 |  |
| follow_move+pin_move | close | pin $2k+ | 76-61 | 55.5 | 2.3 | -1.1 |  |
| follow_move+pin_value | close | pin $2k+ | 15-20 | 42.9 | -7.2 | -19.0 |  |
| money_level+money_moving | close | pin $2k+ | 72-68 | 51.4 | -2.5 | -4.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 70-68 | 50.7 | -2.5 | -4.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 96-134 | 41.7 | -3.9 | -15.1 |  |
| pin_move+pin_value | close | pin $2k+ | 28-27 | 50.9 | 1.5 | 2.6 |  |
| follow_move+money_level | close | pin $2k+ | 80-49 | 62.0 | 1.5 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 51-63 | 44.7 | -3.6 | -11.4 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.3 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 69-48 | 59.0 | 1.3 | 0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 58-65 | 47.2 | -0.9 | -2.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 27-15 | 64.3 | 2.2 | 5.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 18-22 | 45.0 | -3.0 | -21.4 |  |
| follow_move+money_moving | close | pin $2k+ | 53-62 | 46.1 | -3.3 | -10.2 |  |
| money_moving+pin_move | close | pin $2k+ | 58-64 | 47.5 | -1.1 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.3 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.3 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-34 | 20.9 | -16.8 | -46.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 0.5 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.2 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-35 | 20.5 | -17.0 | -47.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 16-22 | 42.1 | -4.5 | -24.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.4 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-34 | 37.0 | -9.4 | -29.8 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-34 | 39.3 | -6.6 | -19.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.4 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.5 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -17.1 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.5 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.3 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-23 | 23.3 | -14.1 | -40.7 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.9 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -3.2 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.5 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.8 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-35 | 23.9 | -11.9 | -37.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-30 | 28.6 | -8.2 | -19.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-24 | 22.6 | -16.3 | -42.6 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 9.5 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-23 | 23.3 | -14.1 | -40.7 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-36 | 25.0 | -10.4 | -29.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.7 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.9 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-11 | 0.0 | -42.8 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-15 | 6.2 | -38.5 | -88.0 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.5 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-9 | 40.0 | 1.8 | -0.3 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.2 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.1 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-5 | 28.6 | -13.3 | -42.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.4 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.6 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.2 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.5 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.0 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.6 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.6 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.6 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.3 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.8 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.2 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.5 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.3 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.8 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.6 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.4 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.3 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.7 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.9 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.3 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.3 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.3 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.7 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.6 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.9 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.6 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.2 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.2 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.7 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
