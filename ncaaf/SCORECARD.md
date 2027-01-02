# NCAAF scorecard

Generated 2027-01-02 01:57 UTC. 118 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 118 on or after it (forward).**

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
sample ran **52.5% favourites** (n=118) and **58.5% overs** (n=118) and **74.4% moneyline favourites** (n=117).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=118 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.8 | 11.2 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 98-89 | 52.4 | 51.9 | 0.5 | -5.03 | -2.7 | 0.29 | 45.5 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.4 | -10.4 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.8 | 4.1 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-49 | 44.3 | 44.4 | -0.1 | -0.66 | -0.8 | 1.04 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.8 | 7.9 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.8 | 11.2 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.9 | 8.1 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.9 | -6.6 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.6 | 24.4 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 49-35 | 58.3 | 54.6 | 3.7 | +4.07 | 4.8 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-26 | 50.0 | 50.4 | -0.4 | -2.16 | -4.2 | -0.04 | 40.4 | no edge shown yet |
| follow_move | total | 23-28 | 45.1 | 48.8 | -3.7 | -6.94 | -13.6 | 0.29 | 41.2 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.9 | -15.8 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.8 | 2.7 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.9 | -41.9 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.5 | -58.5 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-26 | 38.1 | 38.4 | -0.3 | +1.9 | 4.5 | 1.77 | 54.8 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.7 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-14 | 44.0 | 50.3 | -6.3 | -4.1 | -16.4 | 0.48 | 52.0 | keep collecting (25/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.6 | 3.3 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.6 | 11.9 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.5 | -11.0 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.6 | 24.4 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.8 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.5 | -41.5 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.5 | 41.5 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.5 | 41.5 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 32-40 | 44.4 | 37.7 | 6.7 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 123-105 | 53.9 | 51.5 | 2.4 | -0.8 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 55-83 | 39.9 | 41.3 | -1.5 | -20.11 | -14.6 |  |  | DROP: below break-even |
| pin_rlm | both | 15-41 | 26.8 | 35.4 | -8.7 | -15.96 | -28.5 |  |  | DROP: below break-even |
| follow_move | both | 171-140 | 55.0 | 53.5 | 1.5 | -12.0 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 209-138 | 60.2 | 58.7 | 1.6 | +10.29 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 150-195 | 43.5 | 45.4 | -1.9 | -41.28 | -12.0 |  |  | no edge shown yet |
| money_moving | both | 154-192 | 44.5 | 46.6 | -2.1 | -42.67 | -12.3 |  |  | DROP: below break-even |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.8 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 62-59 | 51.2 | 49.7 | 1.5 | -5.59 | -4.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-19 | 55.8 | 53.8 | 2.0 | -3.06 | -7.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.2 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 92-73 | 55.8 | 53.3 | 2.5 | -2.56 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 110-97 | 53.1 | 54.1 | -1.0 | -2.97 | -1.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 106-95 | 52.7 | 53.3 | -0.5 | -1.18 | -0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 147-188 | 43.9 | 45.8 | -1.9 | -41.09 | -12.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 119-74 | 61.7 | 60.1 | 1.5 | -0.5 | -0.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 79-91 | 46.5 | 48.1 | -1.7 | -14.32 | -8.4 |  |  | no edge shown yet |
| money_delta+money_moving | both | 44-61 | 41.9 | 40.1 | 1.8 | -8.07 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 83-55 | 60.1 | 57.6 | 2.5 | +2.38 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-75 | 47.9 | 48.1 | -0.2 | -3.48 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 40-20 | 66.7 | 61.2 | 5.5 | +5.61 | 9.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 32-35 | 47.8 | 46.3 | 1.5 | -9.46 | -14.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 81-90 | 47.4 | 49.4 | -2.1 | -14.69 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 69-74 | 48.3 | 48.6 | -0.4 | -6.73 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.3 | 5.0 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 21-25 | 45.7 | 47.4 | -1.8 | -4.0 | -8.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 40.0 | 0.0 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 43-61 | 41.3 | 40.1 | 1.2 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.5 | -25.5 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.4 | -7.6 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.7 | 6.7 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.4 | 5.8 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.3 | 6.2 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.4 | -11.4 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 29-35 | 45.3 | 44.2 | 1.1 | -10.2 | -15.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 32.8 | 0.5 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 35.0 | 6.0 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.3 | -4.3 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.8 | -7.5 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.4 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 38.0 | 9.1 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.7 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.2 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.4 | 0.9 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 35.9 | -0.4 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.8 | 31.8 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-40 | 25.9 | 35.8 | -9.9 | -19.26 | -35.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 36.8 | -6.2 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.4 | -12.1 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 30.7 | 8.2 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.2 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-41 | 26.8 | 35.4 | -8.7 | -15.96 | -28.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 6-16 | 27.3 | 38.9 | -11.7 | -10.62 | -48.3 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.1 | -35.4 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.7 | 7.0 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.6 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.8 | -12.8 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 25.6 | 9.0 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 42.1 | 4.6 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.7 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 50.8 | 4.7 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 35-45 | 43.8 | 49.6 | -5.8 | -12.94 | -16.2 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.0 | 0.6 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 26-23 | 53.1 | 48.8 | 4.3 | +0.47 | 1.0 |  |  | no edge shown yet |
| money_delta | total | 17-30 | 36.2 | 45.5 | -9.3 | -14.4 | -30.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-22 | 29.0 | 27.2 | 1.8 | -2.28 | -7.4 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 74-40 | 64.9 | 59.4 | 5.5 | -0.11 | -0.1 |  |  | no edge shown yet |
| follow_move | spread | 54-41 | 56.8 | 50.9 | 5.9 | +7.7 | 8.1 |  |  | no edge shown yet |
| follow_move | total | 43-59 | 42.2 | 49.3 | -7.2 | -19.59 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 84-31 | 73.0 | 69.3 | 3.8 | +3.66 | 3.2 |  |  | no edge shown yet |
| money_level | spread | 64-50 | 56.1 | 50.8 | 5.3 | +8.11 | 7.1 |  |  | no edge shown yet |
| money_level | total | 61-57 | 51.7 | 55.9 | -4.2 | -1.48 | -1.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-77 | 31.2 | 32.6 | -1.4 | -27.37 | -24.4 |  |  | no edge shown yet |
| sharp_gap | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | no edge shown yet |
| sharp_gap | total | 52-64 | 44.8 | 52.9 | -8.1 | -16.83 | -14.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-74 | 34.5 | 36.4 | -1.9 | -28.83 | -25.5 |  |  | no edge shown yet |
| money_moving | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | no edge shown yet |
| money_moving | total | 52-64 | 44.8 | 52.9 | -8.1 | -16.77 | -14.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.1 | -12.1 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 48.0 | -3.8 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-33 | 47.6 | 48.8 | -1.2 | -7.6 | -12.1 |  |  | no edge shown yet |
| consensus_gap | spread | 25-16 | 61.0 | 49.9 | 11.0 | +5.67 | 13.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.5 | -11.3 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.1 | 10.6 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.3 | 0.5 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-22 | 40.5 | 41.4 | -0.9 | -11.36 | -30.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 59-17 | 77.6 | 71.2 | 6.5 | +2.16 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.0 | 4.8 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.3 | 8.0 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.6 | 0.2 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.5 | 8.0 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.4 | 8.1 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 25.6 | 9.0 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.4 | 6.8 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 25.6 | 17.2 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 25.6 | 15.3 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 25.6 | 7.7 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 31.7 | 5.8 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-22 | 35.3 | 37.1 | -1.8 | -12.1 | -35.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 3.9 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-71 | 31.7 | 33.1 | -1.4 | -27.35 | -26.3 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.1 | 14.5 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.2 | 8.6 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 26.9 | 3.1 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.4 | 3.9 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.5 | 6.8 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.6 | 36.9 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.1 | 20.9 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 26.9 | 3.1 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-21 | 27.6 | 27.3 | 0.3 | -5.58 | -19.2 |  |  | keep collecting (29/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 25.6 | 16.5 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.1 | 10.2 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 27.7 | 9.8 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 25.6 | 20.5 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.5 | 12.7 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 37.8 | 9.1 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 25.6 | 20.5 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.2 | 8.6 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-22 | 29.0 | 27.2 | 1.8 | -2.28 | -7.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 29.7 | -21.4 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.1 | -8.8 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.6 | 10.3 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.6 | -25.6 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.5 | -20.5 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.1 | -11.9 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.1 | 2.3 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.4 | -35.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.4 | -74.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.1 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.6 | 74.4 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.6 | 74.4 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-6 | 53.8 | 51.4 | 2.5 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.1 | 9.6 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.8 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 50-39 | 56.2 | 50.5 | 5.6 | +6.23 | 7.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 50-39 | 56.2 | 50.5 | 5.6 | +6.23 | 7.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.1 | 7.5 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.4 | 17.3 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-24 | 60.7 | 51.3 | 9.4 | +9.34 | 15.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-27 | 57.1 | 50.9 | 6.2 | +5.31 | 8.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-27 | 57.1 | 50.9 | 6.2 | +5.31 | 8.4 |  |  | no edge shown yet |
| money_delta+money_level | spread | 12-9 | 57.1 | 49.4 | 7.7 | +2.06 | 9.8 |  |  | keep collecting (21/30) |
| money_delta+money_moving | spread | 20-14 | 58.8 | 49.0 | 9.9 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.2 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 20-14 | 58.8 | 49.0 | 9.9 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 14-6 | 70.0 | 51.0 | 19.0 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| consensus_gap+money_moving | spread | 12-7 | 63.2 | 50.4 | 12.8 | +3.33 | 17.6 |  |  | keep collecting (19/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 12-7 | 63.2 | 50.4 | 12.8 | +3.33 | 17.6 |  |  | keep collecting (19/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.5 | -27.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.5 | -22.5 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.5 | -27.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.2 | 6.4 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.8 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.5 | 52.5 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 49.0 | 21.0 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.5 | 52.5 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.1 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.5 | 32.5 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.1 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.3 | 35.0 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.5 | 2.5 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 23-33 | 41.1 | 54.8 | -13.8 | -12.0 | -21.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 21-33 | 38.9 | 49.4 | -10.5 | -13.83 | -25.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 24-41 | 36.9 | 51.7 | -14.8 | -19.1 | -29.4 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.5 | -8.8 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 22-24 | 47.8 | 54.4 | -6.6 | -3.88 | -8.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 41-45 | 47.7 | 55.9 | -8.2 | -7.79 | -9.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 22-35 | 38.6 | 51.3 | -12.7 | -14.93 | -26.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 42.1 | 4.6 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-44 | 47.6 | 56.1 | -8.4 | -7.62 | -9.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 51-63 | 44.7 | 53.0 | -8.2 | -16.67 | -14.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.5 | -8.5 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.4 | -9.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.4 | -9.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 45.1 | -11.7 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.5 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 23-40 | 36.5 | 51.7 | -15.2 | -18.94 | -30.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.5 | -18.1 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.1 | -10.6 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 50.9 | -17.6 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.9 | -24.9 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.7 | -11.1 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.7 | -29.3 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 21-34 | 38.2 | 51.4 | -13.2 | -14.76 | -26.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.9 | -1.3 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.8 | -45.8 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.4 | -43.4 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.8 | -29.1 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.2 | -47.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.3 | -48.3 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.2 | -45.2 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.8 | -45.8 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.2 | -3.8 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.5 | -30.4 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.2 | -13.8 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.5 | -8.2 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.5 | 25.1 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.7 | 4.0 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.5 | -8.2 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.7 | 4.0 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.5 | -41.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.5 | -41.5 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.1 | 4.9 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 28.8 | 11.2 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 98-89 | 52.4 | 51.9 | 0.5 | -5.03 | -2.7 | 0.29 | 45.5 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.4 | -10.4 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.8 | 4.1 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-49 | 44.3 | 44.4 | -0.1 | -0.66 | -0.8 | 1.04 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.8 | 7.9 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.8 | 11.2 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.9 | 8.1 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.9 | -6.6 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.6 | 24.4 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 49-35 | 58.3 | 54.6 | 3.7 | +4.07 | 4.8 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-26 | 50.0 | 50.4 | -0.4 | -2.16 | -4.2 | -0.04 | 40.4 | no edge shown yet |
| follow_move | total | 23-28 | 45.1 | 48.8 | -3.7 | -6.94 | -13.6 | 0.29 | 41.2 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.9 | -15.8 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.8 | 2.7 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.9 | -41.9 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.5 | -58.5 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-26 | 38.1 | 38.4 | -0.3 | +1.9 | 4.5 | 1.77 | 54.8 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.7 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-14 | 44.0 | 50.3 | -6.3 | -4.1 | -16.4 | 0.48 | 52.0 | keep collecting (25/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.6 | 3.3 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.6 | 7.7 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.6 | -0.6 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.1 | -15.1 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.6 | 11.9 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.5 | -11.0 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.6 | 24.4 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.6 | -25.6 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.4 | -74.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.6 | -25.6 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.8 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.5 | -41.5 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.5 | 41.5 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.5 | 41.5 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 32-40 | 44.4 | 37.7 | 6.7 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 123-105 | 53.9 | 51.5 | 2.4 | -0.8 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 55-83 | 39.9 | 41.3 | -1.5 | -20.11 | -14.6 |  |  | DROP: below break-even |
| pin_rlm | both | 15-41 | 26.8 | 35.4 | -8.7 | -15.96 | -28.5 |  |  | DROP: below break-even |
| follow_move | both | 171-140 | 55.0 | 53.5 | 1.5 | -12.0 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 209-138 | 60.2 | 58.7 | 1.6 | +10.29 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 150-195 | 43.5 | 45.4 | -1.9 | -41.28 | -12.0 |  |  | no edge shown yet |
| money_moving | both | 154-192 | 44.5 | 46.6 | -2.1 | -42.67 | -12.3 |  |  | DROP: below break-even |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.8 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 62-59 | 51.2 | 49.7 | 1.5 | -5.59 | -4.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-19 | 55.8 | 53.8 | 2.0 | -3.06 | -7.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.2 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 92-73 | 55.8 | 53.3 | 2.5 | -2.56 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 110-97 | 53.1 | 54.1 | -1.0 | -2.97 | -1.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 106-95 | 52.7 | 53.3 | -0.5 | -1.18 | -0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 147-188 | 43.9 | 45.8 | -1.9 | -41.09 | -12.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 119-74 | 61.7 | 60.1 | 1.5 | -0.5 | -0.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 79-91 | 46.5 | 48.1 | -1.7 | -14.32 | -8.4 |  |  | no edge shown yet |
| money_delta+money_moving | both | 44-61 | 41.9 | 40.1 | 1.8 | -8.07 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 83-55 | 60.1 | 57.6 | 2.5 | +2.38 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-75 | 47.9 | 48.1 | -0.2 | -3.48 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 40-20 | 66.7 | 61.2 | 5.5 | +5.61 | 9.3 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 32-35 | 47.8 | 46.3 | 1.5 | -9.46 | -14.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 81-90 | 47.4 | 49.4 | -2.1 | -14.69 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 69-74 | 48.3 | 48.6 | -0.4 | -6.73 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.3 | 5.0 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 21-25 | 45.7 | 47.4 | -1.8 | -4.0 | -8.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 40.0 | 0.0 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 43-61 | 41.3 | 40.1 | 1.2 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.5 | -25.5 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.4 | -7.6 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 38.8 | -7.0 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.7 | 6.7 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.4 | 5.8 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.3 | 6.2 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.4 | -11.4 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 29-35 | 45.3 | 44.2 | 1.1 | -10.2 | -15.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 32.8 | 0.5 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 35.0 | 6.0 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.3 | -4.3 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.8 | -7.5 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.4 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 38.0 | 9.1 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.7 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.2 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.4 | 0.9 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 35.9 | -0.4 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.8 | 31.8 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-40 | 25.9 | 35.8 | -9.9 | -19.26 | -35.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 36.8 | -6.2 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.4 | -12.1 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 30.7 | 8.2 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.2 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-41 | 26.8 | 35.4 | -8.7 | -15.96 | -28.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 6-16 | 27.3 | 38.9 | -11.7 | -10.62 | -48.3 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.1 | -35.4 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.7 | 7.0 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.6 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.8 | -12.8 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 25.6 | 9.0 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 42.1 | 4.6 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.7 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 50.8 | 4.7 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 35-45 | 43.8 | 49.6 | -5.8 | -12.94 | -16.2 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.0 | 0.6 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 26-23 | 53.1 | 48.8 | 4.3 | +0.47 | 1.0 |  |  | no edge shown yet |
| money_delta | total | 17-30 | 36.2 | 45.5 | -9.3 | -14.4 | -30.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-22 | 29.0 | 27.2 | 1.8 | -2.28 | -7.4 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 74-40 | 64.9 | 59.4 | 5.5 | -0.11 | -0.1 |  |  | no edge shown yet |
| follow_move | spread | 54-41 | 56.8 | 50.9 | 5.9 | +7.7 | 8.1 |  |  | no edge shown yet |
| follow_move | total | 43-59 | 42.2 | 49.3 | -7.2 | -19.59 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 84-31 | 73.0 | 69.3 | 3.8 | +3.66 | 3.2 |  |  | no edge shown yet |
| money_level | spread | 64-50 | 56.1 | 50.8 | 5.3 | +8.11 | 7.1 |  |  | no edge shown yet |
| money_level | total | 61-57 | 51.7 | 55.9 | -4.2 | -1.48 | -1.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-77 | 31.2 | 32.6 | -1.4 | -27.37 | -24.4 |  |  | no edge shown yet |
| sharp_gap | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | no edge shown yet |
| sharp_gap | total | 52-64 | 44.8 | 52.9 | -8.1 | -16.83 | -14.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-74 | 34.5 | 36.4 | -1.9 | -28.83 | -25.5 |  |  | no edge shown yet |
| money_moving | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | no edge shown yet |
| money_moving | total | 52-64 | 44.8 | 52.9 | -8.1 | -16.77 | -14.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.1 | -12.1 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 48.0 | -3.8 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-33 | 47.6 | 48.8 | -1.2 | -7.6 | -12.1 |  |  | no edge shown yet |
| consensus_gap | spread | 25-16 | 61.0 | 49.9 | 11.0 | +5.67 | 13.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.5 | -11.3 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.1 | 10.6 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.3 | 0.5 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-22 | 40.5 | 41.4 | -0.9 | -11.36 | -30.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 59-17 | 77.6 | 71.2 | 6.5 | +2.16 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.0 | 4.8 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.3 | 8.0 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.6 | 0.2 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.5 | 8.0 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.4 | 8.1 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 25.6 | 9.0 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.4 | 6.8 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 25.6 | 17.2 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 25.6 | 15.3 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 28.8 | 9.9 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 25.6 | 7.7 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 31.7 | 5.8 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-22 | 35.3 | 37.1 | -1.8 | -12.1 | -35.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 3.9 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-71 | 31.7 | 33.1 | -1.4 | -27.35 | -26.3 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.1 | 14.5 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.2 | 8.6 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 26.9 | 3.1 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.4 | 3.9 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.5 | 6.8 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.6 | 36.9 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.1 | 20.9 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 26.9 | 3.1 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-21 | 27.6 | 27.3 | 0.3 | -5.58 | -19.2 |  |  | keep collecting (29/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 25.6 | 16.5 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.1 | 10.2 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 27.7 | 9.8 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 25.6 | 20.5 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.5 | 12.7 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 37.8 | 9.1 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 25.6 | 20.5 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.2 | 8.6 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-22 | 29.0 | 27.2 | 1.8 | -2.28 | -7.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 29.7 | -21.4 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.1 | -8.8 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.6 | 10.3 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.6 | -25.6 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.5 | -20.5 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.1 | -11.9 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.1 | 2.3 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.4 | -35.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.1 | -24.8 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.4 | -74.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.8 | -17.1 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.6 | 24.4 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.6 | 74.4 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.6 | 74.4 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-6 | 53.8 | 51.4 | 2.5 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.1 | 9.6 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.8 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 50-39 | 56.2 | 50.5 | 5.6 | +6.23 | 7.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 50-39 | 56.2 | 50.5 | 5.6 | +6.23 | 7.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 63-54 | 53.8 | 50.1 | 3.7 | +2.93 | 2.5 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.1 | 7.5 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.4 | 17.3 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-24 | 60.7 | 51.3 | 9.4 | +9.34 | 15.3 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-27 | 57.1 | 50.9 | 6.2 | +5.31 | 8.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-27 | 57.1 | 50.9 | 6.2 | +5.31 | 8.4 |  |  | no edge shown yet |
| money_delta+money_level | spread | 12-9 | 57.1 | 49.4 | 7.7 | +2.06 | 9.8 |  |  | keep collecting (21/30) |
| money_delta+money_moving | spread | 20-14 | 58.8 | 49.0 | 9.9 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.2 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 20-14 | 58.8 | 49.0 | 9.9 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 14-6 | 70.0 | 51.0 | 19.0 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| consensus_gap+money_moving | spread | 12-7 | 63.2 | 50.4 | 12.8 | +3.33 | 17.6 |  |  | keep collecting (19/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 12-7 | 63.2 | 50.4 | 12.8 | +3.33 | 17.6 |  |  | keep collecting (19/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.5 | -27.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.5 | -22.5 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.5 | -27.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.2 | 6.4 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.8 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.5 | 52.5 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 49.0 | 21.0 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.5 | 52.5 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.1 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.5 | 32.5 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.2 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.1 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.3 | 35.0 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.5 | 2.5 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 23-33 | 41.1 | 54.8 | -13.8 | -12.0 | -21.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 21-33 | 38.9 | 49.4 | -10.5 | -13.83 | -25.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 24-41 | 36.9 | 51.7 | -14.8 | -19.1 | -29.4 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.5 | -8.8 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 22-24 | 47.8 | 54.4 | -6.6 | -3.88 | -8.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 41-45 | 47.7 | 55.9 | -8.2 | -7.79 | -9.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 22-35 | 38.6 | 51.3 | -12.7 | -14.93 | -26.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 42.1 | 4.6 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-44 | 47.6 | 56.1 | -8.4 | -7.62 | -9.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 51-63 | 44.7 | 53.0 | -8.2 | -16.67 | -14.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.5 | -8.5 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.4 | -9.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.4 | -9.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 45.1 | -11.7 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.5 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 23-40 | 36.5 | 51.7 | -15.2 | -18.94 | -30.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.5 | -18.1 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.1 | -10.6 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 50.9 | -17.6 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.9 | -24.9 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.7 | -11.1 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.7 | -29.3 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 21-34 | 38.2 | 51.4 | -13.2 | -14.76 | -26.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.9 | -1.3 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.8 | -45.8 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.4 | -43.4 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.8 | -29.1 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.2 | -47.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.3 | -48.3 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.2 | -45.2 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.8 | -45.8 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.5 | -38.6 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.4 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.2 | -3.8 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.5 | -30.4 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.2 | -13.8 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.5 | -8.2 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.5 | 25.1 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.7 | 4.0 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.5 | -8.2 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.7 | 4.0 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.5 | -41.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.5 | -41.5 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.1 | 4.9 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.5 | -41.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.0 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.3 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.7 | 55.5 |  |
| pin_move | close | 3k+ bets | 120-104 | 53.6 | 1.9 | -1.3 |  |
| pin_move | close | pin $2k+ | 123-105 | 53.9 | 2.4 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 53-80 | 39.8 | -1.8 | -14.6 |  |
| money_delta | close | pin $2k+ | 43-70 | 38.1 | -2.3 | -16.4 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-40 | 25.9 | -9.9 | -30.2 |  |
| pin_rlm | close | pin $2k+ | 15-41 | 26.8 | -8.7 | -28.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 164-139 | 54.1 | 0.6 | -5.6 |  |
| follow_move | close | pin $2k+ | 133-106 | 55.6 | 1.8 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.4 | 16.3 |  |
| money_level | close | 3k+ bets | 203-135 | 60.1 | 1.5 | 2.6 |  |
| money_level | close | pin $2k+ | 165-106 | 60.9 | 2.2 | 4.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 146-190 | 43.5 | -1.9 | -12.0 |  |
| sharp_gap | close | pin $2k+ | 113-157 | 41.9 | -3.4 | -14.5 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 150-187 | 44.5 | -2.1 | -12.4 |  |
| money_moving | close | pin $2k+ | 116-154 | 43.0 | -3.1 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.8 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 62-58 | 51.7 | 1.7 | -3.8 |  |
| consensus_gap | close | pin $2k+ | 52-45 | 53.6 | 2.9 | 1.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.4 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.5 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.7 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.5 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.5 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.9 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.9 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.8 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.8 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-19 | 55.8 | 2.0 | -7.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.2 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 89-72 | 55.3 | 1.8 | -3.0 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 107-95 | 53.0 | -1.1 | -1.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 103-93 | 52.6 | -0.7 | -1.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 143-183 | 43.9 | -2.0 | -12.3 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 114-73 | 61.0 | 0.8 | -1.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 75-90 | 45.5 | -2.7 | -10.6 |  |
| money_delta+money_moving | close | 3k+ bets | 42-59 | 41.6 | 1.1 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 82-54 | 60.3 | 2.6 | 1.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 67-74 | 47.5 | -0.7 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 40-20 | 66.7 | 5.5 | 9.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 32-34 | 48.5 | 1.9 | -12.8 |  |
| follow_move+money_moving | close | 3k+ bets | 77-89 | 46.4 | -3.1 | -10.7 |  |
| money_moving+pin_move | close | 3k+ bets | 67-73 | 47.9 | -0.9 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 3.0 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 20-25 | 44.4 | -3.0 | -10.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.2 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 41-59 | 41.0 | 0.5 | -9.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -8.9 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.0 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.7 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.5 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.4 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 29-34 | 46.0 | 1.5 | -14.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.5 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.2 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.3 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.5 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.5 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.6 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.1 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 29.9 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-39 | 25.0 | -11.2 | -37.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -7.9 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.4 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.3 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.5 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-40 | 25.9 | -9.9 | -30.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-15 | 28.6 | -11.0 | -45.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.4 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.8 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.8 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.2 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 92-73 | 55.8 | 2.5 | -1.6 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 85-77 | 52.5 | -1.2 | -2.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 83-77 | 51.9 | -1.2 | -2.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 111-152 | 42.2 | -3.3 | -14.9 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 94-56 | 62.7 | 2.4 | 1.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -2.8 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 35-51 | 40.7 | 1.8 | -7.8 |  |
| money_level+pin_move | close | pin $2k+ | 83-55 | 60.1 | 2.5 | 1.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 69-75 | 47.9 | -0.2 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 33-15 | 68.8 | 7.4 | 14.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 26-25 | 51.0 | 4.0 | -9.0 |  |
| follow_move+money_moving | close | pin $2k+ | 63-72 | 46.7 | -2.6 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 69-74 | 48.3 | -0.4 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.3 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.6 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.6 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.6 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.6 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 24-25 | 49.0 | 3.1 | -10.7 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.3 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.5 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.1 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 16-19 | 45.7 | -0.9 | -8.6 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.7 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 0.9 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.4 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 30.9 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.2 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-40 | 25.9 | -9.9 | -35.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.2 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.1 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 8.2 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-41 | 26.8 | -8.7 | -28.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 5-14 | 26.3 | -12.1 | -49.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 8.0 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.4 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.7 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.6 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.8 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.2 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.6 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.8 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.4 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.6 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.9 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.1 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.3 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.2 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.8 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.5 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.8 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.4 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.5 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.5 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.6 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.2 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.3 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.7 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.7 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.0 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.4 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.4 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.4 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.5 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.5 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.6 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.5 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.0 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.3 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.7 | 55.5 |  |
| pin_move | close | 3k+ bets | 120-104 | 53.6 | 1.9 | -1.3 |  |
| pin_move | close | pin $2k+ | 123-105 | 53.9 | 2.4 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 53-80 | 39.8 | -1.8 | -14.6 |  |
| money_delta | close | pin $2k+ | 43-70 | 38.1 | -2.3 | -16.4 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-40 | 25.9 | -9.9 | -30.2 |  |
| pin_rlm | close | pin $2k+ | 15-41 | 26.8 | -8.7 | -28.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 164-139 | 54.1 | 0.6 | -5.6 |  |
| follow_move | close | pin $2k+ | 133-106 | 55.6 | 1.8 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.4 | 16.3 |  |
| money_level | close | 3k+ bets | 203-135 | 60.1 | 1.5 | 2.6 |  |
| money_level | close | pin $2k+ | 165-106 | 60.9 | 2.2 | 4.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 146-190 | 43.5 | -1.9 | -12.0 |  |
| sharp_gap | close | pin $2k+ | 113-157 | 41.9 | -3.4 | -14.5 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 150-187 | 44.5 | -2.1 | -12.4 |  |
| money_moving | close | pin $2k+ | 116-154 | 43.0 | -3.1 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.8 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 62-58 | 51.7 | 1.7 | -3.8 |  |
| consensus_gap | close | pin $2k+ | 52-45 | 53.6 | 2.9 | 1.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.4 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.5 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.7 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.5 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.5 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.9 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.9 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.8 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.8 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.4 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.5 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.4 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.4 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-19 | 55.8 | 2.0 | -7.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.2 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 89-72 | 55.3 | 1.8 | -3.0 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 107-95 | 53.0 | -1.1 | -1.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 103-93 | 52.6 | -0.7 | -1.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 143-183 | 43.9 | -2.0 | -12.3 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 114-73 | 61.0 | 0.8 | -1.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 75-90 | 45.5 | -2.7 | -10.6 |  |
| money_delta+money_moving | close | 3k+ bets | 42-59 | 41.6 | 1.1 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 82-54 | 60.3 | 2.6 | 1.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 67-74 | 47.5 | -0.7 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 40-20 | 66.7 | 5.5 | 9.3 |  |
| consensus_gap+money_moving | close | 3k+ bets | 32-34 | 48.5 | 1.9 | -12.8 |  |
| follow_move+money_moving | close | 3k+ bets | 77-89 | 46.4 | -3.1 | -10.7 |  |
| money_moving+pin_move | close | 3k+ bets | 67-73 | 47.9 | -0.9 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 3.0 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 20-25 | 44.4 | -3.0 | -10.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.2 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 41-59 | 41.0 | 0.5 | -9.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -8.9 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.2 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.0 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.7 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.5 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.4 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 29-34 | 46.0 | 1.5 | -14.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.5 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.2 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.3 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.5 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.5 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.6 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.1 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 29.9 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-39 | 25.0 | -11.2 | -37.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -7.9 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.4 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.3 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.5 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-40 | 25.9 | -9.9 | -30.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-15 | 28.6 | -11.0 | -45.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.4 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.8 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.8 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.2 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 92-73 | 55.8 | 2.5 | -1.6 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 85-77 | 52.5 | -1.2 | -2.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 83-77 | 51.9 | -1.2 | -2.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 111-152 | 42.2 | -3.3 | -14.9 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 94-56 | 62.7 | 2.4 | 1.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -2.8 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 35-51 | 40.7 | 1.8 | -7.8 |  |
| money_level+pin_move | close | pin $2k+ | 83-55 | 60.1 | 2.5 | 1.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 69-75 | 47.9 | -0.2 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 33-15 | 68.8 | 7.4 | 14.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 26-25 | 51.0 | 4.0 | -9.0 |  |
| follow_move+money_moving | close | pin $2k+ | 63-72 | 46.7 | -2.6 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 69-74 | 48.3 | -0.4 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.3 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.6 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.6 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.6 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.6 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 24-25 | 49.0 | 3.1 | -10.7 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.3 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.5 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.1 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 16-19 | 45.7 | -0.9 | -8.6 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.7 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 0.9 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.4 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 30.9 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.2 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-40 | 25.9 | -9.9 | -35.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.2 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.1 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 8.2 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-41 | 26.8 | -8.7 | -28.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 5-14 | 26.3 | -12.1 | -49.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 8.0 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.4 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.7 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.6 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.8 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.2 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.6 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.8 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.4 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.6 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.9 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.1 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.3 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.2 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.8 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.5 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.8 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.4 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.5 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.5 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.6 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.2 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.3 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.7 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.7 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.6 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.0 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.4 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.4 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.4 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.6 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.5 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.5 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.5 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.6 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.5 | -100.0 | 1.0 |
