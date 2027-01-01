# NCAAF scorecard

Generated 2027-01-01 07:09 UTC. 116 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 116 on or after it (forward).**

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
sample ran **52.6% favourites** (n=116) and **58.6% overs** (n=116) and **73.9% moneyline favourites** (n=115).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=116 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 29.1 | 10.9 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 95-88 | 51.9 | 51.6 | 0.3 | -5.27 | -2.9 | 0.3 | 45.9 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.2 | -10.2 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.0 | 3.8 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.6 | 0.8 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.1 | 7.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 29.1 | 10.9 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.7 | -6.3 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 47-35 | 57.3 | 54.1 | 3.2 | +3.77 | 4.6 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 49.0 | -5.0 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.7 | -15.6 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.1 | 2.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.6 | -58.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-25 | 39.0 | 38.9 | 0.1 | +2.9 | 7.1 | 1.81 | 56.1 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.8 | 3.1 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.2 | -15.2 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 26.1 | 11.4 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.2 | -10.7 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.4 | -41.4 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.6 | 41.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.6 | 41.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 32-40 | 44.4 | 37.8 | 6.6 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 122-105 | 53.7 | 51.5 | 2.3 | -1.71 | -0.8 |  |  | no edge shown yet |
| money_delta | both | 54-82 | 39.7 | 41.3 | -1.6 | -20.0 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 15-40 | 27.3 | 35.8 | -8.5 | -14.96 | -27.2 |  |  | DROP: below break-even |
| follow_move | both | 168-139 | 54.7 | 53.3 | 1.4 | -12.2 | -4.0 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 205-136 | 60.1 | 58.5 | 1.6 | +10.2 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 148-192 | 43.5 | 45.5 | -2.0 | -40.08 | -11.8 |  |  | no edge shown yet |
| money_moving | both | 152-189 | 44.6 | 46.7 | -2.2 | -41.48 | -12.2 |  |  | DROP: below break-even |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.9 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 61-57 | 51.7 | 49.9 | 1.8 | -4.49 | -3.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.8 | 3.4 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.1 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 91-73 | 55.5 | 53.2 | 2.3 | -3.47 | -2.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 108-96 | 52.9 | 54.1 | -1.2 | -3.78 | -1.9 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 104-94 | 52.5 | 53.3 | -0.7 | -1.98 | -1.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 145-185 | 43.9 | 46.0 | -2.0 | -39.89 | -12.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 116-73 | 61.4 | 59.9 | 1.5 | -0.7 | -0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 78-90 | 46.4 | 48.1 | -1.7 | -14.23 | -8.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 43-61 | 41.3 | 40.1 | 1.2 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+pin_move | both | 82-55 | 59.9 | 57.6 | 2.3 | +1.47 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 68-75 | 47.6 | 48.1 | -0.6 | -4.39 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.4 | 5.9 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 31-33 | 48.4 | 46.5 | 1.9 | -8.36 | -13.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 80-89 | 47.3 | 49.4 | -2.1 | -14.6 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 68-74 | 47.9 | 48.6 | -0.7 | -7.64 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.4 | 4.9 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 20-25 | 44.4 | 47.4 | -2.9 | -4.89 | -10.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 40.1 | -0.1 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 42-61 | 40.8 | 40.1 | 0.6 | -9.86 | -9.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.6 | -25.6 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.6 | -7.8 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.8 | 6.6 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.6 | 5.6 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.5 | 6.0 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.6 | -11.6 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 28-33 | 45.9 | 44.4 | 1.5 | -9.1 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.1 | 0.2 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 35.1 | 5.9 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.3 | -4.4 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.9 | -7.6 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.5 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 38.1 | 9.0 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.7 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.3 | -10.3 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.5 | 0.8 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 36.1 | -0.6 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.9 | 31.7 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-39 | 26.4 | 36.2 | -9.8 | -18.26 | -34.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 37.0 | -6.4 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.5 | -12.2 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 31.0 | 7.9 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.3 | -10.3 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-40 | 27.3 | 35.8 | -8.5 | -14.96 | -27.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 5-16 | 23.8 | 38.5 | -14.7 | -11.52 | -54.8 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.2 | -35.5 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.9 | 6.8 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.7 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.8 | -12.8 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 26.1 | 8.5 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 42.0 | 4.7 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.6 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 50.9 | 4.7 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 34-45 | 43.0 | 49.5 | -6.4 | -13.85 | -17.5 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.4 | 0.2 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 25-23 | 52.1 | 48.7 | 3.4 | -0.42 | -0.9 |  |  | no edge shown yet |
| money_delta | total | 17-29 | 37.0 | 45.5 | -8.5 | -13.4 | -29.1 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-21 | 30.0 | 27.7 | 2.3 | -1.28 | -4.3 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 72-40 | 64.3 | 59.0 | 5.3 | -0.39 | -0.3 |  |  | no edge shown yet |
| follow_move | spread | 54-40 | 57.4 | 50.9 | 6.5 | +8.7 | 9.3 |  |  | no edge shown yet |
| follow_move | total | 42-59 | 41.6 | 49.2 | -7.6 | -20.5 | -20.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 82-31 | 72.6 | 68.8 | 3.7 | +3.37 | 3.0 |  |  | no edge shown yet |
| money_level | spread | 63-49 | 56.2 | 50.8 | 5.5 | +8.22 | 7.3 |  |  | no edge shown yet |
| money_level | total | 60-56 | 51.7 | 55.9 | -4.2 | -1.39 | -1.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-75 | 31.8 | 33.0 | -1.2 | -25.37 | -23.1 |  |  | no edge shown yet |
| sharp_gap | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | no edge shown yet |
| sharp_gap | total | 51-64 | 44.3 | 52.9 | -8.6 | -17.74 | -15.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-72 | 35.1 | 36.9 | -1.7 | -26.83 | -24.2 |  |  | no edge shown yet |
| money_moving | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | no edge shown yet |
| money_moving | total | 51-64 | 44.3 | 52.9 | -8.6 | -17.68 | -15.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.5 | -12.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 48.0 | -3.8 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.8 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.5 | -11.4 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.0 | 10.7 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.9 | 0.8 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.0 | -0.4 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 57-17 | 77.0 | 70.7 | 6.3 | +1.87 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.2 | 4.7 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.1 | 8.1 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.4 | 0.4 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.1 | 8.4 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.6 | 7.9 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 26.1 | 8.5 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.6 | 6.6 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 26.1 | 16.8 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 26.1 | 14.8 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.1 | 7.2 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 32.1 | 5.4 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.7 | -1.3 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-69 | 32.4 | 33.6 | -1.2 | -25.35 | -24.9 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.5 | 14.2 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.6 | 8.2 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.3 | 2.7 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.7 | 3.6 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.1 | 36.4 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.5 | 20.5 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.3 | 2.7 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-20 | 28.6 | 27.8 | 0.8 | -4.58 | -16.4 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 26.1 | 16.0 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.5 | 9.8 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 28.1 | 9.4 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 26.1 | 20.1 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.9 | 12.3 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 38.0 | 8.8 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 26.1 | 20.1 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.6 | 8.2 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-21 | 30.0 | 27.7 | 2.3 | -1.28 | -4.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 30.1 | -21.7 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.4 | -9.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.9 | 9.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.1 | -26.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.9 | -20.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.4 | -12.3 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.4 | 1.9 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.7 | -35.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.9 | -73.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.1 | -17.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.1 | 9.6 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.9 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.33 | 7.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.33 | 7.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.2 | 7.5 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.4 | 17.3 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-23 | 61.7 | 51.3 | 10.4 | +10.34 | 17.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-26 | 58.1 | 50.9 | 7.1 | +6.31 | 10.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-26 | 58.1 | 50.9 | 7.1 | +6.31 | 10.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 11-9 | 55.0 | 49.2 | 5.8 | +1.17 | 5.8 |  |  | keep collecting (20/30) |
| money_delta+money_moving | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.4 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.4 | -22.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.9 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.4 | 52.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 49.0 | 21.0 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.4 | 52.6 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.0 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.4 | 32.6 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.0 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.3 | 35.1 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.4 | 2.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 22-33 | 40.0 | 54.9 | -14.9 | -12.91 | -23.5 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-33 | 37.7 | 49.2 | -11.5 | -14.74 | -27.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-41 | 35.9 | 51.6 | -15.7 | -20.01 | -31.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.5 | -8.8 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 21-24 | 46.7 | 54.4 | -7.7 | -4.79 | -10.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 40-45 | 47.1 | 56.0 | -8.9 | -8.7 | -10.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-35 | 37.5 | 51.2 | -13.7 | -15.84 | -28.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 42.0 | 4.7 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 39-44 | 47.0 | 56.1 | -9.1 | -8.53 | -10.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 50-63 | 44.2 | 53.0 | -8.7 | -17.57 | -15.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.6 | -8.6 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.5 | -10.0 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.5 | -10.0 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 45.0 | -11.6 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.5 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-40 | 35.5 | 51.7 | -16.2 | -19.84 | -32.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.5 | -18.1 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.1 | -10.6 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 51.0 | -17.6 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.8 | -24.8 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.7 | -11.0 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.5 | -29.2 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-34 | 37.0 | 51.3 | -14.2 | -15.67 | -29.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.8 | -1.1 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.7 | -45.7 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.3 | -43.3 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.7 | -29.0 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.1 | -47.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.3 | -48.3 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.1 | -45.1 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.7 | -45.7 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.1 | -3.8 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.4 | -30.3 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.1 | -13.8 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.4 | -8.0 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.4 | 25.3 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.5 | 4.1 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.4 | -41.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.4 | -8.0 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.5 | 4.1 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.4 | -41.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.4 | -41.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.2 | 4.8 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 2-3 | 40.0 | 29.1 | 10.9 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 95-88 | 51.9 | 51.6 | 0.3 | -5.27 | -2.9 | 0.3 | 45.9 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.2 | -10.2 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.0 | 3.8 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.2 | -46.2 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.6 | 0.8 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.1 | 7.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.7 | -7.1 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 29.1 | 10.9 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.1 | 7.9 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.7 | -2.2 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.7 | -6.3 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 47-35 | 57.3 | 54.1 | 3.2 | +3.77 | 4.6 | 0.5 | 51.2 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 49.0 | -5.0 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.7 | -15.6 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.1 | 2.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 58.6 | -58.6 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 16-25 | 39.0 | 38.9 | 0.1 | +2.9 | 7.1 | 1.81 | 56.1 | no edge shown yet |
| consensus_gap | spread | 12-9 | 57.1 | 49.4 | 7.8 | +1.54 | 7.3 | 0.24 | 47.6 | keep collecting (21/30) |
| consensus_gap | total | 11-13 | 45.8 | 50.0 | -4.2 | -3.1 | -12.9 | 0.46 | 50.0 | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -1.5 | -50.0 | -2.67 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-4 | 42.9 | 39.8 | 3.1 | -1.06 | -15.1 | -0.33 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 3-7 | 30.0 | 45.2 | -15.2 | -2.05 | -20.5 | 1.92 | 50.0 | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-5 | 37.5 | 26.1 | 11.4 | +6.02 | 75.2 | 1.19 | 62.5 | keep collecting (8/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.2 | -10.7 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
| money_delta+money_level | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+sharp_gap | moneyline | 2-5 | 28.6 | 46.6 | -18.0 | -4.46 | -63.7 | -2.49 | 14.3 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | moneyline | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.5 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.21 | -5.3 | 1.5 | 75.0 | keep collecting (4/30) |
| money_level+sharp_gap | total | 3-2 | 60.0 | 51.7 | 8.3 | +0.74 | 14.8 | 1.2 | 60.0 | redundant -- identical record to money_level alone, not independent confirmation |
| consensus_gap+follow_move | total | 0-2 | 0.0 | 41.4 | -41.4 | -2.0 | -100.0 | 1.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+money_level | total | 1-0 | 100.0 | 58.6 | 41.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+sharp_gap | total | 1-0 | 100.0 | 58.6 | 41.4 | +0.95 | 95.2 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_value | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 32-40 | 44.4 | 37.8 | 6.6 | -2.88 | -4.0 |  |  | no edge shown yet |
| pin_move | both | 122-105 | 53.7 | 51.5 | 2.3 | -1.71 | -0.8 |  |  | no edge shown yet |
| money_delta | both | 54-82 | 39.7 | 41.3 | -1.6 | -20.0 | -14.7 |  |  | DROP: below break-even |
| pin_rlm | both | 15-40 | 27.3 | 35.8 | -8.5 | -14.96 | -27.2 |  |  | DROP: below break-even |
| follow_move | both | 168-139 | 54.7 | 53.3 | 1.4 | -12.2 | -4.0 |  |  | no edge shown yet |
| rlm_ratio | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 205-136 | 60.1 | 58.5 | 1.6 | +10.2 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 148-192 | 43.5 | 45.5 | -2.0 | -40.08 | -11.8 |  |  | no edge shown yet |
| money_moving | both | 152-189 | 44.6 | 46.7 | -2.2 | -41.48 | -12.2 |  |  | DROP: below break-even |
| pin_value | both | 55-67 | 45.1 | 46.9 | -1.9 | -7.73 | -6.3 |  |  | no edge shown yet |
| consensus_gap | both | 61-57 | 51.7 | 49.9 | 1.8 | -4.49 | -3.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 24-18 | 57.1 | 53.8 | 3.4 | -2.06 | -4.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 28-11 | 71.8 | 53.0 | 18.8 | +10.39 | 26.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.8 | 2.1 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 91-73 | 55.5 | 53.2 | 2.3 | -3.47 | -2.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 18-23 | 43.9 | 50.0 | -6.1 | -7.07 | -17.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 108-96 | 52.9 | 54.1 | -1.2 | -3.78 | -1.9 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 104-94 | 52.5 | 53.3 | -0.7 | -1.98 | -1.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 145-185 | 43.9 | 46.0 | -2.0 | -39.89 | -12.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-31 | 50.8 | 49.2 | 1.6 | +0.91 | 1.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 116-73 | 61.4 | 59.9 | 1.5 | -0.7 | -0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 78-90 | 46.4 | 48.1 | -1.7 | -14.23 | -8.5 |  |  | no edge shown yet |
| money_delta+money_moving | both | 43-61 | 41.3 | 40.1 | 1.2 | -8.96 | -8.6 |  |  | no edge shown yet |
| money_level+pin_move | both | 82-55 | 59.9 | 57.6 | 2.3 | +1.47 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 68-75 | 47.6 | 48.1 | -0.6 | -4.39 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.4 | 5.9 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 31-33 | 48.4 | 46.5 | 1.9 | -8.36 | -13.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 80-89 | 47.3 | 49.4 | -2.1 | -14.6 | -8.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 68-74 | 47.9 | 48.6 | -0.7 | -7.64 | -5.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 29-31 | 48.3 | 43.4 | 4.9 | +1.03 | 1.7 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 20-25 | 44.4 | 47.4 | -2.9 | -4.89 | -10.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-21 | 40.0 | 40.1 | -0.1 | -2.63 | -7.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 42-61 | 40.8 | 40.1 | 0.6 | -9.86 | -9.6 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 5-20 | 20.0 | 45.6 | -25.6 | -15.44 | -61.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_ratio | both | 21-45 | 31.8 | 39.6 | -7.8 | -18.65 | -28.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 22-47 | 31.9 | 39.0 | -7.1 | -18.97 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 32-40 | 44.4 | 37.8 | 6.6 | -2.88 | -4.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 32.6 | 5.6 | -1.12 | -3.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-25 | 40.5 | 34.5 | 6.0 | -1.49 | -3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.6 | -11.6 | -5.68 | -47.3 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 28-33 | 45.9 | 44.4 | 1.5 | -9.1 | -14.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.1 | 0.2 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-23 | 41.0 | 35.1 | 5.9 | -1.17 | -3.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 24-25 | 49.0 | 53.3 | -4.4 | -3.98 | -8.1 |  |  | no edge shown yet |
| money_moving+pin_value | both | 24-37 | 39.3 | 46.9 | -7.6 | -15.64 | -25.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 26-37 | 41.3 | 46.5 | -5.2 | -10.51 | -16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-18 | 47.1 | 38.1 | 9.0 | +1.38 | 4.1 |  |  | no edge shown yet |
| money_delta+pin_value | both | 7-19 | 26.9 | 43.7 | -16.8 | -12.86 | -49.5 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | both | 10-27 | 27.0 | 37.3 | -10.3 | -13.1 | -35.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 22-30 | 42.3 | 41.5 | 0.8 | -2.22 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-20 | 35.5 | 36.1 | -0.6 | -2.44 | -7.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 16-7 | 69.6 | 37.9 | 31.7 | +13.01 | 56.5 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | both | 14-39 | 26.4 | 36.2 | -9.8 | -18.26 | -34.5 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 15-34 | 30.6 | 37.0 | -6.4 | -8.96 | -18.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 10-28 | 26.3 | 38.5 | -12.2 | -14.1 | -37.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 7-11 | 38.9 | 31.0 | 7.9 | +0.1 | 0.5 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_ratio | both | 10-27 | 27.0 | 37.3 | -10.3 | -13.1 | -35.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 15-40 | 27.3 | 35.8 | -8.5 | -14.96 | -27.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 5-16 | 23.8 | 38.5 | -14.7 | -11.52 | -54.8 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | both | 1-12 | 7.7 | 43.2 | -35.5 | -11.07 | -85.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 5-7 | 41.7 | 34.9 | 6.8 | -1.9 | -15.8 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | both | 7-11 | 38.9 | 39.7 | -0.8 | -1.12 | -6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.5 | 14.6 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 3-7 | 30.0 | 42.8 | -12.8 | -4.06 | -40.6 |  |  | keep collecting (10/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 26.1 | 8.5 | -0.75 | -2.9 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 14-16 | 46.7 | 42.0 | 4.7 | -3.04 | -10.1 |  |  | no edge shown yet |
| pin_move | moneyline | 43-24 | 64.2 | 54.6 | 9.5 | +7.8 | 11.6 |  |  | no edge shown yet |
| pin_move | spread | 45-36 | 55.6 | 50.9 | 4.7 | +4.34 | 5.4 |  |  | no edge shown yet |
| pin_move | total | 34-45 | 43.0 | 49.5 | -6.4 | -13.85 | -17.5 |  |  | DROP: below break-even |
| money_delta | moneyline | 12-30 | 28.6 | 28.4 | 0.2 | -6.18 | -14.7 |  |  | no edge shown yet |
| money_delta | spread | 25-23 | 52.1 | 48.7 | 3.4 | -0.42 | -0.9 |  |  | no edge shown yet |
| money_delta | total | 17-29 | 37.0 | 45.5 | -8.5 | -13.4 | -29.1 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 9-21 | 30.0 | 27.7 | 2.3 | -1.28 | -4.3 |  |  | no edge shown yet |
| pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | keep collecting (8/30) |
| pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 72-40 | 64.3 | 59.0 | 5.3 | -0.39 | -0.3 |  |  | no edge shown yet |
| follow_move | spread | 54-40 | 57.4 | 50.9 | 6.5 | +8.7 | 9.3 |  |  | no edge shown yet |
| follow_move | total | 42-59 | 41.6 | 49.2 | -7.6 | -20.5 | -20.3 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | keep collecting (22/30) |
| money_level | moneyline | 82-31 | 72.6 | 68.8 | 3.7 | +3.37 | 3.0 |  |  | no edge shown yet |
| money_level | spread | 63-49 | 56.2 | 50.8 | 5.5 | +8.22 | 7.3 |  |  | no edge shown yet |
| money_level | total | 60-56 | 51.7 | 55.9 | -4.2 | -1.39 | -1.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-75 | 31.8 | 33.0 | -1.2 | -25.37 | -23.1 |  |  | no edge shown yet |
| sharp_gap | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | no edge shown yet |
| sharp_gap | total | 51-64 | 44.3 | 52.9 | -8.6 | -17.74 | -15.4 |  |  | DROP: below break-even |
| money_moving | moneyline | 39-72 | 35.1 | 36.9 | -1.7 | -26.83 | -24.2 |  |  | no edge shown yet |
| money_moving | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | no edge shown yet |
| money_moving | total | 51-64 | 44.3 | 52.9 | -8.6 | -17.68 | -15.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.5 | -12.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 29-26 | 52.7 | 49.9 | 2.9 | -0.97 | -1.8 |  |  | no edge shown yet |
| pin_value | total | 23-29 | 44.2 | 48.0 | -3.8 | -8.3 | -16.0 |  |  | no edge shown yet |
| consensus_gap | moneyline | 30-32 | 48.4 | 49.2 | -0.8 | -6.6 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.5 | -11.4 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 16-8 | 66.7 | 56.0 | 10.7 | +1.0 | 4.2 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.9 | 0.8 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 15-21 | 41.7 | 42.0 | -0.4 | -10.36 | -28.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 13-6 | 68.4 | 53.8 | 14.6 | +2.25 | 11.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 57-17 | 77.0 | 70.7 | 6.3 | +1.87 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-23 | 48.9 | 44.2 | 4.7 | -1.06 | -2.4 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 37-18 | 67.3 | 59.1 | 8.1 | +2.71 | 4.9 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.4 | 0.4 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.1 | 8.4 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-17 | 48.5 | 40.6 | 7.9 | +2.38 | 7.2 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 26.1 | 8.5 | -0.75 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 19-23 | 45.2 | 38.6 | 6.6 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-12 | 42.9 | 26.1 | 16.8 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 9-13 | 40.9 | 26.1 | 14.8 | +3.25 | 14.8 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 12-19 | 38.7 | 29.2 | 9.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.1 | 7.2 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 3-5 | 37.5 | 32.1 | 5.4 | -1.68 | -21.0 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | moneyline | 12-21 | 36.4 | 37.7 | -1.3 | -11.1 | -33.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 33-69 | 32.4 | 33.6 | -1.2 | -25.35 | -24.9 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 7-8 | 46.7 | 32.5 | 14.2 | +4.03 | 26.8 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 7-12 | 36.8 | 28.6 | 8.2 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| money_delta+money_moving | moneyline | 12-28 | 30.0 | 27.3 | 2.7 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 6-11 | 35.3 | 31.7 | 3.6 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | +2.1 | 12.4 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.1 | 36.4 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 7-7 | 50.0 | 29.5 | 20.5 | +5.03 | 35.9 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 12-28 | 30.0 | 27.3 | 2.7 | -4.18 | -10.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 8-20 | 28.6 | 27.8 | 0.8 | -4.58 | -16.4 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | moneyline | 8-11 | 42.1 | 26.1 | 16.0 | +3.57 | 18.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 11-17 | 39.3 | 29.5 | 9.8 | +0.34 | 1.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | moneyline | 9-15 | 37.5 | 28.1 | 9.4 | +4.72 | 19.7 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 6-7 | 46.2 | 26.1 | 20.1 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 7-10 | 41.2 | 28.9 | 12.3 | +1.22 | 7.2 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 15-17 | 46.9 | 38.0 | 8.8 | +5.79 | 18.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-7 | 46.2 | 26.1 | 20.1 | +3.22 | 24.8 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 7-12 | 36.8 | 28.6 | 8.2 | -0.78 | -4.1 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 9-21 | 30.0 | 27.7 | 2.3 | -1.28 | -4.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 1-11 | 8.3 | 30.1 | -21.7 | -10.0 | -83.3 |  |  | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.4 | -9.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.9 | 9.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.1 | -26.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.9 | -20.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.4 | -12.3 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 3-6 | 33.3 | 31.4 | 1.9 | -2.68 | -29.8 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.7 | -35.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.9 | -73.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.1 | -17.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.2 | 28.8 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 34-22 | 60.7 | 51.1 | 9.6 | +8.56 | 15.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-9 | 57.1 | 50.9 | 6.3 | +1.42 | 6.8 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.33 | 7.3 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 49-38 | 56.3 | 50.5 | 5.8 | +6.33 | 7.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 62-53 | 53.9 | 50.1 | 3.8 | +3.04 | 2.6 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 17-12 | 58.6 | 51.2 | 7.5 | +2.72 | 9.4 |  |  | keep collecting (29/30) |
| follow_move+money_delta | spread | 14-7 | 66.7 | 49.4 | 17.3 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| follow_move+money_level | spread | 37-23 | 61.7 | 51.3 | 10.4 | +10.34 | 17.2 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 36-26 | 58.1 | 50.9 | 7.1 | +6.31 | 10.2 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 36-26 | 58.1 | 50.9 | 7.1 | +6.31 | 10.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 11-9 | 55.0 | 49.2 | 5.8 | +1.17 | 5.8 |  |  | keep collecting (20/30) |
| money_delta+money_moving | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.46 | 5.1 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | spread | 19-14 | 57.6 | 48.8 | 8.8 | +3.31 | 10.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 4-5 | 44.4 | 50.3 | -5.8 | -1.37 | -15.2 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 7-9 | 43.8 | 49.4 | -5.6 | -2.74 | -17.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.4 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.6 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 9-7 | 56.2 | 49.0 | 7.2 | +0.91 | 5.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.4 | -22.4 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.4 | -27.4 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 5-4 | 55.6 | 49.1 | 6.4 | +0.48 | 5.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 14-10 | 58.3 | 50.9 | 7.5 | +2.01 | 8.4 |  |  | keep collecting (24/30) |
| money_moving+pin_value | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| pin_value+sharp_gap | spread | 14-9 | 60.9 | 50.1 | 10.8 | +3.07 | 13.3 |  |  | keep collecting (23/30) |
| money_level+pin_move | spread | 30-22 | 57.7 | 51.4 | 6.3 | +4.96 | 9.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 32-23 | 58.2 | 50.8 | 7.4 | +5.66 | 10.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.4 | 52.6 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 14-6 | 70.0 | 49.0 | 21.0 | +6.9 | 34.5 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 5-0 | 100.0 | 47.4 | 52.6 | +4.46 | 89.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | spread | 5-7 | 41.7 | 48.7 | -7.0 | -2.6 | -21.7 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 4-1 | 80.0 | 47.4 | 32.6 | +2.58 | 51.6 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | spread | 5-3 | 62.5 | 48.1 | 14.4 | +1.46 | 18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.5 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.9 | -6.0 | -1.32 | -18.9 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.32 | -5.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 5-1 | 83.3 | 48.3 | 35.1 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.4 | 2.6 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 2-2 | 50.0 | 48.7 | 1.3 | -0.2 | -4.9 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| follow_move+money_level | total | 22-33 | 40.0 | 54.9 | -14.9 | -12.91 | -23.5 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-33 | 37.7 | 49.2 | -11.5 | -14.74 | -27.8 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-41 | 35.9 | 51.6 | -15.7 | -20.01 | -31.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | total | 12-19 | 38.7 | 47.5 | -8.8 | -8.09 | -26.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 21-24 | 46.7 | 54.4 | -7.7 | -4.79 | -10.7 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 40-45 | 47.1 | 56.0 | -8.9 | -8.7 | -10.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-35 | 37.5 | 51.2 | -13.7 | -15.84 | -28.3 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 14-16 | 46.7 | 42.0 | 4.7 | -3.04 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 39-44 | 47.0 | 56.1 | -9.1 | -8.53 | -10.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 50-63 | 44.2 | 53.0 | -8.7 | -17.57 | -15.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 58.6 | -8.6 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 55.5 | -10.0 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 55.5 | -10.0 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 8-16 | 33.3 | 45.0 | -11.6 | -8.57 | -35.7 |  |  | keep collecting (24/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.0 | -13.5 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-40 | 35.5 | 51.7 | -16.2 | -19.84 | -32.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.5 | -18.1 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.1 | -10.6 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-12 | 33.3 | 51.0 | -17.6 | -6.6 | -36.6 |  |  | keep collecting (18/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.8 | -24.8 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-19 | 36.7 | 47.7 | -11.0 | -8.98 | -29.9 |  |  | DROP: below break-even |
| money_delta+pin_move | total | 2-13 | 13.3 | 42.5 | -29.2 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-34 | 37.0 | 51.3 | -14.2 | -15.67 | -29.0 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 42.8 | -1.1 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.7 | -45.7 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 43.3 | -43.3 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-10 | 16.7 | 45.7 | -29.0 | -8.11 | -67.6 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 47.1 | -47.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-10 | 0.0 | 48.3 | -48.3 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 45.1 | -45.1 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.7 | -45.7 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 44.4 | -38.5 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-19 | 13.6 | 45.3 | -31.7 | -16.25 | -73.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-17 | 43.3 | 47.1 | -3.8 | -5.25 | -17.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 41.4 | -30.3 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 47.1 | -13.8 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 41.4 | -8.0 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 41.4 | 25.3 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 42.5 | 4.1 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 41.4 | -41.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 41.4 | -8.0 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 42.5 | 4.1 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 41.4 | -41.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 41.4 | -41.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.2 | 4.8 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 41.4 | -41.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 4.9 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.2 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| pin_move | close | 3k+ bets | 119-104 | 53.4 | 1.7 | -1.8 |  |
| pin_move | close | pin $2k+ | 122-105 | 53.7 | 2.3 | -0.8 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.6 | -14.6 |  |
| money_delta | close | 3k+ bets | 52-79 | 39.7 | -1.9 | -14.7 |  |
| money_delta | close | pin $2k+ | 42-69 | 37.8 | -2.5 | -16.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-39 | 26.4 | -9.8 | -28.9 |  |
| pin_rlm | close | pin $2k+ | 15-40 | 27.3 | -8.5 | -27.2 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 161-138 | 53.8 | 0.6 | -5.7 |  |
| follow_move | close | pin $2k+ | 131-106 | 55.3 | 1.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.5 | 16.3 |  |
| money_level | close | 3k+ bets | 199-133 | 59.9 | 1.5 | 2.6 |  |
| money_level | close | pin $2k+ | 162-106 | 60.4 | 1.9 | 3.4 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 144-187 | 43.5 | -2.0 | -11.8 |  |
| sharp_gap | close | pin $2k+ | 111-156 | 41.6 | -3.7 | -14.9 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| money_moving | close | 3k+ bets | 148-184 | 44.6 | -2.2 | -12.2 |  |
| money_moving | close | pin $2k+ | 114-153 | 42.7 | -3.5 | -14.9 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.1 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.9 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 61-56 | 52.1 | 2.0 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 51-45 | 53.1 | 2.4 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.2 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.5 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.2 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.8 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.8 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.6 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.6 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.4 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 88-72 | 55.0 | 1.6 | -3.6 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 105-94 | 52.8 | -1.3 | -2.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 101-92 | 52.3 | -0.9 | -1.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 141-180 | 43.9 | -2.1 | -12.2 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 111-72 | 60.7 | 0.8 | -1.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 74-89 | 45.4 | -2.7 | -10.7 |  |
| money_delta+money_moving | close | 3k+ bets | 41-59 | 41.0 | 0.5 | -9.2 |  |
| money_level+pin_move | close | 3k+ bets | 81-54 | 60.0 | 2.4 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 66-74 | 47.1 | -1.1 | -4.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.9 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 31-32 | 49.2 | 2.4 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 76-88 | 46.3 | -3.1 | -10.8 |  |
| money_moving+pin_move | close | 3k+ bets | 66-73 | 47.5 | -1.2 | -6.4 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 2.9 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 19-25 | 43.2 | -4.2 | -13.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.3 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-59 | 40.4 | -0.1 | -10.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.6 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -9.0 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 4.9 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.5 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.3 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.6 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 28-32 | 46.7 | 2.0 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.2 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.1 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.4 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.4 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.6 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.7 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.3 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 29.8 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-38 | 25.5 | -11.1 | -36.5 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -8.1 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.6 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.0 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.6 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-39 | 26.4 | -9.8 | -28.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 5-15 | 25.0 | -14.1 | -52.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.5 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 6.8 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.8 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.9 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 91-73 | 55.5 | 2.3 | -2.1 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 83-77 | 51.9 | -1.8 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 81-77 | 51.3 | -1.8 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 109-151 | 41.9 | -3.7 | -15.4 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 92-56 | 62.2 | 2.1 | 0.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 60-73 | 45.1 | -3.2 | -11.3 |  |
| money_delta+money_moving | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| money_level+pin_move | close | pin $2k+ | 82-55 | 59.9 | 2.3 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 68-75 | 47.6 | -0.6 | -3.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.7 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 25-25 | 50.0 | 3.0 | -11.0 |  |
| follow_move+money_moving | close | pin $2k+ | 62-72 | 46.3 | -2.9 | -10.3 |  |
| money_moving+pin_move | close | pin $2k+ | 68-74 | 47.9 | -0.7 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.2 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.4 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.8 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.3 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.4 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 23-25 | 47.9 | 2.0 | -12.8 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.6 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.0 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 15-19 | 44.1 | -2.4 | -11.4 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 33-51 | 39.3 | 0.4 | -10.1 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.6 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.3 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 0.8 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.6 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 30.7 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.4 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-39 | 26.4 | -9.8 | -34.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.4 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.2 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 7.9 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.3 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-40 | 27.3 | -8.5 | -27.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 4-14 | 22.2 | -15.7 | -57.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.8 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.5 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.8 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 6.8 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.3 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.8 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.9 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.6 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.1 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.4 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.0 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.7 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.5 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.4 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.9 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.2 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.6 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.9 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.1 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.9 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.1 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.7 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 23.9 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -73.9 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -73.9 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.1 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.4 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 4.9 | -7.4 |  |
| rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.2 | 1.4 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| pin_move | close | 3k+ bets | 119-104 | 53.4 | 1.7 | -1.8 |  |
| pin_move | close | pin $2k+ | 122-105 | 53.7 | 2.3 | -0.8 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.6 | -14.6 |  |
| money_delta | close | 3k+ bets | 52-79 | 39.7 | -1.9 | -14.7 |  |
| money_delta | close | pin $2k+ | 42-69 | 37.8 | -2.5 | -16.6 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 14-39 | 26.4 | -9.8 | -28.9 |  |
| pin_rlm | close | pin $2k+ | 15-40 | 27.3 | -8.5 | -27.2 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.4 | 60.8 |  |
| follow_move | close | 3k+ bets | 161-138 | 53.8 | 0.6 | -5.7 |  |
| follow_move | close | pin $2k+ | 131-106 | 55.3 | 1.6 | -3.5 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.5 | 16.3 |  |
| money_level | close | 3k+ bets | 199-133 | 59.9 | 1.5 | 2.6 |  |
| money_level | close | pin $2k+ | 162-106 | 60.4 | 1.9 | 3.4 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 144-187 | 43.5 | -2.0 | -11.8 |  |
| sharp_gap | close | pin $2k+ | 111-156 | 41.6 | -3.7 | -14.9 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| money_moving | close | 3k+ bets | 148-184 | 44.6 | -2.2 | -12.2 |  |
| money_moving | close | pin $2k+ | 114-153 | 42.7 | -3.5 | -14.9 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 54-64 | 45.8 | -1.1 | -4.7 |  |
| pin_value | close | pin $2k+ | 55-67 | 45.1 | -1.9 | -6.3 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 61-56 | 52.1 | 2.0 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 51-45 | 53.1 | 2.4 | 0.6 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.2 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.5 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 31.3 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.6 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.2 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.8 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.0 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.8 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.6 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.2 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.6 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.3 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -58.6 | -100.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 24-18 | 57.1 | 3.4 | -4.9 |  |
| consensus_gap+pin_move | close | 3k+ bets | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 88-72 | 55.0 | 1.6 | -3.6 |  |
| follow_move+pin_value | close | 3k+ bets | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | 3k+ bets | 105-94 | 52.8 | -1.3 | -2.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 101-92 | 52.3 | -0.9 | -1.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 141-180 | 43.9 | -2.1 | -12.2 |  |
| pin_move+pin_value | close | 3k+ bets | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | 3k+ bets | 111-72 | 60.7 | 0.8 | -1.8 |  |
| follow_move+sharp_gap | close | 3k+ bets | 74-89 | 45.4 | -2.7 | -10.7 |  |
| money_delta+money_moving | close | 3k+ bets | 41-59 | 41.0 | 0.5 | -9.2 |  |
| money_level+pin_move | close | 3k+ bets | 81-54 | 60.0 | 2.4 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 66-74 | 47.1 | -1.1 | -4.0 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.9 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 31-32 | 49.2 | 2.4 | -11.7 |  |
| follow_move+money_moving | close | 3k+ bets | 76-88 | 46.3 | -3.1 | -10.8 |  |
| money_moving+pin_move | close | 3k+ bets | 66-73 | 47.5 | -1.2 | -6.4 |  |
| follow_move+money_delta | close | 3k+ bets | 27-31 | 46.6 | 2.9 | -2.1 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| money_delta+money_level | close | 3k+ bets | 19-25 | 43.2 | -4.2 | -13.2 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 13-21 | 38.2 | -2.3 | -11.7 |  |
| money_delta+sharp_gap | close | 3k+ bets | 40-59 | 40.4 | -0.1 | -10.2 |  |
| money_level+rlm_ratio | close | 3k+ bets | 5-20 | 20.0 | -25.6 | -61.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 20-45 | 30.8 | -9.0 | -30.8 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 21-47 | 30.9 | -8.3 | -29.9 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 30-40 | 42.9 | 4.9 | -7.4 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-21 | 36.4 | 3.5 | -7.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-25 | 39.0 | 4.3 | -6.9 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 3-9 | 25.0 | -11.6 | -47.3 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 28-32 | 46.7 | 2.0 | -13.5 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.2 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-23 | 39.5 | 4.1 | -6.7 |  |
| money_level+pin_value | close | 3k+ bets | 24-24 | 50.0 | -3.2 | -6.2 |  |
| money_moving+pin_value | close | 3k+ bets | 24-36 | 40.0 | -6.7 | -24.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 26-36 | 41.9 | -4.4 | -15.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 14-18 | 43.8 | 5.4 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 7-19 | 26.9 | -16.8 | -49.5 |  |
| follow_move+pin_rlm | close | 3k+ bets | 9-27 | 25.0 | -12.6 | -40.2 |  |
| money_delta+pin_move | close | 3k+ bets | 20-30 | 40.0 | -1.7 | -9.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 10-19 | 34.5 | -2.3 | -9.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 15-7 | 68.2 | 29.8 | 52.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 13-38 | 25.5 | -11.1 | -36.5 |  |
| pin_move+pin_rlm | close | 3k+ bets | 14-34 | 29.2 | -8.1 | -21.5 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 9-28 | 24.3 | -14.6 | -41.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-11 | 35.3 | 4.0 | -7.4 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 9-27 | 25.0 | -12.6 | -40.2 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 14-39 | 26.4 | -9.8 | -28.9 |  |
| consensus_gap+money_delta | close | 3k+ bets | 5-15 | 25.0 | -14.1 | -52.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 1-12 | 7.7 | -35.5 | -85.2 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 5-7 | 41.7 | 6.8 | -15.8 |  |
| pin_rlm+pin_value | close | 3k+ bets | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 14.6 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 3-7 | 30.0 | -12.8 | -40.6 |  |
| consensus_gap+follow_move | close | pin $2k+ | 19-12 | 61.3 | 5.9 | 6.4 |  |
| consensus_gap+pin_move | close | pin $2k+ | 28-11 | 71.8 | 18.8 | 26.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.1 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 91-73 | 55.5 | 2.3 | -2.1 |  |
| follow_move+pin_value | close | pin $2k+ | 18-23 | 43.9 | -6.1 | -17.3 |  |
| money_level+money_moving | close | pin $2k+ | 83-77 | 51.9 | -1.8 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 81-77 | 51.3 | -1.8 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 109-151 | 41.9 | -3.7 | -15.4 |  |
| pin_move+pin_value | close | pin $2k+ | 32-31 | 50.8 | 1.6 | 1.4 |  |
| follow_move+money_level | close | pin $2k+ | 92-56 | 62.2 | 2.1 | 0.7 |  |
| follow_move+sharp_gap | close | pin $2k+ | 60-73 | 45.1 | -3.2 | -11.3 |  |
| money_delta+money_moving | close | pin $2k+ | 34-51 | 40.0 | 1.1 | -9.0 |  |
| money_level+pin_move | close | pin $2k+ | 82-55 | 59.9 | 2.3 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 68-75 | 47.6 | -0.6 | -3.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.7 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 25-25 | 50.0 | 3.0 | -11.0 |  |
| follow_move+money_moving | close | pin $2k+ | 62-72 | 46.3 | -2.9 | -10.3 |  |
| money_moving+pin_move | close | pin $2k+ | 68-74 | 47.9 | -0.7 | -5.4 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 25-28 | 47.2 | 9.2 | 1.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-18 | 40.0 | 5.4 | -3.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 12-38 | 24.0 | -13.8 | -41.9 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-17 | 32.0 | 0.3 | -14.8 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-19 | 38.7 | 4.4 | -6.7 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 12-39 | 23.5 | -14.0 | -43.1 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 23-25 | 47.9 | 2.0 | -12.8 |  |
| money_level+pin_value | close | pin $2k+ | 24-25 | 49.0 | -4.4 | -8.1 |  |
| money_moving+pin_value | close | pin $2k+ | 24-37 | 39.3 | -7.6 | -25.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 26-37 | 41.3 | -5.2 | -16.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 16-18 | 47.1 | 9.0 | 4.1 |  |
| money_delta+money_level | close | pin $2k+ | 15-19 | 44.1 | -2.4 | -11.4 |  |
| money_delta+pin_value | close | pin $2k+ | 7-19 | 26.9 | -16.8 | -49.5 |  |
| money_delta+sharp_gap | close | pin $2k+ | 33-51 | 39.3 | 0.4 | -10.1 |  |
| follow_move+money_delta | close | pin $2k+ | 23-26 | 46.9 | 4.6 | 1.1 |  |
| follow_move+pin_rlm | close | pin $2k+ | 10-27 | 27.0 | -10.3 | -35.4 |  |
| money_delta+pin_move | close | pin $2k+ | 22-30 | 42.3 | 0.8 | -4.3 |  |
| money_delta+pin_rlm | close | pin $2k+ | 11-20 | 35.5 | -0.6 | -7.9 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 12-6 | 66.7 | 30.7 | 57.2 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 10-18 | 35.7 | -2.4 | -11.8 |  |
| money_moving+pin_rlm | close | pin $2k+ | 14-39 | 26.4 | -9.8 | -34.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 15-34 | 30.6 | -6.4 | -18.3 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 10-28 | 26.3 | -12.2 | -37.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-11 | 38.9 | 7.9 | 0.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 10-27 | 27.0 | -10.3 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 15-40 | 27.3 | -8.5 | -27.2 |  |
| consensus_gap+money_delta | close | pin $2k+ | 4-14 | 22.2 | -15.7 | -57.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 3-4 | 42.9 | 7.8 | -9.7 |  |
| money_level+pin_rlm | close | pin $2k+ | 1-12 | 7.7 | -35.5 | -85.2 |  |
| money_level+rlm_ratio | close | pin $2k+ | 2-16 | 11.1 | -33.8 | -78.6 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 5-7 | 41.7 | 6.8 | -15.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 7-11 | 38.9 | -0.8 | -6.2 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 14.6 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.3 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 3-7 | 30.0 | -12.8 | -40.6 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.9 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -3.5 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.0 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.6 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.3 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.1 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.4 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 40.0 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.7 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.5 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.4 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -52.9 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.4 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.2 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.6 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.9 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.1 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.4 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 41.4 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 10.9 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.1 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.2 | -3.2 | 1.18 |
| consensus_gap+money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move+money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move+money_level | early | <1k bets | 5-4 | 55.6 | -7.7 | -30.9 | -1.81 |
| money_delta+money_level | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| money_delta+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| consensus_gap+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 23.9 | 160.0 | 3.8 |
| consensus_gap+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.4 |
| money_level+rlm_ratio | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -0.6 |
| follow_move+money_moving | early | <1k bets | 0-1 | 0.0 | -73.9 | -100.0 | -1.0 |
| money_level+money_moving | early | <1k bets | 0-1 | 0.0 | -73.9 | -100.0 | -1.0 |
| consensus_gap+money_moving | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 1.1 |
| money_moving+sharp_gap | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | 1.1 |
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 47.0 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.6 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -47.0 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.3 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.6 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.6 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 41.4 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -41.4 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.1 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -41.4 | -100.0 | 1.0 |
