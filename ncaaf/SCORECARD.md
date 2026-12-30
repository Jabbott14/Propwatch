# NCAAF scorecard

Generated 2026-12-30 23:44 UTC. 110 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 110 on or after it (forward).**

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
sample ran **53.6% favourites** (n=110) and **60.0% overs** (n=110) and **75.2% moneyline favourites** (n=109).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=110 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 27.8 | 12.2 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-86 | 52.2 | 51.8 | 0.5 | -4.39 | -2.4 | 0.31 | 46.1 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.8 | -10.8 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.5 | 4.4 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.2 | 8.5 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.8 | 12.2 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.6 | -7.2 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-34 | 57.5 | 54.4 | 3.1 | +3.65 | 4.6 | 0.51 | 51.2 | no edge shown yet |
| follow_move | spread | 26-24 | 52.0 | 50.4 | 1.6 | -0.16 | -0.3 | -0.02 | 42.0 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.4 | -16.3 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.2 | 3.3 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.6 | -41.6 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 60.0 | -60.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.2 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 60.0 | 40.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 60.0 | 40.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-38 | 43.3 | 36.8 | 6.5 | -3.9 | -5.8 |  |  | no edge shown yet |
| pin_move | both | 117-101 | 53.7 | 52.2 | 1.5 | -2.69 | -1.2 |  |  | no edge shown yet |
| money_delta | both | 48-78 | 38.1 | 40.3 | -2.2 | -21.72 | -17.2 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 158-134 | 54.1 | 53.9 | 0.2 | -15.49 | -5.3 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 196-128 | 60.5 | 59.2 | 1.3 | +11.56 | 3.6 |  |  | no edge shown yet |
| sharp_gap | both | 140-182 | 43.5 | 45.5 | -2.0 | -37.79 | -11.7 |  |  | no edge shown yet |
| money_moving | both | 144-179 | 44.6 | 46.8 | -2.2 | -39.19 | -12.1 |  |  | DROP: below break-even |
| pin_value | both | 53-66 | 44.5 | 46.8 | -2.2 | -8.61 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 57-55 | 50.9 | 50.8 | 0.1 | -6.48 | -5.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 21-18 | 53.8 | 56.4 | -2.5 | -5.2 | -13.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 26-11 | 70.3 | 54.9 | 15.4 | +8.21 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.6 | 2.3 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 87-70 | 55.4 | 54.1 | 1.3 | -4.45 | -2.8 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 50.1 | -7.6 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 103-90 | 53.4 | 54.6 | -1.3 | -2.36 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 99-88 | 52.9 | 53.7 | -0.8 | -0.56 | -0.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 137-175 | 43.9 | 46.0 | -2.0 | -37.61 | -12.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.4 | 1.5 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 111-70 | 61.3 | 60.8 | 0.6 | -1.02 | -0.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 72-85 | 45.9 | 48.6 | -2.7 | -15.06 | -9.6 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-59 | 40.4 | 39.2 | 1.2 | -9.89 | -10.0 |  |  | no edge shown yet |
| money_level+pin_move | both | 80-54 | 59.7 | 58.5 | 1.2 | +0.54 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 64-72 | 47.1 | 48.7 | -1.6 | -5.5 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 62.2 | 5.0 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 28-32 | 46.7 | 47.9 | -1.2 | -10.49 | -17.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 74-84 | 46.8 | 50.0 | -3.2 | -15.44 | -9.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 64-71 | 47.4 | 49.2 | -1.8 | -8.74 | -6.5 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-29 | 46.3 | 42.7 | 3.6 | -0.73 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-24 | 42.9 | 46.9 | -4.0 | -5.82 | -13.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 38.9 | -0.2 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-59 | 39.8 | 39.2 | 0.6 | -10.78 | -11.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.6 | -27.2 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.0 | -9.0 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-38 | 43.3 | 36.8 | 6.5 | -3.9 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.5 | 7.2 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 37.9 | -27.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 25-32 | 43.9 | 45.5 | -1.7 | -11.23 | -19.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.0 | -8.0 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.2 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 23-25 | 47.9 | 54.0 | -6.1 | -4.91 | -10.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 23-37 | 38.3 | 46.8 | -8.4 | -16.57 | -27.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 25-37 | 40.3 | 46.3 | -6.0 | -11.43 | -18.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-16 | 46.7 | 37.5 | 9.2 | +1.32 | 4.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 6-19 | 24.0 | 42.8 | -18.8 | -13.79 | -55.1 |  |  | keep collecting (25/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.1 | -15.2 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-29 | 38.3 | 40.6 | -2.3 | -5.02 | -10.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.7 | -2.6 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.4 | -12.5 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.4 | -9.1 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.5 | -17.3 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.7 | 10.3 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.1 | -15.2 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-16 | 20.0 | 38.5 | -18.5 | -12.52 | -62.6 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.3 | -42.3 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.7 | -5.7 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 37.9 | -2.6 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.6 | 15.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.2 | -19.0 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-15 | 46.4 | 40.7 | 5.7 | -3.0 | -10.7 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 41-23 | 64.1 | 56.3 | 7.8 | +6.62 | 10.3 |  |  | no edge shown yet |
| pin_move | spread | 42-36 | 53.8 | 51.4 | 2.4 | +1.54 | 2.0 |  |  | no edge shown yet |
| pin_move | total | 34-42 | 44.7 | 49.5 | -4.7 | -10.85 | -14.3 |  |  | no edge shown yet |
| money_delta | moneyline | 11-30 | 26.8 | 27.2 | -0.4 | -7.18 | -17.5 |  |  | no edge shown yet |
| money_delta | spread | 22-21 | 51.2 | 48.4 | 2.8 | -1.22 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-27 | 35.7 | 44.8 | -9.0 | -13.31 | -31.7 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 67-39 | 63.2 | 60.5 | 2.7 | -3.14 | -3.0 |  |  | no edge shown yet |
| follow_move | spread | 50-40 | 55.6 | 51.4 | 4.2 | +5.12 | 5.7 |  |  | no edge shown yet |
| follow_move | total | 41-55 | 42.7 | 49.0 | -6.2 | -17.46 | -18.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 79-29 | 73.1 | 69.6 | 3.5 | +4.14 | 3.8 |  |  | no edge shown yet |
| money_level | spread | 59-47 | 55.7 | 51.1 | 4.6 | +6.52 | 6.1 |  |  | no edge shown yet |
| money_level | total | 58-52 | 52.7 | 56.7 | -4.0 | +0.9 | 0.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-72 | 30.8 | 32.5 | -1.8 | -25.51 | -24.5 |  |  | no edge shown yet |
| sharp_gap | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | no edge shown yet |
| sharp_gap | total | 50-59 | 45.9 | 53.2 | -7.3 | -13.62 | -12.5 |  |  | no edge shown yet |
| money_moving | moneyline | 36-69 | 34.3 | 36.8 | -2.5 | -26.96 | -25.7 |  |  | no edge shown yet |
| money_moving | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | no edge shown yet |
| money_moving | total | 50-59 | 45.9 | 53.2 | -7.3 | -13.56 | -12.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.5 | -11.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-26 | 51.9 | 49.9 | 2.0 | -1.89 | -3.5 |  |  | no edge shown yet |
| pin_value | total | 22-28 | 44.0 | 48.0 | -4.0 | -8.26 | -16.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-31 | 46.6 | 50.9 | -4.3 | -8.73 | -15.1 |  |  | no edge shown yet |
| consensus_gap | spread | 23-14 | 62.2 | 49.7 | 12.5 | +5.91 | 16.0 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.9 | -11.8 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.8 | 1.1 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.9 | -0.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-20 | 37.5 | 43.7 | -6.2 | -12.5 | -39.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.3 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 55-17 | 76.4 | 71.7 | 4.7 | +1.26 | 1.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-22 | 46.3 | 45.7 | 0.6 | -3.2 | -7.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 35-17 | 67.3 | 61.6 | 5.7 | +1.53 | 2.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.9 | -0.1 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 70.2 | 7.3 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-16 | 46.7 | 41.6 | 5.1 | +1.2 | 4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-22 | 42.1 | 39.4 | 2.7 | -2.66 | -7.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.8 | 17.3 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.8 | 15.2 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.8 | -4.8 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-20 | 31.0 | 38.7 | -7.7 | -13.23 | -45.6 |  |  | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.9 | 3.8 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 30-66 | 31.2 | 33.2 | -1.9 | -25.49 | -26.5 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.0 | 10.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-28 | 28.2 | 26.1 | 2.1 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.1 | 0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.8 | 37.7 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.7 | 17.5 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-28 | 28.2 | 26.1 | 2.1 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.8 | -2.8 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.8 | 16.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.8 | 7.2 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.2 | 6.2 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.4 | 7.3 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-16 | 44.8 | 38.7 | 6.1 | +4.61 | 15.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-11 | 0.0 | 29.4 | -29.4 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.4 | -8.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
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
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.8 | 6.5 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.7 | 28.3 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.6 | 14.4 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 32-22 | 59.3 | 51.8 | 7.5 | +6.76 | 12.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.5 | 3.5 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 45-36 | 55.6 | 50.7 | 4.9 | +4.63 | 5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 45-36 | 55.6 | 50.7 | 4.9 | +4.63 | 5.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.8 | 5.3 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 34-23 | 59.6 | 51.9 | 7.8 | +7.64 | 13.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 33-26 | 55.9 | 51.3 | 4.6 | +3.6 | 6.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 33-26 | 55.9 | 51.3 | 4.6 | +3.6 | 6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.2 | 0.8 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.5 | 6.4 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.5 | 6.4 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 51.2 | 21.0 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.4 | -26.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.4 | -21.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.4 | -26.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.4 | 5.1 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 28-22 | 56.0 | 52.2 | 3.8 | +3.04 | 6.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 30-23 | 56.6 | 51.3 | 5.3 | +3.73 | 7.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 30-23 | 56.6 | 51.3 | 5.3 | +3.73 | 7.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.5 | 7.7 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.4 | 53.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.4 | 53.6 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-7 | 36.4 | 48.3 | -12.0 | -3.52 | -32.0 |  |  | keep collecting (11/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.4 | 28.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.8 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.8 | -7.8 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.8 | -15.5 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.8 | -7.8 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.8 | 32.2 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.4 | 3.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.8 | -15.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.6 | -53.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-30 | 42.3 | 55.4 | -13.1 | -9.91 | -19.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-31 | 39.2 | 49.0 | -9.8 | -12.74 | -25.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-37 | 38.3 | 51.7 | -13.3 | -16.01 | -26.7 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-17 | 41.4 | 46.9 | -5.5 | -6.09 | -21.0 |  |  | keep collecting (29/30) |
| money_level+pin_move | total | 21-23 | 47.7 | 55.0 | -7.3 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-41 | 48.8 | 56.8 | -8.0 | -5.58 | -7.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-33 | 38.9 | 51.5 | -12.6 | -13.84 | -25.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-15 | 46.4 | 40.7 | 5.7 | -3.0 | -10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-40 | 48.7 | 56.9 | -8.2 | -5.41 | -6.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-58 | 45.8 | 53.3 | -7.5 | -13.45 | -12.6 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 4-4 | 50.0 | 60.0 | -10.0 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 56.4 | -10.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 56.4 | -10.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 7-14 | 33.3 | 43.8 | -10.5 | -7.54 | -35.9 |  |  | keep collecting (21/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.3 | -13.8 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-36 | 37.9 | 51.7 | -13.8 | -15.84 | -27.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.1 | -17.6 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.8 | -11.3 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.0 | -24.0 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-17 | 39.3 | 47.1 | -7.9 | -6.98 | -24.9 |  |  | keep collecting (28/30) |
| money_delta+pin_move | total | 2-12 | 14.3 | 41.4 | -27.1 | -10.21 | -73.0 |  |  | keep collecting (14/30) |
| money_moving+pin_move | total | 20-32 | 38.5 | 51.5 | -13.1 | -13.67 | -26.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-6 | 45.5 | 41.8 | 3.6 | -1.32 | -12.0 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.5 | -42.5 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.0 | -24.0 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.6 | -44.6 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 46.9 | -2.1 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.0 | -28.9 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.3 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.0 | -6.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.0 | 31.4 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.4 | 8.6 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.0 | -2.5 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.4 | 8.6 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 56.0 | 4.0 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 27.8 | 12.2 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-86 | 52.2 | 51.8 | 0.5 | -4.39 | -2.4 | 0.31 | 46.1 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.8 | -10.8 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.5 | 4.4 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.4 | 0.3 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.6 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.2 | 8.5 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 27.8 | 12.2 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.8 | 8.2 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 24.8 | 8.6 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.5 | -2.0 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.6 | -7.2 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 24.8 | 25.2 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 75.2 | -75.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 24.8 | -24.8 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 24.8 | 25.2 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 24.8 | -24.8 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-34 | 57.5 | 54.4 | 3.1 | +3.65 | 4.6 | 0.51 | 51.2 | no edge shown yet |
| follow_move | spread | 26-24 | 52.0 | 50.4 | 1.6 | -0.16 | -0.3 | -0.02 | 42.0 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 24.8 | 0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.4 | -16.3 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.2 | 3.3 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.6 | -41.6 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 60.0 | -60.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.2 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 60.0 | 40.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 60.0 | 40.0 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 29-38 | 43.3 | 36.8 | 6.5 | -3.9 | -5.8 |  |  | no edge shown yet |
| pin_move | both | 117-101 | 53.7 | 52.2 | 1.5 | -2.69 | -1.2 |  |  | no edge shown yet |
| money_delta | both | 48-78 | 38.1 | 40.3 | -2.2 | -21.72 | -17.2 |  |  | DROP: below break-even |
| pin_rlm | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | DROP: below break-even |
| follow_move | both | 158-134 | 54.1 | 53.9 | 0.2 | -15.49 | -5.3 |  |  | no edge shown yet |
| rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 196-128 | 60.5 | 59.2 | 1.3 | +11.56 | 3.6 |  |  | no edge shown yet |
| sharp_gap | both | 140-182 | 43.5 | 45.5 | -2.0 | -37.79 | -11.7 |  |  | no edge shown yet |
| money_moving | both | 144-179 | 44.6 | 46.8 | -2.2 | -39.19 | -12.1 |  |  | DROP: below break-even |
| pin_value | both | 53-66 | 44.5 | 46.8 | -2.2 | -8.61 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 57-55 | 50.9 | 50.8 | 0.1 | -6.48 | -5.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 21-18 | 53.8 | 56.4 | -2.5 | -5.2 | -13.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 26-11 | 70.3 | 54.9 | 15.4 | +8.21 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.6 | 2.3 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 87-70 | 55.4 | 54.1 | 1.3 | -4.45 | -2.8 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 50.1 | -7.6 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 103-90 | 53.4 | 54.6 | -1.3 | -2.36 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 99-88 | 52.9 | 53.7 | -0.8 | -0.56 | -0.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 137-175 | 43.9 | 46.0 | -2.0 | -37.61 | -12.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.4 | 1.5 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 111-70 | 61.3 | 60.8 | 0.6 | -1.02 | -0.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 72-85 | 45.9 | 48.6 | -2.7 | -15.06 | -9.6 |  |  | no edge shown yet |
| money_delta+money_moving | both | 40-59 | 40.4 | 39.2 | 1.2 | -9.89 | -10.0 |  |  | no edge shown yet |
| money_level+pin_move | both | 80-54 | 59.7 | 58.5 | 1.2 | +0.54 | 0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 64-72 | 47.1 | 48.7 | -1.6 | -5.5 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 62.2 | 5.0 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 28-32 | 46.7 | 47.9 | -1.2 | -10.49 | -17.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 74-84 | 46.8 | 50.0 | -3.2 | -15.44 | -9.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 64-71 | 47.4 | 49.2 | -1.8 | -8.74 | -6.5 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-29 | 46.3 | 42.7 | 3.6 | -0.73 | -1.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 18-24 | 42.9 | 46.9 | -4.0 | -5.82 | -13.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 38.9 | -0.2 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-59 | 39.8 | 39.2 | 0.6 | -10.78 | -11.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.6 | -27.2 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-42 | 30.0 | 39.0 | -9.0 | -18.75 | -31.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-44 | 30.2 | 38.3 | -8.2 | -19.07 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-38 | 43.3 | 36.8 | 6.5 | -3.9 | -5.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.5 | 7.2 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.5 | 7.5 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-9 | 10.0 | 37.9 | -27.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 25-32 | 43.9 | 45.5 | -1.7 | -11.23 | -19.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.0 | -8.0 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.2 | 7.4 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 23-25 | 47.9 | 54.0 | -6.1 | -4.91 | -10.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 23-37 | 38.3 | 46.8 | -8.4 | -16.57 | -27.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 25-37 | 40.3 | 46.3 | -6.0 | -11.43 | -18.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-16 | 46.7 | 37.5 | 9.2 | +1.32 | 4.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 6-19 | 24.0 | 42.8 | -18.8 | -13.79 | -55.1 |  |  | keep collecting (25/30) |
| follow_move+pin_rlm | both | 7-25 | 21.9 | 37.1 | -15.2 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+pin_move | both | 18-29 | 38.3 | 40.6 | -2.3 | -5.02 | -10.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 34.7 | -2.6 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 35.9 | 34.1 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-37 | 22.9 | 35.4 | -12.5 | -19.36 | -40.3 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-32 | 27.3 | 36.4 | -9.1 | -10.07 | -22.9 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-26 | 21.2 | 38.5 | -17.3 | -15.21 | -46.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 29.7 | 10.3 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-25 | 21.9 | 37.1 | -15.2 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+sharp_gap | both | 12-38 | 24.0 | 35.0 | -11.0 | -16.06 | -32.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-16 | 20.0 | 38.5 | -18.5 | -12.52 | -62.6 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.3 | -42.3 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-7 | 30.0 | 35.7 | -5.7 | -4.08 | -40.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 37.9 | -2.6 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.6 | 15.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.2 | -19.0 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-15 | 46.4 | 40.7 | 5.7 | -3.0 | -10.7 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 41-23 | 64.1 | 56.3 | 7.8 | +6.62 | 10.3 |  |  | no edge shown yet |
| pin_move | spread | 42-36 | 53.8 | 51.4 | 2.4 | +1.54 | 2.0 |  |  | no edge shown yet |
| pin_move | total | 34-42 | 44.7 | 49.5 | -4.7 | -10.85 | -14.3 |  |  | no edge shown yet |
| money_delta | moneyline | 11-30 | 26.8 | 27.2 | -0.4 | -7.18 | -17.5 |  |  | no edge shown yet |
| money_delta | spread | 22-21 | 51.2 | 48.4 | 2.8 | -1.22 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-27 | 35.7 | 44.8 | -9.0 | -13.31 | -31.7 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | keep collecting (16/30) |
| follow_move | moneyline | 67-39 | 63.2 | 60.5 | 2.7 | -3.14 | -3.0 |  |  | no edge shown yet |
| follow_move | spread | 50-40 | 55.6 | 51.4 | 4.2 | +5.12 | 5.7 |  |  | no edge shown yet |
| follow_move | total | 41-55 | 42.7 | 49.0 | -6.2 | -17.46 | -18.2 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | keep collecting (20/30) |
| money_level | moneyline | 79-29 | 73.1 | 69.6 | 3.5 | +4.14 | 3.8 |  |  | no edge shown yet |
| money_level | spread | 59-47 | 55.7 | 51.1 | 4.6 | +6.52 | 6.1 |  |  | no edge shown yet |
| money_level | total | 58-52 | 52.7 | 56.7 | -4.0 | +0.9 | 0.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-72 | 30.8 | 32.5 | -1.8 | -25.51 | -24.5 |  |  | no edge shown yet |
| sharp_gap | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | no edge shown yet |
| sharp_gap | total | 50-59 | 45.9 | 53.2 | -7.3 | -13.62 | -12.5 |  |  | no edge shown yet |
| money_moving | moneyline | 36-69 | 34.3 | 36.8 | -2.5 | -26.96 | -25.7 |  |  | no edge shown yet |
| money_moving | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | no edge shown yet |
| money_moving | total | 50-59 | 45.9 | 53.2 | -7.3 | -13.56 | -12.4 |  |  | no edge shown yet |
| pin_value | moneyline | 3-12 | 20.0 | 31.5 | -11.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-26 | 51.9 | 49.9 | 2.0 | -1.89 | -3.5 |  |  | no edge shown yet |
| pin_value | total | 22-28 | 44.0 | 48.0 | -4.0 | -8.26 | -16.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 27-31 | 46.6 | 50.9 | -4.3 | -8.73 | -15.1 |  |  | no edge shown yet |
| consensus_gap | spread | 23-14 | 62.2 | 49.7 | 12.5 | +5.91 | 16.0 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.9 | -11.8 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 13-8 | 61.9 | 60.8 | 1.1 | -2.13 | -10.2 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 68.9 | -0.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 12-20 | 37.5 | 43.7 | -6.2 | -12.5 | -39.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 11-6 | 64.7 | 57.4 | 7.3 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| follow_move+money_level | moneyline | 55-17 | 76.4 | 71.7 | 4.7 | +1.26 | 1.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-22 | 46.3 | 45.7 | 0.6 | -3.2 | -7.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 35-17 | 67.3 | 61.6 | 5.7 | +1.53 | 2.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.9 | -0.1 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 70.2 | 7.3 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 14-16 | 46.7 | 41.6 | 5.1 | +1.2 | 4.0 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 24.8 | 8.6 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 16-22 | 42.1 | 39.4 | 2.7 | -2.66 | -7.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 24.8 | 17.3 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 24.8 | 15.2 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.4 | 7.3 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 24.8 | -4.8 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.2 | -16.5 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 9-20 | 31.0 | 38.7 | -7.7 | -13.23 | -45.6 |  |  | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.9 | 3.8 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 30-66 | 31.2 | 33.2 | -1.9 | -25.49 | -26.5 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.0 | 10.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-28 | 28.2 | 26.1 | 2.1 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.1 | 0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 24.8 | 37.7 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 28.7 | 17.5 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-28 | 28.2 | 26.1 | 2.1 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 26.8 | -2.8 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 24.8 | 16.4 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 28.8 | 7.2 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.2 | 6.2 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.4 | 7.3 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 13-16 | 44.8 | 38.7 | 6.1 | +4.61 | 15.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 24.8 | 20.7 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 27.9 | 3.3 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 26.6 | -0.7 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-11 | 0.0 | 29.4 | -29.4 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.4 | -8.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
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
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.8 | 6.5 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.7 | 28.3 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.6 | 14.4 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 32-22 | 59.3 | 51.8 | 7.5 | +6.76 | 12.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.5 | 3.5 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 45-36 | 55.6 | 50.7 | 4.9 | +4.63 | 5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 45-36 | 55.6 | 50.7 | 4.9 | +4.63 | 5.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 58-51 | 53.2 | 50.0 | 3.2 | +1.33 | 1.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.8 | 5.3 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.7 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 34-23 | 59.6 | 51.9 | 7.8 | +7.64 | 13.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 33-26 | 55.9 | 51.3 | 4.6 | +3.6 | 6.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 33-26 | 55.9 | 51.3 | 4.6 | +3.6 | 6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 9-9 | 50.0 | 49.2 | 0.8 | -0.76 | -4.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 17-14 | 54.8 | 48.5 | 6.4 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 17-14 | 54.8 | 48.5 | 6.4 | +1.38 | 4.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.9 | -13.4 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.3 | -9.3 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 51.2 | 21.0 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.8 | 4.5 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.4 | -26.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.4 | -21.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.4 | -26.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.4 | 5.1 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.3 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 28-22 | 56.0 | 52.2 | 3.8 | +3.04 | 6.1 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 30-23 | 56.6 | 51.3 | 5.3 | +3.73 | 7.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 30-23 | 56.6 | 51.3 | 5.3 | +3.73 | 7.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.5 | 7.7 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.4 | 53.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.4 | 53.6 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-7 | 36.4 | 48.3 | -12.0 | -3.52 | -32.0 |  |  | keep collecting (11/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.4 | 28.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.4 | 9.7 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.8 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.8 | -7.8 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.8 | -15.5 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.8 | -7.8 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.8 | 32.2 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.4 | 3.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.8 | -15.5 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.6 | -53.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-30 | 42.3 | 55.4 | -13.1 | -9.91 | -19.1 |  |  | no edge shown yet |
| follow_move+pin_move | total | 20-31 | 39.2 | 49.0 | -9.8 | -12.74 | -25.0 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-37 | 38.3 | 51.7 | -13.3 | -16.01 | -26.7 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-17 | 41.4 | 46.9 | -5.5 | -6.09 | -21.0 |  |  | keep collecting (29/30) |
| money_level+pin_move | total | 21-23 | 47.7 | 55.0 | -7.3 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-41 | 48.8 | 56.8 | -8.0 | -5.58 | -7.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-33 | 38.9 | 51.5 | -12.6 | -13.84 | -25.6 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-15 | 46.4 | 40.7 | 5.7 | -3.0 | -10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-40 | 48.7 | 56.9 | -8.2 | -5.41 | -6.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-58 | 45.8 | 53.3 | -7.5 | -13.45 | -12.6 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 4-4 | 50.0 | 60.0 | -10.0 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 56.4 | -10.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 56.4 | -10.9 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 7-14 | 33.3 | 43.8 | -10.5 | -7.54 | -35.9 |  |  | keep collecting (21/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.3 | -13.8 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-36 | 37.9 | 51.7 | -13.8 | -15.84 | -27.3 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.1 | -17.6 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.8 | -11.3 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.0 | -24.0 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-17 | 39.3 | 47.1 | -7.9 | -6.98 | -24.9 |  |  | keep collecting (28/30) |
| money_delta+pin_move | total | 2-12 | 14.3 | 41.4 | -27.1 | -10.21 | -73.0 |  |  | keep collecting (14/30) |
| money_moving+pin_move | total | 20-32 | 38.5 | 51.5 | -13.1 | -13.67 | -26.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-6 | 45.5 | 41.8 | 3.6 | -1.32 | -12.0 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.5 | -42.5 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.0 | -24.0 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-13 | 0.0 | 44.6 | -44.6 | -13.0 | -100.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | total | 0-11 | 0.0 | 45.5 | -45.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | total | 1-15 | 6.2 | 43.8 | -37.5 | -14.14 | -88.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-17 | 15.0 | 44.0 | -29.0 | -14.25 | -71.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 46.9 | -2.1 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.0 | -28.9 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.3 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.0 | -6.7 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.0 | 31.4 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.4 | 8.6 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.0 | -2.5 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.4 | 8.6 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.0 | -40.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 56.0 | 4.0 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-38 | 41.5 | 4.6 | -9.6 |  |
| rlm_quiet | close | pin $2k+ | 23-26 | 46.9 | 9.8 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 114-100 | 53.3 | 0.9 | -2.3 |  |
| pin_move | close | pin $2k+ | 117-101 | 53.7 | 1.5 | -1.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-75 | 38.0 | -2.6 | -17.3 |  |
| money_delta | close | pin $2k+ | 38-68 | 35.8 | -3.6 | -20.0 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 151-133 | 53.2 | -0.7 | -7.2 |  |
| follow_move | close | pin $2k+ | 127-103 | 55.2 | 0.8 | -4.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.5 | 16.3 |  |
| money_level | close | 3k+ bets | 190-125 | 60.3 | 1.2 | 3.2 |  |
| money_level | close | pin $2k+ | 157-102 | 60.6 | 1.4 | 3.4 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 136-177 | 43.5 | -2.0 | -11.8 |  |
| sharp_gap | close | pin $2k+ | 106-152 | 41.1 | -4.2 | -15.8 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 140-174 | 44.6 | -2.3 | -12.2 |  |
| money_moving | close | pin $2k+ | 109-149 | 42.2 | -4.0 | -15.8 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 52-63 | 45.2 | -1.4 | -5.6 |  |
| pin_value | close | pin $2k+ | 53-66 | 44.5 | -2.2 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 57-54 | 51.4 | 0.3 | -4.9 |  |
| consensus_gap | close | pin $2k+ | 49-44 | 52.7 | 1.4 | -0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.0 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.0 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.8 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.8 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.0 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.2 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.0 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 21-18 | 53.8 | -2.5 | -13.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 26-11 | 70.3 | 15.4 | 22.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.3 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 84-69 | 54.9 | 0.5 | -4.4 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 100-88 | 53.2 | -1.4 | -1.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 96-86 | 52.7 | -0.9 | -0.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 133-170 | 43.9 | -2.1 | -12.1 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 106-69 | 60.6 | -0.2 | -2.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 68-84 | 44.7 | -3.8 | -12.0 |  |
| money_delta+money_moving | close | 3k+ bets | 38-57 | 40.0 | 0.4 | -10.7 |  |
| money_level+pin_move | close | 3k+ bets | 79-53 | 59.8 | 1.3 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 62-71 | 46.6 | -2.2 | -5.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.0 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 28-31 | 47.5 | -0.8 | -16.1 |  |
| follow_move+money_moving | close | 3k+ bets | 70-83 | 45.8 | -4.3 | -12.1 |  |
| money_moving+pin_move | close | 3k+ bets | 62-70 | 47.0 | -2.4 | -7.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-29 | 44.2 | 1.2 | -5.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-24 | 41.5 | -5.4 | -16.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.7 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-57 | 39.4 | -0.2 | -11.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.2 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.4 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-38 | 41.5 | 4.6 | -9.6 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -27.9 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 25-31 | 44.6 | -1.3 | -18.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.0 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 23-24 | 48.9 | -5.0 | -8.3 |  |
| money_moving+pin_value | close | 3k+ bets | 23-36 | 39.0 | -7.5 | -26.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -5.1 | -17.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-16 | 42.9 | 5.0 | -3.5 |  |
| money_delta+pin_value | close | 3k+ bets | 6-19 | 24.0 | -18.8 | -55.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-29 | 35.6 | -5.3 | -16.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.7 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 32.0 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.2 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.1 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.2 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.7 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-15 | 21.1 | -18.1 | -60.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.3 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.6 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.0 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 17-12 | 58.6 | 0.6 | -0.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 26-11 | 70.3 | 15.4 | 22.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.3 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 87-70 | 55.4 | 1.3 | -2.8 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 80-75 | 51.6 | -2.6 | -4.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 78-75 | 51.0 | -2.6 | -4.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 104-147 | 41.4 | -4.2 | -16.3 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 91-55 | 62.3 | 1.2 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 57-70 | 44.9 | -4.1 | -11.9 |  |
| money_delta+money_moving | close | pin $2k+ | 31-50 | 38.3 | 0.2 | -11.8 |  |
| money_level+pin_move | close | pin $2k+ | 80-54 | 59.7 | 1.2 | 0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 64-72 | 47.1 | -1.6 | -4.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 5.9 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 23-25 | 47.9 | -0.0 | -16.0 |  |
| follow_move+money_moving | close | pin $2k+ | 59-69 | 46.1 | -3.9 | -10.9 |  |
| money_moving+pin_move | close | pin $2k+ | 64-71 | 47.4 | -1.8 | -6.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-26 | 46.9 | 9.8 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.4 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.3 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.8 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 21-25 | 45.7 | -1.1 | -18.1 |  |
| money_level+pin_value | close | pin $2k+ | 23-25 | 47.9 | -6.1 | -10.2 |  |
| money_moving+pin_value | close | pin $2k+ | 23-37 | 38.3 | -8.4 | -27.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 25-37 | 40.3 | -6.0 | -18.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-16 | 46.7 | 9.2 | 4.4 |  |
| money_delta+money_level | close | pin $2k+ | 13-19 | 40.6 | -5.6 | -18.2 |  |
| money_delta+pin_value | close | pin $2k+ | 6-19 | 24.0 | -18.8 | -55.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-50 | 37.5 | -0.5 | -13.1 |  |
| follow_move+money_delta | close | pin $2k+ | 20-25 | 44.4 | 2.7 | -2.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.2 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-29 | 38.3 | -2.3 | -10.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.6 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.3 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.5 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.1 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.3 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.3 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.2 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-14 | 17.6 | -20.3 | -66.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -17.9 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.3 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.5 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.6 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.6 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.0 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.2 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.9 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.2 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.8 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.2 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.2 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.7 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.0 | -3.2 | 1.18 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.8 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.2 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.8 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.0 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-38 | 41.5 | 4.6 | -9.6 |  |
| rlm_quiet | close | pin $2k+ | 23-26 | 46.9 | 9.8 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 114-100 | 53.3 | 0.9 | -2.3 |  |
| pin_move | close | pin $2k+ | 117-101 | 53.7 | 1.5 | -1.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.9 | -14.6 |  |
| money_delta | close | 3k+ bets | 46-75 | 38.0 | -2.6 | -17.3 |  |
| money_delta | close | pin $2k+ | 38-68 | 35.8 | -3.6 | -20.0 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 25.2 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.1 | 60.8 |  |
| follow_move | close | 3k+ bets | 151-133 | 53.2 | -0.7 | -7.2 |  |
| follow_move | close | pin $2k+ | 127-103 | 55.2 | 0.8 | -4.0 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 75.2 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.5 | 16.3 |  |
| money_level | close | 3k+ bets | 190-125 | 60.3 | 1.2 | 3.2 |  |
| money_level | close | pin $2k+ | 157-102 | 60.6 | 1.4 | 3.4 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 136-177 | 43.5 | -2.0 | -11.8 |  |
| sharp_gap | close | pin $2k+ | 106-152 | 41.1 | -4.2 | -15.8 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 140-174 | 44.6 | -2.3 | -12.2 |  |
| money_moving | close | pin $2k+ | 109-149 | 42.2 | -4.0 | -15.8 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 52-63 | 45.2 | -1.4 | -5.6 |  |
| pin_value | close | pin $2k+ | 53-66 | 44.5 | -2.2 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 57-54 | 51.4 | 0.3 | -4.9 |  |
| consensus_gap | close | pin $2k+ | 49-44 | 52.7 | 1.4 | -0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.0 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.0 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.8 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.4 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.8 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.0 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.2 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.0 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.6 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -60.0 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 21-18 | 53.8 | -2.5 | -13.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 26-11 | 70.3 | 15.4 | 22.2 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.3 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 84-69 | 54.9 | 0.5 | -4.4 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 100-88 | 53.2 | -1.4 | -1.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 96-86 | 52.7 | -0.9 | -0.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 133-170 | 43.9 | -2.1 | -12.1 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 106-69 | 60.6 | -0.2 | -2.0 |  |
| follow_move+sharp_gap | close | 3k+ bets | 68-84 | 44.7 | -3.8 | -12.0 |  |
| money_delta+money_moving | close | 3k+ bets | 38-57 | 40.0 | 0.4 | -10.7 |  |
| money_level+pin_move | close | 3k+ bets | 79-53 | 59.8 | 1.3 | 0.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 62-71 | 46.6 | -2.2 | -5.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.0 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 28-31 | 47.5 | -0.8 | -16.1 |  |
| follow_move+money_moving | close | 3k+ bets | 70-83 | 45.8 | -4.3 | -12.1 |  |
| money_moving+pin_move | close | 3k+ bets | 62-70 | 47.0 | -2.4 | -7.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-29 | 44.2 | 1.2 | -5.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| money_delta+money_level | close | 3k+ bets | 17-24 | 41.5 | -5.4 | -16.4 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.7 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 37-57 | 39.4 | -0.2 | -11.8 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.2 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-42 | 28.8 | -10.4 | -34.1 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-44 | 29.0 | -9.5 | -33.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-38 | 41.5 | 4.6 | -9.6 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 5.0 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.7 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-9 | 10.0 | -27.9 | -78.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 25-31 | 44.6 | -1.3 | -18.3 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.0 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.5 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 23-24 | 48.9 | -5.0 | -8.3 |  |
| money_moving+pin_value | close | 3k+ bets | 23-36 | 39.0 | -7.5 | -26.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -5.1 | -17.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-16 | 42.9 | 5.0 | -3.5 |  |
| money_delta+pin_value | close | 3k+ bets | 6-19 | 24.0 | -18.8 | -55.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| money_delta+pin_move | close | 3k+ bets | 16-29 | 35.6 | -5.3 | -16.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -4.7 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 32.0 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-36 | 21.7 | -14.2 | -42.9 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-32 | 25.6 | -11.1 | -26.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-26 | 18.8 | -20.2 | -51.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.7 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -18.1 | -50.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-37 | 22.9 | -12.5 | -34.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-15 | 21.1 | -18.1 | -60.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.3 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -2.6 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.0 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 17-12 | 58.6 | 0.6 | -0.7 |  |
| consensus_gap+pin_move | close | pin $2k+ | 26-11 | 70.3 | 15.4 | 22.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.3 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 87-70 | 55.4 | 1.3 | -2.8 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.6 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 80-75 | 51.6 | -2.6 | -4.0 |  |
| money_level+sharp_gap | close | pin $2k+ | 78-75 | 51.0 | -2.6 | -4.1 |  |
| money_moving+sharp_gap | close | pin $2k+ | 104-147 | 41.4 | -4.2 | -16.3 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.5 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 91-55 | 62.3 | 1.2 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 57-70 | 44.9 | -4.1 | -11.9 |  |
| money_delta+money_moving | close | pin $2k+ | 31-50 | 38.3 | 0.2 | -11.8 |  |
| money_level+pin_move | close | pin $2k+ | 80-54 | 59.7 | 1.2 | 0.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 64-72 | 47.1 | -1.6 | -4.0 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 5.9 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 23-25 | 47.9 | -0.0 | -16.0 |  |
| follow_move+money_moving | close | pin $2k+ | 59-69 | 46.1 | -3.9 | -10.9 |  |
| money_moving+pin_move | close | pin $2k+ | 64-71 | 47.4 | -1.8 | -6.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-26 | 46.9 | 9.8 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 7.0 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.4 | -49.1 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.3 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.8 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-37 | 19.6 | -17.6 | -50.2 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 21-25 | 45.7 | -1.1 | -18.1 |  |
| money_level+pin_value | close | pin $2k+ | 23-25 | 47.9 | -6.1 | -10.2 |  |
| money_moving+pin_value | close | pin $2k+ | 23-37 | 38.3 | -8.4 | -27.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 25-37 | 40.3 | -6.0 | -18.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-16 | 46.7 | 9.2 | 4.4 |  |
| money_delta+money_level | close | pin $2k+ | 13-19 | 40.6 | -5.6 | -18.2 |  |
| money_delta+pin_value | close | pin $2k+ | 6-19 | 24.0 | -18.8 | -55.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 30-50 | 37.5 | -0.5 | -13.1 |  |
| follow_move+money_delta | close | pin $2k+ | 20-25 | 44.4 | 2.7 | -2.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-25 | 21.9 | -15.2 | -44.4 |  |
| money_delta+pin_move | close | pin $2k+ | 18-29 | 38.3 | -2.3 | -10.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.6 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 35.2 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.3 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-37 | 22.9 | -12.5 | -40.3 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-32 | 27.3 | -9.1 | -22.9 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-26 | 21.2 | -17.3 | -46.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.3 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -15.2 | -44.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -11.0 | -32.1 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-14 | 17.6 | -20.3 | -66.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-4 | 20.0 | -17.9 | -57.2 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.3 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.5 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-7 | 30.0 | -5.7 | -40.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -2.6 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.6 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.0 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.2 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -24.8 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.8 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.6 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.9 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.5 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.2 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | 0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.8 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.0 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.7 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.1 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 25.2 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -24.8 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.0 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.0 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 5.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.3 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 12.2 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.7 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.6 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | 0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.0 | -3.2 | 1.18 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.8 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.8 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.2 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.0 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 24.8 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.0 | -100.0 | 1.0 |
