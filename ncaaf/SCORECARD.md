# NCAAF scorecard

Generated 2027-01-01 23:49 UTC. 117 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 117 on or after it (forward).**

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
sample ran **53.0% favourites** (n=117) and **59.0% overs** (n=117) and **74.1% moneyline favourites** (n=116).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=117 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 96-88 | 52.2 | 51.8 | 0.4 | -5.05 | -2.7 | 0.3 | 45.7 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.3 | -10.3 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.9 | 3.9 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-48 | 44.8 | 44.3 | 0.5 | +0.34 | 0.4 | 1.04 | 51.7 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.9 | 7.8 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.8 | -6.5 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.9 | 24.1 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 48-35 | 57.8 | 54.4 | 3.5 | +3.99 | 4.8 | 0.49 | 50.6 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.8 | -15.7 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.9 | 2.6 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.0 | -59.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-26 | 38.1 | 38.5 | -0.4 | +1.9 | 4.5 | 1.77 | 54.8 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.0 | -24.7 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.7 | 3.2 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.2 | -15.2 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.9 | 11.6 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.4 | -10.8 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.9 | 24.1 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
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
| rlm_quiet | both | 32-40 | 44.4 | 37.5 | 6.9 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 123-105 | 53.9 | 51.6 | 2.4 | -0.8 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 55-83 | 39.9 | 41.2 | -1.4 | -20.11 | -14.6 |  |  | DROP: below break-even |
| pin_rlm | both | 15-41 | 26.8 | 35.4 | -8.6 | -15.96 | -28.5 |  |  | DROP: below break-even |
| follow_move | both | 170-139 | 55.0 | 53.5 | 1.6 | -11.07 | -3.6 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 208-136 | 60.5 | 58.7 | 1.7 | +12.22 | 3.6 |  |  | no edge shown yet |
| sharp_gap | both | 150-193 | 43.7 | 45.5 | -1.8 | -39.28 | -11.5 |  |  | no edge shown yet |
| money_moving | both | 154-190 | 44.8 | 46.7 | -2.0 | -40.67 | -11.8 |  |  | no edge shown yet |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.8 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 62-57 | 52.1 | 49.9 | 2.2 | -3.59 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.9 | 3.3 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.1 | 18.7 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.1 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 92-73 | 55.8 | 53.3 | 2.5 | -2.56 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 110-96 | 53.4 | 54.3 | -0.9 | -1.97 | -1.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 106-94 | 53.0 | 53.4 | -0.4 | -0.18 | -0.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 147-186 | 44.1 | 46.0 | -1.8 | -39.09 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 118-73 | 61.8 | 60.2 | 1.6 | +0.43 | 0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 79-90 | 46.7 | 48.2 | -1.5 | -13.32 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 44-61 | 41.9 | 40.1 | 1.8 | -8.07 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 83-55 | 60.1 | 57.8 | 2.4 | +2.38 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-75 | 47.9 | 48.2 | -0.3 | -3.48 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 40-19 | 67.8 | 61.4 | 6.4 | +6.61 | 11.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 32-33 | 49.2 | 46.6 | 2.6 | -7.46 | -11.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 81-89 | 47.6 | 49.5 | -1.9 | -13.69 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 69-74 | 48.3 | 48.7 | -0.5 | -6.73 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.2 | 5.1 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 21-25 | 45.7 | 47.4 | -1.8 | -4.0 | -8.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 39.9 | 0.1 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 43-61 | 41.3 | 40.1 | 1.3 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.5 | -25.5 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.4 | -7.6 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.5 | 6.9 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.4 | 5.9 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.2 | 6.3 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.4 | -11.4 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 29-33 | 46.8 | 44.5 | 2.3 | -8.2 | -13.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 32.9 | 0.4 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 34.9 | 6.2 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.5 | -4.5 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.9 | -7.5 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.5 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 37.9 | 9.2 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.5 | -16.6 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.1 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.3 | 1.0 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 35.8 | -0.3 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.6 | 32.0 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-40 | 25.9 | 35.8 | -9.8 | -19.26 | -35.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 36.8 | -6.2 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.3 | -12.0 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 30.7 | 8.1 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.1 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-41 | 26.8 | 35.4 | -8.6 | -15.96 | -28.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 6-16 | 27.3 | 39.0 | -11.8 | -10.62 | -48.3 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.0 | -35.4 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.7 | 7.0 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.3 | -0.4 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.3 | 14.9 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.5 | -12.5 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 25.9 | 8.8 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 48.9 | 7.4 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 41.6 | 5.0 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.7 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 51.0 | 4.6 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 35-45 | 43.8 | 49.6 | -5.8 | -12.94 | -16.2 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.2 | 0.4 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 26-23 | 53.1 | 48.6 | 4.5 | +0.47 | 1.0 |  |  | no edge shown yet |
| money_delta | total | 17-30 | 36.2 | 45.2 | -9.1 | -14.4 | -30.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-22 | 29.0 | 27.4 | 1.6 | -2.28 | -7.4 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 73-40 | 64.6 | 59.2 | 5.4 | -0.18 | -0.2 |  |  | no edge shown yet |
| follow_move | spread | 54-40 | 57.4 | 51.1 | 6.4 | +8.7 | 9.3 |  |  | no edge shown yet |
| follow_move | total | 43-59 | 42.2 | 49.3 | -7.1 | -19.59 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 83-31 | 72.8 | 69.1 | 3.8 | +3.59 | 3.1 |  |  | no edge shown yet |
| money_level | spread | 64-49 | 56.6 | 50.9 | 5.7 | +9.11 | 8.1 |  |  | no edge shown yet |
| money_level | total | 61-56 | 52.1 | 56.2 | -4.1 | -0.48 | -0.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-76 | 31.5 | 32.8 | -1.3 | -26.37 | -23.8 |  |  | no edge shown yet |
| sharp_gap | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | no edge shown yet |
| sharp_gap | total | 52-64 | 44.8 | 53.1 | -8.3 | -16.83 | -14.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-73 | 34.8 | 36.6 | -1.8 | -27.83 | -24.8 |  |  | no edge shown yet |
| money_moving | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | no edge shown yet |
| money_moving | total | 52-64 | 44.8 | 53.1 | -8.3 | -16.77 | -14.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.3 | -12.3 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.8 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 47.9 | -3.7 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.8 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 25-15 | 62.5 | 49.9 | 12.6 | +6.67 | 16.7 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.6 | -11.5 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.0 | 10.6 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.1 | 0.6 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.0 | -0.3 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 58-17 | 77.3 | 70.9 | 6.4 | +2.09 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.1 | 4.8 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.2 | 8.1 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.5 | 0.3 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.3 | 8.2 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.5 | 8.0 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 25.9 | 8.8 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.5 | 6.7 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 25.9 | 17.0 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 25.9 | 15.0 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 25.9 | 7.5 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 31.9 | 5.6 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.6 | -1.2 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-70 | 32.0 | 33.4 | -1.3 | -26.35 | -25.6 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.3 | 14.4 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.4 | 8.4 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.1 | 2.9 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.5 | 3.8 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.7 | 6.6 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.9 | 36.6 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.3 | 20.7 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.1 | 2.9 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-21 | 27.6 | 27.5 | 0.1 | -5.58 | -19.2 |  |  | keep collecting (29/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 25.9 | 16.2 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.3 | 10.0 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 27.9 | 9.6 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 25.9 | 20.3 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.7 | 12.5 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 37.9 | 8.9 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 25.9 | 20.3 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.4 | 8.4 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-22 | 29.0 | 27.4 | 1.6 | -2.28 | -7.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 29.9 | -21.6 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.2 | -9.0 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.8 | 10.1 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.9 | -25.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.7 | -20.7 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.3 | -12.1 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.2 | 2.1 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.5 | -35.5 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.7 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.1 | -74.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.9 | -17.2 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.9 | 74.1 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.9 | 74.1 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.5 | 6.8 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.4 | 28.6 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.6 | 14.4 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.3 | 9.4 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 51.0 | 6.1 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.23 | 8.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.23 | 8.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.3 | 7.3 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.3 | 17.4 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-23 | 61.7 | 51.5 | 10.2 | +10.34 | 17.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-26 | 58.1 | 51.1 | 7.0 | +6.31 | 10.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-26 | 58.1 | 51.1 | 7.0 | +6.31 | 10.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 12-9 | 57.1 | 49.3 | 7.9 | +2.06 | 9.8 |  |  | keep collecting (21/30) |
| money_delta+money_moving | spread | 20-14 | 58.8 | 48.8 | 10.1 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.0 | 6.6 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 20-14 | 58.8 | 48.8 | 10.1 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.9 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 14-5 | 73.7 | 51.1 | 22.6 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | spread | 12-6 | 66.7 | 50.3 | 16.3 | +4.33 | 24.1 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 12-6 | 66.7 | 50.3 | 16.3 | +4.33 | 24.1 |  |  | keep collecting (18/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 48.9 | 7.4 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.0 | -22.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.0 | 6.6 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 51.0 | 7.3 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.7 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.7 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.6 | 6.1 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.9 | 7.3 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.9 | 7.3 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.0 | 53.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 48.8 | 21.2 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.0 | 53.0 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.5 | -6.8 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.0 | 33.0 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.0 | 2.0 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.7 | -5.9 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.0 | 2.0 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.0 | 35.3 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.0 | 3.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.5 | 1.5 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 23-33 | 41.1 | 55.1 | -14.1 | -12.0 | -21.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 21-33 | 38.9 | 49.3 | -10.4 | -13.83 | -25.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 24-41 | 36.9 | 51.8 | -14.9 | -19.1 | -29.4 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.4 | -8.7 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 22-24 | 47.8 | 54.7 | -6.9 | -3.88 | -8.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 41-45 | 47.7 | 56.3 | -8.6 | -7.79 | -9.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 22-35 | 38.6 | 51.4 | -12.8 | -14.93 | -26.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 41.6 | 5.0 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-44 | 47.6 | 56.4 | -8.8 | -7.62 | -9.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 51-63 | 44.7 | 53.1 | -8.4 | -16.67 | -14.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 59.0 | -9.0 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.7 | -10.3 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.7 | -10.3 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 44.8 | -11.4 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.1 | -13.6 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 23-40 | 36.5 | 51.9 | -15.3 | -18.94 | -30.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.4 | -17.9 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.3 | -10.8 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 51.0 | -17.7 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.6 | -24.6 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.6 | -10.9 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.2 | -28.9 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 21-34 | 38.2 | 51.5 | -13.3 | -14.76 | -26.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.5 | -0.9 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.5 | -45.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.0 | -43.0 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.5 | -28.8 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.0 | -47.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.2 | -48.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 44.9 | -44.9 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.5 | -45.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.0 | -3.7 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.0 | -29.9 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.0 | -7.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.0 | 25.6 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.2 | 4.4 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.0 | -41.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.0 | -7.7 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.2 | 4.4 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.0 | -41.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.4 | 4.6 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 96-88 | 52.2 | 51.8 | 0.4 | -5.05 | -2.7 | 0.3 | 45.7 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.3 | -10.3 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.9 | 3.9 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-48 | 44.8 | 44.3 | 0.5 | +0.34 | 0.4 | 1.04 | 51.7 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.9 | 7.8 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.8 | -6.5 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.9 | 24.1 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 48-35 | 57.8 | 54.4 | 3.5 | +3.99 | 4.8 | 0.49 | 50.6 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.8 | -15.7 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.9 | 2.6 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.0 | -59.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-26 | 38.1 | 38.5 | -0.4 | +1.9 | 4.5 | 1.77 | 54.8 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.3 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.0 | -24.7 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.7 | 3.2 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.9 | 7.5 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.9 | -0.9 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.2 | -15.2 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.9 | 11.6 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.4 | -10.8 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.9 | 24.1 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.9 | -25.9 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.1 | -74.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.9 | -25.9 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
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
| rlm_quiet | both | 32-40 | 44.4 | 37.5 | 6.9 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 123-105 | 53.9 | 51.6 | 2.4 | -0.8 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 55-83 | 39.9 | 41.2 | -1.4 | -20.11 | -14.6 |  |  | DROP: below break-even |
| pin_rlm | both | 15-41 | 26.8 | 35.4 | -8.6 | -15.96 | -28.5 |  |  | DROP: below break-even |
| follow_move | both | 170-139 | 55.0 | 53.5 | 1.6 | -11.07 | -3.6 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 208-136 | 60.5 | 58.7 | 1.7 | +12.22 | 3.6 |  |  | no edge shown yet |
| sharp_gap | both | 150-193 | 43.7 | 45.5 | -1.8 | -39.28 | -11.5 |  |  | no edge shown yet |
| money_moving | both | 154-190 | 44.8 | 46.7 | -2.0 | -40.67 | -11.8 |  |  | no edge shown yet |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.8 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 62-57 | 52.1 | 49.9 | 2.2 | -3.59 | -3.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.9 | 3.3 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.1 | 18.7 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.1 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 92-73 | 55.8 | 53.3 | 2.5 | -2.56 | -1.6 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 110-96 | 53.4 | 54.3 | -0.9 | -1.97 | -1.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 106-94 | 53.0 | 53.4 | -0.4 | -0.18 | -0.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 147-186 | 44.1 | 46.0 | -1.8 | -39.09 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 118-73 | 61.8 | 60.2 | 1.6 | +0.43 | 0.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 79-90 | 46.7 | 48.2 | -1.5 | -13.32 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 44-61 | 41.9 | 40.1 | 1.8 | -8.07 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 83-55 | 60.1 | 57.8 | 2.4 | +2.38 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-75 | 47.9 | 48.2 | -0.3 | -3.48 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 40-19 | 67.8 | 61.4 | 6.4 | +6.61 | 11.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 32-33 | 49.2 | 46.6 | 2.6 | -7.46 | -11.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 81-89 | 47.6 | 49.5 | -1.9 | -13.69 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 69-74 | 48.3 | 48.7 | -0.5 | -6.73 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.2 | 5.1 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 21-25 | 45.7 | 47.4 | -1.8 | -4.0 | -8.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 39.9 | 0.1 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 43-61 | 41.3 | 40.1 | 1.3 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.5 | -25.5 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.4 | -7.6 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 38.8 | -6.9 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.5 | 6.9 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.4 | 5.9 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.2 | 6.3 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.4 | -11.4 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 29-33 | 46.8 | 44.5 | 2.3 | -8.2 | -13.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 32.9 | 0.4 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 34.9 | 6.2 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.5 | -4.5 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.9 | -7.5 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.5 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 37.9 | 9.2 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.5 | -16.6 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.1 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.3 | 1.0 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 35.8 | -0.3 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.6 | 32.0 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-40 | 25.9 | 35.8 | -9.8 | -19.26 | -35.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 36.8 | -6.2 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.3 | -12.0 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 30.7 | 8.1 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.1 | -10.1 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-41 | 26.8 | 35.4 | -8.6 | -15.96 | -28.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 6-16 | 27.3 | 39.0 | -11.8 | -10.62 | -48.3 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.0 | -35.4 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.7 | 7.0 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.3 | -0.4 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.3 | 14.9 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.5 | -12.5 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 25.9 | 8.8 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 48.9 | 7.4 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 41.6 | 5.0 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.7 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 51.0 | 4.6 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 35-45 | 43.8 | 49.6 | -5.8 | -12.94 | -16.2 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.2 | 0.4 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 26-23 | 53.1 | 48.6 | 4.5 | +0.47 | 1.0 |  |  | no edge shown yet |
| money_delta | total | 17-30 | 36.2 | 45.2 | -9.1 | -14.4 | -30.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-22 | 29.0 | 27.4 | 1.6 | -2.28 | -7.4 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 73-40 | 64.6 | 59.2 | 5.4 | -0.18 | -0.2 |  |  | no edge shown yet |
| follow_move | spread | 54-40 | 57.4 | 51.1 | 6.4 | +8.7 | 9.3 |  |  | no edge shown yet |
| follow_move | total | 43-59 | 42.2 | 49.3 | -7.1 | -19.59 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 83-31 | 72.8 | 69.1 | 3.8 | +3.59 | 3.1 |  |  | no edge shown yet |
| money_level | spread | 64-49 | 56.6 | 50.9 | 5.7 | +9.11 | 8.1 |  |  | no edge shown yet |
| money_level | total | 61-56 | 52.1 | 56.2 | -4.1 | -0.48 | -0.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-76 | 31.5 | 32.8 | -1.3 | -26.37 | -23.8 |  |  | no edge shown yet |
| sharp_gap | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | no edge shown yet |
| sharp_gap | total | 52-64 | 44.8 | 53.1 | -8.3 | -16.83 | -14.5 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-73 | 34.8 | 36.6 | -1.8 | -27.83 | -24.8 |  |  | no edge shown yet |
| money_moving | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | no edge shown yet |
| money_moving | total | 52-64 | 44.8 | 53.1 | -8.3 | -16.77 | -14.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.3 | -12.3 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.8 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 47.9 | -3.7 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.8 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 25-15 | 62.5 | 49.9 | 12.6 | +6.67 | 16.7 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.6 | -11.5 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.0 | 10.6 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.1 | 0.6 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.0 | -0.3 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 58-17 | 77.3 | 70.9 | 6.4 | +2.09 | 2.8 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.1 | 4.8 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.2 | 8.1 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.5 | 0.3 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.3 | 8.2 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.5 | 8.0 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 25.9 | 8.8 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.5 | 6.7 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 25.9 | 17.0 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 25.9 | 15.0 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 29.0 | 9.7 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 25.9 | 7.5 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 31.9 | 5.6 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.6 | -1.2 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-70 | 32.0 | 33.4 | -1.3 | -26.35 | -25.6 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.3 | 14.4 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.4 | 8.4 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.1 | 2.9 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.5 | 3.8 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.7 | 6.6 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.9 | 36.6 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.3 | 20.7 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.1 | 2.9 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-21 | 27.6 | 27.5 | 0.1 | -5.58 | -19.2 |  |  | keep collecting (29/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 25.9 | 16.2 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.3 | 10.0 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 27.9 | 9.6 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 25.9 | 20.3 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.7 | 12.5 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 37.9 | 8.9 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 25.9 | 20.3 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.4 | 8.4 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-22 | 29.0 | 27.4 | 1.6 | -2.28 | -7.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 29.9 | -21.6 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.2 | -9.0 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.8 | 10.1 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.9 | -25.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.7 | -20.7 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.3 | -12.1 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.2 | 2.1 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.5 | -35.5 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.7 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.1 | -74.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.9 | -17.2 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.9 | 24.1 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.9 | 74.1 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.9 | 74.1 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.5 | 6.8 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.4 | 28.6 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.6 | 14.4 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.3 | 9.4 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 51.0 | 6.1 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.23 | 8.2 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 50-38 | 56.8 | 50.6 | 6.2 | +7.23 | 8.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 63-53 | 54.3 | 50.1 | 4.2 | +3.93 | 3.4 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.3 | 7.3 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.3 | 17.4 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-23 | 61.7 | 51.5 | 10.2 | +10.34 | 17.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-26 | 58.1 | 51.1 | 7.0 | +6.31 | 10.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-26 | 58.1 | 51.1 | 7.0 | +6.31 | 10.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 12-9 | 57.1 | 49.3 | 7.9 | +2.06 | 9.8 |  |  | keep collecting (21/30) |
| money_delta+money_moving | spread | 20-14 | 58.8 | 48.8 | 10.1 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.0 | 6.6 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 20-14 | 58.8 | 48.8 | 10.1 | +4.2 | 12.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.9 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.3 | -5.5 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 14-5 | 73.7 | 51.1 | 22.6 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | spread | 12-6 | 66.7 | 50.3 | 16.3 | +4.33 | 24.1 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 12-6 | 66.7 | 50.3 | 16.3 | +4.33 | 24.1 |  |  | keep collecting (18/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 48.9 | 7.4 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.0 | -22.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.0 | -27.0 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.0 | 6.6 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 51.0 | 7.3 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.7 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.7 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.6 | 6.1 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.9 | 7.3 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.9 | 7.3 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.0 | 53.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 48.8 | 21.2 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.0 | 53.0 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.5 | -6.8 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.0 | 33.0 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 47.8 | 14.7 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.0 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.0 | 2.0 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.7 | -5.9 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.0 | 2.0 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.0 | 35.3 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.0 | 3.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.5 | 1.5 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 23-33 | 41.1 | 55.1 | -14.1 | -12.0 | -21.4 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 21-33 | 38.9 | 49.3 | -10.4 | -13.83 | -25.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 24-41 | 36.9 | 51.8 | -14.9 | -19.1 | -29.4 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.4 | -8.7 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 22-24 | 47.8 | 54.7 | -6.9 | -3.88 | -8.4 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 41-45 | 47.7 | 56.3 | -8.6 | -7.79 | -9.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 22-35 | 38.6 | 51.4 | -12.8 | -14.93 | -26.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 41.6 | 5.0 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 40-44 | 47.6 | 56.4 | -8.8 | -7.62 | -9.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 51-63 | 44.7 | 53.1 | -8.4 | -16.67 | -14.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 59.0 | -9.0 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.7 | -10.3 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.7 | -10.3 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 44.8 | -11.4 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.1 | -13.6 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 23-40 | 36.5 | 51.9 | -15.3 | -18.94 | -30.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.4 | -17.9 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.3 | -10.8 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 51.0 | -17.7 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.6 | -24.6 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.6 | -10.9 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.2 | -28.9 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 21-34 | 38.2 | 51.5 | -13.3 | -14.76 | -26.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.5 | -0.9 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.5 | -45.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.0 | -43.0 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.5 | -28.8 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.0 | -47.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.2 | -48.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 44.9 | -44.9 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.5 | -45.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.2 | -38.3 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.1 | -31.5 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.0 | -3.7 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.0 | -29.9 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.0 | -7.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.0 | 25.6 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.2 | 4.4 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.0 | -41.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.0 | -7.7 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.2 | 4.4 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.0 | -41.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.0 | -41.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.4 | 4.6 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.0 | -41.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.2 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.4 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| pin_move | close | 3k+ bets | 120-104 | 53.6 | 1.8 | -1.3 |  |
| pin_move | close | pin $2k+ | 123-105 | 53.9 | 2.4 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 53-80 | 39.8 | -1.7 | -14.6 |  |
| money_delta | close | pin $2k+ | 43-70 | 38.1 | -2.2 | -16.4 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-40 | 25.9 | -9.8 | -30.2 |  |
| pin_rlm | close | pin $2k+ | 15-41 | 26.8 | -8.6 | -28.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 163-138 | 54.2 | 0.7 | -5.3 |  |
| follow_move | close | pin $2k+ | 133-106 | 55.6 | 1.8 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.3 | 16.3 |  |
| money_level | close | 3k+ bets | 202-133 | 60.3 | 1.6 | 3.2 |  |
| money_level | close | pin $2k+ | 165-106 | 60.9 | 2.1 | 4.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 146-188 | 43.7 | -1.8 | -11.5 |  |
| sharp_gap | close | pin $2k+ | 113-157 | 41.9 | -3.5 | -14.5 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| money_moving | close | 3k+ bets | 150-185 | 44.8 | -2.0 | -11.9 |  |
| money_moving | close | pin $2k+ | 116-154 | 43.0 | -3.3 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.8 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 62-56 | 52.5 | 2.4 | -2.2 |  |
| consensus_gap | close | pin $2k+ | 52-45 | 53.6 | 2.9 | 1.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.3 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.0 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.7 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.7 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.3 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.7 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 89-72 | 55.3 | 1.7 | -3.0 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 107-94 | 53.2 | -1.0 | -1.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 103-92 | 52.8 | -0.6 | -0.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 143-181 | 44.1 | -1.9 | -11.8 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 113-72 | 61.1 | 0.9 | -1.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 75-89 | 45.7 | -2.5 | -10.0 |  |
| money_delta+money_moving | close | 3k+ bets | 42-59 | 41.6 | 1.1 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 82-54 | 60.3 | 2.5 | 1.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 67-74 | 47.5 | -0.8 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 40-19 | 67.8 | 6.4 | 11.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 32-32 | 50.0 | 3.1 | -10.1 |  |
| follow_move+money_moving | close | 3k+ bets | 77-88 | 46.7 | -2.9 | -10.2 |  |
| money_moving+pin_move | close | 3k+ bets | 67-73 | 47.9 | -1.0 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 3.1 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 20-25 | 44.4 | -3.0 | -10.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.1 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 41-59 | 41.0 | 0.6 | -9.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -8.8 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.2 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.8 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.6 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.4 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 29-32 | 47.5 | 2.7 | -11.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.4 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.4 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.4 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.3 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.6 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.6 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.4 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.5 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.0 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 30.1 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-39 | 25.0 | -11.2 | -37.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -7.8 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.4 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.3 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.4 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-40 | 25.9 | -9.8 | -30.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-15 | 28.6 | -11.1 | -45.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.4 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.4 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.9 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.5 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.7 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.7 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 92-73 | 55.8 | 2.5 | -1.6 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 85-77 | 52.5 | -1.4 | -2.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 83-77 | 51.9 | -1.4 | -2.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 111-152 | 42.2 | -3.4 | -14.9 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 94-56 | 62.7 | 2.3 | 1.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -2.9 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 35-51 | 40.7 | 1.8 | -7.8 |  |
| money_level+pin_move | close | pin $2k+ | 83-55 | 60.1 | 2.4 | 1.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 69-75 | 47.9 | -0.3 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 33-15 | 68.8 | 7.4 | 14.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 26-25 | 51.0 | 3.8 | -9.0 |  |
| follow_move+money_moving | close | pin $2k+ | 63-72 | 46.7 | -2.7 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 69-74 | 48.3 | -0.5 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.4 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.7 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.6 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.6 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.6 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 24-25 | 49.0 | 2.9 | -10.7 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.5 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.5 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.2 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 16-19 | 45.7 | -0.9 | -8.6 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.6 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.8 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 1.0 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.3 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 31.1 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.2 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-40 | 25.9 | -9.8 | -35.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.2 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.0 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 8.1 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-41 | 26.8 | -8.6 | -28.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 5-14 | 26.3 | -12.3 | -49.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.9 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.4 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.7 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.4 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.9 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.5 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.5 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.7 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.5 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.0 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.8 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.4 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.6 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.0 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.7 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.1 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.5 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.2 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.5 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.5 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.9 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.1 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.1 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.1 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.0 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.4 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.9 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.2 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.4 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| pin_move | close | 3k+ bets | 120-104 | 53.6 | 1.8 | -1.3 |  |
| pin_move | close | pin $2k+ | 123-105 | 53.9 | 2.4 | -0.4 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 53-80 | 39.8 | -1.7 | -14.6 |  |
| money_delta | close | pin $2k+ | 43-70 | 38.1 | -2.2 | -16.4 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-40 | 25.9 | -9.8 | -30.2 |  |
| pin_rlm | close | pin $2k+ | 15-41 | 26.8 | -8.6 | -28.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 163-138 | 54.2 | 0.7 | -5.3 |  |
| follow_move | close | pin $2k+ | 133-106 | 55.6 | 1.8 | -3.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.3 | 16.3 |  |
| money_level | close | 3k+ bets | 202-133 | 60.3 | 1.6 | 3.2 |  |
| money_level | close | pin $2k+ | 165-106 | 60.9 | 2.1 | 4.1 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 146-188 | 43.7 | -1.8 | -11.5 |  |
| sharp_gap | close | pin $2k+ | 113-157 | 41.9 | -3.5 | -14.5 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| money_moving | close | 3k+ bets | 150-185 | 44.8 | -2.0 | -11.9 |  |
| money_moving | close | pin $2k+ | 116-154 | 43.0 | -3.3 | -14.5 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.0 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.8 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 62-56 | 52.5 | 2.4 | -2.2 |  |
| consensus_gap | close | pin $2k+ | 52-45 | 53.6 | 2.9 | 1.5 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.3 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.8 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.0 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.6 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.9 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.6 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.7 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.7 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.0 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.1 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.1 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.3 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.7 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 89-72 | 55.3 | 1.7 | -3.0 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 107-94 | 53.2 | -1.0 | -1.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 103-92 | 52.8 | -0.6 | -0.5 |  |
| money_moving+sharp_gap | close | 3k+ bets | 143-181 | 44.1 | -1.9 | -11.8 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 113-72 | 61.1 | 0.9 | -1.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 75-89 | 45.7 | -2.5 | -10.0 |  |
| money_delta+money_moving | close | 3k+ bets | 42-59 | 41.6 | 1.1 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 82-54 | 60.3 | 2.5 | 1.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 67-74 | 47.5 | -0.8 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 40-19 | 67.8 | 6.4 | 11.2 |  |
| consensus_gap+money_moving | close | 3k+ bets | 32-32 | 50.0 | 3.1 | -10.1 |  |
| follow_move+money_moving | close | 3k+ bets | 77-88 | 46.7 | -2.9 | -10.2 |  |
| money_moving+pin_move | close | 3k+ bets | 67-73 | 47.9 | -1.0 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 3.1 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 20-25 | 44.4 | -3.0 | -10.9 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.1 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 41-59 | 41.0 | 0.6 | -9.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.5 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -8.8 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.1 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 5.2 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.8 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.6 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.4 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 29-32 | 47.5 | 2.7 | -11.8 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.4 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.4 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.4 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.3 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.6 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.6 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.4 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.5 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.0 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 30.1 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-39 | 25.0 | -11.2 | -37.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -7.8 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.4 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.3 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.4 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-40 | 25.9 | -9.8 | -30.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 6-15 | 28.6 | -11.1 | -45.8 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.4 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.4 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.9 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.5 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.7 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.7 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 92-73 | 55.8 | 2.5 | -1.6 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 85-77 | 52.5 | -1.4 | -2.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 83-77 | 51.9 | -1.4 | -2.2 |  |
| money_moving+sharp_gap | close | pin $2k+ | 111-152 | 42.2 | -3.4 | -14.9 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 94-56 | 62.7 | 2.3 | 1.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 61-73 | 45.5 | -2.9 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 35-51 | 40.7 | 1.8 | -7.8 |  |
| money_level+pin_move | close | pin $2k+ | 83-55 | 60.1 | 2.4 | 1.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 69-75 | 47.9 | -0.3 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 33-15 | 68.8 | 7.4 | 14.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 26-25 | 51.0 | 3.8 | -9.0 |  |
| follow_move+money_moving | close | pin $2k+ | 63-72 | 46.7 | -2.7 | -9.6 |  |
| money_moving+pin_move | close | pin $2k+ | 69-74 | 48.3 | -0.5 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.4 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.7 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.6 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.6 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.6 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -13.8 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 24-25 | 49.0 | 2.9 | -10.7 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.5 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.5 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.2 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 16-19 | 45.7 | -0.9 | -8.6 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.6 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.8 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 1.0 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.3 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 31.1 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.2 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-40 | 25.9 | -9.8 | -35.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.2 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.0 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 8.1 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.1 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-41 | 26.8 | -8.6 | -28.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 5-14 | 26.3 | -12.3 | -49.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.9 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.4 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.7 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 7.0 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.4 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.9 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.5 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.5 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.7 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.5 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.0 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.8 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.4 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.6 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.0 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.8 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.7 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.1 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.4 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.5 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.2 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.5 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.5 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.9 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.9 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.1 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.1 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.1 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.9 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.0 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.4 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.9 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.0 | -100.0 | 1.0 |
