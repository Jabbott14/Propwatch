# NCAAF scorecard

Generated 2026-12-29 07:03 UTC. 106 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 106 on or after it (forward).**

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
sample ran **53.8% favourites** (n=106) and **59.4% overs** (n=106) and **75.2% moneyline favourites** (n=105).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=106 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 27.9 | 12.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-83 | 53.1 | 52.1 | 1.0 | -1.39 | -0.8 | 0.28 | 46.3 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.8 | -10.8 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.4 | 4.4 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.2 | 8.5 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.9 | 12.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.7 | 8.3 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.5 | -7.2 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-32 | 59.0 | 55.2 | 3.8 | +5.65 | 7.2 | 0.42 | 51.3 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.5 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.4 | -16.3 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.2 | 3.3 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.6 | -41.6 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.4 | -59.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.6 | -1.1 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.1 | 8.0 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.4 | -25.1 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.2 | 3.7 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 24.8 | 12.7 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 66.1 | -11.5 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.8 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.3 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.4 | 40.6 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.4 | 40.6 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.0 | 7.0 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 111-95 | 53.9 | 51.8 | 2.1 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_delta | both | 47-73 | 39.2 | 40.5 | -1.4 | -17.63 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.1 | -11.1 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 152-128 | 54.3 | 53.7 | 0.6 | -12.84 | -4.6 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 188-124 | 60.3 | 59.0 | 1.2 | +10.41 | 3.3 |  |  | no edge shown yet |
| sharp_gap | both | 135-175 | 43.5 | 45.3 | -1.7 | -35.24 | -11.4 |  |  | no edge shown yet |
| money_moving | both | 139-172 | 44.7 | 46.7 | -2.0 | -36.63 | -11.8 |  |  | no edge shown yet |
| pin_value | both | 51-63 | 44.7 | 46.6 | -1.9 | -7.31 | -6.4 |  |  | no edge shown yet |
| consensus_gap | both | 55-53 | 50.9 | 50.9 | -0.0 | -6.18 | -5.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 20-18 | 52.6 | 56.5 | -3.8 | -6.0 | -15.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 25-11 | 69.4 | 54.9 | 14.5 | +7.4 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-23 | 47.7 | 46.2 | 1.6 | +2.79 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 81-64 | 55.9 | 53.7 | 2.1 | -1.8 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-22 | 42.1 | 49.9 | -7.8 | -7.8 | -20.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 98-86 | 53.3 | 54.4 | -1.2 | -2.8 | -1.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 94-84 | 52.8 | 53.5 | -0.6 | -1.0 | -0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 132-168 | 44.0 | 45.8 | -1.8 | -35.05 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 30-29 | 50.8 | 49.2 | 1.6 | +1.17 | 2.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 105-66 | 61.4 | 60.6 | 0.8 | -0.37 | -0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 69-81 | 46.0 | 48.2 | -2.2 | -13.71 | -9.1 |  |  | no edge shown yet |
| money_delta+money_moving | both | 39-56 | 41.1 | 39.4 | 1.6 | -7.8 | -8.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 74-50 | 59.7 | 58.1 | 1.6 | +1.19 | 1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 61-68 | 47.3 | 48.2 | -1.0 | -4.14 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 37-19 | 66.1 | 62.3 | 3.7 | +4.01 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 26-31 | 45.6 | 47.9 | -2.3 | -11.19 | -19.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 71-80 | 47.0 | 49.7 | -2.7 | -14.08 | -9.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 61-67 | 47.7 | 48.8 | -1.2 | -7.38 | -5.8 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.9 | 4.3 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-23 | 42.5 | 47.0 | -4.5 | -5.72 | -14.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.0 | -0.3 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-56 | 40.4 | 39.4 | 1.0 | -8.69 | -9.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.7 | -27.3 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.1 | -9.1 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.0 | 7.0 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.6 | 7.1 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.7 | 7.4 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 38.0 | -28.0 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 23-31 | 42.6 | 45.4 | -2.8 | -11.93 | -22.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.0 | -8.0 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.4 | 7.3 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-36 | 36.8 | 46.2 | -9.4 | -17.26 | -30.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-36 | 39.0 | 45.7 | -6.8 | -12.13 | -20.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.6 | 10.7 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.1 | -15.3 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.8 | -1.6 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.8 | -2.7 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.0 | 34.0 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.5 | -12.6 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.5 | -9.3 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.6 | -17.4 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.7 | 10.3 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.1 | -15.3 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.1 | -11.1 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.8 | -16.6 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.4 | -42.4 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.7 | -5.7 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.2 | -2.9 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.5 | -19.3 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.3 | 6.9 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 38-22 | 63.3 | 55.0 | 8.3 | +6.91 | 11.5 |  |  | no edge shown yet |
| pin_move | spread | 40-34 | 54.1 | 51.3 | 2.7 | +1.82 | 2.5 |  |  | no edge shown yet |
| pin_move | total | 33-39 | 45.8 | 49.5 | -3.6 | -8.78 | -12.2 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-20 | 51.2 | 48.4 | 2.8 | -1.13 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-25 | 37.5 | 45.3 | -7.8 | -11.31 | -28.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 64-38 | 62.7 | 59.9 | 2.8 | -2.85 | -2.8 |  |  | no edge shown yet |
| follow_move | spread | 48-38 | 55.8 | 51.3 | 4.5 | +5.4 | 6.3 |  |  | no edge shown yet |
| follow_move | total | 40-52 | 43.5 | 49.0 | -5.5 | -15.39 | -16.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 76-28 | 73.1 | 69.4 | 3.7 | +4.44 | 4.3 |  |  | no edge shown yet |
| money_level | spread | 56-46 | 54.9 | 51.1 | 3.8 | +4.89 | 4.8 |  |  | no edge shown yet |
| money_level | total | 56-50 | 52.8 | 56.4 | -3.6 | +1.08 | 1.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-68 | 32.0 | 32.3 | -0.3 | -21.51 | -21.5 |  |  | no edge shown yet |
| sharp_gap | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | no edge shown yet |
| sharp_gap | total | 48-57 | 45.7 | 53.0 | -7.3 | -13.44 | -12.8 |  |  | no edge shown yet |
| money_moving | moneyline | 36-65 | 35.6 | 36.8 | -1.1 | -22.96 | -22.7 |  |  | no edge shown yet |
| money_moving | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | no edge shown yet |
| money_moving | total | 48-57 | 45.7 | 53.0 | -7.3 | -13.38 | -12.7 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.5 | -11.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 27-25 | 51.9 | 49.9 | 2.1 | -1.7 | -3.3 |  |  | no edge shown yet |
| pin_value | total | 21-26 | 44.7 | 47.8 | -3.1 | -7.15 | -15.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -4.0 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 22-13 | 62.9 | 49.7 | 13.2 | +6.1 | 17.4 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.4 | -14.9 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.8 | 1.1 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.9 | -0.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.3 | -5.6 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.3 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 52-16 | 76.5 | 71.5 | 4.9 | +1.55 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21 | 47.5 | 45.0 | 2.5 | -2.2 | -5.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 32-16 | 66.7 | 60.5 | 6.2 | +1.82 | 3.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-13 | 60.6 | 58.4 | 2.2 | -0.58 | -1.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 28-8 | 77.8 | 69.6 | 8.1 | +1.59 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-15 | 48.3 | 40.4 | 7.8 | +2.2 | 7.6 |  |  | keep collecting (29/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-21 | 43.2 | 38.4 | 4.8 | -1.66 | -4.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.8 | 17.3 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.8 | 15.2 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.8 | -4.8 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.2 | -7.0 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-10 | 60.0 | 53.0 | 7.0 | +1.39 | 5.5 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | moneyline | 30-62 | 32.6 | 33.0 | -0.4 | -21.49 | -23.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.0 | 10.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.1 | 3.6 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.1 | 0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.8 | 37.7 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.6 | 17.5 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.1 | 3.6 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.8 | -2.8 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.8 | 16.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.8 | 7.2 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.2 | 6.2 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.4 | 7.3 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-15 | 46.4 | 37.4 | 9.0 | +5.61 | 20.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 29.8 | -29.8 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.4 | -8.1 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.0 | 10.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.8 | -24.8 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.8 | -19.8 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.4 | -11.2 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.0 | -17.7 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 34.9 | -34.9 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.4 | -25.1 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.2 | -75.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.8 | 75.2 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.8 | 75.2 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 6-5 | 54.5 | 51.7 | 2.8 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| consensus_gap+pin_move | spread | 11-3 | 78.6 | 51.6 | 27.0 | +6.53 | 46.6 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.5 | 15.7 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 30-20 | 60.0 | 51.7 | 8.3 | +7.05 | 14.1 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.4 | 1.2 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 42-35 | 54.5 | 50.6 | 3.9 | +3.0 | 3.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 42-35 | 54.5 | 50.6 | 3.9 | +3.0 | 3.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.8 | 3.7 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.8 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 32-22 | 59.3 | 51.8 | 7.4 | +6.92 | 12.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 31-25 | 55.4 | 51.2 | 4.1 | +2.89 | 5.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 31-25 | 55.4 | 51.2 | 4.1 | +2.89 | 5.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-9 | 47.1 | 49.3 | -2.3 | -1.67 | -9.8 |  |  | keep collecting (17/30) |
| money_delta+money_moving | spread | 16-14 | 53.3 | 48.5 | 4.8 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-14 | 53.3 | 48.5 | 4.8 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 12-5 | 70.6 | 51.1 | 19.5 | +5.39 | 31.7 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.2 | -21.2 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.4 | 3.2 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 26-21 | 55.3 | 52.2 | 3.2 | +2.32 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 28-22 | 56.0 | 51.2 | 4.8 | +3.02 | 6.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 28-22 | 56.0 | 51.2 | 4.8 | +3.02 | 6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.2 | 53.8 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.2 | 53.8 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.5 | -8.5 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.2 | 28.8 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.7 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.7 | -15.4 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.7 | 32.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.2 | 3.8 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.7 | -15.4 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-28 | 42.9 | 55.2 | -12.3 | -8.84 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-28 | 40.4 | 49.0 | -8.6 | -10.67 | -22.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 22-35 | 38.6 | 51.5 | -12.9 | -14.94 | -26.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.3 | -4.4 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 20-21 | 48.8 | 54.8 | -6.1 | -2.72 | -6.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-39 | 48.7 | 56.5 | -7.8 | -5.4 | -7.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-31 | 39.2 | 51.3 | -12.1 | -12.77 | -25.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.3 | 6.9 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-38 | 48.6 | 56.6 | -8.0 | -5.23 | -7.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 47-56 | 45.6 | 53.0 | -7.4 | -13.27 | -12.9 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.4 | -16.6 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.7 | -15.7 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.7 | -15.7 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.3 | -9.3 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.2 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 21-34 | 38.2 | 51.5 | -13.4 | -14.77 | -26.9 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-11 | 31.2 | 46.5 | -15.2 | -6.63 | -41.4 |  |  | keep collecting (16/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.0 | -11.2 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-18 | 30.8 | 49.3 | -18.5 | -10.74 | -41.3 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | total | 9-18 | 33.3 | 49.0 | -15.6 | -9.91 | -36.7 |  |  | keep collecting (27/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.8 | -22.5 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.6 | -6.8 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 42.0 | -26.6 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-30 | 38.8 | 51.3 | -12.6 | -12.6 | -25.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.5 | 7.5 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.7 | -45.7 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.9 | -42.9 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.3 | -24.3 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.9 | -46.9 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.9 | -46.9 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.9 | -44.9 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.7 | -45.7 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-15 | 46.4 | 46.6 | -0.2 | -3.25 | -11.6 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.6 | -29.5 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.9 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.6 | -7.2 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.6 | 30.9 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.9 | 8.1 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.6 | -3.1 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.9 | 8.1 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.6 | -40.6 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.7 | 4.3 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 27.9 | 12.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-83 | 53.1 | 52.1 | 1.0 | -1.39 | -0.8 | 0.28 | 46.3 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.8 | -10.8 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.4 | 4.4 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.2 | 8.5 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.9 | 12.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.7 | 8.3 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.5 | -7.2 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-32 | 59.0 | 55.2 | 3.8 | +5.65 | 7.2 | 0.42 | 51.3 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.5 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.4 | -16.3 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.2 | 3.3 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.6 | -41.6 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.4 | -59.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.6 | -1.1 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.1 | 8.0 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.4 | -25.1 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.2 | 3.7 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 24.8 | 12.7 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 66.1 | -11.5 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.8 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.3 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.4 | 40.6 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.4 | 40.6 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 37.0 | 7.0 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 111-95 | 53.9 | 51.8 | 2.1 | -0.04 | -0.0 |  |  | no edge shown yet |
| money_delta | both | 47-73 | 39.2 | 40.5 | -1.4 | -17.63 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.1 | -11.1 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 152-128 | 54.3 | 53.7 | 0.6 | -12.84 | -4.6 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 188-124 | 60.3 | 59.0 | 1.2 | +10.41 | 3.3 |  |  | no edge shown yet |
| sharp_gap | both | 135-175 | 43.5 | 45.3 | -1.7 | -35.24 | -11.4 |  |  | no edge shown yet |
| money_moving | both | 139-172 | 44.7 | 46.7 | -2.0 | -36.63 | -11.8 |  |  | no edge shown yet |
| pin_value | both | 51-63 | 44.7 | 46.6 | -1.9 | -7.31 | -6.4 |  |  | no edge shown yet |
| consensus_gap | both | 55-53 | 50.9 | 50.9 | -0.0 | -6.18 | -5.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 20-18 | 52.6 | 56.5 | -3.8 | -6.0 | -15.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 25-11 | 69.4 | 54.9 | 14.5 | +7.4 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-23 | 47.7 | 46.2 | 1.6 | +2.79 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 81-64 | 55.9 | 53.7 | 2.1 | -1.8 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-22 | 42.1 | 49.9 | -7.8 | -7.8 | -20.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 98-86 | 53.3 | 54.4 | -1.2 | -2.8 | -1.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 94-84 | 52.8 | 53.5 | -0.6 | -1.0 | -0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 132-168 | 44.0 | 45.8 | -1.8 | -35.05 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 30-29 | 50.8 | 49.2 | 1.6 | +1.17 | 2.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 105-66 | 61.4 | 60.6 | 0.8 | -0.37 | -0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 69-81 | 46.0 | 48.2 | -2.2 | -13.71 | -9.1 |  |  | no edge shown yet |
| money_delta+money_moving | both | 39-56 | 41.1 | 39.4 | 1.6 | -7.8 | -8.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 74-50 | 59.7 | 58.1 | 1.6 | +1.19 | 1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 61-68 | 47.3 | 48.2 | -1.0 | -4.14 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 37-19 | 66.1 | 62.3 | 3.7 | +4.01 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 26-31 | 45.6 | 47.9 | -2.3 | -11.19 | -19.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 71-80 | 47.0 | 49.7 | -2.7 | -14.08 | -9.3 |  |  | no edge shown yet |
| money_moving+pin_move | both | 61-67 | 47.7 | 48.8 | -1.2 | -7.38 | -5.8 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.9 | 4.3 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-23 | 42.5 | 47.0 | -4.5 | -5.72 | -14.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.0 | -0.3 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-56 | 40.4 | 39.4 | 1.0 | -8.69 | -9.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.7 | -27.3 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.1 | -9.1 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.4 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.0 | 7.0 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.6 | 7.1 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.7 | 7.4 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 38.0 | -28.0 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 23-31 | 42.6 | 45.4 | -2.8 | -11.93 | -22.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.0 | -8.0 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.4 | 7.3 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-36 | 36.8 | 46.2 | -9.4 | -17.26 | -30.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-36 | 39.0 | 45.7 | -6.8 | -12.13 | -20.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.6 | 10.7 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.1 | -15.3 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.8 | -1.6 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.8 | -2.7 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.0 | 34.0 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.5 | -12.6 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.5 | -9.3 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.6 | -17.4 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.7 | 10.3 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.1 | -15.3 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.1 | -11.1 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.8 | -16.6 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.4 | -42.4 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.7 | -5.7 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.2 | -2.9 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.5 | -19.3 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.3 | 6.9 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 38-22 | 63.3 | 55.0 | 8.3 | +6.91 | 11.5 |  |  | no edge shown yet |
| pin_move | spread | 40-34 | 54.1 | 51.3 | 2.7 | +1.82 | 2.5 |  |  | no edge shown yet |
| pin_move | total | 33-39 | 45.8 | 49.5 | -3.6 | -8.78 | -12.2 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-20 | 51.2 | 48.4 | 2.8 | -1.13 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-25 | 37.5 | 45.3 | -7.8 | -11.31 | -28.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 64-38 | 62.7 | 59.9 | 2.8 | -2.85 | -2.8 |  |  | no edge shown yet |
| follow_move | spread | 48-38 | 55.8 | 51.3 | 4.5 | +5.4 | 6.3 |  |  | no edge shown yet |
| follow_move | total | 40-52 | 43.5 | 49.0 | -5.5 | -15.39 | -16.7 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 76-28 | 73.1 | 69.4 | 3.7 | +4.44 | 4.3 |  |  | no edge shown yet |
| money_level | spread | 56-46 | 54.9 | 51.1 | 3.8 | +4.89 | 4.8 |  |  | no edge shown yet |
| money_level | total | 56-50 | 52.8 | 56.4 | -3.6 | +1.08 | 1.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-68 | 32.0 | 32.3 | -0.3 | -21.51 | -21.5 |  |  | no edge shown yet |
| sharp_gap | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | no edge shown yet |
| sharp_gap | total | 48-57 | 45.7 | 53.0 | -7.3 | -13.44 | -12.8 |  |  | no edge shown yet |
| money_moving | moneyline | 36-65 | 35.6 | 36.8 | -1.1 | -22.96 | -22.7 |  |  | no edge shown yet |
| money_moving | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | no edge shown yet |
| money_moving | total | 48-57 | 45.7 | 53.0 | -7.3 | -13.38 | -12.7 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.5 | -11.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 27-25 | 51.9 | 49.9 | 2.1 | -1.7 | -3.3 |  |  | no edge shown yet |
| pin_value | total | 21-26 | 44.7 | 47.8 | -3.1 | -7.15 | -15.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -4.0 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 22-13 | 62.9 | 49.7 | 13.2 | +6.1 | 17.4 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.4 | -14.9 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.8 | 1.1 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.9 | -0.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.3 | -5.6 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.3 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 52-16 | 76.5 | 71.5 | 4.9 | +1.55 | 2.3 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21 | 47.5 | 45.0 | 2.5 | -2.2 | -5.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 32-16 | 66.7 | 60.5 | 6.2 | +1.82 | 3.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-13 | 60.6 | 58.4 | 2.2 | -0.58 | -1.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 28-8 | 77.8 | 69.6 | 8.1 | +1.59 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-15 | 48.3 | 40.4 | 7.8 | +2.2 | 7.6 |  |  | keep collecting (29/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-21 | 43.2 | 38.4 | 4.8 | -1.66 | -4.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.8 | 17.3 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.8 | 15.2 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.8 | -4.8 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.2 | -7.0 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-10 | 60.0 | 53.0 | 7.0 | +1.39 | 5.5 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | moneyline | 30-62 | 32.6 | 33.0 | -0.4 | -21.49 | -23.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.0 | 10.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.1 | 3.6 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.1 | 0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.8 | 37.7 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.6 | 17.5 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.1 | 3.6 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.8 | -2.8 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.8 | 16.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.8 | 7.2 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.2 | 6.2 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.4 | 7.3 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-15 | 46.4 | 37.4 | 9.0 | +5.61 | 20.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 29.8 | -29.8 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.4 | -8.1 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.0 | 10.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.8 | -24.8 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.8 | -19.8 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.4 | -11.2 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.0 | -17.7 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 34.9 | -34.9 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.4 | -25.1 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.2 | -75.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.8 | 75.2 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.8 | 75.2 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 6-5 | 54.5 | 51.7 | 2.8 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| consensus_gap+pin_move | spread | 11-3 | 78.6 | 51.6 | 27.0 | +6.53 | 46.6 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.5 | 15.7 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 30-20 | 60.0 | 51.7 | 8.3 | +7.05 | 14.1 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.4 | 1.2 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 42-35 | 54.5 | 50.6 | 3.9 | +3.0 | 3.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 42-35 | 54.5 | 50.6 | 3.9 | +3.0 | 3.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 55-50 | 52.4 | 50.0 | 2.4 | -0.29 | -0.3 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.8 | 3.7 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.8 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 32-22 | 59.3 | 51.8 | 7.4 | +6.92 | 12.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 31-25 | 55.4 | 51.2 | 4.1 | +2.89 | 5.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 31-25 | 55.4 | 51.2 | 4.1 | +2.89 | 5.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-9 | 47.1 | 49.3 | -2.3 | -1.67 | -9.8 |  |  | keep collecting (17/30) |
| money_delta+money_moving | spread | 16-14 | 53.3 | 48.5 | 4.8 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-14 | 53.3 | 48.5 | 4.8 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 12-5 | 70.6 | 51.1 | 19.5 | +5.39 | 31.7 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.2 | -21.2 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.4 | 3.2 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 26-21 | 55.3 | 52.2 | 3.2 | +2.32 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 28-22 | 56.0 | 51.2 | 4.8 | +3.02 | 6.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 28-22 | 56.0 | 51.2 | 4.8 | +3.02 | 6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.2 | 53.8 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.2 | 53.8 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.5 | -8.5 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.2 | 28.8 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.3 | 9.8 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.7 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.7 | -15.4 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.7 | 32.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.2 | 3.8 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.7 | -15.4 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-28 | 42.9 | 55.2 | -12.3 | -8.84 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-28 | 40.4 | 49.0 | -8.6 | -10.67 | -22.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 22-35 | 38.6 | 51.5 | -12.9 | -14.94 | -26.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.3 | -4.4 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 20-21 | 48.8 | 54.8 | -6.1 | -2.72 | -6.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-39 | 48.7 | 56.5 | -7.8 | -5.4 | -7.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-31 | 39.2 | 51.3 | -12.1 | -12.77 | -25.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.3 | 6.9 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-38 | 48.6 | 56.6 | -8.0 | -5.23 | -7.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 47-56 | 45.6 | 53.0 | -7.4 | -13.27 | -12.9 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.4 | -16.6 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.7 | -15.7 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.7 | -15.7 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.3 | -9.3 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.2 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 21-34 | 38.2 | 51.5 | -13.4 | -14.77 | -26.9 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-11 | 31.2 | 46.5 | -15.2 | -6.63 | -41.4 |  |  | keep collecting (16/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.0 | -11.2 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-18 | 30.8 | 49.3 | -18.5 | -10.74 | -41.3 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | total | 9-18 | 33.3 | 49.0 | -15.6 | -9.91 | -36.7 |  |  | keep collecting (27/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.8 | -22.5 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.6 | -6.8 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 42.0 | -26.6 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-30 | 38.8 | 51.3 | -12.6 | -12.6 | -25.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.5 | 7.5 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.7 | -45.7 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.9 | -42.9 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.3 | -24.3 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.9 | -46.9 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.9 | -46.9 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.9 | -44.9 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.7 | -45.7 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 44.1 | -37.9 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.3 | -29.3 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-15 | 46.4 | 46.6 | -0.2 | -3.25 | -11.6 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.6 | -29.5 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.9 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.6 | -7.2 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.6 | 30.9 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.9 | 8.1 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.6 | -3.1 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.9 | 8.1 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.6 | -40.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.6 | -40.6 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.7 | 4.3 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.6 | -40.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.1 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.7 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| pin_move | close | 3k+ bets | 108-94 | 53.5 | 1.5 | -1.1 |  |
| pin_move | close | pin $2k+ | 111-95 | 53.9 | 2.1 | -0.0 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 45-70 | 39.1 | -1.8 | -14.7 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -2.7 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.6 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.1 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 145-127 | 53.3 | -0.3 | -6.5 |  |
| follow_move | close | pin $2k+ | 121-97 | 55.5 | 1.3 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.7 | 16.3 |  |
| money_level | close | 3k+ bets | 182-121 | 60.1 | 1.1 | 3.0 |  |
| money_level | close | pin $2k+ | 149-98 | 60.3 | 1.2 | 3.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 131-170 | 43.5 | -1.8 | -11.4 |  |
| sharp_gap | close | pin $2k+ | 101-145 | 41.1 | -4.0 | -15.6 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 135-167 | 44.7 | -2.1 | -11.8 |  |
| money_moving | close | pin $2k+ | 104-142 | 42.3 | -3.8 | -15.6 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 50-60 | 45.5 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 51-63 | 44.7 | -1.9 | -6.4 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 55-52 | 51.4 | 0.2 | -4.8 |  |
| consensus_gap | close | pin $2k+ | 47-42 | 52.8 | 1.3 | -0.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.8 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.8 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.3 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -2.8 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.3 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.2 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.2 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-18 | 52.6 | -3.8 | -15.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | 3k+ bets | 78-63 | 55.3 | 1.3 | -2.9 |  |
| follow_move+pin_value | close | 3k+ bets | 16-22 | 42.1 | -7.8 | -20.5 |  |
| money_level+money_moving | close | 3k+ bets | 95-84 | 53.1 | -1.3 | -2.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 91-82 | 52.6 | -0.8 | -1.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 128-163 | 44.0 | -1.9 | -11.7 |  |
| pin_move+pin_value | close | 3k+ bets | 30-29 | 50.8 | 1.6 | 2.0 |  |
| follow_move+money_level | close | 3k+ bets | 100-65 | 60.6 | 0.0 | -1.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 65-80 | 44.8 | -3.3 | -11.6 |  |
| money_delta+money_moving | close | 3k+ bets | 37-54 | 40.7 | 0.8 | -8.9 |  |
| money_level+pin_move | close | 3k+ bets | 73-49 | 59.8 | 1.6 | 1.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 59-67 | 46.8 | -1.5 | -4.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 37-19 | 66.1 | 3.7 | 7.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 26-30 | 46.4 | -1.9 | -18.2 |  |
| follow_move+money_moving | close | 3k+ bets | 67-79 | 45.9 | -3.8 | -11.8 |  |
| money_moving+pin_move | close | 3k+ bets | 59-66 | 47.2 | -1.7 | -6.9 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.9 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 16-23 | 41.0 | -6.0 | -17.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.8 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 36-54 | 40.0 | 0.2 | -10.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.3 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.5 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.1 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.8 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.6 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -28.0 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 23-30 | 43.4 | -2.4 | -20.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.0 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.3 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-35 | 37.5 | -8.5 | -29.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-35 | 39.7 | -5.8 | -19.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.5 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.2 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.6 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.8 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.8 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.3 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.2 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.3 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.6 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.2 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.6 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.1 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.9 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.3 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 16-12 | 57.1 | -1.1 | -3.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 81-64 | 55.9 | 2.1 | -1.2 |  |
| follow_move+pin_value | close | pin $2k+ | 16-22 | 42.1 | -7.8 | -20.5 |  |
| money_level+money_moving | close | pin $2k+ | 75-71 | 51.4 | -2.6 | -4.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 73-71 | 50.7 | -2.7 | -4.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 99-140 | 41.4 | -4.0 | -16.1 |  |
| pin_move+pin_value | close | pin $2k+ | 30-29 | 50.8 | 1.6 | 2.0 |  |
| follow_move+money_level | close | pin $2k+ | 85-51 | 62.5 | 1.6 | 1.3 |  |
| follow_move+sharp_gap | close | pin $2k+ | 54-66 | 45.0 | -3.5 | -11.5 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.7 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 74-50 | 59.7 | 1.6 | 1.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 61-68 | 47.3 | -1.0 | -3.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 30-15 | 66.7 | 4.2 | 10.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 21-24 | 46.7 | -1.3 | -18.6 |  |
| follow_move+money_moving | close | pin $2k+ | 56-65 | 46.3 | -3.3 | -10.4 |  |
| money_moving+pin_move | close | pin $2k+ | 61-67 | 47.7 | -1.2 | -5.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.7 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.8 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.5 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.3 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.7 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 19-24 | 44.2 | -2.5 | -20.9 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-36 | 36.8 | -9.4 | -30.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-36 | 39.0 | -6.8 | -20.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.7 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.4 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.1 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.5 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.3 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.6 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.7 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.0 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.4 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.6 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.3 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.4 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.3 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.3 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.1 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.2 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -18.0 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.4 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.7 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.9 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.6 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.3 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.2 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.6 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.2 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.3 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.9 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.7 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.3 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.7 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.1 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.6 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.2 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.2 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.3 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.6 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.6 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.7 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.5 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.2 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.2 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.2 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.2 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.8 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.2 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.6 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.8 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.6 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.1 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.7 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| pin_move | close | 3k+ bets | 108-94 | 53.5 | 1.5 | -1.1 |  |
| pin_move | close | pin $2k+ | 111-95 | 53.9 | 2.1 | -0.0 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 45-70 | 39.1 | -1.8 | -14.7 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -2.7 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.6 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.1 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 145-127 | 53.3 | -0.3 | -6.5 |  |
| follow_move | close | pin $2k+ | 121-97 | 55.5 | 1.3 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.7 | 16.3 |  |
| money_level | close | 3k+ bets | 182-121 | 60.1 | 1.1 | 3.0 |  |
| money_level | close | pin $2k+ | 149-98 | 60.3 | 1.2 | 3.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 131-170 | 43.5 | -1.8 | -11.4 |  |
| sharp_gap | close | pin $2k+ | 101-145 | 41.1 | -4.0 | -15.6 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 135-167 | 44.7 | -2.1 | -11.8 |  |
| money_moving | close | pin $2k+ | 104-142 | 42.3 | -3.8 | -15.6 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 50-60 | 45.5 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 51-63 | 44.7 | -1.9 | -6.4 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 55-52 | 51.4 | 0.2 | -4.8 |  |
| consensus_gap | close | pin $2k+ | 47-42 | 52.8 | 1.3 | -0.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.8 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.8 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.3 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -2.8 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.3 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.2 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.2 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.4 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-18 | 52.6 | -3.8 | -15.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | 3k+ bets | 78-63 | 55.3 | 1.3 | -2.9 |  |
| follow_move+pin_value | close | 3k+ bets | 16-22 | 42.1 | -7.8 | -20.5 |  |
| money_level+money_moving | close | 3k+ bets | 95-84 | 53.1 | -1.3 | -2.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 91-82 | 52.6 | -0.8 | -1.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 128-163 | 44.0 | -1.9 | -11.7 |  |
| pin_move+pin_value | close | 3k+ bets | 30-29 | 50.8 | 1.6 | 2.0 |  |
| follow_move+money_level | close | 3k+ bets | 100-65 | 60.6 | 0.0 | -1.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 65-80 | 44.8 | -3.3 | -11.6 |  |
| money_delta+money_moving | close | 3k+ bets | 37-54 | 40.7 | 0.8 | -8.9 |  |
| money_level+pin_move | close | 3k+ bets | 73-49 | 59.8 | 1.6 | 1.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 59-67 | 46.8 | -1.5 | -4.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 37-19 | 66.1 | 3.7 | 7.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 26-30 | 46.4 | -1.9 | -18.2 |  |
| follow_move+money_moving | close | 3k+ bets | 67-79 | 45.9 | -3.8 | -11.8 |  |
| money_moving+pin_move | close | 3k+ bets | 59-66 | 47.2 | -1.7 | -6.9 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.9 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 16-23 | 41.0 | -6.0 | -17.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.8 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 36-54 | 40.0 | 0.2 | -10.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.3 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.5 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.6 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.1 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.8 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.6 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -28.0 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 23-30 | 43.4 | -2.4 | -20.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.0 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.3 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-35 | 37.5 | -8.5 | -29.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-35 | 39.7 | -5.8 | -19.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.5 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.2 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.6 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.8 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.8 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.3 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.2 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.3 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.6 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.2 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.6 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.1 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.9 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.3 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 16-12 | 57.1 | -1.1 | -3.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 81-64 | 55.9 | 2.1 | -1.2 |  |
| follow_move+pin_value | close | pin $2k+ | 16-22 | 42.1 | -7.8 | -20.5 |  |
| money_level+money_moving | close | pin $2k+ | 75-71 | 51.4 | -2.6 | -4.6 |  |
| money_level+sharp_gap | close | pin $2k+ | 73-71 | 50.7 | -2.7 | -4.6 |  |
| money_moving+sharp_gap | close | pin $2k+ | 99-140 | 41.4 | -4.0 | -16.1 |  |
| pin_move+pin_value | close | pin $2k+ | 30-29 | 50.8 | 1.6 | 2.0 |  |
| follow_move+money_level | close | pin $2k+ | 85-51 | 62.5 | 1.6 | 1.3 |  |
| follow_move+sharp_gap | close | pin $2k+ | 54-66 | 45.0 | -3.5 | -11.5 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.7 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 74-50 | 59.7 | 1.6 | 1.0 |  |
| pin_move+sharp_gap | close | pin $2k+ | 61-68 | 47.3 | -1.0 | -3.2 |  |
| consensus_gap+money_level | close | pin $2k+ | 30-15 | 66.7 | 4.2 | 10.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 21-24 | 46.7 | -1.3 | -18.6 |  |
| follow_move+money_moving | close | pin $2k+ | 56-65 | 46.3 | -3.3 | -10.4 |  |
| money_moving+pin_move | close | pin $2k+ | 61-67 | 47.7 | -1.2 | -5.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.7 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.8 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.5 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.3 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.7 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.7 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 19-24 | 44.2 | -2.5 | -20.9 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-36 | 36.8 | -9.4 | -30.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-36 | 39.0 | -6.8 | -20.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.7 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.4 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.1 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.5 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.3 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.6 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.7 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.0 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.4 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.6 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.3 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.4 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.3 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.3 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.1 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.2 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -18.0 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.4 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.7 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.9 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.6 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.3 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.2 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.6 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.2 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.3 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.9 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.7 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.3 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.7 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.1 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.6 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.2 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.2 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.3 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.6 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.6 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.7 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.5 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.2 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.2 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.2 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.2 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.8 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.2 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.9 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.9 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.6 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.6 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.8 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.6 | -100.0 | 1.0 |
