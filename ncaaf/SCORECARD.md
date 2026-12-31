# NCAAF scorecard

Generated 2026-12-31 23:42 UTC. 114 graded games (7 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 114 on or after it (forward).**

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
sample ran **52.6% favourites** (n=114) and **58.8% overs** (n=114) and **73.5% moneyline favourites** (n=113).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=114 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 29.5 | 10.5 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 95-88 | 51.9 | 51.6 | 0.3 | -5.27 | -2.9 | 0.3 | 45.9 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.0 | -10.0 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.3 | 3.6 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.3 | -46.3 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.7 | 0.7 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.5 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.4 | 7.3 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 29.5 | 10.5 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.3 | 7.7 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.3 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.4 | -6.1 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.5 | 23.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 47-35 | 57.3 | 54.0 | 3.3 | +3.77 | 4.6 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.4 | -15.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.3 | 2.2 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.2 | -42.2 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.8 | -58.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-25 | 39.0 | 39.1 | -0.1 | +2.9 | 7.1 | 1.81 | 56.1 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 57.8 | -24.5 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.9 | 2.9 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.3 | -15.3 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 26.5 | 11.0 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 64.9 | -10.4 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.1 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.2 | -41.2 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.8 | 41.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.8 | 41.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-39 | 44.3 | 37.9 | 6.4 | -2.76 | -3.9 |  |  | no edge shown yet |
| pin_move | both | 121-103 | 54.0 | 51.6 | 2.4 | -0.59 | -0.3 |  |  | no edge shown yet |
| money_delta | both | 53-80 | 39.8 | 41.2 | -1.4 | -18.88 | -14.2 |  |  | DROP: below break-even |
| pin_rlm | both | 15-39 | 27.8 | 36.2 | -8.4 | -13.96 | -25.8 |  |  | DROP: below break-even |
| follow_move | both | 165-137 | 54.6 | 53.3 | 1.4 | -12.29 | -4.1 |  |  | no edge shown yet |
| rlm_ratio | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | DROP: below break-even |
| money_level | both | 201-134 | 60.0 | 58.4 | 1.6 | +9.49 | 2.8 |  |  | no edge shown yet |
| sharp_gap | both | 146-188 | 43.7 | 45.6 | -1.9 | -37.83 | -11.3 |  |  | no edge shown yet |
| money_moving | both | 150-185 | 44.8 | 46.8 | -2.1 | -39.22 | -11.7 |  |  | no edge shown yet |
| pin_value | both | 55-66 | 45.5 | 47.0 | -1.6 | -6.73 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 61-57 | 51.7 | 49.9 | 1.8 | -4.49 | -3.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.7 | 3.4 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.9 | 2.0 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 90-72 | 55.6 | 53.3 | 2.2 | -3.35 | -2.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.0 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 106-94 | 53.0 | 54.1 | -1.1 | -3.52 | -1.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 102-92 | 52.6 | 53.3 | -0.7 | -1.73 | -0.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 143-181 | 44.1 | 46.1 | -2.0 | -37.64 | -11.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-30 | 51.6 | 49.3 | 2.3 | +1.91 | 3.1 |  |  | no edge shown yet |
| follow_move+money_level | both | 114-72 | 61.3 | 59.8 | 1.5 | -0.92 | -0.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 77-88 | 46.7 | 48.2 | -1.6 | -13.1 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 43-60 | 41.7 | 40.1 | 1.6 | -7.96 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 82-55 | 59.9 | 57.5 | 2.4 | +1.47 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 68-74 | 47.9 | 48.3 | -0.4 | -3.39 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.2 | 6.1 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 31-33 | 48.4 | 46.6 | 1.8 | -8.36 | -13.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 79-87 | 47.6 | 49.5 | -1.9 | -13.47 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 68-73 | 48.2 | 48.8 | -0.6 | -6.64 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 28-30 | 48.3 | 43.1 | 5.2 | +1.16 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 20-24 | 45.5 | 47.2 | -1.7 | -3.89 | -8.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-20 | 41.2 | 39.7 | 1.5 | -1.63 | -4.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 42-60 | 41.2 | 40.1 | 1.1 | -8.86 | -8.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-19 | 20.8 | 45.1 | -24.3 | -14.44 | -60.2 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 21-43 | 32.8 | 39.6 | -6.8 | -16.65 | -26.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 31-39 | 44.3 | 37.9 | 6.4 | -2.76 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-20 | 39.4 | 33.1 | 6.3 | -0.12 | -0.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-24 | 41.5 | 34.9 | 6.6 | -0.49 | -1.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.8 | -11.8 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 28-33 | 45.9 | 44.5 | 1.4 | -9.1 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.4 | -0.1 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-22 | 42.1 | 35.5 | 6.6 | -0.17 | -0.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.4 | -4.4 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 47.0 | -7.6 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.6 | -5.3 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 15-17 | 46.9 | 38.3 | 8.6 | +1.5 | 4.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.8 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-26 | 27.8 | 37.8 | -10.0 | -12.1 | -33.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 21-30 | 41.2 | 41.4 | -0.2 | -3.09 | -6.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 36.2 | -0.8 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 15-7 | 68.2 | 37.5 | 30.7 | +12.13 | 55.1 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | both | 14-38 | 26.9 | 36.6 | -9.6 | -17.26 | -33.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-33 | 31.2 | 37.4 | -6.2 | -7.96 | -16.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-27 | 27.0 | 39.0 | -12.0 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-10 | 41.2 | 31.6 | 9.6 | +1.1 | 6.5 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 10-26 | 27.8 | 37.8 | -10.0 | -12.1 | -33.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-39 | 27.8 | 36.2 | -8.4 | -13.96 | -25.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 5-16 | 23.8 | 38.7 | -14.9 | -11.52 | -54.8 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.2 | -35.5 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 35.2 | 6.5 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.7 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.7 | -12.7 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-16 | 36.0 | 26.5 | 9.5 | +0.25 | 1.0 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 14-16 | 46.7 | 41.8 | 4.9 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-23 | 65.2 | 55.0 | 10.2 | +8.8 | 13.3 |  |  | no edge shown yet |
| pin_move | spread | 44-36 | 55.0 | 50.9 | 4.1 | +3.46 | 4.3 |  |  | no edge shown yet |
| pin_move | total | 34-44 | 43.6 | 49.6 | -6.0 | -12.85 | -16.5 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.8 | -0.2 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 24-22 | 52.2 | 48.7 | 3.4 | -0.3 | -0.6 |  |  | no edge shown yet |
| money_delta | total | 17-28 | 37.8 | 45.1 | -7.3 | -12.4 | -27.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-20 | 31.0 | 28.2 | 2.9 | -0.28 | -1.0 |  |  | keep collecting (29/30) |
| pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 71-39 | 64.5 | 59.0 | 5.6 | +0.26 | 0.2 |  |  | no edge shown yet |
| follow_move | spread | 52-40 | 56.5 | 51.0 | 5.5 | +6.95 | 7.6 |  |  | no edge shown yet |
| follow_move | total | 42-58 | 42.0 | 49.1 | -7.1 | -19.5 | -19.5 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | keep collecting (21/30) |
| money_level | moneyline | 80-31 | 72.1 | 68.4 | 3.7 | +2.41 | 2.2 |  |  | no edge shown yet |
| money_level | spread | 62-48 | 56.4 | 50.8 | 5.6 | +8.35 | 7.6 |  |  | no edge shown yet |
| money_level | total | 59-55 | 51.8 | 56.0 | -4.2 | -1.27 | -1.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-73 | 32.4 | 33.5 | -1.1 | -23.37 | -21.6 |  |  | no edge shown yet |
| sharp_gap | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | no edge shown yet |
| sharp_gap | total | 50-63 | 44.2 | 52.9 | -8.6 | -17.62 | -15.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-70 | 35.8 | 37.3 | -1.5 | -24.83 | -22.8 |  |  | no edge shown yet |
| money_moving | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | no edge shown yet |
| money_moving | total | 50-63 | 44.2 | 52.9 | -8.6 | -17.56 | -15.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.8 | -12.8 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-28 | 45.1 | 48.1 | -3.0 | -7.3 | -14.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.9 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.6 | -11.4 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 55.9 | 10.8 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.6 | 1.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.2 | -0.5 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.7 | 14.7 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 56-17 | 76.7 | 70.2 | 6.5 | +1.52 | 2.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-22 | 50.0 | 44.7 | 5.3 | -0.06 | -0.1 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-17 | 68.5 | 59.6 | 9.0 | +3.71 | 6.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.3 | 0.5 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 68.8 | 8.7 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-16 | 50.0 | 41.2 | 8.8 | +3.38 | 10.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-16 | 36.0 | 26.5 | 9.5 | +0.25 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-22 | 46.3 | 39.1 | 7.2 | +0.47 | 1.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-11 | 45.0 | 26.5 | 18.5 | +5.25 | 26.2 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | moneyline | 9-12 | 42.9 | 26.5 | 16.3 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_ratio+sharp_gap | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 32.4 | 5.1 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.9 | -1.6 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.6 | 4.1 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-67 | 33.0 | 34.1 | -1.1 | -23.35 | -23.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.8 | 13.9 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-11 | 38.9 | 29.2 | 9.7 | +0.22 | 1.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.7 | 2.3 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 32.1 | 3.2 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 29.3 | 6.0 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.5 | 36.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.9 | 20.1 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.7 | 2.3 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-19 | 29.6 | 28.3 | 1.3 | -3.58 | -13.3 |  |  | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 8-10 | 44.4 | 26.5 | 17.9 | +4.57 | 25.4 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | moneyline | 11-16 | 40.7 | 30.0 | 10.7 | +1.34 | 5.0 |  |  | keep collecting (27/30) |
| pin_move+pin_rlm | moneyline | 9-14 | 39.1 | 28.6 | 10.5 | +5.72 | 24.9 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | moneyline | 6-6 | 50.0 | 26.5 | 23.5 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | moneyline | 7-9 | 43.8 | 29.5 | 14.3 | +2.22 | 13.9 |  |  | keep collecting (16/30) |
| pin_move+sharp_gap | moneyline | 15-16 | 48.4 | 38.7 | 9.7 | +6.79 | 21.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-6 | 50.0 | 26.5 | 23.5 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 7-11 | 38.9 | 29.2 | 9.7 | +0.22 | 1.2 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | moneyline | 9-20 | 31.0 | 28.2 | 2.9 | -0.28 | -1.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 30.5 | -22.1 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.8 | -9.5 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 33.2 | 9.6 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.5 | -26.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 31.2 | -21.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.8 | -12.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.8 | 1.6 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.9 | -35.9 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 57.8 | -24.5 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.5 | -73.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.4 | -17.7 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 33-22 | 60.0 | 51.2 | 8.8 | +7.69 | 14.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.9 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 48-37 | 56.5 | 50.5 | 6.0 | +6.46 | 7.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 48-37 | 56.5 | 50.5 | 6.0 | +6.46 | 7.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.2 | 7.4 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 13-7 | 65.0 | 49.5 | 15.5 | +4.7 | 23.5 |  |  | keep collecting (20/30) |
| follow_move+money_level | spread | 36-23 | 61.0 | 51.3 | 9.7 | +9.47 | 16.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 35-26 | 57.4 | 50.9 | 6.5 | +5.44 | 8.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 35-26 | 57.4 | 50.9 | 6.5 | +5.44 | 8.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 11-9 | 55.0 | 49.2 | 5.8 | +1.17 | 5.8 |  |  | keep collecting (20/30) |
| money_delta+money_moving | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.3 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.4 | -22.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.9 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.4 | 52.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 13-6 | 68.4 | 49.0 | 19.4 | +6.02 | 31.7 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.4 | 52.6 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.0 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.4 | 32.6 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.2 | 1.8 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.0 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.2 | 1.8 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.4 | 31.6 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.4 | 2.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 22-32 | 40.7 | 54.9 | -14.1 | -11.91 | -22.1 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-33 | 37.7 | 49.2 | -11.4 | -14.74 | -27.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-40 | 36.5 | 51.5 | -15.0 | -19.01 | -30.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | total | 12-18 | 40.0 | 47.1 | -7.1 | -7.09 | -23.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 21-24 | 46.7 | 54.5 | -7.8 | -4.79 | -10.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-44 | 47.0 | 56.0 | -9.0 | -8.58 | -10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-35 | 37.5 | 51.3 | -13.8 | -15.84 | -28.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 41.8 | 4.9 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-43 | 46.9 | 56.2 | -9.3 | -8.41 | -10.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-62 | 44.1 | 52.9 | -8.8 | -17.45 | -15.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.8 | -8.8 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.6 | -10.1 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.6 | -10.1 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-15 | 34.8 | 44.3 | -9.5 | -7.57 | -32.9 |  |  | keep collecting (23/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.6 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-39 | 36.1 | 51.6 | -15.5 | -18.84 | -30.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.4 | -18.0 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.2 | -10.7 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.5 | -15.2 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.7 | -24.7 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-18 | 37.9 | 47.3 | -9.3 | -7.98 | -27.5 |  |  | keep collecting (29/30) |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.4 | -29.1 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-34 | 37.0 | 51.3 | -14.3 | -15.67 | -29.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.7 | -1.0 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.6 | -45.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.2 | -43.2 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-9 | 18.2 | 44.4 | -26.2 | -7.11 | -64.7 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.1 | -47.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 47.1 | -47.1 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.0 | -45.0 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.6 | -45.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.3 | -2.5 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.2 | -30.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.1 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.2 | -7.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.2 | 25.4 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.4 | 4.3 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.2 | -41.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.2 | -7.9 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.4 | 4.3 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.2 | -41.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.2 | -41.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.3 | 4.7 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 29.5 | 10.5 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 95-88 | 51.9 | 51.6 | 0.3 | -5.27 | -2.9 | 0.3 | 45.9 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.0 | -10.0 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.3 | 3.6 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.3 | -46.3 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.7 | 0.7 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.5 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.4 | 7.3 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 29.5 | 10.5 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.3 | 7.7 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.3 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.4 | -6.1 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.5 | 23.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 47-35 | 57.3 | 54.0 | 3.3 | +3.77 | 4.6 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.9 | -4.9 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.4 | -15.4 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.3 | 2.2 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.2 | -42.2 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.8 | -58.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-25 | 39.0 | 39.1 | -0.1 | +2.9 | 7.1 | 1.81 | 56.1 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 57.8 | -24.5 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.9 | 2.9 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.3 | -15.3 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 26.5 | 11.0 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 64.9 | -10.4 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.1 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 73.5 | -73.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.8 | 8.2 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.2 | -41.2 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.8 | 41.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.8 | 41.2 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-39 | 44.3 | 37.9 | 6.4 | -2.76 | -3.9 |  |  | no edge shown yet |
| pin_move | both | 121-103 | 54.0 | 51.6 | 2.4 | -0.59 | -0.3 |  |  | no edge shown yet |
| money_delta | both | 53-80 | 39.8 | 41.2 | -1.4 | -18.88 | -14.2 |  |  | DROP: below break-even |
| pin_rlm | both | 15-39 | 27.8 | 36.2 | -8.4 | -13.96 | -25.8 |  |  | DROP: below break-even |
| follow_move | both | 165-137 | 54.6 | 53.3 | 1.4 | -12.29 | -4.1 |  |  | no edge shown yet |
| rlm_ratio | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | DROP: below break-even |
| money_level | both | 201-134 | 60.0 | 58.4 | 1.6 | +9.49 | 2.8 |  |  | no edge shown yet |
| sharp_gap | both | 146-188 | 43.7 | 45.6 | -1.9 | -37.83 | -11.3 |  |  | no edge shown yet |
| money_moving | both | 150-185 | 44.8 | 46.8 | -2.1 | -39.22 | -11.7 |  |  | no edge shown yet |
| pin_value | both | 55-66 | 45.5 | 47.0 | -1.6 | -6.73 | -5.6 |  |  | no edge shown yet |
| consensus_gap | both | 61-57 | 51.7 | 49.9 | 1.8 | -4.49 | -3.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.7 | 3.4 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.9 | 2.0 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 90-72 | 55.6 | 53.3 | 2.2 | -3.35 | -2.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.0 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 106-94 | 53.0 | 54.1 | -1.1 | -3.52 | -1.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 102-92 | 52.6 | 53.3 | -0.7 | -1.73 | -0.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 143-181 | 44.1 | 46.1 | -2.0 | -37.64 | -11.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-30 | 51.6 | 49.3 | 2.3 | +1.91 | 3.1 |  |  | no edge shown yet |
| follow_move+money_level | both | 114-72 | 61.3 | 59.8 | 1.5 | -0.92 | -0.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 77-88 | 46.7 | 48.2 | -1.6 | -13.1 | -7.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 43-60 | 41.7 | 40.1 | 1.6 | -7.96 | -7.7 |  |  | no edge shown yet |
| money_level+pin_move | both | 82-55 | 59.9 | 57.5 | 2.4 | +1.47 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 68-74 | 47.9 | 48.3 | -0.4 | -3.39 | -2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.2 | 6.1 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 31-33 | 48.4 | 46.6 | 1.8 | -8.36 | -13.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 79-87 | 47.6 | 49.5 | -1.9 | -13.47 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_move | both | 68-73 | 48.2 | 48.8 | -0.6 | -6.64 | -4.7 |  |  | no edge shown yet |
| follow_move+money_delta | both | 28-30 | 48.3 | 43.1 | 5.2 | +1.16 | 2.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 20-24 | 45.5 | 47.2 | -1.7 | -3.89 | -8.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-20 | 41.2 | 39.7 | 1.5 | -1.63 | -4.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 42-60 | 41.2 | 40.1 | 1.1 | -8.86 | -8.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-19 | 20.8 | 45.1 | -24.3 | -14.44 | -60.2 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 21-43 | 32.8 | 39.6 | -6.8 | -16.65 | -26.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-45 | 32.8 | 39.0 | -6.2 | -16.97 | -25.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 31-39 | 44.3 | 37.9 | 6.4 | -2.76 | -3.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-20 | 39.4 | 33.1 | 6.3 | -0.12 | -0.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-24 | 41.5 | 34.9 | 6.6 | -0.49 | -1.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.8 | -11.8 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 28-33 | 45.9 | 44.5 | 1.4 | -9.1 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.4 | -0.1 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-22 | 42.1 | 35.5 | 6.6 | -0.17 | -0.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.4 | -4.4 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 47.0 | -7.6 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.6 | -5.3 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 15-17 | 46.9 | 38.3 | 8.6 | +1.5 | 4.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.8 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-26 | 27.8 | 37.8 | -10.0 | -12.1 | -33.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 21-30 | 41.2 | 41.4 | -0.2 | -3.09 | -6.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 36.2 | -0.8 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 15-7 | 68.2 | 37.5 | 30.7 | +12.13 | 55.1 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | both | 14-38 | 26.9 | 36.6 | -9.6 | -17.26 | -33.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-33 | 31.2 | 37.4 | -6.2 | -7.96 | -16.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-27 | 27.0 | 39.0 | -12.0 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-10 | 41.2 | 31.6 | 9.6 | +1.1 | 6.5 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 10-26 | 27.8 | 37.8 | -10.0 | -12.1 | -33.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-39 | 27.8 | 36.2 | -8.4 | -13.96 | -25.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 5-16 | 23.8 | 38.7 | -14.9 | -11.52 | -54.8 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.2 | -35.5 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 35.2 | 6.5 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.7 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.7 | -12.7 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-16 | 36.0 | 26.5 | 9.5 | +0.25 | 1.0 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 14-16 | 46.7 | 41.8 | 4.9 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-23 | 65.2 | 55.0 | 10.2 | +8.8 | 13.3 |  |  | no edge shown yet |
| pin_move | spread | 44-36 | 55.0 | 50.9 | 4.1 | +3.46 | 4.3 |  |  | no edge shown yet |
| pin_move | total | 34-44 | 43.6 | 49.6 | -6.0 | -12.85 | -16.5 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.8 | -0.2 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 24-22 | 52.2 | 48.7 | 3.4 | -0.3 | -0.6 |  |  | no edge shown yet |
| money_delta | total | 17-28 | 37.8 | 45.1 | -7.3 | -12.4 | -27.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-20 | 31.0 | 28.2 | 2.9 | -0.28 | -1.0 |  |  | keep collecting (29/30) |
| pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 71-39 | 64.5 | 59.0 | 5.6 | +0.26 | 0.2 |  |  | no edge shown yet |
| follow_move | spread | 52-40 | 56.5 | 51.0 | 5.5 | +6.95 | 7.6 |  |  | no edge shown yet |
| follow_move | total | 42-58 | 42.0 | 49.1 | -7.1 | -19.5 | -19.5 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | keep collecting (21/30) |
| money_level | moneyline | 80-31 | 72.1 | 68.4 | 3.7 | +2.41 | 2.2 |  |  | no edge shown yet |
| money_level | spread | 62-48 | 56.4 | 50.8 | 5.6 | +8.35 | 7.6 |  |  | no edge shown yet |
| money_level | total | 59-55 | 51.8 | 56.0 | -4.2 | -1.27 | -1.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-73 | 32.4 | 33.5 | -1.1 | -23.37 | -21.6 |  |  | no edge shown yet |
| sharp_gap | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | no edge shown yet |
| sharp_gap | total | 50-63 | 44.2 | 52.9 | -8.6 | -17.62 | -15.6 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-70 | 35.8 | 37.3 | -1.5 | -24.83 | -22.8 |  |  | no edge shown yet |
| money_moving | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | no edge shown yet |
| money_moving | total | 50-63 | 44.2 | 52.9 | -8.6 | -17.56 | -15.5 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.8 | -12.8 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-28 | 45.1 | 48.1 | -3.0 | -7.3 | -14.3 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.9 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.6 | -11.4 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 55.9 | 10.8 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.6 | 1.2 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.2 | -0.5 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.7 | 14.7 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 56-17 | 76.7 | 70.2 | 6.5 | +1.52 | 2.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-22 | 50.0 | 44.7 | 5.3 | -0.06 | -0.1 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-17 | 68.5 | 59.6 | 9.0 | +3.71 | 6.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.3 | 0.5 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 68.8 | 8.7 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-16 | 50.0 | 41.2 | 8.8 | +3.38 | 10.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-16 | 36.0 | 26.5 | 9.5 | +0.25 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-22 | 46.3 | 39.1 | 7.2 | +0.47 | 1.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-11 | 45.0 | 26.5 | 18.5 | +5.25 | 26.2 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | moneyline | 9-12 | 42.9 | 26.5 | 16.3 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_ratio+sharp_gap | moneyline | 12-18 | 40.0 | 29.7 | 10.3 | +1.02 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 32.4 | 5.1 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.9 | -1.6 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.6 | 4.1 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-67 | 33.0 | 34.1 | -1.1 | -23.35 | -23.4 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.8 | 13.9 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-11 | 38.9 | 29.2 | 9.7 | +0.22 | 1.2 |  |  | keep collecting (18/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.7 | 2.3 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 32.1 | 3.2 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 29.3 | 6.0 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.5 | 36.0 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.9 | 20.1 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.7 | 2.3 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-19 | 29.6 | 28.3 | 1.3 | -3.58 | -13.3 |  |  | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 8-10 | 44.4 | 26.5 | 17.9 | +4.57 | 25.4 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | moneyline | 11-16 | 40.7 | 30.0 | 10.7 | +1.34 | 5.0 |  |  | keep collecting (27/30) |
| pin_move+pin_rlm | moneyline | 9-14 | 39.1 | 28.6 | 10.5 | +5.72 | 24.9 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | moneyline | 6-6 | 50.0 | 26.5 | 23.5 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | moneyline | 7-9 | 43.8 | 29.5 | 14.3 | +2.22 | 13.9 |  |  | keep collecting (16/30) |
| pin_move+sharp_gap | moneyline | 15-16 | 48.4 | 38.7 | 9.7 | +6.79 | 21.9 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-6 | 50.0 | 26.5 | 23.5 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 7-11 | 38.9 | 29.2 | 9.7 | +0.22 | 1.2 |  |  | keep collecting (18/30) |
| pin_rlm+sharp_gap | moneyline | 9-20 | 31.0 | 28.2 | 2.9 | -0.28 | -1.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 30.5 | -22.1 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.8 | -9.5 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 33.2 | 9.6 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.5 | -26.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 31.2 | -21.2 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.8 | -12.6 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.8 | 1.6 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.9 | -35.9 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 57.8 | -24.5 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.5 | -73.5 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.4 | -17.7 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 33-22 | 60.0 | 51.2 | 8.8 | +7.69 | 14.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.9 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 48-37 | 56.5 | 50.5 | 6.0 | +6.46 | 7.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 48-37 | 56.5 | 50.5 | 6.0 | +6.46 | 7.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 61-52 | 54.0 | 50.0 | 4.0 | +3.17 | 2.8 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.2 | 7.4 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 13-7 | 65.0 | 49.5 | 15.5 | +4.7 | 23.5 |  |  | keep collecting (20/30) |
| follow_move+money_level | spread | 36-23 | 61.0 | 51.3 | 9.7 | +9.47 | 16.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 35-26 | 57.4 | 50.9 | 6.5 | +5.44 | 8.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 35-26 | 57.4 | 50.9 | 6.5 | +5.44 | 8.9 |  |  | no edge shown yet |
| money_delta+money_level | spread | 11-9 | 55.0 | 49.2 | 5.8 | +1.17 | 5.8 |  |  | keep collecting (20/30) |
| money_delta+money_moving | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.3 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.3 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.4 | -22.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.9 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.4 | 52.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 13-6 | 68.4 | 49.0 | 19.4 | +6.02 | 31.7 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.4 | 52.6 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.0 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.4 | 32.6 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.0 | 14.5 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.2 | 1.8 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.0 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.2 | 1.8 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.4 | 31.6 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.4 | 2.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 22-32 | 40.7 | 54.9 | -14.1 | -11.91 | -22.1 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-33 | 37.7 | 49.2 | -11.4 | -14.74 | -27.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-40 | 36.5 | 51.5 | -15.0 | -19.01 | -30.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | total | 12-18 | 40.0 | 47.1 | -7.1 | -7.09 | -23.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 21-24 | 46.7 | 54.5 | -7.8 | -4.79 | -10.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-44 | 47.0 | 56.0 | -9.0 | -8.58 | -10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-35 | 37.5 | 51.3 | -13.8 | -15.84 | -28.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 41.8 | 4.9 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-43 | 46.9 | 56.2 | -9.3 | -8.41 | -10.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-62 | 44.1 | 52.9 | -8.8 | -17.45 | -15.7 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.8 | -8.8 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.6 | -10.1 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.6 | -10.1 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-15 | 34.8 | 44.3 | -9.5 | -7.57 | -32.9 |  |  | keep collecting (23/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.6 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-39 | 36.1 | 51.6 | -15.5 | -18.84 | -30.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.4 | -18.0 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.2 | -10.7 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.5 | -15.2 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.7 | -24.7 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-18 | 37.9 | 47.3 | -9.3 | -7.98 | -27.5 |  |  | keep collecting (29/30) |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.4 | -29.1 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-34 | 37.0 | 51.3 | -14.3 | -15.67 | -29.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.7 | -1.0 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.6 | -45.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.2 | -43.2 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-9 | 18.2 | 44.4 | -26.2 | -7.11 | -64.7 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.1 | -47.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 47.1 | -47.1 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.0 | -45.0 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.6 | -45.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.3 | -38.4 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-18 | 14.3 | 44.6 | -30.3 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.3 | -2.5 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.2 | -30.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.1 | -13.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.2 | -7.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.2 | 25.4 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.4 | 4.3 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.2 | -41.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.2 | -7.9 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.4 | 4.3 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.2 | -41.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.2 | -41.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.3 | 4.7 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.2 | -41.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 29-39 | 42.6 | 4.6 | -7.5 |  |
| rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 8.9 | 1.7 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.5 | 55.5 |  |
| pin_move | close | 3k+ bets | 118-102 | 53.6 | 1.9 | -1.3 |  |
| pin_move | close | pin $2k+ | 121-103 | 54.0 | 2.4 | -0.3 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.4 | -14.6 |  |
| money_delta | close | 3k+ bets | 51-77 | 39.8 | -1.7 | -14.2 |  |
| money_delta | close | pin $2k+ | 41-69 | 37.3 | -3.2 | -17.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-38 | 26.9 | -9.6 | -27.5 |  |
| pin_rlm | close | pin $2k+ | 15-39 | 27.8 | -8.4 | -25.8 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.5 | 60.8 |  |
| follow_move | close | 3k+ bets | 158-136 | 53.7 | 0.5 | -5.8 |  |
| follow_move | close | pin $2k+ | 130-105 | 55.3 | 1.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.6 | 16.3 |  |
| money_level | close | 3k+ bets | 195-131 | 59.8 | 1.5 | 2.5 |  |
| money_level | close | pin $2k+ | 160-105 | 60.4 | 2.0 | 3.3 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 142-183 | 43.7 | -2.0 | -11.4 |  |
| sharp_gap | close | pin $2k+ | 110-154 | 41.7 | -3.8 | -14.7 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| money_moving | close | 3k+ bets | 146-180 | 44.8 | -2.1 | -11.8 |  |
| money_moving | close | pin $2k+ | 113-151 | 42.8 | -3.5 | -14.7 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-63 | 46.2 | -0.7 | -3.9 |  |
| pin_value | close | pin $2k+ | 55-66 | 45.5 | -1.6 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 61-56 | 52.1 | 2.0 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 51-45 | 53.1 | 2.4 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.0 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.5 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.2 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.0 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.2 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.7 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.1 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.7 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.4 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.4 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.4 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 87-71 | 55.1 | 1.5 | -3.5 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.0 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 103-92 | 52.8 | -1.3 | -2.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 99-90 | 52.4 | -0.8 | -1.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 139-176 | 44.1 | -2.0 | -11.7 |  |
| pin_move+pin_value | close | 3k+ bets | 32-30 | 51.6 | 2.3 | 3.1 |  |
| follow_move+money_level | close | 3k+ bets | 109-71 | 60.6 | 0.8 | -1.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 73-87 | 45.6 | -2.6 | -10.1 |  |
| money_delta+money_moving | close | 3k+ bets | 41-58 | 41.4 | 1.0 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 81-54 | 60.0 | 2.4 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 66-73 | 47.5 | -0.9 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 6.1 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 31-32 | 49.2 | 2.3 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 75-86 | 46.6 | -2.9 | -10.3 |  |
| money_moving+pin_move | close | 3k+ bets | 66-72 | 47.8 | -1.1 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 26-30 | 46.4 | 3.1 | -2.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| money_delta+money_level | close | 3k+ bets | 19-24 | 44.2 | -3.0 | -11.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-20 | 39.4 | -0.7 | -9.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-58 | 40.8 | 0.4 | -9.3 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-19 | 20.8 | -24.3 | -60.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-43 | 31.7 | -8.1 | -28.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 29-39 | 42.6 | 4.6 | -7.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-20 | 37.5 | 4.2 | -4.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-24 | 40.0 | 4.9 | -4.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.8 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 28-32 | 46.7 | 1.9 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | -0.1 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-22 | 40.5 | 4.8 | -4.1 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.8 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.4 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 13-17 | 43.3 | 4.7 | -2.7 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-26 | 25.7 | -12.4 | -38.5 |  |
| money_delta+pin_move | close | 3k+ bets | 19-30 | 38.8 | -2.8 | -10.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.4 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 14-7 | 66.7 | 28.6 | 51.3 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-37 | 26.0 | -11.0 | -35.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-33 | 29.8 | -7.8 | -19.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -14.4 | -40.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-10 | 37.5 | 5.6 | -1.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-26 | 25.7 | -12.4 | -38.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-38 | 26.9 | -9.6 | -27.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 5-15 | 25.0 | -14.3 | -52.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.5 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 6.5 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.7 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 6.0 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 90-72 | 55.6 | 2.2 | -2.1 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.0 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 82-76 | 51.9 | -1.8 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 80-76 | 51.3 | -1.8 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 108-149 | 42.0 | -3.7 | -15.1 |  |
| pin_move+pin_value | close | pin $2k+ | 32-30 | 51.6 | 2.3 | 3.1 |  |
| follow_move+money_level | close | pin $2k+ | 92-56 | 62.2 | 2.2 | 0.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 60-72 | 45.5 | -3.1 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 34-51 | 40.0 | 0.9 | -9.0 |  |
| money_level+pin_move | close | pin $2k+ | 82-55 | 59.9 | 2.4 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 68-74 | 47.9 | -0.4 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.9 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 25-25 | 50.0 | 2.9 | -11.0 |  |
| follow_move+money_moving | close | pin $2k+ | 62-71 | 46.6 | -2.8 | -9.7 |  |
| money_moving+pin_move | close | pin $2k+ | 68-73 | 48.2 | -0.6 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 8.9 | 1.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-17 | 41.4 | 6.3 | -0.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-37 | 24.5 | -13.7 | -40.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | 1.1 | -11.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-18 | 40.0 | 5.2 | -3.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 23-25 | 47.9 | 1.9 | -12.8 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.6 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.3 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 15-17 | 46.9 | 8.6 | 4.7 |  |
| money_delta+money_level | close | pin $2k+ | 15-19 | 44.1 | -2.5 | -11.4 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 33-51 | 39.3 | 0.2 | -10.1 |  |
| follow_move+money_delta | close | pin $2k+ | 22-26 | 45.8 | 3.6 | -0.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-26 | 27.8 | -10.0 | -33.6 |  |
| money_delta+pin_move | close | pin $2k+ | 21-30 | 41.2 | -0.2 | -6.1 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.8 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-6 | 64.7 | 29.3 | 55.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.6 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-38 | 26.9 | -9.6 | -33.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-33 | 31.2 | -6.2 | -16.6 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -12.0 | -35.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-10 | 41.2 | 9.6 | 6.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-26 | 27.8 | -10.0 | -33.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-39 | 27.8 | -8.4 | -25.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 4-14 | 22.2 | -15.9 | -57.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.5 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.5 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.8 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 6.5 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.1 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.7 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.5 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.9 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.4 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.4 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.1 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -1.9 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.3 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.1 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.4 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.7 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.7 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.9 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.3 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.2 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.3 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.4 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -1.9 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.5 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.5 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 2.9 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.8 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.3 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.5 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 23.5 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -73.5 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -73.5 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.9 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.9 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.6 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.3 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.3 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.2 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 29-39 | 42.6 | 4.6 | -7.5 |  |
| rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 8.9 | 1.7 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.5 | 55.5 |  |
| pin_move | close | 3k+ bets | 118-102 | 53.6 | 1.9 | -1.3 |  |
| pin_move | close | pin $2k+ | 121-103 | 54.0 | 2.4 | -0.3 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.4 | -14.6 |  |
| money_delta | close | 3k+ bets | 51-77 | 39.8 | -1.7 | -14.2 |  |
| money_delta | close | pin $2k+ | 41-69 | 37.3 | -3.2 | -17.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-38 | 26.9 | -9.6 | -27.5 |  |
| pin_rlm | close | pin $2k+ | 15-39 | 27.8 | -8.4 | -25.8 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.5 | 60.8 |  |
| follow_move | close | 3k+ bets | 158-136 | 53.7 | 0.5 | -5.8 |  |
| follow_move | close | pin $2k+ | 130-105 | 55.3 | 1.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.6 | 16.3 |  |
| money_level | close | 3k+ bets | 195-131 | 59.8 | 1.5 | 2.5 |  |
| money_level | close | pin $2k+ | 160-105 | 60.4 | 2.0 | 3.3 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 142-183 | 43.7 | -2.0 | -11.4 |  |
| sharp_gap | close | pin $2k+ | 110-154 | 41.7 | -3.8 | -14.7 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| money_moving | close | 3k+ bets | 146-180 | 44.8 | -2.1 | -11.8 |  |
| money_moving | close | pin $2k+ | 113-151 | 42.8 | -3.5 | -14.7 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-63 | 46.2 | -0.7 | -3.9 |  |
| pin_value | close | pin $2k+ | 55-66 | 45.5 | -1.6 | -5.6 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 61-56 | 52.1 | 2.0 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 51-45 | 53.1 | 2.4 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.0 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.6 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.5 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.2 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.2 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.0 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.2 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.7 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.1 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.7 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.4 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.4 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.4 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.1 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.8 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 23.5 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.5 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.4 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 87-71 | 55.1 | 1.5 | -3.5 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.0 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 103-92 | 52.8 | -1.3 | -2.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 99-90 | 52.4 | -0.8 | -1.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 139-176 | 44.1 | -2.0 | -11.7 |  |
| pin_move+pin_value | close | 3k+ bets | 32-30 | 51.6 | 2.3 | 3.1 |  |
| follow_move+money_level | close | 3k+ bets | 109-71 | 60.6 | 0.8 | -1.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 73-87 | 45.6 | -2.6 | -10.1 |  |
| money_delta+money_moving | close | 3k+ bets | 41-58 | 41.4 | 1.0 | -8.3 |  |
| money_level+pin_move | close | 3k+ bets | 81-54 | 60.0 | 2.4 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 66-73 | 47.5 | -0.9 | -3.4 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 6.1 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 31-32 | 49.2 | 2.3 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 75-86 | 46.6 | -2.9 | -10.3 |  |
| money_moving+pin_move | close | 3k+ bets | 66-72 | 47.8 | -1.1 | -5.7 |  |
| follow_move+money_delta | close | 3k+ bets | 26-30 | 46.4 | 3.1 | -2.0 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| money_delta+money_level | close | 3k+ bets | 19-24 | 44.2 | -3.0 | -11.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-20 | 39.4 | -0.7 | -9.1 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-58 | 40.8 | 0.4 | -9.3 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-19 | 20.8 | -24.3 | -60.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-43 | 31.7 | -8.1 | -28.6 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-45 | 31.8 | -7.4 | -27.8 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 29-39 | 42.6 | 4.6 | -7.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-20 | 37.5 | 4.2 | -4.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-24 | 40.0 | 4.9 | -4.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.8 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 28-32 | 46.7 | 1.9 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | -0.1 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-22 | 40.5 | 4.8 | -4.1 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.8 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.4 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 13-17 | 43.3 | 4.7 | -2.7 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-26 | 25.7 | -12.4 | -38.5 |  |
| money_delta+pin_move | close | 3k+ bets | 19-30 | 38.8 | -2.8 | -10.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.4 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 14-7 | 66.7 | 28.6 | 51.3 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-37 | 26.0 | -11.0 | -35.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-33 | 29.8 | -7.8 | -19.8 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -14.4 | -40.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-10 | 37.5 | 5.6 | -1.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-26 | 25.7 | -12.4 | -38.5 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-38 | 26.9 | -9.6 | -27.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 5-15 | 25.0 | -14.3 | -52.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.5 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 6.5 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.7 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 6.0 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 90-72 | 55.6 | 2.2 | -2.1 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.0 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 82-76 | 51.9 | -1.8 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 80-76 | 51.3 | -1.8 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 108-149 | 42.0 | -3.7 | -15.1 |  |
| pin_move+pin_value | close | pin $2k+ | 32-30 | 51.6 | 2.3 | 3.1 |  |
| follow_move+money_level | close | pin $2k+ | 92-56 | 62.2 | 2.2 | 0.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 60-72 | 45.5 | -3.1 | -10.6 |  |
| money_delta+money_moving | close | pin $2k+ | 34-51 | 40.0 | 0.9 | -9.0 |  |
| money_level+pin_move | close | pin $2k+ | 82-55 | 59.9 | 2.4 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 68-74 | 47.9 | -0.4 | -2.4 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.9 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 25-25 | 50.0 | 2.9 | -11.0 |  |
| follow_move+money_moving | close | pin $2k+ | 62-71 | 46.6 | -2.8 | -9.7 |  |
| money_moving+pin_move | close | pin $2k+ | 68-73 | 48.2 | -0.6 | -4.7 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 8.9 | 1.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-17 | 41.4 | 6.3 | -0.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-37 | 24.5 | -13.7 | -40.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | 1.1 | -11.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-18 | 40.0 | 5.2 | -3.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-38 | 24.0 | -13.9 | -41.9 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 23-25 | 47.9 | 1.9 | -12.8 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.6 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.3 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 15-17 | 46.9 | 8.6 | 4.7 |  |
| money_delta+money_level | close | pin $2k+ | 15-19 | 44.1 | -2.5 | -11.4 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 33-51 | 39.3 | 0.2 | -10.1 |  |
| follow_move+money_delta | close | pin $2k+ | 22-26 | 45.8 | 3.6 | -0.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-26 | 27.8 | -10.0 | -33.6 |  |
| money_delta+pin_move | close | pin $2k+ | 21-30 | 41.2 | -0.2 | -6.1 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.8 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-6 | 64.7 | 29.3 | 55.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.6 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-38 | 26.9 | -9.6 | -33.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-33 | 31.2 | -6.2 | -16.6 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -12.0 | -35.4 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-10 | 41.2 | 9.6 | 6.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-26 | 27.8 | -10.0 | -33.6 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-39 | 27.8 | -8.4 | -25.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 4-14 | 22.2 | -15.9 | -57.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.5 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.5 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.8 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 6.5 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.1 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.7 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.5 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.9 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.4 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.4 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.1 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -1.9 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.3 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.1 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.4 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.7 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.7 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.9 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.3 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.2 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.3 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.4 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.5 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -1.9 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.5 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.1 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.5 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 2.9 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 6.8 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.5 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.3 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.5 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 23.5 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -73.5 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -73.5 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.9 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.9 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.6 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.3 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.3 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.5 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.2 | -100.0 | 1.0 |
