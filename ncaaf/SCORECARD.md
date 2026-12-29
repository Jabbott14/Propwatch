# NCAAF scorecard

Generated 2026-12-29 23:46 UTC. 107 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 107 on or after it (forward).**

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
sample ran **53.3% favourites** (n=107) and **59.8% overs** (n=107) and **75.5% moneyline favourites** (n=106).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=107 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-83 | 53.1 | 52.1 | 1.0 | -1.39 | -0.8 | 0.28 | 46.3 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.9 | -10.9 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.3 | 4.5 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.1 | -46.1 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.8 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.0 | 8.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.7 | 8.3 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.4 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.7 | -7.3 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.5 | 25.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-32 | 59.0 | 55.2 | 3.7 | +5.65 | 7.2 | 0.42 | 51.3 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.5 | -16.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.1 | 3.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.5 | -1.0 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.1 | 3.8 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 44.9 | -14.9 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 24.5 | 13.0 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 66.2 | -11.7 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.8 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 24.5 | 25.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.1 | 32.2 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.2 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 113-96 | 54.1 | 51.9 | 2.2 | +0.02 | 0.0 |  |  | no edge shown yet |
| money_delta | both | 48-75 | 39.0 | 40.4 | -1.4 | -18.72 | -15.2 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 154-129 | 54.4 | 53.7 | 0.7 | -12.77 | -4.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 191-124 | 60.6 | 59.1 | 1.5 | +12.38 | 3.9 |  |  | no edge shown yet |
| sharp_gap | both | 137-176 | 43.8 | 45.3 | -1.5 | -34.4 | -11.0 |  |  | no edge shown yet |
| money_moving | both | 141-173 | 44.9 | 46.7 | -1.8 | -35.8 | -11.4 |  |  | no edge shown yet |
| pin_value | both | 51-64 | 44.3 | 46.5 | -2.1 | -8.31 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 55-53 | 50.9 | 51.0 | -0.1 | -6.18 | -5.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 20-18 | 52.6 | 56.5 | -3.8 | -6.0 | -15.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 25-11 | 69.4 | 54.9 | 14.5 | +7.4 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-23 | 47.7 | 46.2 | 1.6 | +2.79 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 83-65 | 56.1 | 53.9 | 2.2 | -1.74 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-22 | 42.1 | 49.7 | -7.6 | -7.8 | -20.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 100-86 | 53.8 | 54.5 | -0.8 | -0.97 | -0.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 96-84 | 53.3 | 53.5 | -0.2 | +0.83 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 134-169 | 44.2 | 45.8 | -1.6 | -34.21 | -11.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 30-29 | 50.8 | 49.1 | 1.8 | +1.17 | 2.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 107-66 | 61.8 | 60.8 | 1.1 | +0.7 | 0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 70-81 | 46.4 | 48.2 | -1.8 | -12.78 | -8.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-57 | 41.2 | 39.3 | 1.9 | -7.89 | -8.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 76-50 | 60.3 | 58.3 | 2.0 | +2.26 | 1.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 62-68 | 47.7 | 48.3 | -0.6 | -3.21 | -2.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 37-19 | 66.1 | 62.4 | 3.6 | +4.01 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 26-31 | 45.6 | 47.9 | -2.3 | -11.19 | -19.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 72-80 | 47.4 | 49.7 | -2.3 | -13.15 | -8.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 62-67 | 48.1 | 48.8 | -0.8 | -6.46 | -5.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.8 | 4.4 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-23 | 43.9 | 47.1 | -3.2 | -4.82 | -11.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 38.9 | -0.1 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-57 | 40.6 | 39.3 | 1.3 | -8.78 | -9.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.6 | -27.2 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.0 | -9.0 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.2 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.4 | 7.3 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 37.8 | -27.8 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 23-31 | 42.6 | 45.4 | -2.8 | -11.93 | -22.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 32.9 | -7.9 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.2 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-36 | 36.8 | 46.1 | -9.3 | -17.26 | -30.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-36 | 39.0 | 45.7 | -6.7 | -12.13 | -20.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.4 | 10.9 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-18 | 25.0 | 42.8 | -17.8 | -12.79 | -53.3 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.0 | -15.1 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.7 | -1.5 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.7 | -2.6 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.4 | -12.5 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.4 | -9.1 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.5 | -17.2 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.6 | 10.4 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.0 | -15.1 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.7 | -16.5 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.3 | -42.3 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.6 | -5.6 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.0 | -2.7 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.7 | 15.5 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.4 | -19.1 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 39-22 | 63.9 | 55.4 | 8.5 | +7.05 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 40-35 | 53.3 | 51.2 | 2.2 | +0.82 | 1.1 |  |  | no edge shown yet |
| pin_move | total | 34-39 | 46.6 | 49.6 | -3.0 | -7.85 | -10.8 |  |  | no edge shown yet |
| money_delta | moneyline | 11-29 | 27.5 | 27.1 | 0.4 | -6.18 | -15.5 |  |  | no edge shown yet |
| money_delta | spread | 22-20 | 52.4 | 48.6 | 3.8 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 15-26 | 36.6 | 45.0 | -8.4 | -12.31 | -30.0 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.4 | -0.5 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 65-38 | 63.1 | 60.1 | 3.0 | -2.71 | -2.6 |  |  | no edge shown yet |
| follow_move | spread | 48-39 | 55.2 | 51.2 | 4.0 | +4.4 | 5.1 |  |  | no edge shown yet |
| follow_move | total | 41-52 | 44.1 | 49.1 | -5.0 | -14.46 | -15.6 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 77-28 | 73.3 | 69.6 | 3.7 | +4.58 | 4.4 |  |  | no edge shown yet |
| money_level | spread | 57-46 | 55.3 | 50.9 | 4.4 | +5.8 | 5.6 |  |  | no edge shown yet |
| money_level | total | 57-50 | 53.3 | 56.7 | -3.4 | +2.01 | 1.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-69 | 31.7 | 32.1 | -0.4 | -22.51 | -22.3 |  |  | no edge shown yet |
| sharp_gap | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | no edge shown yet |
| sharp_gap | total | 49-57 | 46.2 | 53.1 | -6.9 | -12.51 | -11.8 |  |  | no edge shown yet |
| money_moving | moneyline | 36-66 | 35.3 | 36.5 | -1.2 | -23.96 | -23.5 |  |  | no edge shown yet |
| money_moving | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | no edge shown yet |
| money_moving | total | 49-57 | 46.2 | 53.1 | -6.9 | -12.45 | -11.7 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.3 | -11.3 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 27-25 | 51.9 | 49.9 | 2.0 | -1.7 | -3.3 |  |  | no edge shown yet |
| pin_value | total | 21-27 | 43.8 | 47.5 | -3.8 | -8.15 | -17.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -4.0 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 22-13 | 62.9 | 49.7 | 13.1 | +6.1 | 17.4 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.5 | -15.0 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.9 | 1.0 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 69.1 | -0.4 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.2 | -5.5 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.5 | 7.2 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 53-16 | 76.8 | 71.8 | 5.0 | +1.69 | 2.4 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21 | 47.5 | 44.9 | 2.6 | -2.2 | -5.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 33-16 | 67.3 | 60.9 | 6.4 | +1.96 | 4.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-13 | 60.6 | 58.5 | 2.1 | -0.58 | -1.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 29-8 | 78.4 | 70.0 | 8.4 | +1.73 | 4.7 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-15 | 48.3 | 40.3 | 7.9 | +2.2 | 7.6 |  |  | keep collecting (29/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-21 | 43.2 | 38.3 | 4.9 | -1.66 | -4.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.5 | 17.6 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.5 | 15.5 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.0 | -16.4 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.1 | -6.9 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-10 | 60.0 | 53.1 | 6.9 | +1.39 | 5.5 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | moneyline | 30-63 | 32.3 | 32.7 | -0.5 | -22.49 | -24.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 31.8 | 11.1 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-27 | 28.9 | 25.9 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 30.9 | 0.4 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.5 | 38.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.4 | 17.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-27 | 28.9 | 25.9 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.6 | -2.6 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.5 | 16.6 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.6 | 7.4 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.0 | 6.4 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 20.9 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.2 | 7.5 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-15 | 46.4 | 37.3 | 9.2 | +5.61 | 20.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 20.9 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.4 | -0.5 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 29.6 | -29.6 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.2 | -8.0 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 31.8 | 11.1 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.2 | -11.0 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 31.8 | -17.5 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 34.7 | -34.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.5 | -75.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.0 | -16.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 6-5 | 54.5 | 51.5 | 3.1 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| consensus_gap+pin_move | spread | 11-3 | 78.6 | 51.4 | 27.2 | +6.53 | 46.6 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.6 | 15.6 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 30-21 | 58.8 | 51.5 | 7.3 | +6.05 | 11.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.2 | 1.4 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 43-35 | 55.1 | 50.5 | 4.6 | +3.91 | 5.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 43-35 | 55.1 | 50.5 | 4.6 | +3.91 | 5.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.6 | 4.0 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 32-22 | 59.3 | 51.6 | 7.7 | +6.92 | 12.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 31-25 | 55.4 | 51.1 | 4.3 | +2.89 | 5.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 31-25 | 55.4 | 51.1 | 4.3 | +2.89 | 5.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.3 | 0.7 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.6 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.6 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 12-5 | 70.6 | 51.0 | 19.6 | +5.39 | 31.7 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.7 | -26.7 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.7 | -21.7 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.7 | -26.7 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.2 | 3.4 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 26-21 | 55.3 | 51.9 | 3.4 | +2.32 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 28-22 | 56.0 | 51.0 | 5.0 | +3.02 | 6.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 28-22 | 56.0 | 51.0 | 5.0 | +3.02 | 6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.7 | 53.3 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.0 | 15.7 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.7 | 53.3 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.7 | -8.7 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.7 | 28.3 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.9 | 17.8 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.9 | -15.6 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.0 | 32.0 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.7 | 3.3 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.9 | -15.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-28 | 44.0 | 55.5 | -11.5 | -7.91 | -15.8 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-28 | 41.7 | 49.2 | -7.5 | -9.74 | -20.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 23-35 | 39.7 | 51.7 | -12.0 | -14.01 | -24.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.2 | -4.3 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 21-21 | 50.0 | 55.1 | -5.1 | -1.79 | -4.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 38-39 | 49.4 | 56.8 | -7.4 | -4.47 | -5.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-31 | 40.4 | 51.5 | -11.1 | -11.84 | -22.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 37-38 | 49.3 | 56.9 | -7.6 | -4.3 | -5.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 48-56 | 46.2 | 53.2 | -7.1 | -12.34 | -11.9 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.8 | -17.0 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.9 | -15.9 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.9 | -15.9 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.1 | -9.1 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.3 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 22-34 | 39.3 | 51.8 | -12.5 | -13.84 | -24.7 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-11 | 31.2 | 46.3 | -15.1 | -6.63 | -41.4 |  |  | keep collecting (16/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.2 | -11.3 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-18 | 30.8 | 49.2 | -18.5 | -10.74 | -41.3 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | total | 9-18 | 33.3 | 48.9 | -15.6 | -9.91 | -36.7 |  |  | keep collecting (27/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.5 | -6.7 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.7 | -26.3 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 20-30 | 40.0 | 51.6 | -11.6 | -11.67 | -23.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.1 | 7.9 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.6 | -42.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.7 | -44.7 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-15 | 46.4 | 46.5 | -0.1 | -3.25 | -11.6 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.2 | -29.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.2 | 31.2 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.2 | -2.7 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.2 | -40.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.9 | 4.1 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-83 | 53.1 | 52.1 | 1.0 | -1.39 | -0.8 | 0.28 | 46.3 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.9 | -10.9 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.3 | 4.5 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.1 | -46.1 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.8 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.0 | 8.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.7 | 8.3 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.4 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.7 | -7.3 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.5 | 25.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-32 | 59.0 | 55.2 | 3.7 | +5.65 | 7.2 | 0.42 | 51.3 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.5 | -16.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.1 | 3.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.5 | -1.0 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.1 | 3.8 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 44.9 | -14.9 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 24.5 | 13.0 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 66.2 | -11.7 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.8 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 24.5 | 25.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.5 | -75.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 24.5 | -24.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.1 | 32.2 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.2 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 113-96 | 54.1 | 51.9 | 2.2 | +0.02 | 0.0 |  |  | no edge shown yet |
| money_delta | both | 48-75 | 39.0 | 40.4 | -1.4 | -18.72 | -15.2 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 154-129 | 54.4 | 53.7 | 0.7 | -12.77 | -4.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 191-124 | 60.6 | 59.1 | 1.5 | +12.38 | 3.9 |  |  | no edge shown yet |
| sharp_gap | both | 137-176 | 43.8 | 45.3 | -1.5 | -34.4 | -11.0 |  |  | no edge shown yet |
| money_moving | both | 141-173 | 44.9 | 46.7 | -1.8 | -35.8 | -11.4 |  |  | no edge shown yet |
| pin_value | both | 51-64 | 44.3 | 46.5 | -2.1 | -8.31 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 55-53 | 50.9 | 51.0 | -0.1 | -6.18 | -5.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 20-18 | 52.6 | 56.5 | -3.8 | -6.0 | -15.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 25-11 | 69.4 | 54.9 | 14.5 | +7.4 | 20.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-23 | 47.7 | 46.2 | 1.6 | +2.79 | 6.3 |  |  | no edge shown yet |
| follow_move+pin_move | both | 83-65 | 56.1 | 53.9 | 2.2 | -1.74 | -1.2 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-22 | 42.1 | 49.7 | -7.6 | -7.8 | -20.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 100-86 | 53.8 | 54.5 | -0.8 | -0.97 | -0.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 96-84 | 53.3 | 53.5 | -0.2 | +0.83 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 134-169 | 44.2 | 45.8 | -1.6 | -34.21 | -11.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 30-29 | 50.8 | 49.1 | 1.8 | +1.17 | 2.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 107-66 | 61.8 | 60.8 | 1.1 | +0.7 | 0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 70-81 | 46.4 | 48.2 | -1.8 | -12.78 | -8.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-57 | 41.2 | 39.3 | 1.9 | -7.89 | -8.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 76-50 | 60.3 | 58.3 | 2.0 | +2.26 | 1.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 62-68 | 47.7 | 48.3 | -0.6 | -3.21 | -2.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 37-19 | 66.1 | 62.4 | 3.6 | +4.01 | 7.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 26-31 | 45.6 | 47.9 | -2.3 | -11.19 | -19.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 72-80 | 47.4 | 49.7 | -2.3 | -13.15 | -8.7 |  |  | no edge shown yet |
| money_moving+pin_move | both | 62-67 | 48.1 | 48.8 | -0.8 | -6.46 | -5.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.8 | 4.4 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-23 | 43.9 | 47.1 | -3.2 | -4.82 | -11.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 38.9 | -0.1 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-57 | 40.6 | 39.3 | 1.3 | -8.78 | -9.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.6 | -27.2 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.0 | -9.0 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.3 | -8.1 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.2 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.4 | 7.3 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 37.8 | -27.8 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 23-31 | 42.6 | 45.4 | -2.8 | -11.93 | -22.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 32.9 | -7.9 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.2 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-36 | 36.8 | 46.1 | -9.3 | -17.26 | -30.3 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-36 | 39.0 | 45.7 | -6.7 | -12.13 | -20.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.4 | 10.9 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-18 | 25.0 | 42.8 | -17.8 | -12.79 | -53.3 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.0 | -15.1 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.7 | -1.5 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.7 | -2.6 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.4 | -12.5 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.4 | -9.1 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.5 | -17.2 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.6 | 10.4 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.0 | -15.1 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.7 | -16.5 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.3 | -42.3 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.6 | -5.6 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.0 | -2.7 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.7 | 15.5 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.4 | -19.1 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 39-22 | 63.9 | 55.4 | 8.5 | +7.05 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 40-35 | 53.3 | 51.2 | 2.2 | +0.82 | 1.1 |  |  | no edge shown yet |
| pin_move | total | 34-39 | 46.6 | 49.6 | -3.0 | -7.85 | -10.8 |  |  | no edge shown yet |
| money_delta | moneyline | 11-29 | 27.5 | 27.1 | 0.4 | -6.18 | -15.5 |  |  | no edge shown yet |
| money_delta | spread | 22-20 | 52.4 | 48.6 | 3.8 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 15-26 | 36.6 | 45.0 | -8.4 | -12.31 | -30.0 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.4 | -0.5 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 65-38 | 63.1 | 60.1 | 3.0 | -2.71 | -2.6 |  |  | no edge shown yet |
| follow_move | spread | 48-39 | 55.2 | 51.2 | 4.0 | +4.4 | 5.1 |  |  | no edge shown yet |
| follow_move | total | 41-52 | 44.1 | 49.1 | -5.0 | -14.46 | -15.6 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 77-28 | 73.3 | 69.6 | 3.7 | +4.58 | 4.4 |  |  | no edge shown yet |
| money_level | spread | 57-46 | 55.3 | 50.9 | 4.4 | +5.8 | 5.6 |  |  | no edge shown yet |
| money_level | total | 57-50 | 53.3 | 56.7 | -3.4 | +2.01 | 1.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-69 | 31.7 | 32.1 | -0.4 | -22.51 | -22.3 |  |  | no edge shown yet |
| sharp_gap | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | no edge shown yet |
| sharp_gap | total | 49-57 | 46.2 | 53.1 | -6.9 | -12.51 | -11.8 |  |  | no edge shown yet |
| money_moving | moneyline | 36-66 | 35.3 | 36.5 | -1.2 | -23.96 | -23.5 |  |  | no edge shown yet |
| money_moving | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | no edge shown yet |
| money_moving | total | 49-57 | 46.2 | 53.1 | -6.9 | -12.45 | -11.7 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.3 | -11.3 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 27-25 | 51.9 | 49.9 | 2.0 | -1.7 | -3.3 |  |  | no edge shown yet |
| pin_value | total | 21-27 | 43.8 | 47.5 | -3.8 | -8.15 | -17.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -4.0 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 22-13 | 62.9 | 49.7 | 13.1 | +6.1 | 17.4 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.5 | -15.0 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.9 | 1.0 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 69.1 | -0.4 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.2 | -5.5 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.5 | 7.2 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 53-16 | 76.8 | 71.8 | 5.0 | +1.69 | 2.4 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21 | 47.5 | 44.9 | 2.6 | -2.2 | -5.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 33-16 | 67.3 | 60.9 | 6.4 | +1.96 | 4.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-13 | 60.6 | 58.5 | 2.1 | -0.58 | -1.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 29-8 | 78.4 | 70.0 | 8.4 | +1.73 | 4.7 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-15 | 48.3 | 40.3 | 7.9 | +2.2 | 7.6 |  |  | keep collecting (29/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-21 | 43.2 | 38.3 | 4.9 | -1.66 | -4.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.5 | 17.6 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.5 | 15.5 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.2 | 7.5 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.0 | -16.4 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.1 | -6.9 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-10 | 60.0 | 53.1 | 6.9 | +1.39 | 5.5 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | moneyline | 30-63 | 32.3 | 32.7 | -0.5 | -22.49 | -24.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 31.8 | 11.1 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-27 | 28.9 | 25.9 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 30.9 | 0.4 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.5 | 38.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.4 | 17.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-27 | 28.9 | 25.9 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.6 | -2.6 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.5 | 16.6 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.6 | 7.4 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.0 | 6.4 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 20.9 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.2 | 7.5 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-15 | 46.4 | 37.3 | 9.2 | +5.61 | 20.0 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 20.9 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.7 | 3.5 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.4 | -0.5 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 29.6 | -29.6 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.2 | -8.0 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 31.8 | 11.1 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.2 | -11.0 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 31.8 | -17.5 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 34.7 | -34.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.5 | -75.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.0 | -16.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 6-5 | 54.5 | 51.5 | 3.1 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| consensus_gap+pin_move | spread | 11-3 | 78.6 | 51.4 | 27.2 | +6.53 | 46.6 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.6 | 15.6 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 30-21 | 58.8 | 51.5 | 7.3 | +6.05 | 11.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.2 | 1.4 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 43-35 | 55.1 | 50.5 | 4.6 | +3.91 | 5.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 43-35 | 55.1 | 50.5 | 4.6 | +3.91 | 5.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 56-50 | 52.8 | 49.9 | 2.9 | +0.62 | 0.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.6 | 4.0 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 32-22 | 59.3 | 51.6 | 7.7 | +6.92 | 12.8 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 31-25 | 55.4 | 51.1 | 4.3 | +2.89 | 5.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 31-25 | 55.4 | 51.1 | 4.3 | +2.89 | 5.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.3 | 0.7 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.6 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.6 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 12-5 | 70.6 | 51.0 | 19.6 | +5.39 | 31.7 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 10-6 | 62.5 | 50.0 | 12.5 | +2.64 | 16.5 |  |  | keep collecting (16/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.7 | -26.7 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.7 | -21.7 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.7 | -26.7 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.2 | 3.4 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 26-21 | 55.3 | 51.9 | 3.4 | +2.32 | 4.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 28-22 | 56.0 | 51.0 | 5.0 | +3.02 | 6.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 28-22 | 56.0 | 51.0 | 5.0 | +3.02 | 6.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.7 | 53.3 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.0 | 15.7 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.7 | 53.3 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.7 | -8.7 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.7 | 28.3 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.7 | 9.5 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.9 | 17.8 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.9 | -15.6 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.0 | 32.0 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.7 | 3.3 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.9 | -15.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-28 | 44.0 | 55.5 | -11.5 | -7.91 | -15.8 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-28 | 41.7 | 49.2 | -7.5 | -9.74 | -20.3 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 23-35 | 39.7 | 51.7 | -12.0 | -14.01 | -24.2 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.2 | -4.3 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 21-21 | 50.0 | 55.1 | -5.1 | -1.79 | -4.3 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 38-39 | 49.4 | 56.8 | -7.4 | -4.47 | -5.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-31 | 40.4 | 51.5 | -11.1 | -11.84 | -22.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 40.9 | 7.2 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 37-38 | 49.3 | 56.9 | -7.6 | -4.3 | -5.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 48-56 | 46.2 | 53.2 | -7.1 | -12.34 | -11.9 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.8 | -17.0 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.9 | -15.9 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.9 | -15.9 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.1 | -9.1 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.3 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 22-34 | 39.3 | 51.8 | -12.5 | -13.84 | -24.7 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-11 | 31.2 | 46.3 | -15.1 | -6.63 | -41.4 |  |  | keep collecting (16/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.2 | -11.3 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-18 | 30.8 | 49.2 | -18.5 | -10.74 | -41.3 |  |  | keep collecting (26/30) |
| pin_value+sharp_gap | total | 9-18 | 33.3 | 48.9 | -15.6 | -9.91 | -36.7 |  |  | keep collecting (27/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.5 | -6.7 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.7 | -26.3 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 20-30 | 40.0 | 51.6 | -11.6 | -11.67 | -23.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.1 | 7.9 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.6 | -42.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.7 | -44.7 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 43.9 | -37.6 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.1 | -29.1 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-15 | 46.4 | 46.5 | -0.1 | -3.25 | -11.6 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.2 | -29.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.2 | 31.2 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.2 | -2.7 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.6 | 8.4 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.2 | -40.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.9 | 4.1 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.3 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 110-95 | 53.7 | 1.6 | -1.1 |  |
| pin_move | close | pin $2k+ | 113-96 | 54.1 | 2.2 | 0.0 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-72 | 39.0 | -1.8 | -15.2 |  |
| money_delta | close | pin $2k+ | 38-65 | 36.9 | -2.7 | -17.7 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 147-128 | 53.5 | -0.3 | -6.4 |  |
| follow_move | close | pin $2k+ | 123-98 | 55.7 | 1.4 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.5 | 16.3 |  |
| money_level | close | 3k+ bets | 185-121 | 60.5 | 1.4 | 3.6 |  |
| money_level | close | pin $2k+ | 152-98 | 60.8 | 1.6 | 3.9 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 133-171 | 43.8 | -1.5 | -11.0 |  |
| sharp_gap | close | pin $2k+ | 103-146 | 41.4 | -3.7 | -15.1 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 137-168 | 44.9 | -1.8 | -11.5 |  |
| money_moving | close | pin $2k+ | 106-143 | 42.6 | -3.5 | -15.0 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 50-61 | 45.0 | -1.3 | -5.6 |  |
| pin_value | close | pin $2k+ | 51-64 | 44.3 | -2.1 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 55-52 | 51.4 | 0.2 | -4.8 |  |
| consensus_gap | close | pin $2k+ | 47-42 | 52.8 | 1.3 | -0.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.3 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.3 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-18 | 52.6 | -3.8 | -15.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | 3k+ bets | 80-64 | 55.6 | 1.4 | -2.7 |  |
| follow_move+pin_value | close | 3k+ bets | 16-22 | 42.1 | -7.6 | -20.5 |  |
| money_level+money_moving | close | 3k+ bets | 97-84 | 53.6 | -0.9 | -1.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 93-82 | 53.1 | -0.3 | 0.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 130-164 | 44.2 | -1.6 | -11.3 |  |
| pin_move+pin_value | close | 3k+ bets | 30-29 | 50.8 | 1.8 | 2.0 |  |
| follow_move+money_level | close | 3k+ bets | 102-65 | 61.1 | 0.3 | -1.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 66-80 | 45.2 | -2.9 | -10.9 |  |
| money_delta+money_moving | close | 3k+ bets | 38-55 | 40.9 | 1.2 | -8.8 |  |
| money_level+pin_move | close | 3k+ bets | 75-49 | 60.5 | 2.1 | 1.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 60-67 | 47.2 | -1.1 | -3.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 37-19 | 66.1 | 3.6 | 7.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 26-30 | 46.4 | -1.9 | -18.2 |  |
| follow_move+money_moving | close | 3k+ bets | 68-79 | 46.3 | -3.5 | -11.1 |  |
| money_moving+pin_move | close | 3k+ bets | 60-66 | 47.6 | -1.3 | -6.1 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 2.0 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-23 | 42.5 | -4.6 | -14.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.7 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-55 | 40.2 | 0.5 | -9.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.2 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.4 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.3 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -27.8 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 23-30 | 43.4 | -2.4 | -20.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -7.9 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-35 | 37.5 | -8.4 | -29.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-35 | 39.7 | -5.8 | -19.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.7 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-18 | 25.0 | -17.8 | -53.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.5 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.7 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.9 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.1 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.1 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.1 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.8 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.0 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.3 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.6 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.7 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.5 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.1 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 16-12 | 57.1 | -1.1 | -3.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 83-65 | 56.1 | 2.2 | -1.2 |  |
| follow_move+pin_value | close | pin $2k+ | 16-22 | 42.1 | -7.6 | -20.5 |  |
| money_level+money_moving | close | pin $2k+ | 77-71 | 52.0 | -2.0 | -3.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 75-71 | 51.4 | -2.0 | -3.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 101-141 | 41.7 | -3.7 | -15.5 |  |
| pin_move+pin_value | close | pin $2k+ | 30-29 | 50.8 | 1.8 | 2.0 |  |
| follow_move+money_level | close | pin $2k+ | 87-51 | 63.0 | 2.0 | 2.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 55-66 | 45.5 | -3.1 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 31-48 | 39.2 | 1.1 | -9.6 |  |
| money_level+pin_move | close | pin $2k+ | 76-50 | 60.3 | 2.0 | 1.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 62-68 | 47.7 | -0.6 | -2.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 30-15 | 66.7 | 4.2 | 10.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 21-24 | 46.7 | -1.3 | -18.6 |  |
| follow_move+money_moving | close | pin $2k+ | 57-65 | 46.7 | -2.8 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 62-67 | 48.1 | -0.8 | -5.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.4 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.4 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.9 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 19-24 | 44.2 | -2.5 | -20.9 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-36 | 36.8 | -9.3 | -30.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-36 | 39.0 | -6.7 | -20.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.9 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 13-18 | 41.9 | -4.5 | -15.5 |  |
| money_delta+pin_value | close | pin $2k+ | 6-18 | 25.0 | -17.8 | -53.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-48 | 38.5 | 0.4 | -10.8 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.6 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.1 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.5 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.6 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.2 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.5 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.1 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.2 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.4 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.1 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.1 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -17.8 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.3 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.5 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.6 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.7 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.5 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.7 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.1 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.7 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.6 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -12.0 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.3 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.4 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.2 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.5 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.8 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.6 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.8 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.8 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.8 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.8 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.0 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.6 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.5 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.5 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.5 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.7 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.3 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.7 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 38.9 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.8 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.8 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.3 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 110-95 | 53.7 | 1.6 | -1.1 |  |
| pin_move | close | pin $2k+ | 113-96 | 54.1 | 2.2 | 0.0 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-72 | 39.0 | -1.8 | -15.2 |  |
| money_delta | close | pin $2k+ | 38-65 | 36.9 | -2.7 | -17.7 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 147-128 | 53.5 | -0.3 | -6.4 |  |
| follow_move | close | pin $2k+ | 123-98 | 55.7 | 1.4 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.5 | 16.3 |  |
| money_level | close | 3k+ bets | 185-121 | 60.5 | 1.4 | 3.6 |  |
| money_level | close | pin $2k+ | 152-98 | 60.8 | 1.6 | 3.9 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 133-171 | 43.8 | -1.5 | -11.0 |  |
| sharp_gap | close | pin $2k+ | 103-146 | 41.4 | -3.7 | -15.1 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| money_moving | close | 3k+ bets | 137-168 | 44.9 | -1.8 | -11.5 |  |
| money_moving | close | pin $2k+ | 106-143 | 42.6 | -3.5 | -15.0 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 50-61 | 45.0 | -1.3 | -5.6 |  |
| pin_value | close | pin $2k+ | 51-64 | 44.3 | -2.1 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 55-52 | 51.4 | 0.2 | -4.8 |  |
| consensus_gap | close | pin $2k+ | 47-42 | 52.8 | 1.3 | -0.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.3 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.3 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.0 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 20-18 | 52.6 | -3.8 | -15.8 |  |
| consensus_gap+pin_move | close | 3k+ bets | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | 3k+ bets | 80-64 | 55.6 | 1.4 | -2.7 |  |
| follow_move+pin_value | close | 3k+ bets | 16-22 | 42.1 | -7.6 | -20.5 |  |
| money_level+money_moving | close | 3k+ bets | 97-84 | 53.6 | -0.9 | -1.0 |  |
| money_level+sharp_gap | close | 3k+ bets | 93-82 | 53.1 | -0.3 | 0.0 |  |
| money_moving+sharp_gap | close | 3k+ bets | 130-164 | 44.2 | -1.6 | -11.3 |  |
| pin_move+pin_value | close | 3k+ bets | 30-29 | 50.8 | 1.8 | 2.0 |  |
| follow_move+money_level | close | 3k+ bets | 102-65 | 61.1 | 0.3 | -1.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 66-80 | 45.2 | -2.9 | -10.9 |  |
| money_delta+money_moving | close | 3k+ bets | 38-55 | 40.9 | 1.2 | -8.8 |  |
| money_level+pin_move | close | 3k+ bets | 75-49 | 60.5 | 2.1 | 1.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 60-67 | 47.2 | -1.1 | -3.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 37-19 | 66.1 | 3.6 | 7.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 26-30 | 46.4 | -1.9 | -18.2 |  |
| follow_move+money_moving | close | 3k+ bets | 68-79 | 46.3 | -3.5 | -11.1 |  |
| money_moving+pin_move | close | 3k+ bets | 60-66 | 47.6 | -1.3 | -6.1 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 2.0 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-23 | 42.5 | -4.6 | -14.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.7 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-55 | 40.2 | 0.5 | -9.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.2 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.4 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.3 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -27.8 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 23-30 | 43.4 | -2.4 | -20.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -7.9 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-35 | 37.5 | -8.4 | -29.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-35 | 39.7 | -5.8 | -19.2 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.7 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-18 | 25.0 | -17.8 | -53.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.5 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.7 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.9 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.1 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.1 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.1 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.8 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.0 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.3 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.6 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.7 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.5 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.1 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 16-12 | 57.1 | -1.1 | -3.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 25-11 | 69.4 | 14.5 | 20.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-23 | 47.7 | 1.6 | 6.3 |  |
| follow_move+pin_move | close | pin $2k+ | 83-65 | 56.1 | 2.2 | -1.2 |  |
| follow_move+pin_value | close | pin $2k+ | 16-22 | 42.1 | -7.6 | -20.5 |  |
| money_level+money_moving | close | pin $2k+ | 77-71 | 52.0 | -2.0 | -3.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 75-71 | 51.4 | -2.0 | -3.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 101-141 | 41.7 | -3.7 | -15.5 |  |
| pin_move+pin_value | close | pin $2k+ | 30-29 | 50.8 | 1.8 | 2.0 |  |
| follow_move+money_level | close | pin $2k+ | 87-51 | 63.0 | 2.0 | 2.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 55-66 | 45.5 | -3.1 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 31-48 | 39.2 | 1.1 | -9.6 |  |
| money_level+pin_move | close | pin $2k+ | 76-50 | 60.3 | 2.0 | 1.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 62-68 | 47.7 | -0.6 | -2.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 30-15 | 66.7 | 4.2 | 10.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 21-24 | 46.7 | -1.3 | -18.6 |  |
| follow_move+money_moving | close | pin $2k+ | 57-65 | 46.7 | -2.8 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 62-67 | 48.1 | -0.8 | -5.0 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.4 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.4 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.9 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.5 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 19-24 | 44.2 | -2.5 | -20.9 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-36 | 36.8 | -9.3 | -30.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-36 | 39.0 | -6.7 | -20.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.9 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 13-18 | 41.9 | -4.5 | -15.5 |  |
| money_delta+pin_value | close | pin $2k+ | 6-18 | 25.0 | -17.8 | -53.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-48 | 38.5 | 0.4 | -10.8 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.6 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.1 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.5 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.6 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.2 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.5 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.1 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.2 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.4 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.1 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.1 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -17.8 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.3 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.5 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.6 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.7 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.5 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.7 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.1 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.7 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.6 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -12.0 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.3 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.4 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.2 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.5 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.8 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.6 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.8 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.8 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.8 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.8 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.0 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.6 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.5 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.5 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.5 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.7 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.3 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.7 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 38.9 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.8 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.8 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
