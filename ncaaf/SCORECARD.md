# NCAAF scorecard

Generated 2026-12-31 07:11 UTC. 112 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**0 games before 2026-11-21 (fit) · 112 on or after it (forward).**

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
sample ran **52.7% favourites** (n=112) and **59.8% overs** (n=112) and **73.9% moneyline favourites** (n=111).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=112 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-88 | 51.6 | 51.7 | -0.1 | -6.39 | -3.5 | 0.28 | 45.6 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.2 | -10.2 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.1 | 3.8 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.5 | -46.5 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.6 | 0.8 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.1 | 7.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.2 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.3 | 7.7 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.7 | -6.4 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-35 | 56.8 | 54.4 | 2.4 | +2.65 | 3.3 | 0.47 | 50.6 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.6 | -15.6 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.1 | 2.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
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
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.2 | -10.6 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.4 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 30-39 | 43.5 | 37.3 | 6.2 | -3.72 | -5.4 |  |  | no edge shown yet |
| pin_move | both | 119-102 | 53.8 | 51.7 | 2.1 | -1.51 | -0.7 |  |  | no edge shown yet |
| money_delta | both | 50-79 | 38.8 | 40.9 | -2.2 | -20.77 | -16.1 |  |  | DROP: below break-even |
| pin_rlm | both | 13-39 | 25.0 | 35.7 | -10.7 | -15.88 | -30.5 |  |  | DROP: below break-even |
| follow_move | both | 160-136 | 54.1 | 53.4 | 0.7 | -15.36 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | DROP: below break-even |
| money_level | both | 198-131 | 60.2 | 58.7 | 1.5 | +10.39 | 3.2 |  |  | no edge shown yet |
| sharp_gap | both | 143-185 | 43.6 | 45.7 | -2.1 | -37.66 | -11.5 |  |  | no edge shown yet |
| money_moving | both | 147-182 | 44.7 | 46.9 | -2.2 | -39.06 | -11.9 |  |  | no edge shown yet |
| pin_value | both | 53-66 | 44.5 | 46.9 | -2.4 | -8.61 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 60-56 | 51.7 | 50.4 | 1.4 | -4.49 | -3.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 23-18 | 56.1 | 54.5 | 1.6 | -3.06 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 27-11 | 71.1 | 53.8 | 17.3 | +9.39 | 24.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.9 | 2.0 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 88-71 | 55.3 | 53.5 | 1.8 | -4.27 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 49.9 | -7.4 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 104-92 | 53.1 | 54.4 | -1.4 | -3.36 | -1.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 100-90 | 52.6 | 53.6 | -0.9 | -1.56 | -0.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 140-178 | 44.0 | 46.1 | -2.1 | -37.47 | -11.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.2 | 1.7 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 111-71 | 61.0 | 60.1 | 0.9 | -2.02 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 74-87 | 46.0 | 48.3 | -2.3 | -14.93 | -9.3 |  |  | no edge shown yet |
| money_delta+money_moving | both | 41-60 | 40.6 | 39.9 | 0.7 | -9.89 | -9.8 |  |  | no edge shown yet |
| money_level+pin_move | both | 81-54 | 60.0 | 57.8 | 2.2 | +1.54 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 66-73 | 47.5 | 48.4 | -1.0 | -4.32 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.5 | 5.7 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 30-32 | 48.4 | 47.3 | 1.1 | -8.36 | -13.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 76-86 | 46.9 | 49.6 | -2.7 | -15.3 | -9.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 66-72 | 47.8 | 48.9 | -1.1 | -7.56 | -5.5 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-30 | 45.5 | 43.0 | 2.4 | -1.73 | -3.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 19-24 | 44.2 | 47.1 | -3.0 | -4.82 | -11.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-20 | 37.5 | 39.5 | -2.0 | -3.55 | -11.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 40-60 | 40.0 | 39.9 | 0.1 | -10.78 | -10.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.8 | -27.4 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 19-43 | 30.6 | 39.3 | -8.7 | -18.57 | -30.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 30-39 | 43.5 | 37.3 | 6.2 | -3.72 | -5.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-20 | 39.4 | 32.5 | 6.9 | -0.12 | -0.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-24 | 41.5 | 34.3 | 7.1 | -0.49 | -1.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 2-9 | 18.2 | 37.4 | -19.2 | -6.68 | -60.7 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | both | 27-32 | 45.8 | 45.1 | 0.6 | -9.1 | -15.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.0 | 0.3 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-22 | 42.1 | 35.0 | 7.1 | -0.17 | -0.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 23-25 | 47.9 | 53.7 | -5.8 | -4.91 | -10.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 23-37 | 38.3 | 46.9 | -8.6 | -16.57 | -27.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 25-37 | 40.3 | 46.5 | -6.1 | -11.43 | -18.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 15-17 | 46.9 | 37.8 | 9.1 | +1.5 | 4.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 6-19 | 24.0 | 43.3 | -19.3 | -13.79 | -55.1 |  |  | keep collecting (25/30) |
| follow_move+pin_rlm | both | 8-26 | 23.5 | 37.5 | -14.0 | -14.03 | -41.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 19-30 | 38.8 | 41.2 | -2.4 | -5.02 | -10.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-20 | 31.0 | 35.7 | -4.7 | -4.37 | -15.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | both | 14-7 | 66.7 | 36.8 | 29.9 | +11.17 | 53.2 |  |  | keep collecting (21/30) |
| money_moving+pin_rlm | both | 12-38 | 24.0 | 36.1 | -12.1 | -19.18 | -38.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 13-33 | 28.3 | 37.0 | -8.7 | -9.89 | -21.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 8-27 | 22.9 | 38.7 | -15.9 | -15.03 | -42.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 7-10 | 41.2 | 31.1 | 10.1 | +1.1 | 6.5 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 8-26 | 23.5 | 37.5 | -14.0 | -14.03 | -41.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 13-39 | 25.0 | 35.7 | -10.7 | -15.88 | -30.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-16 | 20.0 | 39.1 | -19.1 | -12.52 | -62.6 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.6 | -42.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 4-7 | 36.4 | 35.6 | 0.8 | -2.9 | -26.4 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.6 | -3.3 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.0 | 15.1 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.6 | -19.4 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 9-16 | 36.0 | 26.1 | 9.9 | +0.25 | 1.0 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-16 | 44.8 | 40.9 | 4.0 | -4.0 | -13.8 |  |  | keep collecting (29/30) |
| pin_move | moneyline | 42-23 | 64.6 | 55.5 | 9.1 | +7.8 | 12.0 |  |  | no edge shown yet |
| pin_move | spread | 43-36 | 54.4 | 51.0 | 3.4 | +2.54 | 3.2 |  |  | no edge shown yet |
| pin_move | total | 34-43 | 44.2 | 49.4 | -5.2 | -11.85 | -15.4 |  |  | no edge shown yet |
| money_delta | moneyline | 11-30 | 26.8 | 28.5 | -1.6 | -7.18 | -17.5 |  |  | no edge shown yet |
| money_delta | spread | 23-21 | 52.3 | 48.8 | 3.5 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 16-28 | 36.4 | 44.6 | -8.3 | -13.36 | -30.4 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 8-20 | 28.6 | 27.8 | 0.7 | -1.28 | -4.6 |  |  | keep collecting (28/30) |
| pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 69-39 | 63.9 | 59.3 | 4.6 | -1.01 | -0.9 |  |  | no edge shown yet |
| follow_move | spread | 50-40 | 55.6 | 51.0 | 4.5 | +5.12 | 5.7 |  |  | no edge shown yet |
| follow_move | total | 41-57 | 41.8 | 49.0 | -7.2 | -19.46 | -19.9 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | keep collecting (29/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | keep collecting (21/30) |
| money_level | moneyline | 79-30 | 72.5 | 68.6 | 3.9 | +3.14 | 2.9 |  |  | no edge shown yet |
| money_level | spread | 60-48 | 55.6 | 50.8 | 4.8 | +6.52 | 6.0 |  |  | no edge shown yet |
| money_level | total | 59-53 | 52.7 | 56.7 | -4.0 | +0.73 | 0.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 34-72 | 32.1 | 33.3 | -1.3 | -23.37 | -22.1 |  |  | no edge shown yet |
| sharp_gap | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | no edge shown yet |
| sharp_gap | total | 50-61 | 45.0 | 53.1 | -8.1 | -15.62 | -14.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 38-69 | 35.5 | 37.3 | -1.8 | -24.83 | -23.2 |  |  | no edge shown yet |
| money_moving | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | no edge shown yet |
| money_moving | total | 50-61 | 45.0 | 53.1 | -8.1 | -15.56 | -14.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.5 | -12.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-26 | 51.9 | 49.9 | 2.0 | -1.89 | -3.5 |  |  | no edge shown yet |
| pin_value | total | 22-28 | 44.0 | 48.0 | -4.0 | -8.26 | -16.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 29-31 | 48.3 | 50.0 | -1.7 | -6.6 | -11.0 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.9 | -11.7 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 15-8 | 65.2 | 57.3 | 8.0 | -0.0 | -0.0 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.9 | 0.8 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 14-20 | 41.2 | 43.0 | -1.8 | -10.36 | -30.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 12-6 | 66.7 | 55.3 | 11.4 | +1.25 | 7.0 |  |  | keep collecting (18/30) |
| follow_move+money_level | moneyline | 55-17 | 76.4 | 70.6 | 5.8 | +1.26 | 1.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 21-22 | 48.8 | 45.0 | 3.8 | -1.06 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 36-17 | 67.9 | 60.4 | 7.6 | +2.71 | 5.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.4 | 0.4 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.1 | 8.4 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 15-16 | 48.4 | 41.5 | 6.9 | +2.38 | 7.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-16 | 36.0 | 26.1 | 9.9 | +0.25 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 18-22 | 45.0 | 39.3 | 5.7 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-11 | 45.0 | 26.1 | 18.9 | +5.25 | 26.2 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | moneyline | 9-12 | 42.9 | 26.1 | 16.7 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_ratio+sharp_gap | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.1 | 7.2 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 2-5 | 28.6 | 32.9 | -4.4 | -2.68 | -38.3 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | moneyline | 11-20 | 35.5 | 38.4 | -3.0 | -11.1 | -35.8 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 32-66 | 32.7 | 33.9 | -1.3 | -23.35 | -23.8 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.9 | 9.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | -0.78 | -4.6 |  |  | keep collecting (17/30) |
| money_delta+money_moving | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 32.1 | -0.8 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 29.1 | 2.1 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.1 | 36.4 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.8 | 16.4 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 7-19 | 26.9 | 28.0 | -1.0 | -4.58 | -17.6 |  |  | keep collecting (26/30) |
| money_moving+rlm_quiet | moneyline | 8-10 | 44.4 | 26.1 | 18.3 | +4.57 | 25.4 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | moneyline | 10-16 | 38.5 | 29.8 | 8.7 | +0.34 | 1.3 |  |  | keep collecting (26/30) |
| pin_move+pin_rlm | moneyline | 8-14 | 36.4 | 28.3 | 8.1 | +4.72 | 21.5 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | moneyline | 6-6 | 50.0 | 26.1 | 23.9 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | moneyline | 6-9 | 40.0 | 29.3 | 10.7 | +1.22 | 8.1 |  |  | keep collecting (15/30) |
| pin_move+sharp_gap | moneyline | 14-16 | 46.7 | 38.9 | 7.8 | +5.79 | 19.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-6 | 50.0 | 26.1 | 23.9 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | -0.78 | -4.6 |  |  | keep collecting (17/30) |
| pin_rlm+sharp_gap | moneyline | 8-20 | 28.6 | 27.8 | 0.7 | -1.28 | -4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-11 | 0.0 | 30.5 | -30.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.4 | -9.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.9 | 9.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.1 | -26.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.9 | -20.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.5 | -12.3 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 2-6 | 25.0 | 32.1 | -7.1 | -3.68 | -46.0 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.7 | -35.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.9 | -73.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.1 | -17.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.3 | 28.7 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 32-22 | 59.3 | 51.3 | 8.0 | +6.76 | 12.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.1 | 3.9 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.63 | 5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.63 | 5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.3 | 5.8 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.6 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 34-23 | 59.6 | 51.4 | 8.3 | +7.64 | 13.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 33-26 | 55.9 | 51.0 | 5.0 | +3.6 | 6.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 33-26 | 55.9 | 51.0 | 5.0 | +3.6 | 6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 10-9 | 52.6 | 49.3 | 3.3 | +0.24 | 1.3 |  |  | keep collecting (19/30) |
| money_delta+money_moving | spread | 18-14 | 56.2 | 48.8 | 7.4 | +2.38 | 7.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 18-14 | 56.2 | 48.8 | 7.4 | +2.38 | 7.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.7 | -13.2 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.3 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.3 | -27.3 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.3 | -22.3 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.3 | -27.3 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.0 | 5.5 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.2 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.2 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 29-22 | 56.9 | 51.5 | 5.3 | +4.04 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 31-23 | 57.4 | 50.9 | 6.5 | +4.73 | 8.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 31-23 | 57.4 | 50.9 | 6.5 | +4.73 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.3 | 52.7 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 12-6 | 66.7 | 49.1 | 17.6 | +5.09 | 28.3 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.3 | 52.7 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-7 | 36.4 | 48.8 | -12.4 | -3.52 | -32.0 |  |  | keep collecting (11/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.3 | 27.7 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.4 | -8.4 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.1 | -15.8 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.4 | -8.4 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.4 | 31.6 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.3 | 2.7 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.1 | -15.8 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 52.7 | -52.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-31 | 41.5 | 55.4 | -13.9 | -10.91 | -20.6 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-32 | 38.5 | 48.9 | -10.4 | -13.74 | -26.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-39 | 37.1 | 51.6 | -14.5 | -18.01 | -29.0 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-18 | 40.0 | 46.7 | -6.7 | -7.09 | -23.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 21-23 | 47.7 | 54.9 | -7.2 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-42 | 48.1 | 56.7 | -8.5 | -6.58 | -8.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-34 | 38.2 | 51.3 | -13.1 | -14.84 | -27.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-16 | 44.8 | 40.9 | 4.0 | -4.0 | -13.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-41 | 48.1 | 56.8 | -8.7 | -6.41 | -8.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-60 | 45.0 | 53.2 | -8.2 | -15.45 | -14.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 59.8 | -9.8 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 56.2 | -10.8 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 56.2 | -10.8 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 7-15 | 31.8 | 43.8 | -11.9 | -8.54 | -38.8 |  |  | keep collecting (22/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.3 | -13.8 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-38 | 36.7 | 51.6 | -15.0 | -17.84 | -29.7 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.1 | -17.7 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.7 | -11.2 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-18 | 37.9 | 47.0 | -9.0 | -7.98 | -27.5 |  |  | keep collecting (29/30) |
| money_delta+pin_move | total | 2-13 | 13.3 | 41.5 | -28.2 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-33 | 37.7 | 51.3 | -13.6 | -14.67 | -27.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 41.8 | -0.1 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.1 | -45.1 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 42.4 | -42.4 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-9 | 18.2 | 43.8 | -25.6 | -7.11 | -64.7 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 44.4 | -44.4 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.1 | -45.1 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.0 | -2.1 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.2 | -29.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.8 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-3 | 62.5 | 40.2 | 22.3 | +1.63 | 20.4 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 41.5 | 5.2 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 40.2 | -40.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 40.2 | -6.8 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 41.5 | 5.2 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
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
| rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | keep collecting (5/30) |
| money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | both | 94-88 | 51.6 | 51.7 | -0.1 | -6.39 | -3.5 | 0.28 | 45.6 | no edge shown yet |
| rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | both | 11-11 | 50.0 | 60.2 | -10.2 | -5.58 | -25.3 | -1.29 | 31.8 | keep collecting (22/30) |
| sharp_gap | both | 9-12 | 42.9 | 39.1 | 3.8 | +4.7 | 22.4 | 0.3 | 47.6 | keep collecting (21/30) |
| money_moving | both | 0-4 | 0.0 | 46.5 | -46.5 | -4.0 | -100.0 | 1.02 | 50.0 | keep collecting (4/30) |
| pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | both | 39-47 | 45.3 | 44.6 | 0.8 | +1.34 | 1.6 | 1.05 | 52.3 | no edge shown yet |
| consensus_gap+money_level | both | 3-4 | 42.9 | 53.4 | -10.6 | -1.71 | -24.5 | -0.29 | 57.1 | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 5-7 | 41.7 | 34.1 | 7.6 | +5.81 | 48.4 | 1.29 | 66.7 | keep collecting (12/30) |
| money_level+sharp_gap | both | 5-7 | 41.7 | 48.8 | -7.2 | -3.72 | -31.0 | -0.95 | 33.3 | keep collecting (12/30) |
| follow_move+rlm_quiet | both | 2-3 | 40.0 | 28.9 | 11.1 | +3.6 | 72.0 | 2.08 | 60.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 4-4 | 50.0 | 42.3 | 7.7 | -0.11 | -1.3 | -0.29 | 25.0 | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.4 | 13.3 | 3.07 | 66.7 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 8-10 | 44.4 | 46.6 | -2.1 | -0.58 | -3.2 | 1.18 | 50.0 | keep collecting (18/30) |
| consensus_gap+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_delta | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+money_level | both | 7-5 | 58.3 | 64.7 | -6.4 | -2.12 | -17.7 | -1.64 | 16.7 | keep collecting (12/30) |
| money_delta+money_level | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+rlm_quiet | both | 1-1 | 50.0 | 26.1 | 23.9 | +3.2 | 160.0 | 3.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 6.4 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -0.6 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | both | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_moving | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| money_moving+sharp_gap | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 | 3.55 | 100.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| rlm_quiet | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +4.6 | 115.0 | 2.6 | 75.0 | keep collecting (4/30) |
| rlm_quiet | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | -5.3 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 46-35 | 56.8 | 54.4 | 2.4 | +2.65 | 3.3 | 0.47 | 50.6 | no edge shown yet |
| follow_move | spread | 26-25 | 51.0 | 50.4 | 0.6 | -1.16 | -2.3 | -0.04 | 41.2 | no edge shown yet |
| follow_move | total | 22-28 | 44.0 | 48.8 | -4.8 | -7.88 | -15.8 | 0.32 | 42.0 | no edge shown yet |
| rlm_ratio | moneyline | 1-3 | 25.0 | 26.1 | -1.1 | -0.6 | -15.0 | 2.15 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 8-9 | 47.1 | 62.6 | -15.6 | -6.31 | -37.1 | -2.02 | 23.5 | keep collecting (17/30) |
| money_level | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| sharp_gap | moneyline | 6-10 | 37.5 | 35.1 | 2.4 | +3.96 | 24.8 | 0.01 | 43.8 | keep collecting (16/30) |
| sharp_gap | total | 3-2 | 60.0 | 52.0 | 8.0 | +0.74 | 14.8 | 1.2 | 60.0 | keep collecting (5/30) |
| money_moving | moneyline | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 | 2.03 | 66.7 | keep collecting (3/30) |
| money_moving | total | 0-1 | 0.0 | 59.8 | -59.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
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
| follow_move+money_level | moneyline | 6-5 | 54.5 | 65.2 | -10.6 | -3.07 | -27.9 | -1.79 | 18.2 | keep collecting (11/30) |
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
| consensus_gap+follow_move | spread | 5-1 | 83.3 | 50.9 | 32.4 | +3.47 | 57.9 | -0.17 | 50.0 | keep collecting (6/30) |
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
| rlm_quiet | both | 30-39 | 43.5 | 37.3 | 6.2 | -3.72 | -5.4 |  |  | no edge shown yet |
| pin_move | both | 119-102 | 53.8 | 51.7 | 2.1 | -1.51 | -0.7 |  |  | no edge shown yet |
| money_delta | both | 50-79 | 38.8 | 40.9 | -2.2 | -20.77 | -16.1 |  |  | DROP: below break-even |
| pin_rlm | both | 13-39 | 25.0 | 35.7 | -10.7 | -15.88 | -30.5 |  |  | DROP: below break-even |
| follow_move | both | 160-136 | 54.1 | 53.4 | 0.7 | -15.36 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | DROP: below break-even |
| money_level | both | 198-131 | 60.2 | 58.7 | 1.5 | +10.39 | 3.2 |  |  | no edge shown yet |
| sharp_gap | both | 143-185 | 43.6 | 45.7 | -2.1 | -37.66 | -11.5 |  |  | no edge shown yet |
| money_moving | both | 147-182 | 44.7 | 46.9 | -2.2 | -39.06 | -11.9 |  |  | no edge shown yet |
| pin_value | both | 53-66 | 44.5 | 46.9 | -2.4 | -8.61 | -7.2 |  |  | no edge shown yet |
| consensus_gap | both | 60-56 | 51.7 | 50.4 | 1.4 | -4.49 | -3.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 23-18 | 56.1 | 54.5 | 1.6 | -3.06 | -7.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 27-11 | 71.1 | 53.8 | 17.3 | +9.39 | 24.7 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 46.9 | 2.0 | +3.49 | 7.4 |  |  | no edge shown yet |
| follow_move+pin_move | both | 88-71 | 55.3 | 53.5 | 1.8 | -4.27 | -2.7 |  |  | no edge shown yet |
| follow_move+pin_value | both | 17-23 | 42.5 | 49.9 | -7.4 | -8.0 | -20.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 104-92 | 53.1 | 54.4 | -1.4 | -3.36 | -1.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 100-90 | 52.6 | 53.6 | -0.9 | -1.56 | -0.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 140-178 | 44.0 | 46.1 | -2.1 | -37.47 | -11.8 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-30 | 50.8 | 49.2 | 1.7 | +0.98 | 1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 111-71 | 61.0 | 60.1 | 0.9 | -2.02 | -1.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | both | 74-87 | 46.0 | 48.3 | -2.3 | -14.93 | -9.3 |  |  | no edge shown yet |
| money_delta+money_moving | both | 41-60 | 40.6 | 39.9 | 0.7 | -9.89 | -9.8 |  |  | no edge shown yet |
| money_level+pin_move | both | 81-54 | 60.0 | 57.8 | 2.2 | +1.54 | 1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 66-73 | 47.5 | 48.4 | -1.0 | -4.32 | -3.1 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 39-19 | 67.2 | 61.5 | 5.7 | +5.71 | 9.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 30-32 | 48.4 | 47.3 | 1.1 | -8.36 | -13.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 76-86 | 46.9 | 49.6 | -2.7 | -15.3 | -9.4 |  |  | no edge shown yet |
| money_moving+pin_move | both | 66-72 | 47.8 | 48.9 | -1.1 | -7.56 | -5.5 |  |  | no edge shown yet |
| follow_move+money_delta | both | 25-30 | 45.5 | 43.0 | 2.4 | -1.73 | -3.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 19-24 | 44.2 | 47.1 | -3.0 | -4.82 | -11.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 12-20 | 37.5 | 39.5 | -2.0 | -3.55 | -11.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 40-60 | 40.0 | 39.9 | 0.1 | -10.78 | -10.8 |  |  | no edge shown yet |
| money_level+rlm_ratio | both | 4-19 | 17.4 | 44.8 | -27.4 | -15.37 | -66.8 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 19-43 | 30.6 | 39.3 | -8.7 | -18.57 | -30.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 20-45 | 30.8 | 38.7 | -8.0 | -18.89 | -29.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+rlm_quiet | both | 30-39 | 43.5 | 37.3 | 6.2 | -3.72 | -5.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 13-20 | 39.4 | 32.5 | 6.9 | -0.12 | -0.4 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 17-24 | 41.5 | 34.3 | 7.1 | -0.49 | -1.2 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 2-9 | 18.2 | 37.4 | -19.2 | -6.68 | -60.7 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | both | 27-32 | 45.8 | 45.1 | 0.6 | -9.1 | -15.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 3-6 | 33.3 | 33.0 | 0.3 | -2.79 | -31.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 16-22 | 42.1 | 35.0 | 7.1 | -0.17 | -0.4 |  |  | no edge shown yet |
| money_level+pin_value | both | 23-25 | 47.9 | 53.7 | -5.8 | -4.91 | -10.2 |  |  | no edge shown yet |
| money_moving+pin_value | both | 23-37 | 38.3 | 46.9 | -8.6 | -16.57 | -27.6 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 25-37 | 40.3 | 46.5 | -6.1 | -11.43 | -18.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 15-17 | 46.9 | 37.8 | 9.1 | +1.5 | 4.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 6-19 | 24.0 | 43.3 | -19.3 | -13.79 | -55.1 |  |  | keep collecting (25/30) |
| follow_move+pin_rlm | both | 8-26 | 23.5 | 37.5 | -14.0 | -14.03 | -41.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 19-30 | 38.8 | 41.2 | -2.4 | -5.02 | -10.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-20 | 31.0 | 35.7 | -4.7 | -4.37 | -15.1 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | both | 14-7 | 66.7 | 36.8 | 29.9 | +11.17 | 53.2 |  |  | keep collecting (21/30) |
| money_moving+pin_rlm | both | 12-38 | 24.0 | 36.1 | -12.1 | -19.18 | -38.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 13-33 | 28.3 | 37.0 | -8.7 | -9.89 | -21.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 8-27 | 22.9 | 38.7 | -15.9 | -15.03 | -42.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_rlm+rlm_quiet | both | 7-10 | 41.2 | 31.1 | 10.1 | +1.1 | 6.5 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 8-26 | 23.5 | 37.5 | -14.0 | -14.03 | -41.3 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 13-39 | 25.0 | 35.7 | -10.7 | -15.88 | -30.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | both | 4-16 | 20.0 | 39.1 | -19.1 | -12.52 | -62.6 |  |  | keep collecting (20/30) |
| money_level+pin_rlm | both | 0-12 | 0.0 | 42.6 | -42.6 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 4-7 | 36.4 | 35.6 | 0.8 | -2.9 | -26.4 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | both | 6-11 | 35.3 | 38.6 | -3.3 | -2.04 | -12.0 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 4-3 | 57.1 | 42.0 | 15.1 | +0.79 | 11.4 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 41.6 | -19.4 | -4.98 | -55.4 |  |  | keep collecting (9/30) |
| rlm_quiet | moneyline | 9-16 | 36.0 | 26.1 | 9.9 | +0.25 | 1.0 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| rlm_quiet | total | 13-16 | 44.8 | 40.9 | 4.0 | -4.0 | -13.8 |  |  | keep collecting (29/30) |
| pin_move | moneyline | 42-23 | 64.6 | 55.5 | 9.1 | +7.8 | 12.0 |  |  | no edge shown yet |
| pin_move | spread | 43-36 | 54.4 | 51.0 | 3.4 | +2.54 | 3.2 |  |  | no edge shown yet |
| pin_move | total | 34-43 | 44.2 | 49.4 | -5.2 | -11.85 | -15.4 |  |  | no edge shown yet |
| money_delta | moneyline | 11-30 | 26.8 | 28.5 | -1.6 | -7.18 | -17.5 |  |  | no edge shown yet |
| money_delta | spread | 23-21 | 52.3 | 48.8 | 3.5 | -0.22 | -0.5 |  |  | no edge shown yet |
| money_delta | total | 16-28 | 36.4 | 44.6 | -8.3 | -13.36 | -30.4 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 8-20 | 28.6 | 27.8 | 0.7 | -1.28 | -4.6 |  |  | keep collecting (28/30) |
| pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | keep collecting (7/30) |
| pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | keep collecting (17/30) |
| follow_move | moneyline | 69-39 | 63.9 | 59.3 | 4.6 | -1.01 | -0.9 |  |  | no edge shown yet |
| follow_move | spread | 50-40 | 55.6 | 51.0 | 4.5 | +5.12 | 5.7 |  |  | no edge shown yet |
| follow_move | total | 41-57 | 41.8 | 49.0 | -7.2 | -19.46 | -19.9 |  |  | DROP: below break-even |
| rlm_ratio | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | keep collecting (29/30) |
| rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | keep collecting (21/30) |
| money_level | moneyline | 79-30 | 72.5 | 68.6 | 3.9 | +3.14 | 2.9 |  |  | no edge shown yet |
| money_level | spread | 60-48 | 55.6 | 50.8 | 4.8 | +6.52 | 6.0 |  |  | no edge shown yet |
| money_level | total | 59-53 | 52.7 | 56.7 | -4.0 | +0.73 | 0.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 34-72 | 32.1 | 33.3 | -1.3 | -23.37 | -22.1 |  |  | no edge shown yet |
| sharp_gap | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | no edge shown yet |
| sharp_gap | total | 50-61 | 45.0 | 53.1 | -8.1 | -15.62 | -14.1 |  |  | DROP: below break-even |
| money_moving | moneyline | 38-69 | 35.5 | 37.3 | -1.8 | -24.83 | -23.2 |  |  | no edge shown yet |
| money_moving | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | no edge shown yet |
| money_moving | total | 50-61 | 45.0 | 53.1 | -8.1 | -15.56 | -14.0 |  |  | DROP: below break-even |
| pin_value | moneyline | 3-12 | 20.0 | 32.5 | -12.5 | +1.54 | 10.3 |  |  | keep collecting (15/30) |
| pin_value | spread | 28-26 | 51.9 | 49.9 | 2.0 | -1.89 | -3.5 |  |  | no edge shown yet |
| pin_value | total | 22-28 | 44.0 | 48.0 | -4.0 | -8.26 | -16.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 29-31 | 48.3 | 50.0 | -1.7 | -6.6 | -11.0 |  |  | no edge shown yet |
| consensus_gap | spread | 24-15 | 61.5 | 49.8 | 11.7 | +5.77 | 14.8 |  |  | no edge shown yet |
| consensus_gap | total | 7-10 | 41.2 | 52.9 | -11.7 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 15-8 | 65.2 | 57.3 | 8.0 | -0.0 | -0.0 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | moneyline | 22-10 | 68.8 | 67.9 | 0.8 | -0.15 | -0.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | moneyline | 14-20 | 41.2 | 43.0 | -1.8 | -10.36 | -30.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 12-6 | 66.7 | 55.3 | 11.4 | +1.25 | 7.0 |  |  | keep collecting (18/30) |
| follow_move+money_level | moneyline | 55-17 | 76.4 | 70.6 | 5.8 | +1.26 | 1.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 21-22 | 48.8 | 45.0 | 3.8 | -1.06 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 36-17 | 67.9 | 60.4 | 7.6 | +2.71 | 5.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 20-14 | 58.8 | 58.4 | 0.4 | -1.58 | -4.6 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 69.1 | 8.4 | +1.3 | 3.2 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 15-16 | 48.4 | 41.5 | 6.9 | +2.38 | 7.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 9-16 | 36.0 | 26.1 | 9.9 | +0.25 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 18-22 | 45.0 | 39.3 | 5.7 | -0.53 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 9-11 | 45.0 | 26.1 | 18.9 | +5.25 | 26.2 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | moneyline | 9-12 | 42.9 | 26.1 | 16.7 | +4.25 | 20.2 |  |  | keep collecting (21/30) |
| rlm_ratio+sharp_gap | moneyline | 11-18 | 37.9 | 29.4 | 8.5 | +0.02 | 0.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 2-4 | 33.3 | 26.1 | 7.2 | -1.68 | -28.0 |  |  | keep collecting (6/30) |
| consensus_gap+rlm_ratio | moneyline | 2-5 | 28.6 | 32.9 | -4.4 | -2.68 | -38.3 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | moneyline | 11-20 | 35.5 | 38.4 | -3.0 | -11.1 | -35.8 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-11 | 57.7 | 53.7 | 4.0 | +0.39 | 1.5 |  |  | keep collecting (26/30) |
| money_moving+sharp_gap | moneyline | 32-66 | 32.7 | 33.9 | -1.3 | -23.35 | -23.8 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 6-8 | 42.9 | 32.9 | 9.9 | +3.03 | 21.6 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | -0.78 | -4.6 |  |  | keep collecting (17/30) |
| money_delta+money_moving | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 5-11 | 31.2 | 32.1 | -0.8 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | moneyline | 5-11 | 31.2 | 29.1 | 2.1 | +1.1 | 6.9 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | moneyline | 5-3 | 62.5 | 26.1 | 36.4 | +7.1 | 88.8 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 6-7 | 46.2 | 29.8 | 16.4 | +4.03 | 31.0 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | moneyline | 11-28 | 28.2 | 27.4 | 0.9 | -5.18 | -13.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 7-19 | 26.9 | 28.0 | -1.0 | -4.58 | -17.6 |  |  | keep collecting (26/30) |
| money_moving+rlm_quiet | moneyline | 8-10 | 44.4 | 26.1 | 18.3 | +4.57 | 25.4 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | moneyline | 10-16 | 38.5 | 29.8 | 8.7 | +0.34 | 1.3 |  |  | keep collecting (26/30) |
| pin_move+pin_rlm | moneyline | 8-14 | 36.4 | 28.3 | 8.1 | +4.72 | 21.5 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | moneyline | 6-6 | 50.0 | 26.1 | 23.9 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | moneyline | 6-9 | 40.0 | 29.3 | 10.7 | +1.22 | 8.1 |  |  | keep collecting (15/30) |
| pin_move+sharp_gap | moneyline | 14-16 | 46.7 | 38.9 | 7.8 | +5.79 | 19.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 6-6 | 50.0 | 26.1 | 23.9 | +4.22 | 35.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 6-11 | 35.3 | 28.9 | 6.4 | -0.78 | -4.6 |  |  | keep collecting (17/30) |
| pin_rlm+sharp_gap | moneyline | 8-20 | 28.6 | 27.8 | 0.7 | -1.28 | -4.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 0-11 | 0.0 | 30.5 | -30.5 | -11.0 | -100.0 |  |  | keep collecting (11/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 31.4 | -9.2 | +2.24 | 24.9 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-4 | 42.9 | 32.9 | 9.9 | +0.54 | 7.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 26.1 | -26.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 30.9 | -20.9 | -7.86 | -78.6 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 2-9 | 18.2 | 30.5 | -12.3 | -3.56 | -32.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 2-6 | 25.0 | 32.1 | -7.1 | -3.68 | -46.0 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | moneyline | 0-5 | 0.0 | 35.7 | -35.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 58.0 | -24.6 | -0.86 | -28.7 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-2 | 0.0 | 73.9 | -73.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 1-5 | 16.7 | 34.1 | -17.4 | -4.07 | -67.9 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 2-2 | 50.0 | 26.1 | 23.9 | +3.44 | 86.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +1.14 | 114.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 7-5 | 58.3 | 51.3 | 7.0 | +1.04 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_move | spread | 12-3 | 80.0 | 51.3 | 28.7 | +7.33 | 48.9 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | spread | 16-9 | 64.0 | 49.7 | 14.3 | +4.67 | 18.7 |  |  | keep collecting (25/30) |
| follow_move+pin_move | spread | 32-22 | 59.3 | 51.3 | 8.0 | +6.76 | 12.5 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-9 | 55.0 | 51.1 | 3.9 | +0.49 | 2.5 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.63 | 5.6 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 46-37 | 55.4 | 50.5 | 4.9 | +4.63 | 5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 59-52 | 53.2 | 50.0 | 3.1 | +1.33 | 1.2 |  |  | redundant -- identical record to money_moving alone, not independent confirmation |
| pin_move+pin_value | spread | 16-12 | 57.1 | 51.3 | 5.8 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 12-7 | 63.2 | 49.6 | 13.6 | +3.78 | 19.9 |  |  | keep collecting (19/30) |
| follow_move+money_level | spread | 34-23 | 59.6 | 51.4 | 8.3 | +7.64 | 13.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 33-26 | 55.9 | 51.0 | 5.0 | +3.6 | 6.1 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 33-26 | 55.9 | 51.0 | 5.0 | +3.6 | 6.1 |  |  | no edge shown yet |
| money_delta+money_level | spread | 10-9 | 52.6 | 49.3 | 3.3 | +0.24 | 1.3 |  |  | keep collecting (19/30) |
| money_delta+money_moving | spread | 18-14 | 56.2 | 48.8 | 7.4 | +2.38 | 7.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.47 | -5.8 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | spread | 18-14 | 56.2 | 48.8 | 7.4 | +2.38 | 7.5 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 3-5 | 37.5 | 50.7 | -13.2 | -2.29 | -28.7 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 6-9 | 40.0 | 49.5 | -9.5 | -3.66 | -24.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_level | spread | 13-5 | 72.2 | 50.9 | 21.3 | +6.2 | 34.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 11-6 | 64.7 | 50.2 | 14.5 | +3.44 | 20.2 |  |  | keep collecting (17/30) |
| follow_move+rlm_quiet | spread | 8-7 | 53.3 | 49.1 | 4.2 | +0.03 | 0.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-4 | 20.0 | 47.3 | -27.3 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-3 | 25.0 | 47.3 | -22.3 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 1-4 | 20.0 | 47.3 | -27.3 | -3.12 | -62.5 |  |  | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.39 | -4.9 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 13-10 | 56.5 | 51.0 | 5.5 | +1.08 | 4.7 |  |  | keep collecting (23/30) |
| money_moving+pin_value | spread | 13-9 | 59.1 | 50.2 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 13-9 | 59.1 | 50.2 | 8.8 | +2.14 | 9.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | spread | 29-22 | 56.9 | 51.5 | 5.3 | +4.04 | 7.9 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 31-23 | 57.4 | 50.9 | 6.5 | +4.73 | 8.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 31-23 | 57.4 | 50.9 | 6.5 | +4.73 | 8.8 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 4-3 | 57.1 | 49.6 | 7.5 | +0.48 | 6.9 |  |  | keep collecting (7/30) |
| consensus_gap+pin_rlm | spread | 2-0 | 100.0 | 47.3 | 52.7 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 12-6 | 66.7 | 49.1 | 17.6 | +5.09 | 28.3 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | spread | 4-0 | 100.0 | 47.3 | 52.7 | +3.53 | 88.3 |  |  | keep collecting (4/30) |
| money_delta+pin_value | spread | 4-7 | 36.4 | 48.8 | -12.4 | -3.52 | -32.0 |  |  | keep collecting (11/30) |
| money_moving+pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 3-1 | 75.0 | 47.3 | 27.7 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_rlm+sharp_gap | spread | 4-3 | 57.1 | 48.1 | 9.1 | +0.53 | 7.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | spread | 2-1 | 66.7 | 49.1 | 17.6 | +0.73 | 24.3 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 2-3 | 40.0 | 48.4 | -8.4 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| pin_move+rlm_ratio | spread | 2-4 | 33.3 | 49.1 | -15.8 | -2.25 | -37.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | spread | 2-3 | 40.0 | 48.4 | -8.4 | -1.25 | -24.9 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 4-1 | 80.0 | 48.4 | 31.6 | +2.44 | 48.7 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-1 | 50.0 | 47.3 | 2.7 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | spread | 1-2 | 33.3 | 49.1 | -15.8 | -1.12 | -37.4 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 52.7 | -52.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | total | 22-31 | 41.5 | 55.4 | -13.9 | -10.91 | -20.6 |  |  | DROP: below break-even |
| follow_move+pin_move | total | 20-32 | 38.5 | 48.9 | -10.4 | -13.74 | -26.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 23-39 | 37.1 | 51.6 | -14.5 | -18.01 | -29.0 |  |  | DROP: below break-even |
| money_delta+money_moving | total | 12-18 | 40.0 | 46.7 | -6.7 | -7.09 | -23.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 21-23 | 47.7 | 54.9 | -7.2 | -3.79 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 39-42 | 48.1 | 56.7 | -8.5 | -6.58 | -8.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 21-34 | 38.2 | 51.3 | -13.1 | -14.84 | -27.0 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 13-16 | 44.8 | 40.9 | 4.0 | -4.0 | -13.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 38-41 | 48.1 | 56.8 | -8.7 | -6.41 | -8.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 49-60 | 45.0 | 53.2 | -8.2 | -15.45 | -14.2 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 4-4 | 50.0 | 59.8 | -9.8 | -0.33 | -4.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_moving | total | 5-6 | 45.5 | 56.2 | -10.8 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| consensus_gap+sharp_gap | total | 5-6 | 45.5 | 56.2 | -10.8 | -1.44 | -13.0 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 7-15 | 31.8 | 43.8 | -11.9 | -8.54 | -38.8 |  |  | keep collecting (22/30) |
| consensus_gap+follow_move | total | 1-5 | 16.7 | 50.0 | -33.3 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | total | 5-8 | 38.5 | 52.3 | -13.8 | -3.42 | -26.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 22-38 | 36.7 | 51.6 | -15.0 | -17.84 | -29.7 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_value | total | 5-12 | 29.4 | 47.1 | -17.7 | -7.63 | -44.9 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-13 | 43.5 | 54.7 | -11.2 | -3.99 | -17.3 |  |  | keep collecting (23/30) |
| money_moving+pin_value | total | 9-19 | 32.1 | 50.0 | -17.9 | -10.85 | -38.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | total | 10-19 | 34.5 | 49.7 | -15.2 | -10.02 | -34.5 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 6-11 | 35.3 | 50.6 | -15.3 | -5.6 | -32.9 |  |  | keep collecting (17/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 44.1 | -24.1 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 11-18 | 37.9 | 47.0 | -9.0 | -7.98 | -27.5 |  |  | keep collecting (29/30) |
| money_delta+pin_move | total | 2-13 | 13.3 | 41.5 | -28.2 | -11.21 | -74.8 |  |  | keep collecting (15/30) |
| money_moving+pin_move | total | 20-33 | 37.7 | 51.3 | -13.6 | -14.67 | -27.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | total | 5-7 | 41.7 | 41.8 | -0.1 | -2.33 | -19.4 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | total | 0-12 | 0.0 | 45.1 | -45.1 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| follow_move+rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 0-9 | 0.0 | 42.4 | -42.4 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 2-9 | 18.2 | 43.8 | -25.6 | -7.11 | -64.7 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | total | 0-6 | 0.0 | 46.7 | -46.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | total | 0-9 | 0.0 | 46.7 | -46.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 0-14 | 0.0 | 44.4 | -44.4 | -14.0 | -100.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | total | 0-12 | 0.0 | 45.1 | -45.1 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | total | 1-16 | 5.9 | 43.6 | -37.8 | -15.14 | -89.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 3-18 | 14.3 | 43.9 | -29.6 | -15.25 | -72.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_value | total | 13-16 | 44.8 | 47.0 | -2.1 | -4.25 | -14.7 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | total | 1-8 | 11.1 | 40.2 | -29.1 | -7.14 | -79.3 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 40.2 | -6.8 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 5-3 | 62.5 | 40.2 | 22.3 | +1.63 | 20.4 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | total | 7-8 | 46.7 | 41.5 | 5.2 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | total | 0-3 | 0.0 | 40.2 | -40.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 3-6 | 33.3 | 40.2 | -6.8 | -3.25 | -36.1 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 7-8 | 46.7 | 41.5 | 5.2 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+rlm_ratio | total | 0-2 | 0.0 | 40.2 | -40.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | total | 0-5 | 0.0 | 40.2 | -40.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | total | 3-2 | 60.0 | 55.9 | 4.1 | +0.8 | 16.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_rlm | total | 0-1 | 0.0 | 40.2 | -40.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 28-39 | 41.8 | 4.4 | -9.0 |  |
| rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 9.5 | 1.7 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| pin_move | close | 3k+ bets | 116-101 | 53.5 | 1.6 | -1.7 |  |
| pin_move | close | pin $2k+ | 119-102 | 53.8 | 2.1 | -0.7 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 48-76 | 38.7 | -2.5 | -16.2 |  |
| money_delta | close | pin $2k+ | 39-69 | 36.1 | -4.0 | -19.7 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 12-38 | 24.0 | -12.1 | -32.5 |  |
| pin_rlm | close | pin $2k+ | 13-39 | 25.0 | -10.7 | -30.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.3 | 60.8 |  |
| follow_move | close | 3k+ bets | 153-135 | 53.1 | -0.2 | -7.0 |  |
| follow_move | close | pin $2k+ | 128-104 | 55.2 | 1.3 | -3.9 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| rlm_ratio | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.1 | 16.3 |  |
| money_level | close | 3k+ bets | 192-128 | 60.0 | 1.4 | 2.8 |  |
| money_level | close | pin $2k+ | 159-103 | 60.7 | 1.9 | 3.7 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 139-180 | 43.6 | -2.1 | -11.5 |  |
| sharp_gap | close | pin $2k+ | 108-153 | 41.4 | -4.1 | -15.2 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| money_moving | close | 3k+ bets | 143-177 | 44.7 | -2.3 | -11.9 |  |
| money_moving | close | pin $2k+ | 111-150 | 42.5 | -3.8 | -15.2 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 52-63 | 45.2 | -1.6 | -5.6 |  |
| pin_value | close | pin $2k+ | 53-66 | 44.5 | -2.4 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 60-55 | 52.2 | 1.6 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 50-45 | 52.6 | 1.6 | -0.4 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.3 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.1 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 30.8 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 30.8 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.7 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.3 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.6 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.2 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.2 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 23-18 | 56.1 | 1.6 | -7.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 27-11 | 71.1 | 17.3 | 24.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 85-70 | 54.8 | 1.1 | -4.2 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.4 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 101-90 | 52.9 | -1.5 | -2.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 97-88 | 52.4 | -1.1 | -1.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 136-173 | 44.0 | -2.2 | -11.8 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.7 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 106-70 | 60.2 | 0.1 | -2.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 70-86 | 44.9 | -3.4 | -11.6 |  |
| money_delta+money_moving | close | 3k+ bets | 39-58 | 40.2 | -0.1 | -10.5 |  |
| money_level+pin_move | close | 3k+ bets | 80-53 | 60.2 | 2.3 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 64-72 | 47.1 | -1.5 | -4.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.7 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 30-31 | 49.2 | 1.5 | -12.1 |  |
| follow_move+money_moving | close | 3k+ bets | 72-85 | 45.9 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 64-71 | 47.4 | -1.6 | -6.5 |  |
| follow_move+money_delta | close | 3k+ bets | 23-30 | 43.4 | 0.1 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| money_delta+money_level | close | 3k+ bets | 18-24 | 42.9 | -4.3 | -13.6 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-20 | 35.5 | -4.4 | -15.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 38-58 | 39.6 | -0.7 | -11.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.4 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -10.0 | -32.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 28-39 | 41.8 | 4.4 | -9.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-20 | 37.5 | 4.8 | -4.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-24 | 40.0 | 5.5 | -4.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 2-9 | 18.2 | -19.2 | -60.7 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 27-31 | 46.6 | 1.1 | -14.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.3 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-22 | 40.5 | 5.3 | -4.1 |  |
| money_level+pin_value | close | 3k+ bets | 23-24 | 48.9 | -4.7 | -8.3 |  |
| money_moving+pin_value | close | 3k+ bets | 23-36 | 39.0 | -7.7 | -26.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -5.3 | -17.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 13-17 | 43.3 | 5.2 | -2.7 |  |
| money_delta+pin_value | close | 3k+ bets | 6-19 | 24.0 | -19.3 | -55.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 7-26 | 21.2 | -16.6 | -46.6 |  |
| money_delta+pin_move | close | 3k+ bets | 17-30 | 36.2 | -5.2 | -15.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-19 | 29.6 | -6.8 | -17.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-7 | 65.0 | 27.7 | 49.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -13.6 | -40.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 12-33 | 26.7 | -10.6 | -25.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 7-27 | 20.6 | -18.5 | -48.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-10 | 37.5 | 6.1 | -1.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 7-26 | 21.2 | -16.6 | -46.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 12-38 | 24.0 | -12.1 | -32.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-15 | 21.1 | -18.8 | -60.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.6 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 4-7 | 36.4 | 0.8 | -26.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -3.3 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.1 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.4 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 18-12 | 60.0 | 3.6 | 3.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 27-11 | 71.1 | 17.3 | 24.7 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 88-71 | 55.3 | 1.8 | -2.7 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.4 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 81-75 | 51.9 | -2.0 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 79-75 | 51.3 | -2.1 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 106-148 | 41.7 | -4.1 | -15.7 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.7 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 91-55 | 62.3 | 1.9 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 58-71 | 45.0 | -3.7 | -11.6 |  |
| money_delta+money_moving | close | pin $2k+ | 32-51 | 38.6 | -0.3 | -11.5 |  |
| money_level+pin_move | close | pin $2k+ | 81-54 | 60.0 | 2.2 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 66-73 | 47.5 | -1.0 | -3.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.6 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 24-25 | 49.0 | 1.4 | -13.3 |  |
| follow_move+money_moving | close | pin $2k+ | 60-70 | 46.2 | -3.4 | -10.6 |  |
| money_moving+pin_move | close | pin $2k+ | 66-72 | 47.8 | -1.1 | -5.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 9.5 | 1.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-17 | 41.4 | 6.8 | -0.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 10-37 | 21.3 | -16.6 | -46.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | 1.6 | -11.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-18 | 40.0 | 5.7 | -3.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 22-25 | 46.8 | 0.3 | -15.2 |  |
| money_level+pin_value | close | pin $2k+ | 23-25 | 47.9 | -5.8 | -10.2 |  |
| money_moving+pin_value | close | pin $2k+ | 23-37 | 38.3 | -8.6 | -27.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 25-37 | 40.3 | -6.1 | -18.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 15-17 | 46.9 | 9.1 | 4.7 |  |
| money_delta+money_level | close | pin $2k+ | 14-19 | 42.4 | -4.0 | -14.6 |  |
| money_delta+pin_value | close | pin $2k+ | 6-19 | 24.0 | -19.3 | -55.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 31-51 | 37.8 | -1.0 | -12.7 |  |
| follow_move+money_delta | close | pin $2k+ | 20-26 | 43.5 | 1.3 | -4.9 |  |
| follow_move+pin_rlm | close | pin $2k+ | 8-26 | 23.5 | -14.0 | -41.3 |  |
| money_delta+pin_move | close | pin $2k+ | 19-30 | 38.8 | -2.4 | -10.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-20 | 31.0 | -4.7 | -15.1 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-6 | 64.7 | 29.9 | 55.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-18 | 30.8 | -7.2 | -20.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -12.1 | -38.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 13-33 | 28.3 | -8.7 | -21.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 8-27 | 22.9 | -15.9 | -42.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-10 | 41.2 | 10.1 | 6.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 8-26 | 23.5 | -14.0 | -41.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 13-39 | 25.0 | -10.7 | -30.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-14 | 17.6 | -21.0 | -66.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -3.1 | -28.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.6 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.6 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 4-7 | 36.4 | 0.8 | -26.4 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -3.3 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.1 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.3 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.4 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.4 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.0 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.2 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.8 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.4 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.7 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.3 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.5 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.9 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.0 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.2 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.2 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.9 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.1 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.4 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.7 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.4 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.4 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.0 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.0 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.1 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| rlm_quiet | close | 3k+ bets | 28-39 | 41.8 | 4.4 | -9.0 |  |
| rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 9.5 | 1.7 |  |
| pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| pin_move | close | 3k+ bets | 116-101 | 53.5 | 1.6 | -1.7 |  |
| pin_move | close | pin $2k+ | 119-102 | 53.8 | 2.1 | -0.7 |  |
| money_delta | close | 1-3k bets | 2-3 | 40.0 | 6.8 | -14.6 |  |
| money_delta | close | 3k+ bets | 48-76 | 38.7 | -2.5 | -16.2 |  |
| money_delta | close | pin $2k+ | 39-69 | 36.1 | -4.0 | -19.7 |  |
| pin_rlm | close | 1-3k bets | 1-1 | 50.0 | 23.9 | 18.0 |  |
| pin_rlm | close | 3k+ bets | 12-38 | 24.0 | -12.1 | -32.5 |  |
| pin_rlm | close | pin $2k+ | 13-39 | 25.0 | -10.7 | -30.5 |  |
| follow_move | close | 1-3k bets | 7-1 | 87.5 | 33.3 | 60.8 |  |
| follow_move | close | 3k+ bets | 153-135 | 53.1 | -0.2 | -7.0 |  |
| follow_move | close | pin $2k+ | 128-104 | 55.2 | 1.3 | -3.9 |  |
| rlm_ratio | close | 1-3k bets | 1-0 | 100.0 | 73.9 | 136.0 |  |
| rlm_ratio | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| rlm_ratio | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| money_level | close | 1-3k bets | 6-3 | 66.7 | 5.1 | 16.3 |  |
| money_level | close | 3k+ bets | 192-128 | 60.0 | 1.4 | 2.8 |  |
| money_level | close | pin $2k+ | 159-103 | 60.7 | 1.9 | 3.7 |  |
| sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| sharp_gap | close | 3k+ bets | 139-180 | 43.6 | -2.1 | -11.5 |  |
| sharp_gap | close | pin $2k+ | 108-153 | 41.4 | -4.1 | -15.2 |  |
| money_moving | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| money_moving | close | 3k+ bets | 143-177 | 44.7 | -2.3 | -11.9 |  |
| money_moving | close | pin $2k+ | 111-150 | 42.5 | -3.8 | -15.2 |  |
| pin_value | close | 1-3k bets | 1-3 | 25.0 | -25.0 | -53.2 |  |
| pin_value | close | 3k+ bets | 52-63 | 45.2 | -1.6 | -5.6 |  |
| pin_value | close | pin $2k+ | 53-66 | 44.5 | -2.4 | -7.2 |  |
| consensus_gap | close | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 |  |
| consensus_gap | close | 3k+ bets | 60-55 | 52.2 | 1.6 | -3.0 |  |
| consensus_gap | close | pin $2k+ | 50-45 | 52.6 | 1.6 | -0.4 |  |
| follow_move+money_delta | close | 1-3k bets | 2-0 | 100.0 | 63.3 | 113.5 |  |
| follow_move+money_level | close | 1-3k bets | 5-1 | 83.3 | 22.1 | 42.6 |  |
| follow_move+money_moving | close | 1-3k bets | 4-1 | 80.0 | 30.8 | 62.8 |  |
| follow_move+pin_move | close | 1-3k bets | 3-1 | 75.0 | 31.6 | 55.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 4-1 | 80.0 | 30.8 | 62.8 |  |
| money_delta+money_level | close | 1-3k bets | 1-0 | 100.0 | 52.7 | 90.9 |  |
| money_delta+money_moving | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_delta+pin_move | close | 1-3k bets | 2-0 | 100.0 | 63.3 | 113.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 2-2 | 50.0 | 18.6 | 6.7 |  |
| money_level+money_moving | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_level+pin_move | close | 1-3k bets | 1-1 | 50.0 | -3.6 | -4.5 |  |
| money_level+sharp_gap | close | 1-3k bets | 3-2 | 60.0 | 4.1 | 15.6 |  |
| money_moving+pin_move | close | 1-3k bets | 2-1 | 66.7 | 22.2 | 42.3 |  |
| money_moving+sharp_gap | close | 1-3k bets | 4-5 | 44.4 | -0.6 | -9.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 2-1 | 66.7 | 22.2 | 42.3 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| money_level+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| money_moving+pin_value | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 2-0 | 100.0 | 66.8 | 115.6 |  |
| pin_value+sharp_gap | close | 1-3k bets | 0-1 | 0.0 | -59.8 | -100.0 |  |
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
| consensus_gap+follow_move | close | 3k+ bets | 23-18 | 56.1 | 1.6 | -7.5 |  |
| consensus_gap+pin_move | close | 3k+ bets | 27-11 | 71.1 | 17.3 | 24.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | 3k+ bets | 85-70 | 54.8 | 1.1 | -4.2 |  |
| follow_move+pin_value | close | 3k+ bets | 17-23 | 42.5 | -7.4 | -20.0 |  |
| money_level+money_moving | close | 3k+ bets | 101-90 | 52.9 | -1.5 | -2.2 |  |
| money_level+sharp_gap | close | 3k+ bets | 97-88 | 52.4 | -1.1 | -1.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 136-173 | 44.0 | -2.2 | -11.8 |  |
| pin_move+pin_value | close | 3k+ bets | 31-30 | 50.8 | 1.7 | 1.6 |  |
| follow_move+money_level | close | 3k+ bets | 106-70 | 60.2 | 0.1 | -2.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 70-86 | 44.9 | -3.4 | -11.6 |  |
| money_delta+money_moving | close | 3k+ bets | 39-58 | 40.2 | -0.1 | -10.5 |  |
| money_level+pin_move | close | 3k+ bets | 80-53 | 60.2 | 2.3 | 1.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 64-72 | 47.1 | -1.5 | -4.1 |  |
| consensus_gap+money_level | close | 3k+ bets | 39-19 | 67.2 | 5.7 | 9.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 30-31 | 49.2 | 1.5 | -12.1 |  |
| follow_move+money_moving | close | 3k+ bets | 72-85 | 45.9 | -3.8 | -11.7 |  |
| money_moving+pin_move | close | 3k+ bets | 64-71 | 47.4 | -1.6 | -6.5 |  |
| follow_move+money_delta | close | 3k+ bets | 23-30 | 43.4 | 0.1 | -7.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| money_delta+money_level | close | 3k+ bets | 18-24 | 42.9 | -4.3 | -13.6 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 11-20 | 35.5 | -4.4 | -15.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 38-58 | 39.6 | -0.7 | -11.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 4-19 | 17.4 | -27.4 | -66.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 18-43 | 29.5 | -10.0 | -32.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 19-45 | 29.7 | -9.2 | -31.6 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 28-39 | 41.8 | 4.4 | -9.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 12-20 | 37.5 | 4.8 | -4.6 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 16-24 | 40.0 | 5.5 | -4.6 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 2-9 | 18.2 | -19.2 | -60.7 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 27-31 | 46.6 | 1.1 | -14.0 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 3-6 | 33.3 | 0.3 | -31.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 15-22 | 40.5 | 5.3 | -4.1 |  |
| money_level+pin_value | close | 3k+ bets | 23-24 | 48.9 | -4.7 | -8.3 |  |
| money_moving+pin_value | close | 3k+ bets | 23-36 | 39.0 | -7.7 | -26.4 |  |
| pin_value+sharp_gap | close | 3k+ bets | 25-36 | 41.0 | -5.3 | -17.1 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 13-17 | 43.3 | 5.2 | -2.7 |  |
| money_delta+pin_value | close | 3k+ bets | 6-19 | 24.0 | -19.3 | -55.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 7-26 | 21.2 | -16.6 | -46.6 |  |
| money_delta+pin_move | close | 3k+ bets | 17-30 | 36.2 | -5.2 | -15.5 |  |
| money_delta+pin_rlm | close | 3k+ bets | 8-19 | 29.6 | -6.8 | -17.5 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 13-7 | 65.0 | 27.7 | 49.0 |  |
| money_moving+pin_rlm | close | 3k+ bets | 11-37 | 22.9 | -13.6 | -40.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 12-33 | 26.7 | -10.6 | -25.0 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 7-27 | 20.6 | -18.5 | -48.2 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 6-10 | 37.5 | 6.1 | -1.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 7-26 | 21.2 | -16.6 | -46.6 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 12-38 | 24.0 | -12.1 | -32.5 |  |
| consensus_gap+money_delta | close | 3k+ bets | 4-15 | 21.1 | -18.8 | -60.6 |  |
| money_level+pin_rlm | close | 3k+ bets | 0-12 | 0.0 | -42.6 | -100.0 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 4-7 | 36.4 | 0.8 | -26.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-11 | 35.3 | -3.3 | -12.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 4-3 | 57.1 | 15.1 | 11.4 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 2-7 | 22.2 | -19.4 | -55.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 18-12 | 60.0 | 3.6 | 3.2 |  |
| consensus_gap+pin_move | close | pin $2k+ | 27-11 | 71.1 | 17.3 | 24.7 |  |
| consensus_gap+pin_value | close | pin $2k+ | 23-24 | 48.9 | 2.0 | 7.4 |  |
| follow_move+pin_move | close | pin $2k+ | 88-71 | 55.3 | 1.8 | -2.7 |  |
| follow_move+pin_value | close | pin $2k+ | 17-23 | 42.5 | -7.4 | -20.0 |  |
| money_level+money_moving | close | pin $2k+ | 81-75 | 51.9 | -2.0 | -3.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 79-75 | 51.3 | -2.1 | -3.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 106-148 | 41.7 | -4.1 | -15.7 |  |
| pin_move+pin_value | close | pin $2k+ | 31-30 | 50.8 | 1.7 | 1.6 |  |
| follow_move+money_level | close | pin $2k+ | 91-55 | 62.3 | 1.9 | 0.8 |  |
| follow_move+sharp_gap | close | pin $2k+ | 58-71 | 45.0 | -3.7 | -11.6 |  |
| money_delta+money_moving | close | pin $2k+ | 32-51 | 38.6 | -0.3 | -11.5 |  |
| money_level+pin_move | close | pin $2k+ | 81-54 | 60.0 | 2.2 | 1.1 |  |
| pin_move+sharp_gap | close | pin $2k+ | 66-73 | 47.5 | -1.0 | -3.1 |  |
| consensus_gap+money_level | close | pin $2k+ | 32-15 | 68.1 | 6.6 | 13.3 |  |
| consensus_gap+money_moving | close | pin $2k+ | 24-25 | 49.0 | 1.4 | -13.3 |  |
| follow_move+money_moving | close | pin $2k+ | 60-70 | 46.2 | -3.4 | -10.6 |  |
| money_moving+pin_move | close | pin $2k+ | 66-72 | 47.8 | -1.1 | -5.5 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 24-27 | 47.1 | 9.5 | 1.7 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 12-17 | 41.4 | 6.8 | -0.2 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 10-37 | 21.3 | -16.6 | -46.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 8-16 | 33.3 | 1.6 | -11.3 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 12-18 | 40.0 | 5.7 | -3.6 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 10-38 | 20.8 | -16.8 | -47.7 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 22-25 | 46.8 | 0.3 | -15.2 |  |
| money_level+pin_value | close | pin $2k+ | 23-25 | 47.9 | -5.8 | -10.2 |  |
| money_moving+pin_value | close | pin $2k+ | 23-37 | 38.3 | -8.6 | -27.6 |  |
| pin_value+sharp_gap | close | pin $2k+ | 25-37 | 40.3 | -6.1 | -18.4 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 15-17 | 46.9 | 9.1 | 4.7 |  |
| money_delta+money_level | close | pin $2k+ | 14-19 | 42.4 | -4.0 | -14.6 |  |
| money_delta+pin_value | close | pin $2k+ | 6-19 | 24.0 | -19.3 | -55.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 31-51 | 37.8 | -1.0 | -12.7 |  |
| follow_move+money_delta | close | pin $2k+ | 20-26 | 43.5 | 1.3 | -4.9 |  |
| follow_move+pin_rlm | close | pin $2k+ | 8-26 | 23.5 | -14.0 | -41.3 |  |
| money_delta+pin_move | close | pin $2k+ | 19-30 | 38.8 | -2.4 | -10.2 |  |
| money_delta+pin_rlm | close | pin $2k+ | 9-20 | 31.0 | -4.7 | -15.1 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 11-6 | 64.7 | 29.9 | 55.4 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 8-18 | 30.8 | -7.2 | -20.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 12-38 | 24.0 | -12.1 | -38.4 |  |
| pin_move+pin_rlm | close | pin $2k+ | 13-33 | 28.3 | -8.7 | -21.5 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 8-27 | 22.9 | -15.9 | -42.9 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 7-10 | 41.2 | 10.1 | 6.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 8-26 | 23.5 | -14.0 | -41.3 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 13-39 | 25.0 | -10.7 | -30.5 |  |
| consensus_gap+money_delta | close | pin $2k+ | 3-14 | 17.6 | -21.0 | -66.8 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 2-4 | 33.3 | -3.1 | -28.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 0-12 | 0.0 | -42.6 | -100.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 1-16 | 5.9 | -38.6 | -88.7 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 4-7 | 36.4 | 0.8 | -26.4 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-11 | 35.3 | -3.3 | -12.0 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-3 | 57.1 | 15.1 | 11.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 3-2 | 60.0 | 24.3 | 24.3 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 2-7 | 22.2 | -19.4 | -55.4 |  |
| rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.4 | -100.0 | 0.5 |
| money_delta | early | <1k bets | 0-1 | 0.0 | -26.1 | -100.0 | -5.3 |
| follow_move | early | 1-3k bets | 3-2 | 60.0 | -4.0 | 11.3 | -0.28 |
| follow_move | early | <1k bets | 78-72 | 52.0 | 0.1 | -2.2 | 0.08 |
| follow_move | early | first seen late | 1-2 | 33.3 | -22.2 | -37.2 | -1.77 |
| follow_move | early | pin $2k+ | 1-1 | 50.0 | 16.8 | 47.5 | 2.8 |
| rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| money_level | early | 1-3k bets | 2-1 | 66.7 | -2.5 | 21.9 | -1.13 |
| money_level | early | <1k bets | 9-10 | 47.4 | -11.4 | -32.8 | -1.31 |
| money_level | early | first seen late | 3-0 | 100.0 | 39.7 | 85.0 | -2.43 |
| sharp_gap | early | 1-3k bets | 2-1 | 66.7 | 29.3 | 39.1 | 1.37 |
| sharp_gap | early | <1k bets | 7-11 | 38.9 | -0.5 | 19.6 | 0.12 |
| sharp_gap | early | first seen late | 2-1 | 66.7 | 12.9 | 23.9 | -2.43 |
| money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| money_moving | early | <1k bets | 0-3 | 0.0 | -53.3 | -100.0 | -0.63 |
| money_moving | early | first seen late | 1-1 | 50.0 | 7.0 | -8.4 | 3.15 |
| pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 2-1 | 66.7 | 33.5 | 34.7 | 1.37 |
| consensus_gap | early | <1k bets | 36-43 | 45.6 | -0.2 | 2.5 | 1.11 |
| consensus_gap | early | first seen late | 2-1 | 66.7 | 22.2 | 22.2 | 1.77 |
| consensus_gap+money_moving | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 23.9 | 11.0 | 2.05 |
| follow_move+money_level | early | 1-3k bets | 2-1 | 66.7 | -2.5 | 21.9 | -1.13 |
| money_moving+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -26.1 | -100.0 | 6.0 |
| follow_move+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 40.2 | 95.2 | 0.0 |
| consensus_gap+money_level | early | <1k bets | 3-4 | 42.9 | -10.6 | -24.5 | -0.29 |
| consensus_gap+sharp_gap | early | <1k bets | 4-6 | 40.0 | 4.3 | 55.9 | 1.14 |
| money_level+sharp_gap | early | <1k bets | 4-7 | 36.4 | -11.5 | -42.5 | -1.04 |
| follow_move+rlm_quiet | early | <1k bets | 2-3 | 40.0 | 11.1 | 72.0 | 2.08 |
| follow_move+rlm_ratio | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| follow_move+sharp_gap | early | <1k bets | 3-4 | 42.9 | 3.1 | -15.1 | -0.33 |
| rlm_quiet+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_quiet+sharp_gap | early | <1k bets | 1-2 | 33.3 | 7.2 | 13.3 | 3.07 |
| rlm_ratio+sharp_gap | early | <1k bets | 1-3 | 25.0 | -1.1 | -15.0 | 2.15 |
| consensus_gap+follow_move | early | <1k bets | 8-10 | 44.4 | -2.1 | -3.2 | 1.18 |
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
| consensus_gap+money_level | early | first seen late | 2-0 | 100.0 | 46.4 | 83.3 | -0.5 |
| consensus_gap+sharp_gap | early | first seen late | 1-0 | 100.0 | 52.7 | 83.3 | -1.0 |
| follow_move+rlm_quiet | early | first seen late | 0-2 | 0.0 | -46.4 | -100.0 | 0.5 |
| money_level+sharp_gap | early | first seen late | 2-0 | 100.0 | 39.4 | 85.9 | -3.65 |
| consensus_gap+money_moving | early | first seen late | 1-1 | 50.0 | 7.0 | -8.4 | 3.15 |
| follow_move+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 1-1 | 50.0 | -7.0 | -5.8 | -3.15 |
| money_level+money_moving | early | first seen late | 1-0 | 100.0 | 40.2 | 83.3 | 0.0 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 0-1 | 0.0 | -40.2 | -100.0 | 0.0 |
| follow_move+money_level | early | first seen late | 1-0 | 100.0 | 26.1 | 88.5 | -6.3 |
| follow_move+pin_value | early | pin $2k+ | 0-1 | 0.0 | -40.2 | -100.0 | 1.0 |
