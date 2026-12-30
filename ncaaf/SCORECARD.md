# NCAAF scorecard

Generated 2026-12-30 09:48 UTC. 109 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 109 on or after it (forward).**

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
sample ran **53.2% favourites** (n=109) and **59.6% overs** (n=109) and **75.0% moneyline favourites** (n=108).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=109 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.1 | 11.9 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-86 | 52.2 | 51.7 | 0.5 | -4.39 | -2.4 | 0.31 | 46.1 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.7 | -10.7 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.6 | 4.3 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.5 | 0.2 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.3 | 8.3 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.1 | 11.9 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.4 | -7.1 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.0 | 25.0 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-34 | 57.5 | 54.4 | 3.1 | +3.65 | 4.6 | 0.51 | 51.2 | no edge shown yet |
| follow_move | spread | 26-24 | 52.0 | 50.4 | 1.6 | -0.16 | -0.3 | -0.02 | 42.0 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.2 | -16.2 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.4 | 3.1 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.7 | -41.7 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.8 | -1.2 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.3 | -25.0 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.3 | 3.6 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.0 | 12.5 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.9 | -11.4 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.0 | 25.0 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.1 | 32.3 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 37.0 | 6.9 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 115-100 | 53.5 | 52.0 | 1.4 | -2.76 | -1.3 |  |  | no edge shown yet |
| money_delta | both | 48-76 | 38.7 | 40.6 | -1.9 | -19.72 | -15.9 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.3 | -11.3 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 156-133 | 54.0 | 53.8 | 0.2 | -15.56 | -5.4 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 193-128 | 60.1 | 59.0 | 1.2 | +9.6 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 138-181 | 43.3 | 45.5 | -2.2 | -38.6 | -12.1 |  |  | no edge shown yet |
| money_moving | both | 142-178 | 44.4 | 46.8 | -2.4 | -39.99 | -12.5 |  |  | DROP: below break-even |
| pin_value | both | 52-65 | 44.4 | 46.7 | -2.3 | -8.5 | -7.3 |  |  | no edge shown yet |
| consensus_gap | both | 56-53 | 51.4 | 51.0 | 0.4 | -5.37 | -4.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 21-18 | 53.8 | 56.3 | -2.4 | -5.2 | -13.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 26-11 | 70.3 | 54.8 | 15.5 | +8.21 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 22-23 | 48.9 | 46.4 | 2.5 | +3.59 | 8.0 |  |  | no edge shown yet |
| follow_move+pin_move | both | 85-69 | 55.2 | 54.0 | 1.2 | -4.52 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 50.1 | -7.6 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 101-90 | 52.9 | 54.5 | -1.6 | -4.16 | -2.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 97-88 | 52.4 | 53.5 | -1.1 | -2.36 | -1.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 135-174 | 43.7 | 46.0 | -2.3 | -38.41 | -12.4 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.3 | 1.5 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 109-70 | 60.9 | 60.5 | 0.4 | -2.09 | -1.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 71-85 | 45.5 | 48.5 | -3.0 | -15.97 | -10.2 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-58 | 40.8 | 39.5 | 1.3 | -8.89 | -9.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 78-54 | 59.1 | 58.2 | 0.9 | -0.53 | -0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 63-72 | 46.7 | 48.6 | -1.9 | -6.41 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 38-19 | 66.7 | 62.0 | 4.6 | +4.82 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 27-31 | 46.6 | 48.0 | -1.5 | -10.38 | -17.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 73-84 | 46.5 | 49.9 | -3.4 | -16.34 | -10.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 63-71 | 47.0 | 49.1 | -2.1 | -9.65 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-29 | 46.3 | 42.9 | 3.4 | -0.73 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-24 | 42.9 | 46.9 | -4.1 | -5.82 | -13.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.1 | -0.3 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-58 | 40.2 | 39.5 | 0.7 | -9.78 | -10.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.7 | -27.3 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.2 | -9.2 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.0 | 6.9 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.8 | 6.9 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.8 | 7.2 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 38.1 | -28.1 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 24-31 | 43.6 | 45.7 | -2.0 | -11.12 | -20.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.2 | -8.2 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.5 | 7.1 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 22-25 | 46.8 | 53.7 | -6.9 | -5.8 | -12.3 |  |  | no edge shown yet |
| money_moving+pin_value | both | 22-37 | 37.3 | 46.6 | -9.3 | -17.46 | -29.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 24-37 | 39.3 | 46.1 | -6.8 | -12.32 | -20.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.6 | 10.6 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-18 | 25.0 | 42.9 | -17.9 | -12.79 | -53.3 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.3 | -15.4 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-29 | 38.3 | 40.8 | -2.5 | -5.02 | -10.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.0 | -2.8 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.1 | 33.9 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.7 | -12.8 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.7 | -9.4 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.7 | -17.5 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.0 | 10.0 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.3 | -15.4 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.3 | -11.3 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.9 | -16.7 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.4 | -42.4 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.9 | -5.9 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.3 | -3.0 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.5 | -19.3 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.0 | 8.3 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 40-23 | 63.5 | 56.0 | 7.5 | +6.46 | 10.3 |  |  | no edge shown yet |
| pin_move | spread | 41-36 | 53.2 | 51.2 | 2.0 | +0.63 | 0.8 |  |  | no edge shown yet |
| pin_move | total | 34-41 | 45.3 | 49.6 | -4.3 | -9.85 | -13.1 |  |  | no edge shown yet |
| money_delta | moneyline | 11-29 | 27.5 | 27.5 | 0.0 | -6.18 | -15.5 |  |  | no edge shown yet |
| money_delta | spread | 22-20 | 52.4 | 48.6 | 3.8 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 15-27 | 35.7 | 45.0 | -9.2 | -13.31 | -31.7 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.9 | -0.9 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 66-39 | 62.9 | 60.2 | 2.6 | -3.3 | -3.1 |  |  | no edge shown yet |
| follow_move | spread | 49-40 | 55.1 | 51.2 | 3.9 | +4.21 | 4.7 |  |  | no edge shown yet |
| follow_move | total | 41-54 | 43.2 | 49.1 | -5.9 | -16.46 | -17.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 78-29 | 72.9 | 69.4 | 3.5 | +3.99 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 58-47 | 55.2 | 50.9 | 4.3 | +5.61 | 5.3 |  |  | no edge shown yet |
| money_level | total | 57-52 | 52.3 | 56.5 | -4.2 | +0.01 | 0.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-71 | 31.1 | 32.8 | -1.7 | -24.51 | -23.8 |  |  | no edge shown yet |
| sharp_gap | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | no edge shown yet |
| sharp_gap | total | 49-59 | 45.4 | 53.0 | -7.7 | -14.51 | -13.4 |  |  | no edge shown yet |
| money_moving | moneyline | 36-68 | 34.6 | 37.0 | -2.4 | -25.96 | -25.0 |  |  | no edge shown yet |
| money_moving | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | no edge shown yet |
| money_moving | total | 49-59 | 45.4 | 53.0 | -7.7 | -14.45 | -13.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.7 | -11.7 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-25 | 52.8 | 49.9 | 2.9 | -0.89 | -1.7 |  |  | no edge shown yet |
| pin_value | total | 21-28 | 42.9 | 47.8 | -5.0 | -9.15 | -18.7 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -3.9 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 23-13 | 63.9 | 49.8 | 14.1 | +6.91 | 19.2 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.4 | -14.9 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.7 | 1.2 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.8 | 0.0 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.4 | -5.6 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.4 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 54-17 | 76.1 | 71.5 | 4.6 | +1.1 | 1.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-22 | 46.3 | 45.7 | 0.6 | -3.2 | -7.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 34-17 | 66.7 | 61.3 | 5.4 | +1.37 | 2.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.8 | 0.0 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 30-9 | 76.9 | 69.9 | 7.1 | +1.14 | 2.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-16 | 46.7 | 41.7 | 5.0 | +1.2 | 4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.0 | 8.3 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-22 | 42.1 | 39.5 | 2.6 | -2.66 | -7.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.0 | 17.1 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.0 | 15.0 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.0 | -5.0 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.3 | -16.7 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.3 | -7.1 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.8 | 3.8 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 30-65 | 31.6 | 33.4 | -1.8 | -24.49 | -25.8 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.1 | 10.7 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-27 | 28.9 | 26.3 | 2.6 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.2 | 0.0 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.0 | 37.5 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.8 | 17.3 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-27 | 28.9 | 26.3 | 2.6 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.0 | -3.0 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.0 | 16.2 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.0 | 7.0 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.4 | 6.0 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.0 | 20.5 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.6 | 7.1 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-16 | 44.8 | 38.8 | 6.0 | +4.61 | 15.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.0 | 20.5 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.9 | -0.9 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.0 | -30.0 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.6 | -8.3 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.1 | 10.7 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.0 | -25.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.0 | -20.0 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.5 | -11.4 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.1 | -17.9 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.3 | -25.0 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.0 | -75.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.3 | -16.7 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.0 | 75.0 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.0 | 75.0 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.6 | 6.7 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.5 | 28.5 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-8 | 66.7 | 49.7 | 16.9 | +5.67 | 23.6 |  |  | keep collecting (24/30) |
| follow_move+pin_move | spread | 31-22 | 58.5 | 51.5 | 7.0 | +5.85 | 11.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.3 | 3.7 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 44-36 | 55.0 | 50.6 | 4.4 | +3.72 | 4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 44-36 | 55.0 | 50.6 | 4.4 | +3.72 | 4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.6 | 5.5 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 33-23 | 58.9 | 51.6 | 7.3 | +6.73 | 12.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 32-26 | 55.2 | 51.1 | 4.1 | +2.7 | 4.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 32-26 | 55.2 | 51.1 | 4.1 | +2.7 | 4.6 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.3 | 0.7 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.7 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.7 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 51.1 | 21.2 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.8 | -26.8 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.8 | -21.8 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.8 | -26.8 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.3 | 5.3 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 27-22 | 55.1 | 51.9 | 3.2 | +2.13 | 4.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 29-23 | 55.8 | 51.1 | 4.7 | +2.82 | 5.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 29-23 | 55.8 | 51.1 | 4.7 | +2.82 | 5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.8 | 53.2 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.7 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.8 | 53.2 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.7 | -8.7 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.8 | 28.2 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.9 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.1 | -8.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.9 | -15.6 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.1 | -8.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.1 | 31.9 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.8 | 3.2 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.9 | -15.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-30 | 42.3 | 55.2 | -12.9 | -9.91 | -19.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-30 | 40.0 | 49.2 | -9.2 | -11.74 | -23.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-37 | 38.3 | 51.6 | -13.3 | -16.01 | -26.7 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-17 | 41.4 | 47.0 | -5.6 | -6.09 | -21.0 |  |  | keep collecting (29/30) |
| money_level+pin_move | total | 21-23 | 47.7 | 54.8 | -7.1 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 38-41 | 48.1 | 56.5 | -8.4 | -6.47 | -8.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-33 | 38.9 | 51.4 | -12.5 | -13.84 | -25.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 37-40 | 48.1 | 56.6 | -8.6 | -6.3 | -8.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 48-58 | 45.3 | 53.1 | -7.8 | -14.34 | -13.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.8 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.8 | -15.8 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.8 | -15.8 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-14 | 33.3 | 44.0 | -10.7 | -7.54 | -35.9 |  |  | keep collecting (21/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.3 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 22-36 | 37.9 | 51.7 | -13.7 | -15.84 | -27.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.2 | -17.8 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 9-13 | 40.9 | 54.4 | -13.5 | -4.88 | -22.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | total | 8-19 | 29.6 | 49.6 | -20.0 | -11.74 | -43.5 |  |  | keep collecting (27/30) |
| pin_value+sharp_gap | total | 9-19 | 32.1 | 49.3 | -17.2 | -10.91 | -39.0 |  |  | keep collecting (28/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-17 | 39.3 | 47.2 | -8.0 | -6.98 | -24.9 |  |  | keep collecting (28/30) |
| money_delta+pin_move | total | 2-12 | 14.3 | 41.7 | -27.5 | -10.21 | -73.0 |  |  | keep collecting (14/30) |
| money_moving+pin_move | total | 20-32 | 38.5 | 51.5 | -13.0 | -13.67 | -26.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.6 | -45.6 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.8 | -42.8 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.8 | -46.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.8 | -44.8 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.6 | -45.6 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.0 | -2.2 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.4 | -29.3 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.0 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.1 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.7 | 8.3 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.7 | 8.3 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.4 | -40.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.8 | 4.2 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 28.1 | 11.9 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-86 | 52.2 | 51.7 | 0.5 | -4.39 | -2.4 | 0.31 | 46.1 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.7 | -10.7 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.6 | 4.3 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.5 | 0.2 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.3 | 8.3 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.1 | 11.9 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.4 | -7.1 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.0 | 25.0 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-34 | 57.5 | 54.4 | 3.1 | +3.65 | 4.6 | 0.51 | 51.2 | no edge shown yet |
| follow_move | spread | 26-24 | 52.0 | 50.4 | 1.6 | -0.16 | -0.3 | -0.02 | 42.0 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.2 | -16.2 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.4 | 3.1 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.7 | -41.7 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.8 | -1.2 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.2 | 7.9 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.3 | -25.0 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.3 | 3.6 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.0 | 8.3 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.0 | 0.0 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.0 | 12.5 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.9 | -11.4 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.4 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.0 | 25.0 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.0 | -25.0 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 75.0 | -75.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.0 | -25.0 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.1 | 32.3 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 37.0 | 6.9 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 115-100 | 53.5 | 52.0 | 1.4 | -2.76 | -1.3 |  |  | no edge shown yet |
| money_delta | both | 48-76 | 38.7 | 40.6 | -1.9 | -19.72 | -15.9 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.3 | -11.3 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 156-133 | 54.0 | 53.8 | 0.2 | -15.56 | -5.4 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 193-128 | 60.1 | 59.0 | 1.2 | +9.6 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 138-181 | 43.3 | 45.5 | -2.2 | -38.6 | -12.1 |  |  | no edge shown yet |
| money_moving | both | 142-178 | 44.4 | 46.8 | -2.4 | -39.99 | -12.5 |  |  | DROP: below break-even |
| pin_value | both | 52-65 | 44.4 | 46.7 | -2.3 | -8.5 | -7.3 |  |  | no edge shown yet |
| consensus_gap | both | 56-53 | 51.4 | 51.0 | 0.4 | -5.37 | -4.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 21-18 | 53.8 | 56.3 | -2.4 | -5.2 | -13.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 26-11 | 70.3 | 54.8 | 15.5 | +8.21 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 22-23 | 48.9 | 46.4 | 2.5 | +3.59 | 8.0 |  |  | no edge shown yet |
| follow_move+pin_move | both | 85-69 | 55.2 | 54.0 | 1.2 | -4.52 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 50.1 | -7.6 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 101-90 | 52.9 | 54.5 | -1.6 | -4.16 | -2.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 97-88 | 52.4 | 53.5 | -1.1 | -2.36 | -1.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 135-174 | 43.7 | 46.0 | -2.3 | -38.41 | -12.4 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.3 | 1.5 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 109-70 | 60.9 | 60.5 | 0.4 | -2.09 | -1.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 71-85 | 45.5 | 48.5 | -3.0 | -15.97 | -10.2 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-58 | 40.8 | 39.5 | 1.3 | -8.89 | -9.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 78-54 | 59.1 | 58.2 | 0.9 | -0.53 | -0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 63-72 | 46.7 | 48.6 | -1.9 | -6.41 | -4.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 38-19 | 66.7 | 62.0 | 4.6 | +4.82 | 8.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 27-31 | 46.6 | 48.0 | -1.5 | -10.38 | -17.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 73-84 | 46.5 | 49.9 | -3.4 | -16.34 | -10.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 63-71 | 47.0 | 49.1 | -2.1 | -9.65 | -7.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-29 | 46.3 | 42.9 | 3.4 | -0.73 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-24 | 42.9 | 46.9 | -4.1 | -5.82 | -13.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.1 | -0.3 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-58 | 40.2 | 39.5 | 0.7 | -9.78 | -10.1 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.7 | -27.3 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.2 | -9.2 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.5 | -8.3 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.0 | 6.9 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.8 | 6.9 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.8 | 7.2 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 38.1 | -28.1 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 24-31 | 43.6 | 45.7 | -2.0 | -11.12 | -20.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.2 | -8.2 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.5 | 7.1 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 22-25 | 46.8 | 53.7 | -6.9 | -5.8 | -12.3 |  |  | no edge shown yet |
| money_moving+pin_value | both | 22-37 | 37.3 | 46.6 | -9.3 | -17.46 | -29.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 24-37 | 39.3 | 46.1 | -6.8 | -12.32 | -20.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.6 | 10.6 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-18 | 25.0 | 42.9 | -17.9 | -12.79 | -53.3 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.3 | -15.4 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-29 | 38.3 | 40.8 | -2.5 | -5.02 | -10.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.0 | -2.8 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.1 | 33.9 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.7 | -12.8 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.7 | -9.4 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.7 | -17.5 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.0 | 10.0 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.3 | -15.4 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.3 | -11.3 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 38.9 | -16.7 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.4 | -42.4 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.9 | -5.9 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.3 | -3.0 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.5 | -19.3 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.0 | 8.3 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 40-23 | 63.5 | 56.0 | 7.5 | +6.46 | 10.3 |  |  | no edge shown yet |
| pin_move | spread | 41-36 | 53.2 | 51.2 | 2.0 | +0.63 | 0.8 |  |  | no edge shown yet |
| pin_move | total | 34-41 | 45.3 | 49.6 | -4.3 | -9.85 | -13.1 |  |  | no edge shown yet |
| money_delta | moneyline | 11-29 | 27.5 | 27.5 | 0.0 | -6.18 | -15.5 |  |  | no edge shown yet |
| money_delta | spread | 22-20 | 52.4 | 48.6 | 3.8 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 15-27 | 35.7 | 45.0 | -9.2 | -13.31 | -31.7 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.9 | -0.9 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 66-39 | 62.9 | 60.2 | 2.6 | -3.3 | -3.1 |  |  | no edge shown yet |
| follow_move | spread | 49-40 | 55.1 | 51.2 | 3.9 | +4.21 | 4.7 |  |  | no edge shown yet |
| follow_move | total | 41-54 | 43.2 | 49.1 | -5.9 | -16.46 | -17.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 78-29 | 72.9 | 69.4 | 3.5 | +3.99 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 58-47 | 55.2 | 50.9 | 4.3 | +5.61 | 5.3 |  |  | no edge shown yet |
| money_level | total | 57-52 | 52.3 | 56.5 | -4.2 | +0.01 | 0.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-71 | 31.1 | 32.8 | -1.7 | -24.51 | -23.8 |  |  | no edge shown yet |
| sharp_gap | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | no edge shown yet |
| sharp_gap | total | 49-59 | 45.4 | 53.0 | -7.7 | -14.51 | -13.4 |  |  | no edge shown yet |
| money_moving | moneyline | 36-68 | 34.6 | 37.0 | -2.4 | -25.96 | -25.0 |  |  | no edge shown yet |
| money_moving | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | no edge shown yet |
| money_moving | total | 49-59 | 45.4 | 53.0 | -7.7 | -14.45 | -13.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.7 | -11.7 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-25 | 52.8 | 49.9 | 2.9 | -0.89 | -1.7 |  |  | no edge shown yet |
| pin_value | total | 21-28 | 42.9 | 47.8 | -5.0 | -9.15 | -18.7 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-30 | 47.4 | 51.3 | -3.9 | -7.73 | -13.6 |  |  | no edge shown yet |
| consensus_gap | spread | 23-13 | 63.9 | 49.8 | 14.1 | +6.91 | 19.2 |  |  | no edge shown yet |
| consensus_gap | total | 6-10 | 37.5 | 52.4 | -14.9 | -4.55 | -28.4 |  |  | keep collecting (16/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.7 | 1.2 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.8 | 0.0 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-19 | 38.7 | 44.4 | -5.6 | -11.5 | -37.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.4 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 54-17 | 76.1 | 71.5 | 4.6 | +1.1 | 1.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-22 | 46.3 | 45.7 | 0.6 | -3.2 | -7.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 34-17 | 66.7 | 61.3 | 5.4 | +1.37 | 2.7 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.8 | 0.0 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 30-9 | 76.9 | 69.9 | 7.1 | +1.14 | 2.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-16 | 46.7 | 41.7 | 5.0 | +1.2 | 4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.0 | 8.3 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-22 | 42.1 | 39.5 | 2.6 | -2.66 | -7.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.0 | 17.1 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.0 | 15.0 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.6 | 7.1 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.0 | -5.0 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.3 | -16.7 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-19 | 32.1 | 39.3 | -7.1 | -12.23 | -43.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.8 | 3.8 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 30-65 | 31.6 | 33.4 | -1.8 | -24.49 | -25.8 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.1 | 10.7 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-27 | 28.9 | 26.3 | 2.6 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.2 | 0.0 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.0 | 37.5 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.8 | 17.3 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-27 | 28.9 | 26.3 | 2.6 | -4.18 | -11.0 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.0 | -3.0 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.0 | 16.2 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.0 | 7.0 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.4 | 6.0 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.0 | 20.5 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.6 | 7.1 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-16 | 44.8 | 38.8 | 6.0 | +4.61 | 15.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.0 | 20.5 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.1 | 3.1 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.9 | -0.9 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.0 | -30.0 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.6 | -8.3 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.1 | 10.7 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.0 | -25.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.0 | -20.0 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.5 | -11.4 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.1 | -17.9 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.3 | -25.0 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 75.0 | -75.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.3 | -16.7 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.0 | 25.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.0 | 75.0 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.0 | 75.0 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.6 | 6.7 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.5 | 28.5 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-8 | 66.7 | 49.7 | 16.9 | +5.67 | 23.6 |  |  | keep collecting (24/30) |
| follow_move+pin_move | spread | 31-22 | 58.5 | 51.5 | 7.0 | +5.85 | 11.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.3 | 3.7 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 44-36 | 55.0 | 50.6 | 4.4 | +3.72 | 4.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 44-36 | 55.0 | 50.6 | 4.4 | +3.72 | 4.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 57-51 | 52.8 | 50.0 | 2.8 | +0.42 | 0.4 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.6 | 5.5 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.5 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 33-23 | 58.9 | 51.6 | 7.3 | +6.73 | 12.0 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 32-26 | 55.2 | 51.1 | 4.1 | +2.7 | 4.6 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 32-26 | 55.2 | 51.1 | 4.1 | +2.7 | 4.6 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.3 | 0.7 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.7 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.7 | 6.2 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.8 | -13.3 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.4 | -9.4 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 51.1 | 21.2 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.9 | 4.4 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.8 | -26.8 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.8 | -21.8 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.8 | -26.8 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.2 | 0.8 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.3 | 5.3 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 27-22 | 55.1 | 51.9 | 3.2 | +2.13 | 4.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 29-23 | 55.8 | 51.1 | 4.7 | +2.82 | 5.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 29-23 | 55.8 | 51.1 | 4.7 | +2.82 | 5.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.8 | 53.2 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 49.1 | 15.7 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.8 | 53.2 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.7 | -8.7 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.8 | 28.2 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.7 | 9.4 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.9 | 17.7 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.1 | -8.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.9 | -15.6 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.1 | -8.1 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.1 | 31.9 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.8 | 3.2 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.9 | -15.6 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.2 | -53.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-30 | 42.3 | 55.2 | -12.9 | -9.91 | -19.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-30 | 40.0 | 49.2 | -9.2 | -11.74 | -23.5 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-37 | 38.3 | 51.6 | -13.3 | -16.01 | -26.7 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-17 | 41.4 | 47.0 | -5.6 | -6.09 | -21.0 |  |  | keep collecting (29/30) |
| money_level+pin_move | total | 21-23 | 47.7 | 54.8 | -7.1 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 38-41 | 48.1 | 56.5 | -8.4 | -6.47 | -8.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-33 | 38.9 | 51.4 | -12.5 | -13.84 | -25.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 37-40 | 48.1 | 56.6 | -8.6 | -6.3 | -8.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 48-58 | 45.3 | 53.1 | -7.8 | -14.34 | -13.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.8 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-6 | 40.0 | 55.8 | -15.8 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | total | 4-6 | 40.0 | 55.8 | -15.8 | -2.33 | -23.3 |  |  | keep collecting (10/30) |
| follow_move+money_delta | total | 7-14 | 33.3 | 44.0 | -10.7 | -7.54 | -35.9 |  |  | keep collecting (21/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 4-8 | 33.3 | 51.6 | -18.3 | -4.31 | -35.9 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 22-36 | 37.9 | 51.7 | -13.7 | -15.84 | -27.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.2 | -17.8 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 9-13 | 40.9 | 54.4 | -13.5 | -4.88 | -22.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | total | 8-19 | 29.6 | 49.6 | -20.0 | -11.74 | -43.5 |  |  | keep collecting (27/30) |
| pin_value+sharp_gap | total | 9-19 | 32.1 | 49.3 | -17.2 | -10.91 | -39.0 |  |  | keep collecting (28/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-17 | 39.3 | 47.2 | -8.0 | -6.98 | -24.9 |  |  | keep collecting (28/30) |
| money_delta+pin_move | total | 2-12 | 14.3 | 41.7 | -27.5 | -10.21 | -73.0 |  |  | keep collecting (14/30) |
| money_moving+pin_move | total | 20-32 | 38.5 | 51.5 | -13.0 | -13.67 | -26.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.6 | -45.6 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.8 | -42.8 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.8 | -46.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.8 | -44.8 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.6 | -45.6 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 44.0 | -37.7 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.2 | -29.2 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.0 | -2.2 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.4 | -29.3 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.0 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.1 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.7 | 8.3 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.7 | 8.3 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.4 | -40.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.8 | 4.2 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.1 | 55.5 |  |
| pin_move | close | 3k+ bets | 112-99 | 53.1 | 0.9 | -2.4 |  |
| pin_move | close | pin $2k+ | 115-100 | 53.5 | 1.4 | -1.3 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.6 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-73 | 38.7 | -2.3 | -16.0 |  |
| money_delta | close | pin $2k+ | 38-66 | 36.5 | -3.2 | -18.5 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.8 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.3 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 149-132 | 53.0 | -0.7 | -7.3 |  |
| follow_move | close | pin $2k+ | 125-102 | 55.1 | 0.7 | -4.1 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.8 | 16.3 |  |
| money_level | close | 3k+ bets | 187-125 | 59.9 | 1.1 | 2.6 |  |
| money_level | close | pin $2k+ | 154-102 | 60.2 | 1.1 | 2.7 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 134-176 | 43.2 | -2.3 | -12.2 |  |
| sharp_gap | close | pin $2k+ | 104-151 | 40.8 | -4.5 | -16.3 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 138-173 | 44.4 | -2.5 | -12.6 |  |
| money_moving | close | pin $2k+ | 107-148 | 42.0 | -4.3 | -16.3 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 51-62 | 45.1 | -1.5 | -5.6 |  |
| pin_value | close | pin $2k+ | 52-65 | 44.4 | -2.3 | -7.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 56-52 | 51.9 | 0.6 | -4.0 |  |
| consensus_gap | close | pin $2k+ | 48-42 | 53.3 | 1.8 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.1 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.8 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.1 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.2 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.1 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.2 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 21-18 | 53.8 | -2.4 | -13.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 26-11 | 70.3 | 15.5 | 22.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 22-23 | 48.9 | 2.5 | 8.0 |  |
| follow_move+pin_move | close | 3k+ bets | 82-68 | 54.7 | 0.4 | -4.5 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 98-88 | 52.7 | -1.8 | -2.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 94-86 | 52.2 | -1.3 | -1.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 131-169 | 43.7 | -2.3 | -12.5 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 104-69 | 60.1 | -0.4 | -2.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 67-84 | 44.4 | -4.1 | -12.7 |  |
| money_delta+money_moving | close | 3k+ bets | 38-56 | 40.4 | 0.5 | -9.7 |  |
| money_level+pin_move | close | 3k+ bets | 77-53 | 59.2 | 1.0 | -0.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 61-71 | 46.2 | -2.5 | -5.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 38-19 | 66.7 | 4.6 | 8.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 27-30 | 47.4 | -1.1 | -16.5 |  |
| follow_move+money_moving | close | 3k+ bets | 69-83 | 45.4 | -4.5 | -12.8 |  |
| money_moving+pin_move | close | 3k+ bets | 61-70 | 46.6 | -2.7 | -8.3 |  |
| follow_move+money_delta | close | 3k+ bets | 23-29 | 44.2 | 1.1 | -5.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-24 | 41.5 | -5.5 | -16.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.9 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-56 | 39.8 | -0.1 | -10.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.3 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.6 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.7 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.4 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -28.1 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 24-30 | 44.4 | -1.6 | -18.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.2 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.2 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 22-24 | 47.8 | -5.8 | -10.4 |  |
| money_moving+pin_value | close | 3k+ bets | 22-36 | 37.9 | -8.4 | -28.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 24-36 | 40.0 | -5.9 | -18.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.4 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-18 | 25.0 | -17.9 | -53.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.3 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-29 | 35.6 | -5.5 | -16.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.0 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.7 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.4 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.3 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.3 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.4 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.3 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.8 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.2 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.9 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -3.0 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.3 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 17-12 | 58.6 | 0.7 | -0.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 26-11 | 70.3 | 15.5 | 22.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 22-23 | 48.9 | 2.5 | 8.0 |  |
| follow_move+pin_move | close | pin $2k+ | 85-69 | 55.2 | 1.2 | -2.9 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 78-75 | 51.0 | -3.1 | -5.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 76-75 | 50.3 | -3.1 | -5.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 102-146 | 41.1 | -4.5 | -16.9 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 89-55 | 61.8 | 1.0 | 0.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 56-70 | 44.4 | -4.4 | -12.7 |  |
| money_delta+money_moving | close | pin $2k+ | 31-49 | 38.8 | 0.4 | -10.7 |  |
| money_level+pin_move | close | pin $2k+ | 78-54 | 59.1 | 0.9 | -0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 63-72 | 46.7 | -1.9 | -4.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 31-15 | 67.4 | 5.3 | 11.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 22-24 | 47.8 | -0.3 | -16.5 |  |
| follow_move+money_moving | close | pin $2k+ | 58-69 | 45.7 | -4.2 | -11.7 |  |
| money_moving+pin_move | close | pin $2k+ | 63-71 | 47.0 | -2.1 | -7.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.7 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.6 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.1 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.5 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 20-24 | 45.5 | -1.5 | -18.6 |  |
| money_level+pin_value | close | pin $2k+ | 22-25 | 46.8 | -6.9 | -12.3 |  |
| money_moving+pin_value | close | pin $2k+ | 22-37 | 37.3 | -9.3 | -29.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 24-37 | 39.3 | -6.8 | -20.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.6 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 13-19 | 40.6 | -5.6 | -18.2 |  |
| money_delta+pin_value | close | pin $2k+ | 6-18 | 25.0 | -17.9 | -53.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-49 | 38.0 | -0.4 | -12.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-25 | 44.4 | 2.5 | -2.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.4 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-29 | 38.3 | -2.5 | -10.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.8 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.9 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.5 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.8 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.4 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.5 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.0 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.4 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.3 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.3 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -18.1 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.4 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.6 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.9 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -3.0 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.5 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.3 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.9 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.9 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.2 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.8 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.1 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.0 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.6 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.7 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.4 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.9 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.0 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.2 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.0 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.9 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.6 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.3 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.3 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.3 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.0 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.0 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.0 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.8 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.2 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.7 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.7 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.0 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.1 | 55.5 |  |
| pin_move | close | 3k+ bets | 112-99 | 53.1 | 0.9 | -2.4 |  |
| pin_move | close | pin $2k+ | 115-100 | 53.5 | 1.4 | -1.3 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.6 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-73 | 38.7 | -2.3 | -16.0 |  |
| money_delta | close | pin $2k+ | 38-66 | 36.5 | -3.2 | -18.5 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.8 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.3 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 149-132 | 53.0 | -0.7 | -7.3 |  |
| follow_move | close | pin $2k+ | 125-102 | 55.1 | 0.7 | -4.1 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.8 | 16.3 |  |
| money_level | close | 3k+ bets | 187-125 | 59.9 | 1.1 | 2.6 |  |
| money_level | close | pin $2k+ | 154-102 | 60.2 | 1.1 | 2.7 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 134-176 | 43.2 | -2.3 | -12.2 |  |
| sharp_gap | close | pin $2k+ | 104-151 | 40.8 | -4.5 | -16.3 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 138-173 | 44.4 | -2.5 | -12.6 |  |
| money_moving | close | pin $2k+ | 107-148 | 42.0 | -4.3 | -16.3 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 51-62 | 45.1 | -1.5 | -5.6 |  |
| pin_value | close | pin $2k+ | 52-65 | 44.4 | -2.3 | -7.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 56-52 | 51.9 | 0.6 | -4.0 |  |
| consensus_gap | close | pin $2k+ | 48-42 | 53.3 | 1.8 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.1 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.8 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.1 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.2 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.1 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.2 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.9 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 25.0 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 75.0 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 21-18 | 53.8 | -2.4 | -13.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 26-11 | 70.3 | 15.5 | 22.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 22-23 | 48.9 | 2.5 | 8.0 |  |
| follow_move+pin_move | close | 3k+ bets | 82-68 | 54.7 | 0.4 | -4.5 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 98-88 | 52.7 | -1.8 | -2.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 94-86 | 52.2 | -1.3 | -1.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 131-169 | 43.7 | -2.3 | -12.5 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 104-69 | 60.1 | -0.4 | -2.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 67-84 | 44.4 | -4.1 | -12.7 |  |
| money_delta+money_moving | close | 3k+ bets | 38-56 | 40.4 | 0.5 | -9.7 |  |
| money_level+pin_move | close | 3k+ bets | 77-53 | 59.2 | 1.0 | -0.3 |  |
| pin_move+sharp_gap | close | 3k+ bets | 61-71 | 46.2 | -2.5 | -5.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 38-19 | 66.7 | 4.6 | 8.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 27-30 | 47.4 | -1.1 | -16.5 |  |
| follow_move+money_moving | close | 3k+ bets | 69-83 | 45.4 | -4.5 | -12.8 |  |
| money_moving+pin_move | close | 3k+ bets | 61-70 | 46.6 | -2.7 | -8.3 |  |
| follow_move+money_delta | close | 3k+ bets | 23-29 | 44.2 | 1.1 | -5.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-24 | 41.5 | -5.5 | -16.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.9 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-56 | 39.8 | -0.1 | -10.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.3 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.6 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.7 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.7 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.4 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -28.1 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 24-30 | 44.4 | -1.6 | -18.7 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.2 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.2 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 22-24 | 47.8 | -5.8 | -10.4 |  |
| money_moving+pin_value | close | 3k+ bets | 22-36 | 37.9 | -8.4 | -28.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 24-36 | 40.0 | -5.9 | -18.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.4 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-18 | 25.0 | -17.9 | -53.3 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.3 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-29 | 35.6 | -5.5 | -16.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.0 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.7 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.4 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.3 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.3 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.4 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.3 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.8 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.2 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.9 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -3.0 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.3 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 17-12 | 58.6 | 0.7 | -0.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 26-11 | 70.3 | 15.5 | 22.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 22-23 | 48.9 | 2.5 | 8.0 |  |
| follow_move+pin_move | close | pin $2k+ | 85-69 | 55.2 | 1.2 | -2.9 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 78-75 | 51.0 | -3.1 | -5.3 |  |
| money_level+sharp_gap | close | pin $2k+ | 76-75 | 50.3 | -3.1 | -5.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 102-146 | 41.1 | -4.5 | -16.9 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 89-55 | 61.8 | 1.0 | 0.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 56-70 | 44.4 | -4.4 | -12.7 |  |
| money_delta+money_moving | close | pin $2k+ | 31-49 | 38.8 | 0.4 | -10.7 |  |
| money_level+pin_move | close | pin $2k+ | 78-54 | 59.1 | 0.9 | -0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 63-72 | 46.7 | -1.9 | -4.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 31-15 | 67.4 | 5.3 | 11.6 |  |
| consensus_gap+money_moving | close | pin $2k+ | 22-24 | 47.8 | -0.3 | -16.5 |  |
| follow_move+money_moving | close | pin $2k+ | 58-69 | 45.7 | -4.2 | -11.7 |  |
| money_moving+pin_move | close | pin $2k+ | 63-71 | 47.0 | -2.1 | -7.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.7 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.6 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.1 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.5 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.8 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 20-24 | 45.5 | -1.5 | -18.6 |  |
| money_level+pin_value | close | pin $2k+ | 22-25 | 46.8 | -6.9 | -12.3 |  |
| money_moving+pin_value | close | pin $2k+ | 22-37 | 37.3 | -9.3 | -29.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 24-37 | 39.3 | -6.8 | -20.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.6 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 13-19 | 40.6 | -5.6 | -18.2 |  |
| money_delta+pin_value | close | pin $2k+ | 6-18 | 25.0 | -17.9 | -53.3 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-49 | 38.0 | -0.4 | -12.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-25 | 44.4 | 2.5 | -2.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.4 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-29 | 38.3 | -2.5 | -10.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.8 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.9 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.5 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.8 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.4 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.5 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.0 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.4 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.3 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.3 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -18.1 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.4 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.6 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.9 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -3.0 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.5 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.3 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.9 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.9 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.2 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.8 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.1 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.0 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.6 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.7 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.4 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.9 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.0 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.2 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.0 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.9 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.6 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.3 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.3 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.0 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.3 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 25.0 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -75.0 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -75.0 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.0 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.8 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.2 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.1 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.7 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.7 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.0 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
