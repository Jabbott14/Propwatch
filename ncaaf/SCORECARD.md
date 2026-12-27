# NCAAF scorecard

Generated 2026-12-27 19:52 UTC. 104 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 104 on or after it (forward).**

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
sample ran **53.8% favourites** (n=104) and **59.6% overs** (n=104) and **74.8% moneyline favourites** (n=103).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=104 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.3 | 11.7 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 93-83 | 52.8 | 52.2 | 0.6 | -2.53 | -1.4 | 0.15 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.6 | -10.6 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.7 | 4.2 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.5 | 0.2 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.5 | 8.2 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.3 | 11.7 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.9 | 8.1 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.2 | -6.9 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.2 | 24.8 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 45-32 | 58.4 | 55.5 | 3.0 | +4.51 | 5.9 | 0.12 | 50.6 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.5 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.1 | -16.0 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.5 | 3.0 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.7 | -41.7 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.9 | -1.4 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.1 | 8.1 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.3 | -24.9 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.4 | 3.5 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.2 | 12.3 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.8 | -11.2 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.2 | 24.8 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.3 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 37.1 | 6.9 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 107-93 | 53.5 | 51.6 | 1.9 | -0.5 | -0.2 |  |  | no edge shown yet |
| money_delta | both | 47-73 | 39.2 | 40.6 | -1.5 | -17.63 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 12-37 | 24.5 | 35.2 | -10.7 | -15.06 | -30.7 |  |  | DROP: below break-even |
| follow_move | both | 149-126 | 54.2 | 53.5 | 0.7 | -12.37 | -4.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | DROP: below break-even |
| money_level | both | 184-122 | 60.1 | 58.9 | 1.3 | +9.93 | 3.2 |  |  | no edge shown yet |
| sharp_gap | both | 133-171 | 43.8 | 45.3 | -1.6 | -32.57 | -10.7 |  |  | no edge shown yet |
| money_moving | both | 137-168 | 44.9 | 46.7 | -1.8 | -33.97 | -11.1 |  |  | no edge shown yet |
| pin_value | both | 49-60 | 45.0 | 46.9 | -2.0 | -6.14 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 53-52 | 50.5 | 50.8 | -0.3 | -6.51 | -6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-17 | 51.4 | 56.4 | -4.9 | -6.34 | -18.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 23-10 | 69.7 | 54.7 | 14.9 | +7.07 | 21.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-22 | 48.8 | 46.4 | 2.5 | +3.79 | 8.8 |  |  | no edge shown yet |
| follow_move+pin_move | both | 78-62 | 55.7 | 53.5 | 2.3 | -1.33 | -1.0 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-21 | 43.2 | 50.1 | -6.9 | -6.8 | -18.4 |  |  | no edge shown yet |
| money_level+money_moving | both | 96-84 | 53.3 | 54.3 | -1.0 | -2.14 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 92-82 | 52.9 | 53.3 | -0.5 | -0.34 | -0.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 130-164 | 44.2 | 45.8 | -1.6 | -32.38 | -11.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 29-28 | 50.9 | 49.5 | 1.3 | +1.25 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | both | 102-65 | 61.1 | 60.4 | 0.7 | -0.9 | -0.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 67-79 | 45.9 | 48.0 | -2.1 | -13.04 | -8.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 39-56 | 41.1 | 39.6 | 1.5 | -7.8 | -8.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 71-49 | 59.2 | 57.8 | 1.3 | +0.67 | 0.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 59-66 | 47.2 | 48.1 | -0.9 | -3.47 | -2.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 35-19 | 64.8 | 62.1 | 2.7 | +2.68 | 5.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 24-30 | 44.4 | 47.5 | -3.1 | -11.52 | -21.3 |  |  | no edge shown yet |
| follow_move+money_moving | both | 69-78 | 46.9 | 49.6 | -2.6 | -13.41 | -9.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 59-65 | 47.6 | 48.7 | -1.1 | -6.72 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.9 | 4.2 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-23 | 42.5 | 47.1 | -4.6 | -5.72 | -14.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.1 | -0.4 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-56 | 40.4 | 39.6 | 0.9 | -8.69 | -9.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.8 | -27.4 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-41 | 30.5 | 39.2 | -8.7 | -17.75 | -30.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.1 | 6.9 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.8 | 6.9 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.9 | 7.2 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 37.9 | -26.8 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 21-30 | 41.2 | 44.9 | -3.8 | -12.26 | -24.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.3 | -8.3 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.6 | 7.1 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-35 | 37.5 | 46.4 | -8.9 | -16.26 | -29.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-35 | 39.7 | 45.9 | -6.2 | -11.13 | -19.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.7 | 10.6 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-24 | 22.6 | 37.2 | -14.6 | -13.21 | -42.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.8 | -1.7 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.0 | -2.9 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.2 | 33.8 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-36 | 23.4 | 35.6 | -12.2 | -18.36 | -39.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-31 | 27.9 | 36.6 | -8.7 | -9.07 | -21.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-25 | 21.9 | 38.7 | -16.8 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.0 | 10.0 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-24 | 22.6 | 37.2 | -14.6 | -13.21 | -42.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-37 | 24.5 | 35.2 | -10.7 | -15.06 | -30.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.0 | -16.8 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.5 | -42.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.4 | -2.1 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-10 | 37.5 | 38.0 | -0.5 | -1.04 | -6.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-6 | 25.0 | 41.6 | -16.6 | -3.98 | -49.8 |  |  | keep collecting (8/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.2 | 8.1 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 36-22 | 62.1 | 54.3 | 7.8 | +6.29 | 10.9 |  |  | no edge shown yet |
| pin_move | spread | 39-33 | 54.2 | 51.3 | 2.9 | +1.91 | 2.7 |  |  | no edge shown yet |
| pin_move | total | 32-38 | 45.7 | 49.7 | -4.0 | -8.7 | -12.4 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.8 | 0.4 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-20 | 51.2 | 48.4 | 2.8 | -1.13 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-25 | 37.5 | 45.2 | -7.7 | -11.31 | -28.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | keep collecting (15/30) |
| follow_move | moneyline | 62-38 | 62.0 | 59.4 | 2.6 | -3.47 | -3.5 |  |  | no edge shown yet |
| follow_move | spread | 47-37 | 56.0 | 51.3 | 4.7 | +5.49 | 6.5 |  |  | no edge shown yet |
| follow_move | total | 40-51 | 44.0 | 49.0 | -5.1 | -14.39 | -15.8 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | keep collecting (19/30) |
| money_level | moneyline | 74-28 | 72.5 | 68.9 | 3.6 | +3.82 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 55-45 | 55.0 | 51.1 | 3.9 | +4.98 | 5.0 |  |  | no edge shown yet |
| money_level | total | 55-49 | 52.9 | 56.5 | -3.6 | +1.13 | 1.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 31-67 | 31.6 | 32.3 | -0.7 | -20.93 | -21.4 |  |  | no edge shown yet |
| sharp_gap | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | no edge shown yet |
| sharp_gap | total | 48-55 | 46.6 | 53.1 | -6.5 | -11.44 | -11.1 |  |  | no edge shown yet |
| money_moving | moneyline | 35-64 | 35.4 | 36.7 | -1.4 | -22.39 | -22.6 |  |  | no edge shown yet |
| money_moving | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | no edge shown yet |
| money_moving | total | 48-55 | 46.6 | 53.1 | -6.5 | -11.38 | -11.0 |  |  | no edge shown yet |
| pin_value | moneyline | 3-11 | 21.4 | 32.3 | -10.9 | +2.54 | 18.1 |  |  | keep collecting (14/30) |
| pin_value | spread | 26-24 | 52.0 | 50.0 | 2.0 | -1.61 | -3.2 |  |  | no edge shown yet |
| pin_value | total | 20-25 | 44.4 | 48.1 | -3.6 | -7.08 | -15.7 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-30 | 46.4 | 50.9 | -4.5 | -8.16 | -14.6 |  |  | no edge shown yet |
| consensus_gap | spread | 21-13 | 61.8 | 49.5 | 12.2 | +5.2 | 15.3 |  |  | no edge shown yet |
| consensus_gap | total | 6-9 | 40.0 | 53.2 | -13.2 | -3.55 | -23.7 |  |  | keep collecting (15/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.9 | 0.1 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.4 | -0.6 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-19 | 36.7 | 43.4 | -6.7 | -11.92 | -39.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.2 | 6.3 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 50-16 | 75.8 | 71.0 | 4.8 | +0.93 | 1.4 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-21 | 46.2 | 44.3 | 1.9 | -2.62 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 30-16 | 65.2 | 59.7 | 5.5 | +1.2 | 2.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 19-13 | 59.4 | 57.7 | 1.6 | -1.0 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 26-8 | 76.5 | 68.9 | 7.5 | +0.97 | 2.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 13-15 | 46.4 | 39.4 | 7.0 | +1.77 | 6.3 |  |  | keep collecting (28/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.2 | 8.1 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 15-21 | 41.7 | 37.6 | 4.0 | -2.08 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.2 | 16.9 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.2 | 14.8 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.2 | -5.2 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-19 | 29.6 | 38.1 | -8.5 | -12.66 | -46.9 |  |  | keep collecting (27/30) |
| money_level+sharp_gap | moneyline | 14-10 | 58.3 | 52.1 | 6.3 | +0.96 | 4.0 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 29-61 | 32.2 | 32.9 | -0.7 | -20.91 | -23.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.3 | 10.5 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.4 | -0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.2 | 37.3 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.1 | 17.1 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.2 | -3.2 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.2 | 15.9 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.2 | 6.8 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.6 | 5.7 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.2 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.8 | 6.9 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 12-15 | 44.4 | 36.2 | 8.2 | +5.18 | 19.2 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.2 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.2 | -30.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.7 | -8.5 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.3 | 10.5 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.2 | -25.2 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.7 | -11.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.3 | -18.0 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.1 | -35.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.3 | -24.9 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.8 | -74.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.2 | 74.8 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.2 | 74.8 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 5-5 | 50.0 | 51.5 | -1.5 | -0.67 | -6.7 |  |  | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 10-3 | 76.9 | 51.5 | 25.4 | +5.62 | 43.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.5 | 15.7 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 29-19 | 60.4 | 51.6 | 8.8 | +7.14 | 14.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.4 | 1.2 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 41-34 | 54.7 | 50.6 | 4.1 | +3.09 | 4.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 41-34 | 54.7 | 50.6 | 4.1 | +3.09 | 4.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.9 | 3.7 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.8 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 31-21 | 59.6 | 51.8 | 7.8 | +7.01 | 13.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 30-24 | 55.6 | 51.1 | 4.4 | +2.98 | 5.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 30-24 | 55.6 | 51.1 | 4.4 | +2.98 | 5.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-9 | 47.1 | 49.3 | -2.3 | -1.67 | -9.8 |  |  | keep collecting (17/30) |
| money_delta+money_moving | spread | 16-14 | 53.3 | 48.5 | 4.9 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.0 | 1.0 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-14 | 53.3 | 48.5 | 4.9 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 51.0 | -13.5 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 11-5 | 68.8 | 51.0 | 17.8 | +4.48 | 28.0 |  |  | keep collecting (16/30) |
| consensus_gap+money_moving | spread | 9-6 | 60.0 | 49.7 | 10.3 | +1.73 | 11.5 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 9-6 | 60.0 | 49.7 | 10.3 | +1.73 | 11.5 |  |  | keep collecting (15/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.2 | -21.2 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.0 | 1.0 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.4 | 3.1 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 25-20 | 55.6 | 52.1 | 3.4 | +2.41 | 5.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 27-21 | 56.2 | 51.1 | 5.1 | +3.11 | 6.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 27-21 | 56.2 | 51.1 | 5.1 | +3.11 | 6.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.2 | 53.8 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.2 | 53.8 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.5 | -8.5 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.2 | 28.8 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.7 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.7 | -15.4 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.7 | 32.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.2 | 3.8 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.7 | -15.4 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-28 | 42.9 | 55.3 | -12.4 | -8.84 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-27 | 41.3 | 49.2 | -7.9 | -9.67 | -21.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-34 | 39.3 | 51.7 | -12.4 | -13.94 | -24.9 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.3 | -4.4 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 20-21 | 48.8 | 54.9 | -6.1 | -2.72 | -6.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-38 | 49.3 | 56.5 | -7.2 | -4.4 | -5.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-30 | 40.0 | 51.5 | -11.5 | -11.77 | -23.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-37 | 49.3 | 56.7 | -7.4 | -4.23 | -5.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 47-54 | 46.5 | 53.1 | -6.6 | -11.27 | -11.2 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.8 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.2 | -9.2 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.9 | -31.9 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 4-7 | 36.4 | 52.6 | -16.3 | -3.31 | -30.1 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 21-33 | 38.9 | 51.8 | -12.9 | -13.77 | -25.5 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-10 | 33.3 | 46.8 | -13.5 | -5.63 | -37.5 |  |  | keep collecting (15/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.1 | -11.3 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-17 | 32.0 | 49.6 | -17.6 | -9.74 | -39.0 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | total | 9-17 | 34.6 | 49.3 | -14.6 | -8.91 | -34.3 |  |  | keep collecting (26/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.5 | -6.8 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.9 | -26.5 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-29 | 39.6 | 51.6 | -12.0 | -11.6 | -24.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-10 | 0.0 | 46.2 | -46.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| follow_move+rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.8 | -42.8 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.8 | -46.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-12 | 0.0 | 45.2 | -45.2 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | total | 0-10 | 0.0 | 46.2 | -46.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-14 | 46.2 | 47.0 | -0.9 | -3.18 | -12.2 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | total | 1-7 | 12.5 | 40.4 | -27.9 | -6.14 | -76.7 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.0 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-4 | 0.0 | 40.4 | -40.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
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
| rlm_quiet | both | 2-3 | 40.0 | 28.3 | 11.7 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 93-83 | 52.8 | 52.2 | 0.6 | -2.53 | -1.4 | 0.15 | 46.0 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.6 | -10.6 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 38.7 | 4.2 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 38-47 | 44.7 | 44.5 | 0.2 | -0.0 | -0.0 | 1.03 | 51.8 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.5 | -10.7 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 33.5 | 8.2 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.3 | 11.7 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 41.9 | 8.1 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 65.2 | -6.9 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 25.2 | 24.8 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 45-32 | 58.4 | 55.5 | 3.0 | +4.51 | 5.9 | 0.12 | 50.6 | no edge shown yet |
| follow_move | spread | 26-23 | 53.1 | 50.5 | 2.5 | +0.84 | 1.7 | 0.02 | 42.9 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 63.1 | -16.0 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 34.5 | 3.0 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.9 | 8.1 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 41.7 | -41.7 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.6 | -59.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 15-25 | 37.5 | 38.9 | -1.4 | +1.56 | 3.9 | 1.78 | 55.0 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.1 | 8.1 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.3 | -24.9 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.4 | 3.5 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 25.2 | 8.1 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 25.2 | -0.2 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.0 | -15.0 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 25.2 | 12.3 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.8 | -11.2 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.5 | -17.9 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 25.2 | 24.8 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.2 | -25.2 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 74.8 | -74.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 25.2 | -25.2 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 51.3 | 32.1 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 29-37 | 43.9 | 37.1 | 6.9 | -2.9 | -4.4 |  |  | no edge shown yet |
| pin_move | both | 107-93 | 53.5 | 51.6 | 1.9 | -0.5 | -0.2 |  |  | no edge shown yet |
| money_delta | both | 47-73 | 39.2 | 40.6 | -1.5 | -17.63 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 12-37 | 24.5 | 35.2 | -10.7 | -15.06 | -30.7 |  |  | DROP: below break-even |
| follow_move | both | 149-126 | 54.2 | 53.5 | 0.7 | -12.37 | -4.5 |  |  | no edge shown yet |
| rlm_ratio | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | DROP: below break-even |
| money_level | both | 184-122 | 60.1 | 58.9 | 1.3 | +9.93 | 3.2 |  |  | no edge shown yet |
| sharp_gap | both | 133-171 | 43.8 | 45.3 | -1.6 | -32.57 | -10.7 |  |  | no edge shown yet |
| money_moving | both | 137-168 | 44.9 | 46.7 | -1.8 | -33.97 | -11.1 |  |  | no edge shown yet |
| pin_value | both | 49-60 | 45.0 | 46.9 | -2.0 | -6.14 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 53-52 | 50.5 | 50.8 | -0.3 | -6.51 | -6.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-17 | 51.4 | 56.4 | -4.9 | -6.34 | -18.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 23-10 | 69.7 | 54.7 | 14.9 | +7.07 | 21.4 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 21-22 | 48.8 | 46.4 | 2.5 | +3.79 | 8.8 |  |  | no edge shown yet |
| follow_move+pin_move | both | 78-62 | 55.7 | 53.5 | 2.3 | -1.33 | -1.0 |  |  | no edge shown yet |
| follow_move+pin_value | both | 16-21 | 43.2 | 50.1 | -6.9 | -6.8 | -18.4 |  |  | no edge shown yet |
| money_level+money_moving | both | 96-84 | 53.3 | 54.3 | -1.0 | -2.14 | -1.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 92-82 | 52.9 | 53.3 | -0.5 | -0.34 | -0.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 130-164 | 44.2 | 45.8 | -1.6 | -32.38 | -11.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 29-28 | 50.9 | 49.5 | 1.3 | +1.25 | 2.2 |  |  | no edge shown yet |
| follow_move+money_level | both | 102-65 | 61.1 | 60.4 | 0.7 | -0.9 | -0.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 67-79 | 45.9 | 48.0 | -2.1 | -13.04 | -8.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 39-56 | 41.1 | 39.6 | 1.5 | -7.8 | -8.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 71-49 | 59.2 | 57.8 | 1.3 | +0.67 | 0.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 59-66 | 47.2 | 48.1 | -0.9 | -3.47 | -2.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 35-19 | 64.8 | 62.1 | 2.7 | +2.68 | 5.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 24-30 | 44.4 | 47.5 | -3.1 | -11.52 | -21.3 |  |  | no edge shown yet |
| follow_move+money_moving | both | 69-78 | 46.9 | 49.6 | -2.6 | -13.41 | -9.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 59-65 | 47.6 | 48.7 | -1.1 | -6.72 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-28 | 47.2 | 42.9 | 4.2 | +0.27 | 0.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 17-23 | 42.5 | 47.1 | -4.6 | -5.72 | -14.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-19 | 38.7 | 39.1 | -0.4 | -2.55 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-56 | 40.4 | 39.6 | 0.9 | -8.69 | -9.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.8 | -27.4 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 18-41 | 30.5 | 39.2 | -8.7 | -17.75 | -30.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-43 | 30.6 | 38.5 | -7.9 | -18.07 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 29-37 | 43.9 | 37.1 | 6.9 | -2.9 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 12-19 | 38.7 | 31.8 | 6.9 | -0.3 | -1.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 16-23 | 41.0 | 33.9 | 7.2 | -0.67 | -1.7 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 1-8 | 11.1 | 37.9 | -26.8 | -6.86 | -76.2 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 21-30 | 41.2 | 44.9 | -3.8 | -12.26 | -24.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 2-6 | 25.0 | 33.3 | -8.3 | -3.97 | -49.6 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 15-21 | 41.7 | 34.6 | 7.1 | -0.35 | -1.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 21-24 | 46.7 | 53.7 | -7.0 | -5.61 | -12.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 21-35 | 37.5 | 46.4 | -8.9 | -16.26 | -29.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 23-35 | 39.7 | 45.9 | -6.2 | -11.13 | -19.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 14-15 | 48.3 | 37.7 | 10.6 | +2.32 | 8.0 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 6-17 | 26.1 | 42.9 | -16.8 | -11.79 | -51.2 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | both | 7-24 | 22.6 | 37.2 | -14.6 | -13.21 | -42.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 18-28 | 39.1 | 40.8 | -1.7 | -4.02 | -8.7 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-19 | 32.1 | 35.0 | -2.9 | -3.37 | -12.0 |  |  | keep collecting (28/30) |
| money_delta+rlm_quiet | both | 14-6 | 70.0 | 36.2 | 33.8 | +12.17 | 60.8 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | both | 11-36 | 23.4 | 35.6 | -12.2 | -18.36 | -39.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 12-31 | 27.9 | 36.6 | -8.7 | -9.07 | -21.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 7-25 | 21.9 | 38.7 | -16.8 | -14.21 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 6-9 | 40.0 | 30.0 | 10.0 | +0.92 | 6.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | both | 7-24 | 22.6 | 37.2 | -14.6 | -13.21 | -42.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-37 | 24.5 | 35.2 | -10.7 | -15.06 | -30.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-14 | 22.2 | 39.0 | -16.8 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.5 | -42.5 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 3-6 | 33.3 | 35.4 | -2.1 | -3.08 | -34.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | both | 6-10 | 37.5 | 38.0 | -0.5 | -1.04 | -6.5 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 41.8 | 15.3 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-6 | 25.0 | 41.6 | -16.6 | -3.98 | -49.8 |  |  | keep collecting (8/30) |
| rlm_quiet | moneyline | 8-16 | 33.3 | 25.2 | 8.1 | -0.93 | -3.9 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 36-22 | 62.1 | 54.3 | 7.8 | +6.29 | 10.9 |  |  | no edge shown yet |
| pin_move | spread | 39-33 | 54.2 | 51.3 | 2.9 | +1.91 | 2.7 |  |  | no edge shown yet |
| pin_move | total | 32-38 | 45.7 | 49.7 | -4.0 | -8.7 | -12.4 |  |  | no edge shown yet |
| money_delta | moneyline | 11-28 | 28.2 | 27.8 | 0.4 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta | spread | 21-20 | 51.2 | 48.4 | 2.8 | -1.13 | -2.8 |  |  | no edge shown yet |
| money_delta | total | 15-25 | 37.5 | 45.2 | -7.7 | -11.31 | -28.3 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | keep collecting (27/30) |
| pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | keep collecting (15/30) |
| follow_move | moneyline | 62-38 | 62.0 | 59.4 | 2.6 | -3.47 | -3.5 |  |  | no edge shown yet |
| follow_move | spread | 47-37 | 56.0 | 51.3 | 4.7 | +5.49 | 6.5 |  |  | no edge shown yet |
| follow_move | total | 40-51 | 44.0 | 49.0 | -5.1 | -14.39 | -15.8 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | keep collecting (19/30) |
| money_level | moneyline | 74-28 | 72.5 | 68.9 | 3.6 | +3.82 | 3.7 |  |  | no edge shown yet |
| money_level | spread | 55-45 | 55.0 | 51.1 | 3.9 | +4.98 | 5.0 |  |  | no edge shown yet |
| money_level | total | 55-49 | 52.9 | 56.5 | -3.6 | +1.13 | 1.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 31-67 | 31.6 | 32.3 | -0.7 | -20.93 | -21.4 |  |  | no edge shown yet |
| sharp_gap | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | no edge shown yet |
| sharp_gap | total | 48-55 | 46.6 | 53.1 | -6.5 | -11.44 | -11.1 |  |  | no edge shown yet |
| money_moving | moneyline | 35-64 | 35.4 | 36.7 | -1.4 | -22.39 | -22.6 |  |  | no edge shown yet |
| money_moving | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | no edge shown yet |
| money_moving | total | 48-55 | 46.6 | 53.1 | -6.5 | -11.38 | -11.0 |  |  | no edge shown yet |
| pin_value | moneyline | 3-11 | 21.4 | 32.3 | -10.9 | +2.54 | 18.1 |  |  | keep collecting (14/30) |
| pin_value | spread | 26-24 | 52.0 | 50.0 | 2.0 | -1.61 | -3.2 |  |  | no edge shown yet |
| pin_value | total | 20-25 | 44.4 | 48.1 | -3.6 | -7.08 | -15.7 |  |  | no edge shown yet |
| consensus_gap | moneyline | 26-30 | 46.4 | 50.9 | -4.5 | -8.16 | -14.6 |  |  | no edge shown yet |
| consensus_gap | spread | 21-13 | 61.8 | 49.5 | 12.2 | +5.2 | 15.3 |  |  | no edge shown yet |
| consensus_gap | total | 6-9 | 40.0 | 53.2 | -13.2 | -3.55 | -23.7 |  |  | keep collecting (15/30) |
| consensus_gap+follow_move | moneyline | 12-8 | 60.0 | 59.9 | 0.1 | -2.56 | -12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 21-10 | 67.7 | 68.4 | -0.6 | -0.58 | -1.9 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 11-19 | 36.7 | 43.4 | -6.7 | -11.92 | -39.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 10-6 | 62.5 | 56.2 | 6.3 | -0.35 | -2.2 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 50-16 | 75.8 | 71.0 | 4.8 | +0.93 | 1.4 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-21 | 46.2 | 44.3 | 1.9 | -2.62 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 30-16 | 65.2 | 59.7 | 5.5 | +1.2 | 2.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 19-13 | 59.4 | 57.7 | 1.6 | -1.0 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 26-8 | 76.5 | 68.9 | 7.5 | +0.97 | 2.9 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 13-15 | 46.4 | 39.4 | 7.0 | +1.77 | 6.3 |  |  | keep collecting (28/30) |
| follow_move+rlm_quiet | moneyline | 8-16 | 33.3 | 25.2 | 8.1 | -0.93 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 15-21 | 41.7 | 37.6 | 4.0 | -2.08 | -5.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 8-11 | 42.1 | 25.2 | 16.9 | +4.07 | 21.4 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 8-12 | 40.0 | 25.2 | 14.8 | +3.07 | 15.3 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 10-18 | 35.7 | 28.8 | 6.9 | -1.16 | -4.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-4 | 20.0 | 25.2 | -5.2 | -2.86 | -57.2 |  |  | keep collecting (5/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -3.86 | -64.3 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 8-19 | 29.6 | 38.1 | -8.5 | -12.66 | -46.9 |  |  | keep collecting (27/30) |
| money_level+sharp_gap | moneyline | 14-10 | 58.3 | 52.1 | 6.3 | +0.96 | 4.0 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 29-61 | 32.2 | 32.9 | -0.7 | -20.91 | -23.2 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.3 | 10.5 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| money_delta+money_moving | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 31.4 | -0.2 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 25.2 | 37.3 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.1 | 17.1 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-26 | 29.7 | 26.6 | 3.1 | -3.18 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 6-19 | 24.0 | 27.2 | -3.2 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 7-10 | 41.2 | 25.2 | 15.9 | +3.39 | 19.9 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 9-16 | 36.0 | 29.2 | 6.8 | -0.84 | -3.3 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | moneyline | 7-14 | 33.3 | 27.6 | 5.7 | +3.54 | 16.9 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 5-6 | 45.5 | 25.2 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 5-9 | 35.7 | 28.8 | 6.9 | +0.04 | 0.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 12-15 | 44.4 | 36.2 | 8.2 | +5.18 | 19.2 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_quiet | moneyline | 5-6 | 45.5 | 25.2 | 20.2 | +3.04 | 27.6 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 28.3 | 2.9 | -1.96 | -12.3 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 7-20 | 25.9 | 27.1 | -1.2 | -2.46 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-10 | 0.0 | 30.2 | -30.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 30.7 | -8.5 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.3 | 10.5 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 25.2 | -25.2 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 29.7 | -11.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 1-6 | 14.3 | 32.3 | -18.0 | -4.86 | -69.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.1 | -35.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.3 | -24.9 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 74.8 | -74.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 33.5 | -16.8 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 25.2 | 24.8 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 25.2 | 74.8 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 25.2 | 74.8 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 5-5 | 50.0 | 51.5 | -1.5 | -0.67 | -6.7 |  |  | keep collecting (10/30) |
| consensus_gap+pin_move | spread | 10-3 | 76.9 | 51.5 | 25.4 | +5.62 | 43.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | spread | 15-8 | 65.2 | 49.5 | 15.7 | +4.86 | 21.1 |  |  | keep collecting (23/30) |
| follow_move+pin_move | spread | 29-19 | 60.4 | 51.6 | 8.8 | +7.14 | 14.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-9 | 52.6 | 51.4 | 1.2 | -0.31 | -1.7 |  |  | keep collecting (19/30) |
| money_level+money_moving | spread | 41-34 | 54.7 | 50.6 | 4.1 | +3.09 | 4.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 41-34 | 54.7 | 50.6 | 4.1 | +3.09 | 4.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 54-49 | 52.4 | 49.9 | 2.5 | -0.2 | -0.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 15-12 | 55.6 | 51.9 | 3.7 | +0.99 | 3.7 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.4 | 13.8 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 31-21 | 59.6 | 51.8 | 7.8 | +7.01 | 13.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 30-24 | 55.6 | 51.1 | 4.4 | +2.98 | 5.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 30-24 | 55.6 | 51.1 | 4.4 | +2.98 | 5.5 |  |  | no edge shown yet |
| money_delta+money_level | spread | 8-9 | 47.1 | 49.3 | -2.3 | -1.67 | -9.8 |  |  | keep collecting (17/30) |
| money_delta+money_moving | spread | 16-14 | 53.3 | 48.5 | 4.9 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.0 | 1.0 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 16-14 | 53.3 | 48.5 | 4.9 | +0.48 | 1.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 51.0 | -13.5 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.2 | -9.2 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 11-5 | 68.8 | 51.0 | 17.8 | +4.48 | 28.0 |  |  | keep collecting (16/30) |
| consensus_gap+money_moving | spread | 9-6 | 60.0 | 49.7 | 10.3 | +1.73 | 11.5 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 9-6 | 60.0 | 49.7 | 10.3 | +1.73 | 11.5 |  |  | keep collecting (15/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 48.7 | 4.6 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 46.2 | -21.2 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.0 | 1.0 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 12-10 | 54.5 | 51.4 | 3.1 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| money_moving+pin_value | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 12-9 | 57.1 | 50.2 | 7.0 | +1.34 | 6.4 |  |  | keep collecting (21/30) |
| money_level+pin_move | spread | 25-20 | 55.6 | 52.1 | 3.4 | +2.41 | 5.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 27-21 | 56.2 | 51.1 | 5.1 | +3.11 | 6.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 27-21 | 56.2 | 51.1 | 5.1 | +3.11 | 6.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.48 | 24.7 |  |  | keep collecting (6/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 46.2 | 53.8 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 11-6 | 64.7 | 48.9 | 15.8 | +4.09 | 24.1 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 46.2 | 53.8 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-6 | 40.0 | 48.5 | -8.5 | -2.52 | -25.2 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 46.2 | 28.8 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 47.3 | 9.9 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 48.7 | 17.9 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 48.7 | -15.4 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 47.7 | -7.7 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 47.7 | 32.3 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 46.2 | 3.8 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 48.7 | -15.4 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 21-28 | 42.9 | 55.3 | -12.4 | -8.84 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 19-27 | 41.3 | 49.2 | -7.9 | -9.67 | -21.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 22-34 | 39.3 | 51.7 | -12.4 | -13.94 | -24.9 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-16 | 42.9 | 47.3 | -4.4 | -5.09 | -18.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 20-21 | 48.8 | 54.9 | -6.1 | -2.72 | -6.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 37-38 | 49.3 | 56.5 | -7.2 | -4.4 | -5.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-30 | 40.0 | 51.5 | -11.5 | -11.77 | -23.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-14 | 48.1 | 41.1 | 7.1 | -2.0 | -7.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 36-37 | 49.3 | 56.7 | -7.4 | -4.23 | -5.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 47-54 | 46.5 | 53.1 | -6.6 | -11.27 | -11.2 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 3-4 | 42.9 | 59.6 | -16.8 | -1.22 | -17.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| consensus_gap+sharp_gap | total | 4-5 | 44.4 | 57.5 | -13.0 | -1.33 | -14.8 |  |  | keep collecting (9/30) |
| follow_move+money_delta | total | 7-13 | 35.0 | 44.2 | -9.2 | -6.54 | -32.7 |  |  | keep collecting (20/30) |
| consensus_gap+follow_move | total | 1-4 | 20.0 | 51.9 | -31.9 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | total | 4-7 | 36.4 | 52.6 | -16.3 | -3.31 | -30.1 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 21-33 | 38.9 | 51.8 | -12.9 | -13.77 | -25.5 |  |  | DROP: below break-even |
| follow_move+pin_value | total | 5-10 | 33.3 | 46.8 | -13.5 | -5.63 | -37.5 |  |  | keep collecting (15/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 54.1 | -11.3 | -3.88 | -18.5 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 8-17 | 32.0 | 49.6 | -17.6 | -9.74 | -39.0 |  |  | keep collecting (25/30) |
| pin_value+sharp_gap | total | 9-17 | 34.6 | 49.3 | -14.6 | -8.91 | -34.3 |  |  | keep collecting (26/30) |
| money_delta+money_level | total | 6-10 | 37.5 | 51.2 | -13.7 | -4.6 | -28.7 |  |  | keep collecting (16/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 44.7 | -22.4 | -5.26 | -58.5 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 11-16 | 40.7 | 47.5 | -6.8 | -5.98 | -22.2 |  |  | keep collecting (27/30) |
| money_delta+pin_move | total | 2-11 | 15.4 | 41.9 | -26.5 | -9.21 | -70.9 |  |  | keep collecting (13/30) |
| money_moving+pin_move | total | 19-29 | 39.6 | 51.6 | -12.0 | -11.6 | -24.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-5 | 50.0 | 42.3 | 7.7 | -0.32 | -3.2 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | total | 0-10 | 0.0 | 46.2 | -46.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| follow_move+rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-8 | 0.0 | 42.8 | -42.8 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 2-8 | 20.0 | 44.2 | -24.2 | -6.11 | -61.1 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.8 | -46.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.8 | -46.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-12 | 0.0 | 45.2 | -45.2 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | total | 0-10 | 0.0 | 46.2 | -46.2 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | total | 1-14 | 6.7 | 44.2 | -37.6 | -13.14 | -87.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-16 | 15.8 | 44.4 | -28.6 | -13.25 | -69.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 12-14 | 46.2 | 47.0 | -0.9 | -3.18 | -12.2 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | total | 1-7 | 12.5 | 40.4 | -27.9 | -6.14 | -76.7 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.8 | -13.5 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.4 | -7.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 40.4 | 31.0 | +2.63 | 37.6 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | total | 0-2 | 0.0 | 40.4 | -40.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 3-5 | 37.5 | 40.4 | -2.9 | -2.25 | -28.1 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 7-7 | 50.0 | 41.8 | 8.2 | -0.62 | -4.4 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | total | 0-1 | 0.0 | 40.4 | -40.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | total | 0-4 | 0.0 | 40.4 | -40.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 59.6 | 15.4 | +1.8 | 45.1 |  |  | keep collecting (4/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 104-92 | 53.1 | 1.3 | -1.4 |  |
| pin_move | close | pin $2k+ | 107-93 | 53.5 | 1.9 | -0.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.5 | -14.6 |  |
| money_delta | close | 3k+ bets | 45-70 | 39.1 | -1.9 | -14.7 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -2.8 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-36 | 23.4 | -12.2 | -32.8 |  |
| pin_rlm | close | pin $2k+ | 12-37 | 24.5 | -10.7 | -30.7 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 142-125 | 53.2 | -0.3 | -6.5 |  |
| follow_move | close | pin $2k+ | 118-95 | 55.4 | 1.4 | -2.9 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.8 | 16.3 |  |
| money_level | close | 3k+ bets | 178-119 | 59.9 | 1.2 | 2.9 |  |
| money_level | close | pin $2k+ | 145-96 | 60.2 | 1.3 | 3.0 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 129-166 | 43.7 | -1.6 | -10.7 |  |
| sharp_gap | close | pin $2k+ | 99-141 | 41.2 | -3.8 | -14.9 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 133-163 | 44.9 | -1.8 | -11.2 |  |
| money_moving | close | pin $2k+ | 102-138 | 42.5 | -3.6 | -14.8 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 48-57 | 45.7 | -1.1 | -3.8 |  |
| pin_value | close | pin $2k+ | 49-60 | 45.0 | -2.0 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 53-51 | 51.0 | -0.1 | -5.3 |  |
| consensus_gap | close | pin $2k+ | 45-41 | 52.3 | 1.0 | -0.7 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.3 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.9 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.8 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.5 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.3 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.5 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -2.9 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 18-17 | 51.4 | -4.9 | -18.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 23-10 | 69.7 | 14.9 | 21.4 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-22 | 48.8 | 2.5 | 8.8 |  |
| follow_move+pin_move | close | 3k+ bets | 75-61 | 55.1 | 1.4 | -2.6 |  |
| follow_move+pin_value | close | 3k+ bets | 16-21 | 43.2 | -6.9 | -18.4 |  |
| money_level+money_moving | close | 3k+ bets | 93-82 | 53.1 | -1.2 | -1.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 89-80 | 52.7 | -0.6 | -0.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 126-159 | 44.2 | -1.6 | -11.1 |  |
| pin_move+pin_value | close | 3k+ bets | 29-28 | 50.9 | 1.3 | 2.2 |  |
| follow_move+money_level | close | 3k+ bets | 97-64 | 60.2 | -0.1 | -2.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 63-78 | 44.7 | -3.3 | -11.5 |  |
| money_delta+money_moving | close | 3k+ bets | 37-54 | 40.7 | 0.7 | -8.9 |  |
| money_level+pin_move | close | 3k+ bets | 70-48 | 59.3 | 1.4 | 0.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 57-65 | 46.7 | -1.5 | -3.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 35-19 | 64.8 | 2.7 | 5.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 24-29 | 45.3 | -2.6 | -19.9 |  |
| follow_move+money_moving | close | 3k+ bets | 65-77 | 45.8 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 57-64 | 47.1 | -1.7 | -6.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.9 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| money_delta+money_level | close | 3k+ bets | 16-23 | 41.0 | -6.1 | -17.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.9 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 36-54 | 40.0 | 0.0 | -10.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.4 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-41 | 29.3 | -10.1 | -33.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.6 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.4 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -26.8 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 21-29 | 42.0 | -3.3 | -22.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.3 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.2 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-34 | 38.2 | -7.9 | -27.8 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-34 | 40.4 | -5.3 | -17.8 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.4 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-24 | 20.0 | -17.6 | -48.6 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.7 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.0 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.7 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-35 | 22.2 | -13.9 | -41.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-31 | 26.2 | -10.7 | -24.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -19.8 | -50.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.3 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-24 | 20.0 | -17.6 | -48.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-36 | 23.4 | -12.2 | -32.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.3 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.5 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.1 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-10 | 37.5 | -0.5 | -6.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-6 | 25.0 | -16.6 | -49.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 14-11 | 56.0 | -2.3 | -5.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 23-10 | 69.7 | 14.9 | 21.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-22 | 48.8 | 2.5 | 8.8 |  |
| follow_move+pin_move | close | pin $2k+ | 78-62 | 55.7 | 2.3 | -1.0 |  |
| follow_move+pin_value | close | pin $2k+ | 16-21 | 43.2 | -6.9 | -18.4 |  |
| money_level+money_moving | close | pin $2k+ | 73-69 | 51.4 | -2.4 | -4.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 71-69 | 50.7 | -2.5 | -4.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 97-136 | 41.6 | -3.8 | -15.4 |  |
| pin_move+pin_value | close | pin $2k+ | 29-28 | 50.9 | 1.3 | 2.2 |  |
| follow_move+money_level | close | pin $2k+ | 82-50 | 62.1 | 1.4 | 1.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 52-64 | 44.8 | -3.5 | -11.3 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.5 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 71-49 | 59.2 | 1.3 | 0.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 59-66 | 47.2 | -0.9 | -2.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 28-15 | 65.1 | 3.0 | 7.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 19-23 | 45.2 | -2.2 | -20.7 |  |
| follow_move+money_moving | close | pin $2k+ | 54-63 | 46.2 | -3.2 | -10.2 |  |
| money_moving+pin_move | close | pin $2k+ | 59-65 | 47.6 | -1.1 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.6 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.2 | -47.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.0 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.5 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 17-23 | 42.5 | -3.6 | -23.4 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-35 | 37.5 | -8.9 | -29.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-35 | 39.7 | -6.2 | -19.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.6 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.5 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.3 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.4 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-24 | 22.6 | -14.6 | -42.6 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.7 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.9 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.9 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.6 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-36 | 23.4 | -12.2 | -39.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-31 | 27.9 | -8.7 | -21.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -16.8 | -44.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.0 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-24 | 22.6 | -14.6 | -42.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-37 | 24.5 | -10.7 | -30.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.4 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.6 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.5 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.7 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.1 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-10 | 37.5 | -0.5 | -6.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.4 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-6 | 25.0 | -16.6 | -49.8 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.7 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.1 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.2 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.0 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.8 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.8 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.0 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.9 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.8 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.0 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.9 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.7 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.5 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.2 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.8 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.8 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.8 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.1 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.8 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.1 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.5 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.2 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| pin_move | close | 3k+ bets | 104-92 | 53.1 | 1.3 | -1.4 |  |
| pin_move | close | pin $2k+ | 107-93 | 53.5 | 1.9 | -0.2 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 7.5 | -14.6 |  |
| money_delta | close | 3k+ bets | 45-70 | 39.1 | -1.9 | -14.7 |  |
| money_delta | close | pin $2k+ | 37-63 | 37.0 | -2.8 | -17.2 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 11-36 | 23.4 | -12.2 | -32.8 |  |
| pin_rlm | close | pin $2k+ | 12-37 | 24.5 | -10.7 | -30.7 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.2 | 60.8 |  |
| follow_move | close | 3k+ bets | 142-125 | 53.2 | -0.3 | -6.5 |  |
| follow_move | close | pin $2k+ | 118-95 | 55.4 | 1.4 | -2.9 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 4.8 | 16.3 |  |
| money_level | close | 3k+ bets | 178-119 | 59.9 | 1.2 | 2.9 |  |
| money_level | close | pin $2k+ | 145-96 | 60.2 | 1.3 | 3.0 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 129-166 | 43.7 | -1.6 | -10.7 |  |
| sharp_gap | close | pin $2k+ | 99-141 | 41.2 | -3.8 | -14.9 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| money_moving | close | 3k+ bets | 133-163 | 44.9 | -1.8 | -11.2 |  |
| money_moving | close | pin $2k+ | 102-138 | 42.5 | -3.6 | -14.8 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 48-57 | 45.7 | -1.1 | -3.8 |  |
| pin_value | close | pin $2k+ | 49-60 | 45.0 | -2.0 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 53-51 | 51.0 | -0.1 | -5.3 |  |
| consensus_gap | close | pin $2k+ | 45-41 | 52.3 | 1.0 | -0.7 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 64.3 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 21.9 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 32.2 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.1 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 53.8 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 19.5 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 64.3 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 19.5 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -2.9 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.2 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.1 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 23.0 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 67.2 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 24.8 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 74.8 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 18-17 | 51.4 | -4.9 | -18.1 |  |
| consensus_gap+pin_move | close | 3k+ bets | 23-10 | 69.7 | 14.9 | 21.4 |  |
| consensus_gap+pin_value | close | 3k+ bets | 21-22 | 48.8 | 2.5 | 8.8 |  |
| follow_move+pin_move | close | 3k+ bets | 75-61 | 55.1 | 1.4 | -2.6 |  |
| follow_move+pin_value | close | 3k+ bets | 16-21 | 43.2 | -6.9 | -18.4 |  |
| money_level+money_moving | close | 3k+ bets | 93-82 | 53.1 | -1.2 | -1.7 |  |
| money_level+sharp_gap | close | 3k+ bets | 89-80 | 52.7 | -0.6 | -0.7 |  |
| money_moving+sharp_gap | close | 3k+ bets | 126-159 | 44.2 | -1.6 | -11.1 |  |
| pin_move+pin_value | close | 3k+ bets | 29-28 | 50.9 | 1.3 | 2.2 |  |
| follow_move+money_level | close | 3k+ bets | 97-64 | 60.2 | -0.1 | -2.1 |  |
| follow_move+sharp_gap | close | 3k+ bets | 63-78 | 44.7 | -3.3 | -11.5 |  |
| money_delta+money_moving | close | 3k+ bets | 37-54 | 40.7 | 0.7 | -8.9 |  |
| money_level+pin_move | close | 3k+ bets | 70-48 | 59.3 | 1.4 | 0.6 |  |
| pin_move+sharp_gap | close | 3k+ bets | 57-65 | 46.7 | -1.5 | -3.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 35-19 | 64.8 | 2.7 | 5.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 24-29 | 45.3 | -2.6 | -19.9 |  |
| follow_move+money_moving | close | 3k+ bets | 65-77 | 45.8 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 57-64 | 47.1 | -1.7 | -6.6 |  |
| follow_move+money_delta | close | 3k+ bets | 23-28 | 45.1 | 1.9 | -3.9 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| money_delta+money_level | close | 3k+ bets | 16-23 | 41.0 | -6.1 | -17.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | -2.9 | -13.0 |  |
| money_delta+sharp_gap | close | 3k+ bets | 36-54 | 40.0 | 0.0 | -10.0 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.4 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 17-41 | 29.3 | -10.1 | -33.0 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 18-43 | 29.5 | -9.2 | -31.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 27-37 | 42.2 | 5.0 | -8.1 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 11-19 | 36.7 | 4.6 | -5.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 15-23 | 39.5 | 5.4 | -5.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 1-8 | 11.1 | -26.8 | -76.2 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 21-29 | 42.0 | -3.3 | -22.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 2-6 | 25.0 | -8.3 | -49.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 14-21 | 40.0 | 5.2 | -4.9 |  |
| money_level+pin_value | close | 3k+ bets | 21-23 | 47.7 | -5.8 | -10.5 |  |
| money_moving+pin_value | close | 3k+ bets | 21-34 | 38.2 | -7.9 | -27.8 |  |
| pin_value+sharp_gap | close | 3k+ bets | 23-34 | 40.4 | -5.3 | -17.8 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 12-15 | 44.4 | 6.4 | 0.0 |  |
| money_delta+pin_value | close | 3k+ bets | 6-17 | 26.1 | -16.8 | -51.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 6-24 | 20.0 | -17.6 | -48.6 |  |
| money_delta+pin_move | close | 3k+ bets | 16-28 | 36.4 | -4.7 | -14.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-18 | 30.8 | -5.0 | -14.3 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-6 | 68.4 | 31.7 | 56.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 10-35 | 22.2 | -13.9 | -41.6 |  |
| pin_move+pin_rlm | close | 3k+ bets | 11-31 | 26.2 | -10.7 | -24.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 6-25 | 19.4 | -19.8 | -50.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 5-9 | 35.7 | 5.3 | -3.2 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 6-24 | 20.0 | -17.6 | -48.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 11-36 | 23.4 | -12.2 | -32.8 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-13 | 23.5 | -16.3 | -56.0 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.5 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -2.1 | -34.2 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-10 | 37.5 | -0.5 | -6.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.3 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-6 | 25.0 | -16.6 | -49.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 14-11 | 56.0 | -2.3 | -5.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 23-10 | 69.7 | 14.9 | 21.4 |  |
| consensus_gap+pin_value | close | pin $2k+ | 21-22 | 48.8 | 2.5 | 8.8 |  |
| follow_move+pin_move | close | pin $2k+ | 78-62 | 55.7 | 2.3 | -1.0 |  |
| follow_move+pin_value | close | pin $2k+ | 16-21 | 43.2 | -6.9 | -18.4 |  |
| money_level+money_moving | close | pin $2k+ | 73-69 | 51.4 | -2.4 | -4.2 |  |
| money_level+sharp_gap | close | pin $2k+ | 71-69 | 50.7 | -2.5 | -4.3 |  |
| money_moving+sharp_gap | close | pin $2k+ | 97-136 | 41.6 | -3.8 | -15.4 |  |
| pin_move+pin_value | close | pin $2k+ | 29-28 | 50.9 | 1.3 | 2.2 |  |
| follow_move+money_level | close | pin $2k+ | 82-50 | 62.1 | 1.4 | 1.0 |  |
| follow_move+sharp_gap | close | pin $2k+ | 52-64 | 44.8 | -3.5 | -11.3 |  |
| money_delta+money_moving | close | pin $2k+ | 30-47 | 39.0 | 0.5 | -9.7 |  |
| money_level+pin_move | close | pin $2k+ | 71-49 | 59.2 | 1.3 | 0.6 |  |
| pin_move+sharp_gap | close | pin $2k+ | 59-66 | 47.2 | -0.9 | -2.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 28-15 | 65.1 | 3.0 | 7.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 19-23 | 45.2 | -2.2 | -20.7 |  |
| follow_move+money_moving | close | pin $2k+ | 54-63 | 46.2 | -3.2 | -10.2 |  |
| money_moving+pin_move | close | pin $2k+ | 59-65 | 47.6 | -1.1 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 23-25 | 47.9 | 10.6 | 3.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 11-16 | 40.7 | 6.6 | -0.9 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 9-35 | 20.5 | -17.2 | -47.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 7-15 | 31.8 | 1.0 | -13.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 11-17 | 39.3 | 5.5 | -4.4 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 9-36 | 20.0 | -17.3 | -49.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 17-23 | 42.5 | -3.6 | -23.4 |  |
| money_level+pin_value | close | pin $2k+ | 21-24 | 46.7 | -7.0 | -12.5 |  |
| money_moving+pin_value | close | pin $2k+ | 21-35 | 37.5 | -8.9 | -29.0 |  |
| pin_value+sharp_gap | close | pin $2k+ | 23-35 | 39.7 | -6.2 | -19.2 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 10.6 | 8.0 |  |
| money_delta+money_level | close | pin $2k+ | 12-18 | 40.0 | -6.5 | -19.1 |  |
| money_delta+pin_value | close | pin $2k+ | 6-17 | 26.1 | -16.8 | -51.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 29-47 | 38.2 | -0.3 | -11.0 |  |
| follow_move+money_delta | close | pin $2k+ | 20-24 | 45.5 | 3.4 | -0.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 7-24 | 22.6 | -14.6 | -42.6 |  |
| money_delta+pin_move | close | pin $2k+ | 18-28 | 39.1 | -1.7 | -8.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-19 | 32.1 | -2.9 | -12.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-5 | 68.8 | 34.9 | 65.1 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | -5.6 | -16.9 |  |
| money_moving+pin_rlm | close | pin $2k+ | 11-36 | 23.4 | -12.2 | -39.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 12-31 | 27.9 | -8.7 | -21.1 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 7-25 | 21.9 | -16.8 | -44.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 6-9 | 40.0 | 10.0 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 7-24 | 22.6 | -14.6 | -42.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 12-37 | 24.5 | -10.7 | -30.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-12 | 20.0 | -18.4 | -62.3 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 1-3 | 25.0 | -12.6 | -46.5 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.5 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.7 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 3-6 | 33.3 | -2.1 | -34.2 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-10 | 37.5 | -0.5 | -6.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.3 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 2-2 | 50.0 | 12.4 | 0.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-6 | 25.0 | -16.6 | -49.8 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.7 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.1 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | -0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -23.0 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 17.2 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -3.0 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.8 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.8 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 30.0 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.1 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.9 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.2 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 34.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | 0.0 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 23.0 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 24.8 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -3.0 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.7 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.9 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.4 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.7 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.5 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 8.1 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -0.2 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -8.2 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 24.8 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -74.8 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -74.8 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -25.2 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.1 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 53.8 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.1 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.5 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 25.2 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.4 | -100.0 | 1.0 |
