# NCAAF scorecard

Generated 2026-12-26 16:51 UTC. 99 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 99 on or after it (forward).**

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
sample ran **53.5% favourites** (n=99) and **59.6% overs** (n=99) and **75.5% moneyline favourites** (n=98).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=99 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 91-83 | 52.3 | 52.3 | -0.0 | -4.44 | -2.6 | 0.23 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.9 | -10.9 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.3 | 4.5 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.6 | 0.6 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.8 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.0 | 8.7 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.6 | 8.4 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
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
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 43-32 | 57.3 | 55.8 | 1.6 | +2.6 | 3.5 | 0.3 | 50.7 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.5 | -16.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.1 | 3.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 38.9 | -0.4 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 8.0 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.2 | 32.2 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.6 | 40.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.6 | 40.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.1 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 103-85 | 54.8 | 51.2 | 3.6 | +5.22 | 2.8 |  |  | no edge shown yet |
| money_delta | both | 46-69 | 40.0 | 40.0 | 0.0 | -14.54 | -12.6 |  |  | no edge shown yet |
| pin_rlm | both | 12-33 | 26.7 | 33.6 | -6.9 | -11.06 | -24.6 |  |  | DROP: below break-even |
| follow_move | both | 143-119 | 54.6 | 53.3 | 1.3 | -9.21 | -3.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | DROP: below break-even |
| money_level | both | 178-113 | 61.2 | 59.0 | 2.2 | +15.15 | 5.2 |  |  | no edge shown yet |
| sharp_gap | both | 128-162 | 44.1 | 45.0 | -0.8 | -29.08 | -10.0 |  |  | no edge shown yet |
| money_moving | both | 132-159 | 45.4 | 46.5 | -1.1 | -30.48 | -10.5 |  |  | no edge shown yet |
| pin_value | both | 45-57 | 44.1 | 47.0 | -2.9 | -6.6 | -6.5 |  |  | no edge shown yet |
| consensus_gap | both | 49-49 | 50.0 | 51.0 | -1.0 | -6.96 | -7.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-16 | 50.0 | 56.1 | -6.1 | -7.03 | -22.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 21-9 | 70.0 | 54.2 | 15.8 | +6.37 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 18-21 | 46.2 | 46.3 | -0.1 | +2.21 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 74-55 | 57.4 | 53.1 | 4.3 | +3.38 | 2.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-19 | 44.1 | 50.5 | -6.4 | -5.64 | -16.6 |  |  | no edge shown yet |
| money_level+money_moving | both | 93-77 | 54.7 | 54.3 | 0.4 | +2.96 | 1.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 89-75 | 54.3 | 53.2 | 1.1 | +4.76 | 2.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 125-155 | 44.6 | 45.5 | -0.9 | -28.9 | -10.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-26 | 51.9 | 49.7 | 2.1 | +2.41 | 4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 97-59 | 62.2 | 60.5 | 1.6 | +2.21 | 1.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 64-73 | 46.7 | 47.5 | -0.7 | -8.94 | -6.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-52 | 42.2 | 38.7 | 3.5 | -4.71 | -5.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 67-42 | 61.5 | 57.8 | 3.7 | +5.38 | 4.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 56-59 | 48.7 | 47.4 | 1.3 | +1.62 | 1.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 33-18 | 64.7 | 62.5 | 2.2 | +1.98 | 3.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 22-28 | 44.0 | 47.0 | -3.0 | -11.22 | -22.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 66-72 | 47.8 | 49.1 | -1.3 | -9.32 | -6.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 56-58 | 49.1 | 48.0 | 1.1 | -1.62 | -1.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-26 | 49.0 | 42.2 | 6.8 | +2.27 | 4.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-19 | 47.2 | 46.3 | 1.0 | -1.72 | -4.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-17 | 41.4 | 37.5 | 3.8 | -0.55 | -1.9 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | both | 37-52 | 41.6 | 38.7 | 2.9 | -5.6 | -6.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-16 | 20.0 | 43.5 | -23.5 | -12.37 | -61.8 |  |  | keep collecting (20/30) |
| money_moving+rlm_ratio | both | 18-37 | 32.7 | 38.2 | -5.5 | -13.75 | -25.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.1 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.4 | 7.3 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-7 | 12.5 | 32.9 | -20.4 | -5.86 | -73.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 19-28 | 40.4 | 44.1 | -3.7 | -11.96 | -25.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 32.9 | -7.9 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.3 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 54.0 | -7.5 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-33 | 37.7 | 46.3 | -8.6 | -15.1 | -28.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 22-33 | 40.0 | 45.8 | -5.8 | -9.96 | -18.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.4 | 10.8 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-20 | 25.9 | 35.1 | -9.2 | -9.21 | -34.1 |  |  | keep collecting (27/30) |
| money_delta+pin_move | both | 18-25 | 41.9 | 39.6 | 2.3 | -1.02 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-17 | 34.6 | 32.9 | 1.7 | -1.37 | -5.3 |  |  | keep collecting (26/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-32 | 25.6 | 34.0 | -8.4 | -14.36 | -33.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-27 | 30.8 | 35.0 | -4.2 | -5.07 | -13.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-21 | 25.0 | 36.9 | -11.9 | -10.21 | -36.5 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.5 | 10.5 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-20 | 25.9 | 35.1 | -9.2 | -9.21 | -34.1 |  |  | keep collecting (27/30) |
| pin_rlm+sharp_gap | both | 12-33 | 26.7 | 33.6 | -6.9 | -11.06 | -24.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-13 | 23.5 | 36.5 | -13.0 | -9.52 | -56.0 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | both | 0-9 | 0.0 | 39.1 | -39.1 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| consensus_gap+pin_rlm | both | 3-5 | 37.5 | 30.0 | 7.5 | -2.08 | -26.0 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | both | 6-8 | 42.9 | 37.6 | 5.3 | +0.96 | 6.8 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.7 | 15.4 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-4 | 33.3 | 42.0 | -8.6 | -1.98 | -33.1 |  |  | keep collecting (6/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.0 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 34-20 | 63.0 | 52.8 | 10.1 | +7.7 | 14.3 |  |  | no edge shown yet |
| pin_move | spread | 37-31 | 54.4 | 51.0 | 3.4 | +2.22 | 3.3 |  |  | no edge shown yet |
| pin_move | total | 32-34 | 48.5 | 50.0 | -1.5 | -4.7 | -7.1 |  |  | no edge shown yet |
| money_delta | moneyline | 11-27 | 28.9 | 25.8 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta | spread | 21-18 | 53.8 | 48.5 | 5.4 | +0.87 | 2.2 |  |  | no edge shown yet |
| money_delta | total | 14-24 | 36.8 | 45.5 | -8.6 | -11.22 | -29.5 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-19 | 26.9 | 24.5 | 2.4 | -1.46 | -5.6 |  |  | keep collecting (26/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | keep collecting (12/30) |
| follow_move | moneyline | 59-36 | 62.1 | 58.9 | 3.2 | -2.67 | -2.8 |  |  | no edge shown yet |
| follow_move | spread | 44-36 | 55.0 | 51.1 | 3.9 | +3.85 | 4.8 |  |  | no edge shown yet |
| follow_move | total | 40-47 | 46.0 | 49.2 | -3.3 | -10.39 | -11.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | keep collecting (27/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | keep collecting (16/30) |
| money_level | moneyline | 71-26 | 73.2 | 69.2 | 4.0 | +4.62 | 4.8 |  |  | no edge shown yet |
| money_level | spread | 53-42 | 55.8 | 50.9 | 4.9 | +6.29 | 6.6 |  |  | no edge shown yet |
| money_level | total | 54-45 | 54.5 | 56.7 | -2.1 | +4.25 | 4.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 29-65 | 30.9 | 31.0 | -0.2 | -21.84 | -23.2 |  |  | no edge shown yet |
| sharp_gap | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | no edge shown yet |
| sharp_gap | total | 47-51 | 48.0 | 53.5 | -5.6 | -8.35 | -8.5 |  |  | no edge shown yet |
| money_moving | moneyline | 33-62 | 34.7 | 35.8 | -1.0 | -23.3 | -24.5 |  |  | no edge shown yet |
| money_moving | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | no edge shown yet |
| money_moving | total | 47-51 | 48.0 | 53.5 | -5.6 | -8.29 | -8.5 |  |  | no edge shown yet |
| pin_value | moneyline | 3-10 | 23.1 | 32.3 | -9.3 | +3.54 | 27.2 |  |  | keep collecting (13/30) |
| pin_value | spread | 23-24 | 48.9 | 50.1 | -1.1 | -4.19 | -8.9 |  |  | no edge shown yet |
| pin_value | total | 19-23 | 45.2 | 48.2 | -2.9 | -5.95 | -14.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-27 | 49.1 | 51.4 | -2.4 | -5.16 | -9.7 |  |  | no edge shown yet |
| consensus_gap | spread | 18-13 | 58.1 | 49.4 | 8.6 | +2.62 | 8.5 |  |  | no edge shown yet |
| consensus_gap | total | 5-9 | 35.7 | 52.7 | -17.0 | -4.42 | -31.6 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | moneyline | 12-7 | 63.2 | 59.4 | 3.8 | -1.56 | -8.2 |  |  | keep collecting (19/30) |
| consensus_gap+money_level | moneyline | 21-9 | 70.0 | 68.7 | 1.3 | +0.42 | 1.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-17 | 39.3 | 42.7 | -3.4 | -9.92 | -35.4 |  |  | keep collecting (28/30) |
| consensus_gap+pin_move | moneyline | 10-5 | 66.7 | 55.1 | 11.6 | +0.65 | 4.3 |  |  | keep collecting (15/30) |
| follow_move+money_level | moneyline | 47-14 | 77.0 | 71.3 | 5.7 | +1.73 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 17-20 | 45.9 | 42.4 | 3.5 | -1.83 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 28-14 | 66.7 | 58.5 | 8.2 | +2.61 | 6.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 18-12 | 60.0 | 56.8 | 3.2 | -0.21 | -0.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 24-6 | 80.0 | 68.7 | 11.3 | +2.38 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 12-14 | 46.2 | 36.3 | 9.9 | +2.57 | 9.9 |  |  | keep collecting (26/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-20 | 41.2 | 35.0 | 6.2 | -1.29 | -3.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.5 | 17.6 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.5 | 15.5 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+sharp_gap | moneyline | 8-17 | 32.0 | 36.7 | -4.7 | -10.66 | -42.6 |  |  | keep collecting (25/30) |
| money_level+sharp_gap | moneyline | 13-9 | 59.1 | 50.0 | 9.1 | +1.75 | 8.0 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | moneyline | 27-59 | 31.4 | 31.6 | -0.2 | -21.82 | -25.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-7 | 46.2 | 28.4 | 17.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | -0.96 | -6.4 |  |  | keep collecting (15/30) |
| money_delta+money_moving | moneyline | 11-25 | 30.6 | 24.5 | 6.1 | -2.18 | -6.1 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-10 | 33.3 | 27.9 | 5.4 | +2.1 | 14.0 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | +2.1 | 14.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.5 | 38.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-6 | 50.0 | 24.5 | 25.5 | +5.03 | 41.9 |  |  | keep collecting (12/30) |
| money_delta+sharp_gap | moneyline | 11-25 | 30.6 | 24.5 | 6.1 | -2.18 | -6.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-18 | 25.0 | 24.5 | 0.5 | -4.76 | -19.8 |  |  | keep collecting (24/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.5 | 16.7 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-15 | 37.5 | 26.6 | 10.9 | +0.16 | 0.7 |  |  | keep collecting (24/30) |
| pin_move+pin_rlm | moneyline | 7-13 | 35.0 | 24.5 | 10.5 | +4.54 | 22.7 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 21.0 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-8 | 38.5 | 24.5 | 14.0 | +1.04 | 8.0 |  |  | keep collecting (13/30) |
| pin_move+sharp_gap | moneyline | 11-14 | 44.0 | 32.7 | 11.3 | +5.98 | 23.9 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 21.0 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | -0.96 | -6.4 |  |  | keep collecting (15/30) |
| pin_rlm+sharp_gap | moneyline | 7-19 | 26.9 | 24.5 | 2.4 | -1.46 | -5.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-9 | 0.0 | 24.5 | -24.5 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 30.9 | -5.9 | +3.24 | 40.5 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-3 | 50.0 | 24.5 | 25.5 | +1.54 | 25.6 |  |  | keep collecting (6/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.1 | -10.9 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-5 | 16.7 | 24.5 | -7.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| money_level+pin_rlm | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.5 | -75.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -3.07 | -61.5 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 8-3 | 72.7 | 51.0 | 21.8 | +3.92 | 35.7 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 13-8 | 61.9 | 49.5 | 12.4 | +3.15 | 15.0 |  |  | keep collecting (21/30) |
| follow_move+pin_move | spread | 27-18 | 60.0 | 51.3 | 8.7 | +6.44 | 14.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.2 | -1.2 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 39-31 | 55.7 | 50.4 | 5.3 | +4.4 | 6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 39-31 | 55.7 | 50.4 | 5.3 | +4.4 | 6.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.6 | 2.2 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 29-20 | 59.2 | 51.5 | 7.7 | +6.32 | 12.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 28-23 | 54.9 | 50.9 | 4.0 | +2.29 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-23 | 54.9 | 50.9 | 4.0 | +2.29 | 4.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-7 | 53.3 | 49.3 | 4.0 | +0.33 | 2.2 |  |  | keep collecting (15/30) |
| money_delta+money_moving | spread | 16-12 | 57.1 | 48.5 | 8.7 | +2.48 | 8.8 |  |  | keep collecting (28/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-12 | 57.1 | 48.5 | 8.7 | +2.48 | 8.8 |  |  | keep collecting (28/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 9-5 | 64.3 | 50.5 | 13.8 | +2.79 | 19.9 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 7-6 | 53.8 | 49.2 | 4.7 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 7-6 | 53.8 | 49.2 | 4.7 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.5 | -26.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.5 | -21.5 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.5 | -26.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.2 | 1.2 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 23-18 | 56.1 | 51.8 | 4.3 | +2.72 | 6.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 25-19 | 56.8 | 50.8 | 6.0 | +3.41 | 7.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 25-19 | 56.8 | 50.8 | 6.0 | +3.41 | 7.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.5 | 53.5 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-5 | 68.8 | 48.7 | 20.1 | +5.09 | 31.8 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.5 | 53.5 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.5 | 28.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.8 | 17.8 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.9 | -7.9 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.8 | -15.5 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.9 | -7.9 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.9 | 32.1 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.5 | 3.5 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.8 | -15.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-25 | 45.7 | 55.8 | -10.2 | -5.84 | -12.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-23 | 45.2 | 49.5 | -4.3 | -5.67 | -13.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-30 | 42.3 | 52.2 | -9.9 | -9.94 | -19.1 |  |  | no edge shown yet |
| money_delta+money_moving | total | 11-15 | 42.3 | 47.8 | -5.5 | -5.0 | -19.2 |  |  | keep collecting (26/30) |
| money_level+pin_move | total | 20-18 | 52.6 | 55.6 | -2.9 | +0.28 | 0.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-35 | 51.4 | 56.9 | -5.5 | -1.4 | -1.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-26 | 43.5 | 52.1 | -8.6 | -7.77 | -16.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.0 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-34 | 51.4 | 57.1 | -5.7 | -1.23 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-50 | 47.9 | 53.6 | -5.7 | -8.18 | -8.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.7 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-12 | 36.8 | 44.4 | -7.6 | -5.54 | -29.1 |  |  | keep collecting (19/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.9 | -31.9 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 3-7 | 30.0 | 51.9 | -21.9 | -4.18 | -41.8 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 21-29 | 42.0 | 52.3 | -10.3 | -9.77 | -19.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 5-8 | 38.5 | 47.8 | -9.3 | -3.63 | -27.9 |  |  | keep collecting (13/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.8 | -9.8 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-15 | 34.8 | 50.4 | -15.6 | -7.74 | -33.7 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | total | 9-15 | 37.5 | 50.0 | -12.5 | -6.91 | -28.8 |  |  | keep collecting (24/30) |
| money_delta+money_level | total | 6-9 | 40.0 | 51.9 | -11.9 | -3.6 | -24.0 |  |  | keep collecting (15/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-15 | 40.0 | 48.1 | -8.1 | -5.89 | -23.6 |  |  | keep collecting (25/30) |
| money_delta+pin_move | total | 2-10 | 16.7 | 42.0 | -25.3 | -8.21 | -68.5 |  |  | keep collecting (12/30) |
| money_moving+pin_move | total | 19-25 | 43.2 | 52.2 | -9.0 | -7.6 | -17.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| follow_move+rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-7 | 0.0 | 43.1 | -43.1 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.11 | -56.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-12 | 50.0 | 47.6 | 2.4 | -1.18 | -4.9 |  |  | keep collecting (24/30) |
| pin_rlm+pin_value | total | 1-5 | 16.7 | 40.4 | -23.7 | -4.14 | -69.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.0 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.6 | 15.4 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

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
| follow_move | both | 91-83 | 52.3 | 52.3 | -0.0 | -4.44 | -2.6 | 0.23 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.9 | -10.9 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.3 | 4.5 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.0 | -46.0 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-46 | 45.2 | 44.6 | 0.6 | +1.0 | 1.2 | 1.14 | 52.4 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.8 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.0 | 8.7 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.0 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.7 | 12.3 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.6 | 8.4 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.5 | 8.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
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
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.5 | -24.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 43-32 | 57.3 | 55.8 | 1.6 | +2.6 | 3.5 | 0.3 | 50.7 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.6 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.5 | 0.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.5 | -16.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.1 | 3.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.5 | -41.5 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-24 | 38.5 | 38.9 | -0.4 | +2.56 | 6.6 | 2.05 | 56.4 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 8.0 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.2 | 32.2 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 59.6 | 40.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 59.6 | 40.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.1 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 103-85 | 54.8 | 51.2 | 3.6 | +5.22 | 2.8 |  |  | no edge shown yet |
| money_delta | both | 46-69 | 40.0 | 40.0 | 0.0 | -14.54 | -12.6 |  |  | no edge shown yet |
| pin_rlm | both | 12-33 | 26.7 | 33.6 | -6.9 | -11.06 | -24.6 |  |  | DROP: below break-even |
| follow_move | both | 143-119 | 54.6 | 53.3 | 1.3 | -9.21 | -3.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | DROP: below break-even |
| money_level | both | 178-113 | 61.2 | 59.0 | 2.2 | +15.15 | 5.2 |  |  | no edge shown yet |
| sharp_gap | both | 128-162 | 44.1 | 45.0 | -0.8 | -29.08 | -10.0 |  |  | no edge shown yet |
| money_moving | both | 132-159 | 45.4 | 46.5 | -1.1 | -30.48 | -10.5 |  |  | no edge shown yet |
| pin_value | both | 45-57 | 44.1 | 47.0 | -2.9 | -6.6 | -6.5 |  |  | no edge shown yet |
| consensus_gap | both | 49-49 | 50.0 | 51.0 | -1.0 | -6.96 | -7.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-16 | 50.0 | 56.1 | -6.1 | -7.03 | -22.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 21-9 | 70.0 | 54.2 | 15.8 | +6.37 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 18-21 | 46.2 | 46.3 | -0.1 | +2.21 | 5.7 |  |  | no edge shown yet |
| follow_move+pin_move | both | 74-55 | 57.4 | 53.1 | 4.3 | +3.38 | 2.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 15-19 | 44.1 | 50.5 | -6.4 | -5.64 | -16.6 |  |  | no edge shown yet |
| money_level+money_moving | both | 93-77 | 54.7 | 54.3 | 0.4 | +2.96 | 1.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 89-75 | 54.3 | 53.2 | 1.1 | +4.76 | 2.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 125-155 | 44.6 | 45.5 | -0.9 | -28.9 | -10.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-26 | 51.9 | 49.7 | 2.1 | +2.41 | 4.5 |  |  | no edge shown yet |
| follow_move+money_level | both | 97-59 | 62.2 | 60.5 | 1.6 | +2.21 | 1.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 64-73 | 46.7 | 47.5 | -0.7 | -8.94 | -6.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 38-52 | 42.2 | 38.7 | 3.5 | -4.71 | -5.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 67-42 | 61.5 | 57.8 | 3.7 | +5.38 | 4.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 56-59 | 48.7 | 47.4 | 1.3 | +1.62 | 1.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 33-18 | 64.7 | 62.5 | 2.2 | +1.98 | 3.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 22-28 | 44.0 | 47.0 | -3.0 | -11.22 | -22.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 66-72 | 47.8 | 49.1 | -1.3 | -9.32 | -6.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 56-58 | 49.1 | 48.0 | 1.1 | -1.62 | -1.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-26 | 49.0 | 42.2 | 6.8 | +2.27 | 4.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-19 | 47.2 | 46.3 | 1.0 | -1.72 | -4.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-17 | 41.4 | 37.5 | 3.8 | -0.55 | -1.9 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | both | 37-52 | 41.6 | 38.7 | 2.9 | -5.6 | -6.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-16 | 20.0 | 43.5 | -23.5 | -12.37 | -61.8 |  |  | keep collecting (20/30) |
| money_moving+rlm_ratio | both | 18-37 | 32.7 | 38.2 | -5.5 | -13.75 | -25.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-39 | 32.8 | 37.5 | -4.7 | -14.07 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 36.8 | 7.1 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.4 | 7.3 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-7 | 12.5 | 32.9 | -20.4 | -5.86 | -73.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 19-28 | 40.4 | 44.1 | -3.7 | -11.96 | -25.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 32.9 | -7.9 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.3 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 20-23 | 46.5 | 54.0 | -7.5 | -5.44 | -12.6 |  |  | no edge shown yet |
| money_moving+pin_value | both | 20-33 | 37.7 | 46.3 | -8.6 | -15.1 | -28.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 22-33 | 40.0 | 45.8 | -5.8 | -9.96 | -18.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.4 | 10.8 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-20 | 25.9 | 35.1 | -9.2 | -9.21 | -34.1 |  |  | keep collecting (27/30) |
| money_delta+pin_move | both | 18-25 | 41.9 | 39.6 | 2.3 | -1.02 | -2.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-17 | 34.6 | 32.9 | 1.7 | -1.37 | -5.3 |  |  | keep collecting (26/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-32 | 25.6 | 34.0 | -8.4 | -14.36 | -33.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-27 | 30.8 | 35.0 | -4.2 | -5.07 | -13.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-21 | 25.0 | 36.9 | -11.9 | -10.21 | -36.5 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.5 | 10.5 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-20 | 25.9 | 35.1 | -9.2 | -9.21 | -34.1 |  |  | keep collecting (27/30) |
| pin_rlm+sharp_gap | both | 12-33 | 26.7 | 33.6 | -6.9 | -11.06 | -24.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-13 | 23.5 | 36.5 | -13.0 | -9.52 | -56.0 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | both | 0-9 | 0.0 | 39.1 | -39.1 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| consensus_gap+pin_rlm | both | 3-5 | 37.5 | 30.0 | 7.5 | -2.08 | -26.0 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | both | 6-8 | 42.9 | 37.6 | 5.3 | +0.96 | 6.8 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.7 | 15.4 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-4 | 33.3 | 42.0 | -8.6 | -1.98 | -33.1 |  |  | keep collecting (6/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.0 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 34-20 | 63.0 | 52.8 | 10.1 | +7.7 | 14.3 |  |  | no edge shown yet |
| pin_move | spread | 37-31 | 54.4 | 51.0 | 3.4 | +2.22 | 3.3 |  |  | no edge shown yet |
| pin_move | total | 32-34 | 48.5 | 50.0 | -1.5 | -4.7 | -7.1 |  |  | no edge shown yet |
| money_delta | moneyline | 11-27 | 28.9 | 25.8 | 3.1 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta | spread | 21-18 | 53.8 | 48.5 | 5.4 | +0.87 | 2.2 |  |  | no edge shown yet |
| money_delta | total | 14-24 | 36.8 | 45.5 | -8.6 | -11.22 | -29.5 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-19 | 26.9 | 24.5 | 2.4 | -1.46 | -5.6 |  |  | keep collecting (26/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | keep collecting (12/30) |
| follow_move | moneyline | 59-36 | 62.1 | 58.9 | 3.2 | -2.67 | -2.8 |  |  | no edge shown yet |
| follow_move | spread | 44-36 | 55.0 | 51.1 | 3.9 | +3.85 | 4.8 |  |  | no edge shown yet |
| follow_move | total | 40-47 | 46.0 | 49.2 | -3.3 | -10.39 | -11.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | keep collecting (27/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | keep collecting (16/30) |
| money_level | moneyline | 71-26 | 73.2 | 69.2 | 4.0 | +4.62 | 4.8 |  |  | no edge shown yet |
| money_level | spread | 53-42 | 55.8 | 50.9 | 4.9 | +6.29 | 6.6 |  |  | no edge shown yet |
| money_level | total | 54-45 | 54.5 | 56.7 | -2.1 | +4.25 | 4.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 29-65 | 30.9 | 31.0 | -0.2 | -21.84 | -23.2 |  |  | no edge shown yet |
| sharp_gap | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | no edge shown yet |
| sharp_gap | total | 47-51 | 48.0 | 53.5 | -5.6 | -8.35 | -8.5 |  |  | no edge shown yet |
| money_moving | moneyline | 33-62 | 34.7 | 35.8 | -1.0 | -23.3 | -24.5 |  |  | no edge shown yet |
| money_moving | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | no edge shown yet |
| money_moving | total | 47-51 | 48.0 | 53.5 | -5.6 | -8.29 | -8.5 |  |  | no edge shown yet |
| pin_value | moneyline | 3-10 | 23.1 | 32.3 | -9.3 | +3.54 | 27.2 |  |  | keep collecting (13/30) |
| pin_value | spread | 23-24 | 48.9 | 50.1 | -1.1 | -4.19 | -8.9 |  |  | no edge shown yet |
| pin_value | total | 19-23 | 45.2 | 48.2 | -2.9 | -5.95 | -14.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-27 | 49.1 | 51.4 | -2.4 | -5.16 | -9.7 |  |  | no edge shown yet |
| consensus_gap | spread | 18-13 | 58.1 | 49.4 | 8.6 | +2.62 | 8.5 |  |  | no edge shown yet |
| consensus_gap | total | 5-9 | 35.7 | 52.7 | -17.0 | -4.42 | -31.6 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | moneyline | 12-7 | 63.2 | 59.4 | 3.8 | -1.56 | -8.2 |  |  | keep collecting (19/30) |
| consensus_gap+money_level | moneyline | 21-9 | 70.0 | 68.7 | 1.3 | +0.42 | 1.4 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-17 | 39.3 | 42.7 | -3.4 | -9.92 | -35.4 |  |  | keep collecting (28/30) |
| consensus_gap+pin_move | moneyline | 10-5 | 66.7 | 55.1 | 11.6 | +0.65 | 4.3 |  |  | keep collecting (15/30) |
| follow_move+money_level | moneyline | 47-14 | 77.0 | 71.3 | 5.7 | +1.73 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 17-20 | 45.9 | 42.4 | 3.5 | -1.83 | -4.9 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 28-14 | 66.7 | 58.5 | 8.2 | +2.61 | 6.2 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 18-12 | 60.0 | 56.8 | 3.2 | -0.21 | -0.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 24-6 | 80.0 | 68.7 | 11.3 | +2.38 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 12-14 | 46.2 | 36.3 | 9.9 | +2.57 | 9.9 |  |  | keep collecting (26/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.5 | 8.8 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 14-20 | 41.2 | 35.0 | 6.2 | -1.29 | -3.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.5 | 17.6 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.5 | 15.5 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-17 | 37.0 | 26.4 | 10.7 | -0.16 | -0.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+sharp_gap | moneyline | 8-17 | 32.0 | 36.7 | -4.7 | -10.66 | -42.6 |  |  | keep collecting (25/30) |
| money_level+sharp_gap | moneyline | 13-9 | 59.1 | 50.0 | 9.1 | +1.75 | 8.0 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | moneyline | 27-59 | 31.4 | 31.6 | -0.2 | -21.82 | -25.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-7 | 46.2 | 28.4 | 17.7 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | -0.96 | -6.4 |  |  | keep collecting (15/30) |
| money_delta+money_moving | moneyline | 11-25 | 30.6 | 24.5 | 6.1 | -2.18 | -6.1 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-10 | 33.3 | 27.9 | 5.4 | +2.1 | 14.0 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | +2.1 | 14.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.5 | 38.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-6 | 50.0 | 24.5 | 25.5 | +5.03 | 41.9 |  |  | keep collecting (12/30) |
| money_delta+sharp_gap | moneyline | 11-25 | 30.6 | 24.5 | 6.1 | -2.18 | -6.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-18 | 25.0 | 24.5 | 0.5 | -4.76 | -19.8 |  |  | keep collecting (24/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.5 | 16.7 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-15 | 37.5 | 26.6 | 10.9 | +0.16 | 0.7 |  |  | keep collecting (24/30) |
| pin_move+pin_rlm | moneyline | 7-13 | 35.0 | 24.5 | 10.5 | +4.54 | 22.7 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 21.0 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-8 | 38.5 | 24.5 | 14.0 | +1.04 | 8.0 |  |  | keep collecting (13/30) |
| pin_move+sharp_gap | moneyline | 11-14 | 44.0 | 32.7 | 11.3 | +5.98 | 23.9 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.5 | 21.0 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-10 | 33.3 | 24.5 | 8.8 | -0.96 | -6.4 |  |  | keep collecting (15/30) |
| pin_rlm+sharp_gap | moneyline | 7-19 | 26.9 | 24.5 | 2.4 | -1.46 | -5.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-9 | 0.0 | 24.5 | -24.5 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 30.9 | -5.9 | +3.24 | 40.5 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-3 | 50.0 | 24.5 | 25.5 | +1.54 | 25.6 |  |  | keep collecting (6/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.1 | -10.9 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-5 | 16.7 | 24.5 | -7.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| money_level+pin_rlm | moneyline | 0-4 | 0.0 | 24.5 | -24.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.5 | -25.2 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.5 | -75.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-4 | 20.0 | 24.5 | -4.5 | -3.07 | -61.5 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 24.5 | 25.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 24.5 | 75.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 8-3 | 72.7 | 51.0 | 21.8 | +3.92 | 35.7 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 13-8 | 61.9 | 49.5 | 12.4 | +3.15 | 15.0 |  |  | keep collecting (21/30) |
| follow_move+pin_move | spread | 27-18 | 60.0 | 51.3 | 8.7 | +6.44 | 14.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-9 | 50.0 | 51.2 | -1.2 | -1.15 | -6.4 |  |  | keep collecting (18/30) |
| money_level+money_moving | spread | 39-31 | 55.7 | 50.4 | 5.3 | +4.4 | 6.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 39-31 | 55.7 | 50.4 | 5.3 | +4.4 | 6.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 52-46 | 53.1 | 49.8 | 3.3 | +1.1 | 1.1 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 14-12 | 53.8 | 51.6 | 2.2 | +0.15 | 0.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 29-20 | 59.2 | 51.5 | 7.7 | +6.32 | 12.9 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 28-23 | 54.9 | 50.9 | 4.0 | +2.29 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-23 | 54.9 | 50.9 | 4.0 | +2.29 | 4.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-7 | 53.3 | 49.3 | 4.0 | +0.33 | 2.2 |  |  | keep collecting (15/30) |
| money_delta+money_moving | spread | 16-12 | 57.1 | 48.5 | 8.7 | +2.48 | 8.8 |  |  | keep collecting (28/30) |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-12 | 57.1 | 48.5 | 8.7 | +2.48 | 8.8 |  |  | keep collecting (28/30) |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 9-5 | 64.3 | 50.5 | 13.8 | +2.79 | 19.9 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 7-6 | 53.8 | 49.2 | 4.7 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 7-6 | 53.8 | 49.2 | 4.7 | +0.03 | 0.2 |  |  | keep collecting (13/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.5 | -26.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.5 | -21.5 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.5 | -26.5 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 11-10 | 52.4 | 51.2 | 1.2 | -0.56 | -2.7 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 11-9 | 55.0 | 50.0 | 5.0 | +0.5 | 2.5 |  |  | keep collecting (20/30) |
| money_level+pin_move | spread | 23-18 | 56.1 | 51.8 | 4.3 | +2.72 | 6.6 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 25-19 | 56.8 | 50.8 | 6.0 | +3.41 | 7.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 25-19 | 56.8 | 50.8 | 6.0 | +3.41 | 7.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.5 | 53.5 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-5 | 68.8 | 48.7 | 20.1 | +5.09 | 31.8 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.5 | 53.5 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.5 | 28.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.5 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.8 | 17.8 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.9 | -7.9 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.8 | -15.5 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.9 | -7.9 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.9 | 32.1 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.5 | 3.5 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.8 | -15.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-25 | 45.7 | 55.8 | -10.2 | -5.84 | -12.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-23 | 45.2 | 49.5 | -4.3 | -5.67 | -13.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-30 | 42.3 | 52.2 | -9.9 | -9.94 | -19.1 |  |  | no edge shown yet |
| money_delta+money_moving | total | 11-15 | 42.3 | 47.8 | -5.5 | -5.0 | -19.2 |  |  | keep collecting (26/30) |
| money_level+pin_move | total | 20-18 | 52.6 | 55.6 | -2.9 | +0.28 | 0.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-35 | 51.4 | 56.9 | -5.5 | -1.4 | -1.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-26 | 43.5 | 52.1 | -8.6 | -7.77 | -16.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.0 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-34 | 51.4 | 57.1 | -5.7 | -1.23 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 46-50 | 47.9 | 53.6 | -5.7 | -8.18 | -8.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.7 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-12 | 36.8 | 44.4 | -7.6 | -5.54 | -29.1 |  |  | keep collecting (19/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.9 | -31.9 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 3-7 | 30.0 | 51.9 | -21.9 | -4.18 | -41.8 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 21-29 | 42.0 | 52.3 | -10.3 | -9.77 | -19.5 |  |  | no edge shown yet |
| follow_move+pin_value | total | 5-8 | 38.5 | 47.8 | -9.3 | -3.63 | -27.9 |  |  | keep collecting (13/30) |
| money_level+pin_value | total | 9-11 | 45.0 | 54.8 | -9.8 | -2.88 | -14.4 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 8-15 | 34.8 | 50.4 | -15.6 | -7.74 | -33.7 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | total | 9-15 | 37.5 | 50.0 | -12.5 | -6.91 | -28.8 |  |  | keep collecting (24/30) |
| money_delta+money_level | total | 6-9 | 40.0 | 51.9 | -11.9 | -3.6 | -24.0 |  |  | keep collecting (15/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 10-15 | 40.0 | 48.1 | -8.1 | -5.89 | -23.6 |  |  | keep collecting (25/30) |
| money_delta+pin_move | total | 2-10 | 16.7 | 42.0 | -25.3 | -8.21 | -68.5 |  |  | keep collecting (12/30) |
| money_moving+pin_move | total | 19-25 | 43.2 | 52.2 | -9.0 | -7.6 | -17.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| follow_move+rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-7 | 0.0 | 43.1 | -43.1 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.11 | -56.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 0-7 | 0.0 | 48.6 | -48.6 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | total | 1-11 | 8.3 | 45.2 | -36.9 | -10.14 | -84.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-13 | 18.8 | 45.2 | -26.5 | -10.25 | -64.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-12 | 50.0 | 47.6 | 2.4 | -1.18 | -4.9 |  |  | keep collecting (24/30) |
| pin_rlm+pin_value | total | 1-5 | 16.7 | 40.4 | -23.7 | -4.14 | -69.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.0 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.6 | 15.4 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.2 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| pin_move | close | 3k+ bets | 100-84 | 54.3 | 3.0 | 1.6 |  |
| pin_move | close | pin $2k+ | 103-85 | 54.8 | 3.6 | 2.8 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-66 | 40.0 | -0.3 | -12.6 |  |
| money_delta | close | pin $2k+ | 37-60 | 38.1 | -1.0 | -14.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -8.4 | -26.6 |  |
| pin_rlm | close | pin $2k+ | 12-33 | 26.7 | -6.9 | -24.6 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 136-118 | 53.5 | 0.3 | -5.5 |  |
| follow_move | close | pin $2k+ | 114-88 | 56.4 | 2.6 | -0.7 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.6 | 16.3 |  |
| money_level | close | 3k+ bets | 172-110 | 61.0 | 2.1 | 4.9 |  |
| money_level | close | pin $2k+ | 140-89 | 61.1 | 2.1 | 4.8 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 124-157 | 44.1 | -0.9 | -10.0 |  |
| sharp_gap | close | pin $2k+ | 95-133 | 41.7 | -3.0 | -14.1 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 128-154 | 45.4 | -1.1 | -10.5 |  |
| money_moving | close | pin $2k+ | 98-130 | 43.0 | -2.8 | -14.1 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 44-54 | 44.9 | -2.0 | -4.6 |  |
| pin_value | close | pin $2k+ | 45-57 | 44.1 | -2.9 | -6.5 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 49-48 | 50.5 | -0.7 | -6.1 |  |
| consensus_gap | close | pin $2k+ | 41-38 | 51.9 | 0.3 | -1.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.5 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 20.0 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 20.0 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.1 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.1 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 16-16 | 50.0 | -6.1 | -22.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 21-9 | 70.0 | 15.8 | 21.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 18-21 | 46.2 | -0.1 | 5.7 |  |
| follow_move+pin_move | close | 3k+ bets | 71-54 | 56.8 | 3.4 | 0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 15-19 | 44.1 | -6.4 | -16.6 |  |
| money_level+money_moving | close | 3k+ bets | 90-75 | 54.5 | 0.3 | 1.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 86-73 | 54.1 | 1.0 | 2.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 121-150 | 44.6 | -0.9 | -10.3 |  |
| pin_move+pin_value | close | 3k+ bets | 28-26 | 51.9 | 2.1 | 4.5 |  |
| follow_move+money_level | close | 3k+ bets | 92-58 | 61.3 | 0.8 | -0.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 60-72 | 45.5 | -1.9 | -9.2 |  |
| money_delta+money_moving | close | 3k+ bets | 36-50 | 41.9 | 2.8 | -5.8 |  |
| money_level+pin_move | close | 3k+ bets | 66-41 | 61.7 | 3.8 | 5.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 54-58 | 48.2 | 0.7 | 0.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 33-18 | 64.7 | 2.2 | 3.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 22-27 | 44.9 | -2.6 | -20.9 |  |
| follow_move+money_moving | close | 3k+ bets | 62-71 | 46.6 | -2.5 | -9.4 |  |
| money_moving+pin_move | close | 3k+ bets | 54-57 | 48.6 | 0.5 | -2.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-26 | 46.9 | 4.4 | -0.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| money_delta+money_level | close | 3k+ bets | 16-19 | 45.7 | -0.5 | -7.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-17 | 39.3 | 1.3 | -6.8 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-50 | 41.2 | 2.1 | -6.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-16 | 20.0 | -23.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-37 | 31.5 | -7.0 | -28.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.2 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-7 | 12.5 | -20.4 | -73.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 19-27 | 41.3 | -3.3 | -23.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -7.9 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.2 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-32 | 38.5 | -7.6 | -27.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-32 | 40.7 | -4.8 | -16.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.6 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-20 | 23.1 | -12.4 | -40.6 |  |
| money_delta+pin_move | close | 3k+ bets | 16-25 | 39.0 | -0.7 | -8.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-16 | 33.3 | -0.3 | -7.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.9 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-31 | 24.4 | -10.1 | -35.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-27 | 28.9 | -6.3 | -16.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-21 | 22.2 | -15.1 | -42.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.8 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-20 | 23.1 | -12.4 | -40.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-32 | 25.6 | -8.4 | -26.6 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-12 | 25.0 | -12.2 | -53.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-9 | 0.0 | -39.1 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-5 | 37.5 | 7.5 | -26.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-8 | 42.9 | 5.3 | 6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.4 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-4 | 33.3 | -8.6 | -33.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 12-10 | 54.5 | -3.6 | -9.3 |  |
| consensus_gap+pin_move | close | pin $2k+ | 21-9 | 70.0 | 15.8 | 21.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 18-21 | 46.2 | -0.1 | 5.7 |  |
| follow_move+pin_move | close | pin $2k+ | 74-55 | 57.4 | 4.3 | 2.6 |  |
| follow_move+pin_value | close | pin $2k+ | 15-19 | 44.1 | -6.4 | -16.6 |  |
| money_level+money_moving | close | pin $2k+ | 70-63 | 52.6 | -1.1 | -1.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 68-63 | 51.9 | -1.1 | -1.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 93-128 | 42.1 | -3.0 | -14.7 |  |
| pin_move+pin_value | close | pin $2k+ | 28-26 | 51.9 | 2.1 | 4.5 |  |
| follow_move+money_level | close | pin $2k+ | 78-44 | 63.9 | 3.0 | 4.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 49-58 | 45.8 | -1.8 | -8.4 |  |
| money_delta+money_moving | close | pin $2k+ | 30-44 | 40.5 | 3.1 | -6.0 |  |
| money_level+pin_move | close | pin $2k+ | 67-42 | 61.5 | 3.7 | 4.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 56-59 | 48.7 | 1.3 | 1.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 26-14 | 65.0 | 2.5 | 6.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 17-21 | 44.7 | -2.1 | -22.1 |  |
| follow_move+money_moving | close | pin $2k+ | 51-57 | 47.2 | -1.6 | -7.2 |  |
| money_moving+pin_move | close | pin $2k+ | 56-58 | 49.1 | 1.1 | -1.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-31 | 22.5 | -13.6 | -42.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.4 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.9 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 15-21 | 41.7 | -3.6 | -25.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.5 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-33 | 37.7 | -8.6 | -28.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-33 | 40.0 | -5.8 | -18.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.8 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-15 | 44.4 | -0.8 | -10.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-44 | 39.7 | 2.3 | -7.3 |  |
| follow_move+money_delta | close | pin $2k+ | 20-22 | 47.6 | 6.5 | 4.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-20 | 25.9 | -9.2 | -34.1 |  |
| money_delta+pin_move | close | pin $2k+ | 18-25 | 41.9 | 2.3 | -2.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-17 | 34.6 | 1.7 | -5.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-15 | 34.8 | -0.7 | -9.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-32 | 25.6 | -8.4 | -33.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-27 | 30.8 | -4.2 | -13.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-21 | 25.0 | -11.9 | -36.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.5 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-20 | 25.9 | -9.2 | -34.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-33 | 26.7 | -6.9 | -24.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-11 | 21.4 | -14.0 | -59.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-2 | 33.3 | 8.8 | -28.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-9 | 0.0 | -39.1 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-13 | 7.1 | -35.6 | -86.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-5 | 37.5 | 7.5 | -26.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-8 | 42.9 | 5.3 | 6.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.4 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.8 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -8.6 | -33.1 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.7 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.1 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -12.0 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.5 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.2 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.5 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 8.0 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.9 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.1 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.5 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.0 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 8.0 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -8.0 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.2 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| pin_move | close | 3k+ bets | 100-84 | 54.3 | 3.0 | 1.6 |  |
| pin_move | close | pin $2k+ | 103-85 | 54.8 | 3.6 | 2.8 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 44-66 | 40.0 | -0.3 | -12.6 |  |
| money_delta | close | pin $2k+ | 37-60 | 38.1 | -1.0 | -14.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -8.4 | -26.6 |  |
| pin_rlm | close | pin $2k+ | 12-33 | 26.7 | -6.9 | -24.6 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 136-118 | 53.5 | 0.3 | -5.5 |  |
| follow_move | close | pin $2k+ | 114-88 | 56.4 | 2.6 | -0.7 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.6 | 16.3 |  |
| money_level | close | 3k+ bets | 172-110 | 61.0 | 2.1 | 4.9 |  |
| money_level | close | pin $2k+ | 140-89 | 61.1 | 2.1 | 4.8 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 124-157 | 44.1 | -0.9 | -10.0 |  |
| sharp_gap | close | pin $2k+ | 95-133 | 41.7 | -3.0 | -14.1 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 128-154 | 45.4 | -1.1 | -10.5 |  |
| money_moving | close | pin $2k+ | 98-130 | 43.0 | -2.8 | -14.1 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 44-54 | 44.9 | -2.0 | -4.6 |  |
| pin_value | close | pin $2k+ | 45-57 | 44.1 | -2.9 | -6.5 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 49-48 | 50.5 | -0.7 | -6.1 |  |
| consensus_gap | close | pin $2k+ | 41-38 | 51.9 | 0.3 | -1.3 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.3 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.5 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 20.0 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.5 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 20.0 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.1 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | 0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.1 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 16-16 | 50.0 | -6.1 | -22.0 |  |
| consensus_gap+pin_move | close | 3k+ bets | 21-9 | 70.0 | 15.8 | 21.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 18-21 | 46.2 | -0.1 | 5.7 |  |
| follow_move+pin_move | close | 3k+ bets | 71-54 | 56.8 | 3.4 | 0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 15-19 | 44.1 | -6.4 | -16.6 |  |
| money_level+money_moving | close | 3k+ bets | 90-75 | 54.5 | 0.3 | 1.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 86-73 | 54.1 | 1.0 | 2.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 121-150 | 44.6 | -0.9 | -10.3 |  |
| pin_move+pin_value | close | 3k+ bets | 28-26 | 51.9 | 2.1 | 4.5 |  |
| follow_move+money_level | close | 3k+ bets | 92-58 | 61.3 | 0.8 | -0.2 |  |
| follow_move+sharp_gap | close | 3k+ bets | 60-72 | 45.5 | -1.9 | -9.2 |  |
| money_delta+money_moving | close | 3k+ bets | 36-50 | 41.9 | 2.8 | -5.8 |  |
| money_level+pin_move | close | 3k+ bets | 66-41 | 61.7 | 3.8 | 5.1 |  |
| pin_move+sharp_gap | close | 3k+ bets | 54-58 | 48.2 | 0.7 | 0.3 |  |
| consensus_gap+money_level | close | 3k+ bets | 33-18 | 64.7 | 2.2 | 3.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 22-27 | 44.9 | -2.6 | -20.9 |  |
| follow_move+money_moving | close | 3k+ bets | 62-71 | 46.6 | -2.5 | -9.4 |  |
| money_moving+pin_move | close | 3k+ bets | 54-57 | 48.6 | 0.5 | -2.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-26 | 46.9 | 4.4 | -0.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| money_delta+money_level | close | 3k+ bets | 16-19 | 45.7 | -0.5 | -7.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-17 | 39.3 | 1.3 | -6.8 |  |
| money_delta+sharp_gap | close | 3k+ bets | 35-50 | 41.2 | 2.1 | -6.9 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-16 | 20.0 | -23.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-37 | 31.5 | -7.0 | -28.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-39 | 31.6 | -6.1 | -27.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.2 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-7 | 12.5 | -20.4 | -73.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 19-27 | 41.3 | -3.3 | -23.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -7.9 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 20-22 | 47.6 | -6.2 | -10.6 |  |
| money_moving+pin_value | close | 3k+ bets | 20-32 | 38.5 | -7.6 | -27.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 22-32 | 40.7 | -4.8 | -16.6 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.6 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-20 | 23.1 | -12.4 | -40.6 |  |
| money_delta+pin_move | close | 3k+ bets | 16-25 | 39.0 | -0.7 | -8.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-16 | 33.3 | -0.3 | -7.2 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.9 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-31 | 24.4 | -10.1 | -35.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-27 | 28.9 | -6.3 | -16.9 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-21 | 22.2 | -15.1 | -42.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.8 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-20 | 23.1 | -12.4 | -40.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-32 | 25.6 | -8.4 | -26.6 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-12 | 25.0 | -12.2 | -53.2 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-9 | 0.0 | -39.1 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-5 | 37.5 | 7.5 | -26.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-8 | 42.9 | 5.3 | 6.8 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.4 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-4 | 33.3 | -8.6 | -33.1 |  |
| consensus_gap+follow_move | close | pin $2k+ | 12-10 | 54.5 | -3.6 | -9.3 |  |
| consensus_gap+pin_move | close | pin $2k+ | 21-9 | 70.0 | 15.8 | 21.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 18-21 | 46.2 | -0.1 | 5.7 |  |
| follow_move+pin_move | close | pin $2k+ | 74-55 | 57.4 | 4.3 | 2.6 |  |
| follow_move+pin_value | close | pin $2k+ | 15-19 | 44.1 | -6.4 | -16.6 |  |
| money_level+money_moving | close | pin $2k+ | 70-63 | 52.6 | -1.1 | -1.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 68-63 | 51.9 | -1.1 | -1.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 93-128 | 42.1 | -3.0 | -14.7 |  |
| pin_move+pin_value | close | pin $2k+ | 28-26 | 51.9 | 2.1 | 4.5 |  |
| follow_move+money_level | close | pin $2k+ | 78-44 | 63.9 | 3.0 | 4.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 49-58 | 45.8 | -1.8 | -8.4 |  |
| money_delta+money_moving | close | pin $2k+ | 30-44 | 40.5 | 3.1 | -6.0 |  |
| money_level+pin_move | close | pin $2k+ | 67-42 | 61.5 | 3.7 | 4.9 |  |
| pin_move+sharp_gap | close | pin $2k+ | 56-59 | 48.7 | 1.3 | 1.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 26-14 | 65.0 | 2.5 | 6.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 17-21 | 44.7 | -2.1 | -22.1 |  |
| follow_move+money_moving | close | pin $2k+ | 51-57 | 47.2 | -1.6 | -7.2 |  |
| money_moving+pin_move | close | pin $2k+ | 56-58 | 49.1 | 1.1 | -1.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.8 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-31 | 22.5 | -13.6 | -42.7 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.4 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.9 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-32 | 22.0 | -13.9 | -44.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 15-21 | 41.7 | -3.6 | -25.1 |  |
| money_level+pin_value | close | pin $2k+ | 20-23 | 46.5 | -7.5 | -12.6 |  |
| money_moving+pin_value | close | pin $2k+ | 20-33 | 37.7 | -8.6 | -28.5 |  |
| pin_value+sharp_gap | close | pin $2k+ | 22-33 | 40.0 | -5.8 | -18.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.8 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-15 | 44.4 | -0.8 | -10.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-44 | 39.7 | 2.3 | -7.3 |  |
| follow_move+money_delta | close | pin $2k+ | 20-22 | 47.6 | 6.5 | 4.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-20 | 25.9 | -9.2 | -34.1 |  |
| money_delta+pin_move | close | pin $2k+ | 18-25 | 41.9 | 2.3 | -2.4 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-17 | 34.6 | 1.7 | -5.3 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-15 | 34.8 | -0.7 | -9.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-32 | 25.6 | -8.4 | -33.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-27 | 30.8 | -4.2 | -13.0 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-21 | 25.0 | -11.9 | -36.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.5 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-20 | 25.9 | -9.2 | -34.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-33 | 26.7 | -6.9 | -24.6 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-11 | 21.4 | -14.0 | -59.7 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-2 | 33.3 | 8.8 | -28.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-9 | 0.0 | -39.1 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-13 | 7.1 | -35.6 | -86.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-5 | 37.5 | 7.5 | -26.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-8 | 42.9 | 5.3 | 6.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.4 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.8 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -8.6 | -33.1 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.3 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.7 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.1 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -12.0 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.5 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.2 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.5 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 8.0 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.9 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.1 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.5 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.0 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 8.0 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -8.0 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
