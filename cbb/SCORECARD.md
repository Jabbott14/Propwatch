# CBB scorecard

Generated 2026-12-23 01:47 UTC. 1953 graded games (45 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1254 on or after it (forward).**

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
sample ran **48.0% favourites** (n=1950) and **50.1% overs** (n=1953) and **72.2% moneyline favourites** (n=1739).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1254 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-74 | 41.3 | 37.9 | 3.3 | +12.83 | 10.2 | 0.36 | 40.5 | no edge shown yet |
| pin_move | both | 24-37 | 39.3 | 51.3 | -12.0 | -14.43 | -23.7 | 0.31 | 44.3 | DROP: below break-even |
| money_delta | both | 7-10 | 41.2 | 38.7 | 2.5 | -0.75 | -4.4 | 1.42 | 64.7 | keep collecting (17/30) |
| pin_rlm | both | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | both | 1030-939 | 52.3 | 49.7 | 2.6 | -20.95 | -1.1 | 0.04 | 38.0 | no edge shown yet |
| rlm_ratio | both | 27-31 | 46.6 | 37.3 | 9.2 | +29.26 | 50.4 | 0.22 | 46.6 | no edge shown yet |
| money_level | both | 191-120 | 61.4 | 58.3 | 3.1 | -5.18 | -1.7 | -0.12 | 37.3 | no edge shown yet |
| sharp_gap | both | 150-132 | 53.2 | 49.4 | 3.8 | +15.77 | 5.6 | 0.05 | 39.4 | no edge shown yet |
| money_moving | both | 109-95 | 53.4 | 49.3 | 4.1 | +23.66 | 11.6 | 0.3 | 43.6 | no edge shown yet |
| pin_value | both | 40-47 | 46.0 | 50.1 | -4.2 | -11.35 | -13.1 | 0.14 | 37.9 | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 502-469 | 51.7 | 52.7 | -1.0 | -65.26 | -6.7 | 0.48 | 47.4 | DROP: below break-even |
| follow_move+money_level | both | 87-35 | 71.3 | 58.5 | 12.8 | +15.78 | 12.9 | 0.16 | 41.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 75-55 | 57.7 | 48.1 | 9.6 | +31.56 | 24.3 | 0.27 | 42.3 | no edge shown yet |
| money_level+sharp_gap | both | 107-66 | 61.8 | 55.9 | 6.0 | +2.43 | 1.4 | -0.06 | 37.0 | no edge shown yet |
| follow_move+money_moving | both | 51-40 | 56.0 | 47.9 | 8.1 | +29.91 | 32.9 | 0.52 | 45.1 | no edge shown yet |
| money_level+money_moving | both | 65-40 | 61.9 | 55.0 | 6.9 | +7.21 | 6.9 | 0.25 | 43.8 | no edge shown yet |
| consensus_gap+money_level | both | 53-33 | 61.6 | 63.5 | -1.9 | -9.27 | -10.8 | -0.08 | 37.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 52-74 | 41.3 | 37.9 | 3.3 | +12.83 | 10.2 | 0.36 | 40.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 27-31 | 46.6 | 37.3 | 9.2 | +29.26 | 50.4 | 0.22 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-22 | 46.3 | 35.7 | 10.6 | +25.87 | 63.1 | -0.04 | 41.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | both | 24-29 | 45.3 | 37.7 | 7.6 | +23.64 | 44.6 | 0.2 | 41.5 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 27-31 | 46.6 | 37.3 | 9.2 | +29.26 | 50.4 | 0.22 | 46.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 79-49 | 61.7 | 55.7 | 6.1 | +14.83 | 11.6 | 0.87 | 54.7 | no edge shown yet |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 39.2 | 5.8 | +21.53 | 53.8 | 0.55 | 42.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-13 | 55.2 | 35.2 | 20.0 | +32.53 | 112.2 | 1.1 | 58.6 | keep collecting (29/30) |
| money_moving+sharp_gap | both | 67-56 | 54.5 | 46.9 | 7.6 | +32.99 | 26.8 | 0.37 | 47.2 | no edge shown yet |
| consensus_gap+money_moving | both | 22-14 | 61.1 | 54.2 | 6.9 | +7.99 | 22.2 | 1.09 | 58.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 33-27 | 55.0 | 56.8 | -1.8 | -2.33 | -3.9 | -0.04 | 38.3 | no edge shown yet |
| money_level+rlm_ratio | both | 7-9 | 43.8 | 40.7 | 3.0 | +2.43 | 15.2 | 0.95 | 62.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 11-17 | 39.3 | 49.9 | -10.7 | -6.02 | -21.5 | 0.16 | 39.3 | keep collecting (28/30) |
| follow_move+money_delta | both | 5-5 | 50.0 | 39.5 | 10.5 | +2.43 | 24.3 | 1.3 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 1-3 | 25.0 | 39.0 | -14.0 | -2.09 | -52.3 | 1.68 | 100.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 7-10 | 41.2 | 38.7 | 2.5 | -0.75 | -4.4 | 1.42 | 64.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 3-5 | 37.5 | 36.4 | 1.1 | +0.56 | 7.0 | 1.62 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 5-9 | 35.7 | 36.0 | -0.3 | -1.62 | -11.6 | 1.72 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 11-8 | 57.9 | 50.2 | 7.7 | +2.01 | 10.6 | -0.47 | 21.1 | keep collecting (19/30) |
| consensus_gap+pin_move | both | 6-4 | 60.0 | 56.3 | 3.7 | +1.02 | 10.2 | 0.4 | 40.0 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 17-14 | 54.8 | 48.9 | 6.0 | +0.92 | 3.0 | 0.21 | 32.3 | no edge shown yet |
| money_level+pin_move | both | 4-7 | 36.4 | 52.2 | -15.9 | -4.02 | -36.6 | -0.32 | 36.4 | keep collecting (11/30) |
| money_level+pin_value | both | 8-7 | 53.3 | 51.7 | 1.6 | +0.2 | 1.3 | 0.45 | 40.0 | keep collecting (15/30) |
| pin_move+pin_value | both | 9-16 | 36.0 | 50.7 | -14.7 | -7.78 | -31.1 | 0.45 | 44.0 | keep collecting (25/30) |
| money_moving+pin_value | both | 6-4 | 60.0 | 52.4 | 7.6 | +1.46 | 14.6 | 0.87 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | both | 2-7 | 22.2 | 52.5 | -30.3 | -5.22 | -58.0 | 0.74 | 55.6 | keep collecting (9/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_ratio | both | 3-0 | 100.0 | 35.5 | 64.5 | +11.17 | 372.3 | 0.2 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | both | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | both | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 1-9 | 10.0 | 46.1 | -36.1 | -8.83 | -88.3 | 0.16 | 50.0 | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 34.9 | 8.0 | +1.56 | 22.3 | 1.43 | 57.1 | keep collecting (7/30) |
| consensus_gap+rlm_quiet | both | 3-1 | 75.0 | 39.3 | 35.7 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.4 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | both | 0-5 | 0.0 | 37.1 | -37.1 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | both | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.2 | -20.2 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 26-54 | 32.5 | 31.2 | 1.3 | +8.79 | 11.0 | 0.31 | 36.2 | no edge shown yet |
| rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 15.9 | +0.91 | 30.3 | 0.33 | 33.3 | keep collecting (3/30) |
| rlm_quiet | total | 24-19 | 55.8 | 49.5 | 6.3 | +3.12 | 7.3 | 0.47 | 48.8 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 55.4 | -17.9 | -3.88 | -24.3 | 0.58 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 6-13 | 31.6 | 49.7 | -18.1 | -7.55 | -39.7 | 0.16 | 26.3 | keep collecting (19/30) |
| pin_move | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.0 | -11.5 | 0.27 | 50.0 | keep collecting (26/30) |
| money_delta | moneyline | 2-7 | 22.2 | 28.5 | -6.3 | -2.35 | -26.1 | 1.23 | 77.8 | keep collecting (9/30) |
| money_delta | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 3-3 | 50.0 | 49.5 | 0.5 | -0.27 | -4.5 | 2.17 | 66.7 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | keep collecting (7/30) |
| follow_move | moneyline | 376-323 | 53.8 | 48.9 | 4.9 | -8.55 | -1.2 | -0.07 | 39.5 | no edge shown yet |
| follow_move | spread | 286-271 | 51.3 | 50.3 | 1.0 | -3.73 | -0.7 | -0.03 | 30.0 | no edge shown yet |
| follow_move | total | 368-345 | 51.6 | 50.0 | 1.6 | -8.67 | -1.2 | 0.21 | 42.9 | no edge shown yet |
| rlm_ratio | moneyline | 15-23 | 39.5 | 30.8 | 8.7 | +26.22 | 69.0 | -0.09 | 39.5 | no edge shown yet |
| rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| rlm_ratio | total | 12-6 | 66.7 | 49.5 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | keep collecting (18/30) |
| money_level | moneyline | 113-51 | 68.9 | 65.5 | 3.4 | -6.87 | -4.2 | -0.15 | 38.4 | no edge shown yet |
| money_level | spread | 6-9 | 40.0 | 49.0 | -9.0 | -3.48 | -23.2 | 0.27 | 26.7 | keep collecting (15/30) |
| money_level | total | 72-60 | 54.5 | 50.4 | 4.1 | +5.17 | 3.9 | -0.13 | 37.1 | no edge shown yet |
| sharp_gap | moneyline | 81-66 | 55.1 | 49.0 | 6.1 | +18.88 | 12.8 | -0.22 | 38.1 | no edge shown yet |
| sharp_gap | spread | 3-12 | 20.0 | 49.3 | -29.3 | -9.31 | -62.1 | 0.8 | 46.7 | keep collecting (15/30) |
| sharp_gap | total | 66-54 | 55.0 | 50.0 | 5.0 | +6.21 | 5.2 | 0.29 | 40.0 | no edge shown yet |
| money_moving | moneyline | 55-44 | 55.6 | 48.5 | 7.1 | +25.42 | 25.7 | 0.3 | 46.5 | no edge shown yet |
| money_moving | spread | 4-8 | 33.3 | 50.4 | -17.0 | -4.34 | -36.2 | 0.83 | 41.7 | keep collecting (12/30) |
| money_moving | total | 50-43 | 53.8 | 50.0 | 3.8 | +2.59 | 2.8 | 0.23 | 40.9 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 17-25 | 40.5 | 49.6 | -9.1 | -10.08 | -24.0 | 0.21 | 33.3 | DROP: below break-even |
| pin_value | total | 23-19 | 54.8 | 50.2 | 4.6 | +1.73 | 4.1 | -0.12 | 38.1 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 234-224 | 51.1 | 56.1 | -5.0 | -57.14 | -12.5 | 0.52 | 49.6 | DROP: below break-even |
| consensus_gap | spread | 118-95 | 55.4 | 49.3 | 6.1 | +6.73 | 3.2 | 0.29 | 40.4 | no edge shown yet |
| consensus_gap | total | 150-150 | 50.0 | 50.1 | -0.1 | -14.85 | -4.9 | 0.54 | 49.0 | no edge shown yet |
| consensus_gap+money_level | moneyline | 46-20 | 69.7 | 67.6 | 2.1 | -2.51 | -3.8 | -0.1 | 42.4 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 26-54 | 32.5 | 31.2 | 1.3 | +8.79 | 11.0 | 0.31 | 36.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 15-23 | 39.5 | 30.8 | 8.7 | +26.22 | 69.0 | -0.09 | 39.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 40-27 | 59.7 | 46.5 | 13.2 | +27.5 | 41.0 | -0.07 | 34.3 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-18 | 37.9 | 30.0 | 7.9 | +22.56 | 77.8 | -0.16 | 37.9 | keep collecting (29/30) |
| rlm_quiet+sharp_gap | moneyline | 12-20 | 37.5 | 29.9 | 7.6 | +21.6 | 67.5 | -0.07 | 37.5 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 15-23 | 39.5 | 30.8 | 8.7 | +26.22 | 69.0 | -0.09 | 39.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 48-24 | 66.7 | 60.1 | 6.5 | +11.99 | 16.7 | 0.78 | 50.0 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 16-7 | 69.6 | 56.5 | 13.0 | +9.53 | 41.5 | 1.13 | 56.5 | keep collecting (23/30) |
| consensus_gap+sharp_gap | moneyline | 27-14 | 65.9 | 60.0 | 5.9 | +5.29 | 12.9 | -0.1 | 41.5 | no edge shown yet |
| money_level+money_moving | moneyline | 35-15 | 70.0 | 60.3 | 9.7 | +5.02 | 10.0 | 0.4 | 44.0 | no edge shown yet |
| money_level+sharp_gap | moneyline | 63-28 | 69.2 | 61.1 | 8.1 | +0.56 | 0.6 | -0.27 | 35.2 | no edge shown yet |
| money_moving+sharp_gap | moneyline | 35-29 | 54.7 | 44.0 | 10.7 | +30.9 | 48.3 | 0.35 | 48.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | moneyline | 51-13 | 79.7 | 66.1 | 13.6 | +5.03 | 7.9 | 0.01 | 34.4 | no edge shown yet |
| follow_move+money_moving | moneyline | 28-21 | 57.1 | 46.1 | 11.1 | +27.83 | 56.8 | 0.34 | 38.8 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 33.5 | 5.0 | +20.17 | 77.6 | 0.65 | 46.2 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 12-10 | 54.5 | 30.5 | 24.1 | +31.89 | 145.0 | 0.95 | 54.5 | keep collecting (22/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.2 | -57.2 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 4-5 | 44.4 | 33.3 | 11.2 | +3.66 | 40.7 | 0.13 | 44.4 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 40.8 | -40.8 | -7.0 | -100.0 | 0.49 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 2-7 | 22.2 | 28.5 | -6.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-7 | 22.2 | 28.5 | -6.3 | -2.35 | -26.1 | 1.23 | 77.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | 1.85 | 100.0 | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 2-3 | 40.0 | 28.5 | 11.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 28.5 | 11.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 2-3 | 40.0 | 28.5 | 11.5 | +1.65 | 33.0 | 2.0 | 80.0 | keep collecting (5/30) |
| consensus_gap+rlm_quiet | moneyline | 3-1 | 75.0 | 39.3 | 35.7 | +10.68 | 267.1 | 1.0 | 75.0 | keep collecting (4/30) |
| follow_move+pin_move | moneyline | 2-4 | 33.3 | 50.0 | -16.7 | -1.28 | -21.3 | -0.58 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.2 | -23.8 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 37.1 | -37.1 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.8 | -26.2 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 2-1 | 66.7 | 71.5 | -4.8 | +0.46 | 15.4 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 28.5 | 71.5 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.5 | -28.5 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.5 | -28.5 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 71.5 | -71.5 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 4-4 | 50.0 | 49.5 | 0.5 | -0.33 | -4.1 | 0.5 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | spread | 2-3 | 40.0 | 51.3 | -11.3 | -1.13 | -22.6 | 1.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.22 | -46.1 | 1.14 | 42.9 | keep collecting (7/30) |
| money_level+money_moving | spread | 1-5 | 16.7 | 49.3 | -32.6 | -4.09 | -68.2 | 1.17 | 50.0 | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-9 | 25.0 | 48.9 | -23.9 | -6.32 | -52.6 | 0.67 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | spread | 1-7 | 12.5 | 50.0 | -37.5 | -6.09 | -76.1 | 1.25 | 62.5 | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 2.5 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.14 | -22.8 | -0.6 | 0.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 49.3 | -27.1 | -5.19 | -57.6 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 7-7 | 50.0 | 48.8 | 1.2 | -1.09 | -7.8 | 0.07 | 21.4 | keep collecting (14/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -15.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.55 | -17.2 | 0.67 | 44.4 | keep collecting (9/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.2 | -52.2 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 15.9 | +0.91 | 30.3 | 0.33 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.05 | -51.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.1 | -1.1 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 0-2 | 0.0 | 47.8 | -47.8 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-2 | 0.0 | 47.8 | -47.8 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.2 | 47.8 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.2 | -2.2 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.2 | 47.8 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 32-18 | 64.0 | 50.3 | 13.7 | +11.08 | 22.2 | 0.3 | 52.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 33-23 | 58.9 | 49.9 | 9.0 | +7.28 | 13.0 | 0.57 | 51.8 | no edge shown yet |
| money_level+sharp_gap | total | 41-29 | 58.6 | 50.3 | 8.2 | +8.18 | 11.7 | 0.09 | 40.0 | no edge shown yet |
| follow_move+money_moving | total | 21-16 | 56.8 | 50.0 | 6.8 | +3.22 | 8.7 | 0.62 | 54.1 | no edge shown yet |
| money_level+money_moving | total | 29-20 | 59.2 | 50.4 | 8.8 | +6.28 | 12.8 | -0.02 | 42.9 | no edge shown yet |
| follow_move+rlm_quiet | total | 24-19 | 55.8 | 49.5 | 6.3 | +3.12 | 7.3 | 0.47 | 48.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 12-6 | 66.7 | 49.5 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.5 | 17.1 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 12-8 | 60.0 | 49.5 | 10.5 | +3.04 | 15.2 | 0.55 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 12-6 | 66.7 | 49.5 | 17.1 | +5.04 | 28.0 | 0.61 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.5 | 8.8 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.5 | 17.1 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 31-20 | 60.8 | 50.0 | 10.8 | +8.19 | 16.1 | 0.27 | 43.1 | no edge shown yet |
| follow_move+pin_move | total | 7-8 | 46.7 | 50.0 | -3.4 | -1.59 | -10.6 | 0.6 | 53.3 | keep collecting (15/30) |
| consensus_gap+follow_move | total | 27-20 | 57.4 | 49.9 | 7.5 | +4.39 | 9.3 | 1.04 | 63.8 | no edge shown yet |
| consensus_gap+money_level | total | 7-11 | 38.9 | 50.4 | -11.5 | -4.75 | -26.4 | 0.0 | 22.2 | keep collecting (18/30) |
| consensus_gap+sharp_gap | total | 6-11 | 35.3 | 50.1 | -14.8 | -5.62 | -33.1 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.5 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 3-3 | 50.0 | 49.5 | 0.5 | -0.27 | -4.5 | 2.17 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.5 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 2.6 | 80.0 | keep collecting (5/30) |
| money_level+rlm_ratio | total | 3-2 | 60.0 | 49.5 | 10.5 | +0.77 | 15.4 | 1.8 | 100.0 | keep collecting (5/30) |
| follow_move+pin_value | total | 9-5 | 64.3 | 50.1 | 14.1 | +3.15 | 22.5 | -0.43 | 28.6 | keep collecting (14/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 10-6 | 62.5 | 50.2 | 12.3 | +3.02 | 18.9 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | total | 2-4 | 33.3 | 50.5 | -17.1 | -2.14 | -35.7 | -0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 7-3 | 70.0 | 50.4 | 19.6 | +3.25 | 32.5 | 0.5 | 40.0 | keep collecting (10/30) |
| pin_move+pin_value | total | 7-8 | 46.7 | 50.2 | -3.5 | -1.59 | -10.6 | 0.33 | 46.7 | keep collecting (15/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.54 | -11.9 | 1.0 | 61.5 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.8 | 35.9 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 49.5 | 50.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-2 | 50.0 | 50.2 | -0.2 | -0.22 | -5.5 | 0.75 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | total | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | 1.33 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 489-701 | 41.1 | 41.2 | -0.1 | -70.48 | -5.9 |  |  | no edge shown yet |
| pin_move | both | 961-952 | 50.2 | 49.4 | 0.9 | -8.08 | -0.4 |  |  | no edge shown yet |
| money_delta | both | 539-655 | 45.1 | 43.5 | 1.6 | -26.71 | -2.2 |  |  | no edge shown yet |
| pin_rlm | both | 244-325 | 42.9 | 40.6 | 2.3 | +1.26 | 0.2 |  |  | no edge shown yet |
| follow_move | both | 1504-1483 | 50.4 | 49.6 | 0.7 | -122.86 | -4.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 343-466 | 42.4 | 41.5 | 0.9 | -33.76 | -4.2 |  |  | no edge shown yet |
| money_level | both | 1987-1504 | 56.9 | 55.7 | 1.2 | -145.39 | -4.2 |  |  | DROP: below break-even |
| sharp_gap | both | 1592-1736 | 47.8 | 48.1 | -0.2 | -217.07 | -6.5 |  |  | DROP: below break-even |
| money_moving | both | 1598-1733 | 48.0 | 48.3 | -0.3 | -218.14 | -6.5 |  |  | DROP: below break-even |
| pin_value | both | 677-622 | 52.1 | 49.3 | 2.8 | +20.93 | 1.6 |  |  | no edge shown yet |
| consensus_gap | both | 563-462 | 54.9 | 54.0 | 1.0 | -46.5 | -4.5 |  |  | no edge shown yet |
| follow_move+pin_move | both | 707-695 | 50.4 | 49.3 | 1.2 | +5.37 | 0.4 |  |  | no edge shown yet |
| money_delta+money_moving | both | 402-536 | 42.9 | 42.4 | 0.5 | -36.02 | -3.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 400-530 | 43.0 | 42.3 | 0.7 | -31.67 | -3.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 1547-1691 | 47.8 | 48.1 | -0.3 | -206.22 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 396-226 | 63.7 | 61.3 | 2.4 | -8.06 | -1.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 489-701 | 41.1 | 41.2 | -0.1 | -70.48 | -5.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 253-290 | 46.6 | 42.5 | 4.1 | +39.98 | 7.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 186-134 | 58.1 | 55.3 | 2.8 | -5.19 | -1.6 |  |  | no edge shown yet |
| follow_move+money_level | both | 802-589 | 57.7 | 56.2 | 1.4 | -47.56 | -3.4 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1016-877 | 53.7 | 53.3 | 0.4 | -104.62 | -5.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1010-875 | 53.6 | 53.1 | 0.5 | -104.73 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_moving | both | 237-224 | 51.4 | 51.9 | -0.5 | -21.75 | -4.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 140-108 | 56.5 | 53.4 | 3.1 | +11.28 | 4.5 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 174-157 | 52.6 | 48.5 | 4.0 | +19.34 | 5.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 236-225 | 51.2 | 51.4 | -0.2 | -20.97 | -4.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 767-829 | 48.1 | 47.9 | 0.2 | -78.31 | -4.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 247-194 | 56.0 | 49.9 | 6.1 | +36.77 | 8.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 766-838 | 47.8 | 47.7 | 0.0 | -84.11 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 480-425 | 53.0 | 53.5 | -0.5 | -38.74 | -4.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 343-312 | 52.4 | 50.4 | 2.0 | -12.86 | -2.0 |  |  | no edge shown yet |
| money_moving+pin_move | both | 508-538 | 48.6 | 47.7 | 0.9 | +2.9 | 0.3 |  |  | no edge shown yet |
| money_moving+pin_value | both | 309-296 | 51.1 | 48.6 | 2.4 | +7.16 | 1.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 314-282 | 52.7 | 50.0 | 2.7 | -1.42 | -0.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 501-546 | 47.9 | 47.5 | 0.4 | -8.26 | -0.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 312-304 | 50.6 | 48.7 | 1.9 | +1.73 | 0.3 |  |  | no edge shown yet |
| follow_move+money_delta | both | 262-343 | 43.3 | 43.3 | 0.0 | -41.81 | -6.9 |  |  | no edge shown yet |
| money_delta+pin_move | both | 181-203 | 47.1 | 44.6 | 2.6 | +6.42 | 1.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 158-229 | 40.8 | 40.2 | 0.6 | -24.45 | -6.3 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 343-466 | 42.4 | 41.5 | 0.9 | -33.76 | -4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 272-385 | 41.4 | 40.6 | 0.8 | -20.69 | -3.1 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 337-453 | 42.7 | 41.6 | 1.1 | -27.42 | -3.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 223-336 | 39.9 | 39.4 | 0.5 | -17.24 | -3.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 272-392 | 41.0 | 40.5 | 0.4 | -27.07 | -4.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 343-466 | 42.4 | 41.5 | 0.9 | -33.76 | -4.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 124-139 | 47.1 | 47.2 | -0.0 | -20.01 | -7.6 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 32-53 | 37.6 | 39.7 | -2.0 | -21.61 | -25.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 31-31 | 50.0 | 39.6 | 10.4 | +0.14 | 0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+rlm_ratio | both | 170-250 | 40.5 | 41.2 | -0.8 | -34.62 | -8.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 24-31 | 43.6 | 40.2 | 3.4 | -6.15 | -11.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 58-55 | 51.3 | 46.3 | 5.0 | -0.84 | -0.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 241-314 | 43.4 | 40.6 | 2.8 | +9.1 | 1.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 244-325 | 42.9 | 40.6 | 2.3 | +1.26 | 0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 93-100 | 48.2 | 46.4 | 1.8 | -12.63 | -6.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 57-54 | 51.4 | 40.3 | 11.0 | +24.44 | 22.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | both | 203-238 | 46.0 | 41.2 | 4.8 | +37.17 | 8.4 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 121-178 | 40.5 | 40.3 | 0.2 | -19.16 | -6.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 233-256 | 47.6 | 42.5 | 5.2 | +50.14 | 10.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 205-219 | 48.3 | 42.9 | 5.4 | +47.89 | 11.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 137-175 | 43.9 | 39.0 | 4.9 | +37.88 | 12.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 203-238 | 46.0 | 41.2 | 4.8 | +37.17 | 8.4 |  |  | no edge shown yet |
| money_delta+pin_value | both | 113-91 | 55.4 | 47.0 | 8.4 | +32.38 | 15.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | both | 72-68 | 51.4 | 48.4 | 3.0 | +8.08 | 5.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 59-45 | 56.7 | 48.1 | 8.6 | +9.24 | 8.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 64-58 | 52.5 | 46.2 | 6.2 | +1.49 | 1.2 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 146-359 | 28.9 | 29.1 | -0.2 | -45.91 | -9.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 111-114 | 49.3 | 51.1 | -1.8 | -10.83 | -4.8 |  |  | no edge shown yet |
| rlm_quiet | total | 232-228 | 50.4 | 49.6 | 0.9 | -13.74 | -3.0 |  |  | no edge shown yet |
| pin_move | moneyline | 228-249 | 47.8 | 47.0 | 0.8 | +27.6 | 5.8 |  |  | no edge shown yet |
| pin_move | spread | 355-349 | 50.4 | 50.3 | 0.1 | -25.41 | -3.6 |  |  | no edge shown yet |
| pin_move | total | 378-354 | 51.6 | 50.0 | 1.7 | -10.27 | -1.4 |  |  | no edge shown yet |
| money_delta | moneyline | 124-270 | 31.5 | 30.3 | 1.2 | -20.6 | -5.2 |  |  | no edge shown yet |
| money_delta | spread | 176-179 | 49.6 | 50.6 | -1.0 | -19.34 | -5.4 |  |  | no edge shown yet |
| money_delta | total | 239-206 | 53.7 | 49.6 | 4.1 | +13.23 | 3.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 72-191 | 27.4 | 29.8 | -2.4 | -22.4 | -8.5 |  |  | DROP: below break-even |
| pin_rlm | spread | 47-37 | 56.0 | 50.6 | 5.4 | +5.64 | 6.7 |  |  | no edge shown yet |
| pin_rlm | total | 125-97 | 56.3 | 49.6 | 6.7 | +18.03 | 8.1 |  |  | no edge shown yet |
| follow_move | moneyline | 517-537 | 49.1 | 48.7 | 0.4 | -79.74 | -7.6 |  |  | DROP: below break-even |
| follow_move | spread | 440-426 | 50.8 | 50.3 | 0.5 | -21.73 | -2.5 |  |  | no edge shown yet |
| follow_move | total | 547-520 | 51.3 | 50.0 | 1.3 | -21.38 | -2.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 94-238 | 28.3 | 29.5 | -1.2 | -34.21 | -10.3 |  |  | DROP: below break-even |
| rlm_ratio | spread | 58-59 | 49.6 | 50.6 | -1.1 | -6.04 | -5.2 |  |  | no edge shown yet |
| rlm_ratio | total | 191-169 | 53.1 | 49.6 | 3.4 | +6.48 | 1.8 |  |  | no edge shown yet |
| money_level | moneyline | 791-347 | 69.5 | 67.6 | 1.9 | -64.1 | -5.6 |  |  | DROP: below break-even |
| money_level | spread | 583-528 | 52.5 | 49.5 | 3.0 | -2.85 | -0.3 |  |  | no edge shown yet |
| money_level | total | 613-629 | 49.4 | 50.4 | -1.0 | -78.45 | -6.3 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 453-598 | 43.1 | 44.2 | -1.1 | -112.64 | -10.7 |  |  | DROP: below break-even |
| sharp_gap | spread | 544-548 | 49.8 | 49.8 | 0.0 | -56.65 | -5.2 |  |  | DROP: below break-even |
| sharp_gap | total | 595-590 | 50.2 | 49.9 | 0.3 | -47.77 | -4.0 |  |  | no edge shown yet |
| money_moving | moneyline | 458-589 | 43.7 | 44.8 | -1.1 | -108.75 | -10.4 |  |  | DROP: below break-even |
| money_moving | spread | 548-544 | 50.2 | 49.8 | 0.4 | -48.98 | -4.5 |  |  | DROP: below break-even |
| money_moving | total | 592-600 | 49.7 | 49.9 | -0.3 | -60.41 | -5.1 |  |  | DROP: below break-even |
| pin_value | moneyline | 27-63 | 30.0 | 38.5 | -8.5 | +5.28 | 5.9 |  |  | no edge shown yet |
| pin_value | spread | 298-268 | 52.7 | 50.0 | 2.6 | -9.14 | -1.6 |  |  | no edge shown yet |
| pin_value | total | 352-291 | 54.7 | 50.1 | 4.6 | +24.78 | 3.9 |  |  | no edge shown yet |
| consensus_gap | moneyline | 306-248 | 55.2 | 57.4 | -2.1 | -58.72 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 104-92 | 53.1 | 49.7 | 3.4 | -2.27 | -1.2 |  |  | no edge shown yet |
| consensus_gap | total | 153-122 | 55.6 | 50.2 | 5.5 | +14.49 | 5.3 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 257-103 | 71.4 | 69.5 | 1.9 | -6.52 | -1.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 185-198 | 48.3 | 46.8 | 1.5 | +25.49 | 6.7 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 146-359 | 28.9 | 29.1 | -0.2 | -45.91 | -9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 76-122 | 38.4 | 29.2 | 9.2 | +44.29 | 22.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 99-76 | 56.6 | 59.7 | -3.1 | -24.07 | -13.8 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 331-151 | 68.7 | 67.7 | 1.0 | -36.27 | -7.5 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 429-572 | 42.9 | 44.1 | -1.2 | -101.86 | -10.2 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 224-307 | 42.2 | 43.6 | -1.5 | -51.76 | -9.7 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 219-307 | 41.6 | 43.1 | -1.4 | -52.2 | -9.9 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 306-180 | 63.0 | 63.1 | -0.1 | -47.46 | -9.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 299-179 | 62.6 | 62.7 | -0.1 | -49.48 | -10.4 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 94-238 | 28.3 | 29.5 | -1.2 | -34.21 | -10.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 80-210 | 27.6 | 28.8 | -1.2 | -22.61 | -7.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 92-230 | 28.6 | 29.6 | -1.0 | -29.23 | -9.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 74-198 | 27.2 | 28.5 | -1.3 | -16.65 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 82-210 | 28.1 | 28.7 | -0.6 | -20.13 | -6.9 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 94-238 | 28.3 | 29.5 | -1.2 | -34.21 | -10.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 113-121 | 48.3 | 53.9 | -5.6 | -28.4 | -12.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 6-37 | 14.0 | 29.5 | -15.6 | -28.97 | -67.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 7-23 | 23.3 | 28.5 | -5.2 | -13.29 | -44.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 110-121 | 47.6 | 52.9 | -5.3 | -28.36 | -12.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.1 | -4.2 | -10.3 | -38.1 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | moneyline | 11-20 | 35.5 | 36.8 | -1.3 | -8.64 | -27.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 71-183 | 28.0 | 29.7 | -1.7 | -15.7 | -6.2 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 72-191 | 27.4 | 29.8 | -2.4 | -22.4 | -8.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 15-27 | 35.7 | 38.7 | -3.0 | +9.79 | 23.3 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 15-31 | 32.6 | 35.0 | -2.4 | -14.54 | -31.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 58-36 | 61.7 | 58.7 | 3.0 | +11.0 | 11.7 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 115-77 | 59.9 | 66.1 | -6.2 | -19.46 | -10.1 |  |  | DROP: below break-even |
| consensus_gap+money_delta | moneyline | 17-37 | 31.5 | 30.1 | 1.4 | +5.66 | 10.5 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 64-157 | 29.0 | 31.4 | -2.5 | -37.47 | -17.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 63-128 | 33.0 | 29.9 | 3.1 | +18.58 | 9.7 |  |  | no edge shown yet |
| money_delta+money_moving | moneyline | 107-249 | 30.1 | 30.0 | 0.1 | -18.14 | -5.1 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 36-77 | 31.9 | 31.2 | 0.7 | +0.22 | 0.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 36-111 | 24.5 | 30.3 | -5.8 | -30.08 | -20.5 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 52-130 | 28.6 | 29.2 | -0.6 | -23.18 | -12.7 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 48-138 | 25.8 | 30.4 | -4.6 | -34.59 | -18.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 108-246 | 30.5 | 29.8 | 0.7 | -14.1 | -4.0 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 99-152 | 39.4 | 40.2 | -0.7 | +17.6 | 7.0 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 61-122 | 33.3 | 30.2 | 3.2 | +26.48 | 14.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 53-97 | 35.3 | 30.2 | 5.1 | +30.52 | 20.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 96-157 | 37.9 | 39.6 | -1.6 | +13.04 | 5.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 51-107 | 32.3 | 28.5 | 3.8 | +26.67 | 16.9 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 63-128 | 33.0 | 29.9 | 3.1 | +18.58 | 9.7 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 5-14 | 26.3 | 44.3 | -18.0 | +0.94 | 4.9 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 28.5 | -1.2 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 21-32 | 39.6 | 35.8 | 3.8 | -6.21 | -11.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-14 | 36.4 | 61.7 | -25.4 | -9.06 | -41.2 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 8-18 | 30.8 | 45.0 | -14.3 | -9.13 | -35.1 |  |  | keep collecting (26/30) |
| money_delta+pin_value | moneyline | 7-22 | 24.1 | 28.5 | -4.4 | +6.38 | 22.0 |  |  | keep collecting (29/30) |
| money_moving+pin_value | moneyline | 14-37 | 27.5 | 34.4 | -7.0 | +4.99 | 9.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 14-39 | 26.4 | 35.8 | -9.4 | +2.99 | 5.6 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 3-18 | 14.3 | 28.5 | -14.2 | -13.36 | -63.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 28.5 | -6.3 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 236-224 | 51.3 | 50.4 | 0.9 | -7.65 | -1.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 542-542 | 50.0 | 49.8 | 0.2 | -52.39 | -4.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 111-114 | 49.3 | 51.1 | -1.8 | -10.83 | -4.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 424-398 | 51.6 | 49.6 | 2.0 | -15.69 | -1.9 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 425-403 | 51.3 | 49.5 | 1.8 | -19.86 | -2.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 61-65 | 48.4 | 51.2 | -2.7 | -8.35 | -6.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 75-63 | 54.3 | 49.8 | 4.6 | +1.76 | 1.3 |  |  | no edge shown yet |
| follow_move+money_level | spread | 197-172 | 53.4 | 49.9 | 3.5 | +7.73 | 2.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 211-196 | 51.8 | 50.2 | 1.6 | -3.46 | -0.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 209-200 | 51.1 | 50.2 | 0.9 | -9.28 | -2.3 |  |  | no edge shown yet |
| money_level+pin_move | spread | 174-156 | 52.7 | 49.9 | 2.8 | +1.11 | 0.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 185-171 | 52.0 | 50.2 | 1.8 | -3.74 | -1.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 183-172 | 51.5 | 50.2 | 1.4 | -6.56 | -1.8 |  |  | no edge shown yet |
| money_delta+money_level | spread | 56-56 | 50.0 | 50.2 | -0.2 | -5.64 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 112-120 | 48.3 | 50.5 | -2.2 | -18.86 | -8.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 109-118 | 48.0 | 50.5 | -2.4 | -19.55 | -8.6 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 49-42 | 53.8 | 49.2 | 4.6 | +0.19 | 0.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 48-48 | 50.0 | 49.6 | 0.4 | -6.5 | -6.8 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 49-48 | 50.5 | 49.5 | 1.0 | -5.67 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 141-122 | 53.6 | 49.5 | 4.1 | -0.26 | -0.1 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 135-130 | 50.9 | 49.8 | 1.1 | -12.92 | -4.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 136-131 | 50.9 | 49.8 | 1.1 | -13.08 | -4.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 73-71 | 50.7 | 50.9 | -0.2 | -3.97 | -2.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 58-59 | 49.6 | 50.6 | -1.1 | -6.04 | -5.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 24-29 | 45.3 | 50.9 | -5.6 | -7.16 | -13.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 58-59 | 49.6 | 50.6 | -1.1 | -6.04 | -5.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 58-59 | 49.6 | 50.6 | -1.1 | -6.04 | -5.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 89-63 | 58.6 | 50.3 | 8.2 | +15.16 | 10.0 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 133-119 | 52.8 | 50.3 | 2.4 | -2.66 | -1.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 35-32 | 52.2 | 50.2 | 2.1 | -1.54 | -2.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 28-16 | 63.6 | 49.9 | 13.7 | +8.29 | 18.8 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 7-6 | 53.8 | 51.2 | 2.7 | +0.09 | 0.7 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | spread | 16-22 | 42.1 | 51.4 | -9.3 | -7.89 | -20.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 33-32 | 50.8 | 51.1 | -0.3 | -1.54 | -2.4 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 36-37 | 49.3 | 51.1 | -1.8 | -3.97 | -5.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 18-17 | 51.4 | 51.2 | 0.3 | -0.45 | -1.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 34-38 | 47.2 | 51.1 | -3.9 | -6.79 | -9.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 12-9 | 57.1 | 50.5 | 6.6 | +1.47 | 7.0 |  |  | keep collecting (21/30) |
| money_delta+pin_move | spread | 56-54 | 50.9 | 50.9 | 0.0 | -3.29 | -3.0 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 45-33 | 57.7 | 50.6 | 7.1 | +6.65 | 8.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 47-37 | 56.0 | 50.6 | 5.4 | +5.64 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 47-37 | 56.0 | 50.6 | 5.4 | +5.64 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 17-13 | 56.7 | 50.7 | 5.9 | +1.96 | 6.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 47-37 | 56.0 | 50.6 | 5.4 | +5.64 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-2 | 71.4 | 50.9 | 20.5 | +2.31 | 33.0 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | spread | 33-30 | 52.4 | 50.2 | 2.1 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 42-34 | 55.3 | 50.6 | 4.6 | +4.2 | 5.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 13-10 | 56.5 | 50.8 | 5.7 | +1.47 | 6.4 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | spread | 34-28 | 54.8 | 50.6 | 4.2 | +3.02 | 4.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 21-19 | 52.5 | 51.0 | 1.5 | +0.09 | 0.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 14-10 | 58.3 | 51.3 | 7.1 | +2.86 | 11.9 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | spread | 34-28 | 54.8 | 50.6 | 4.2 | +3.02 | 4.9 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 24-16 | 60.0 | 50.1 | 9.9 | +5.7 | 14.3 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 183-167 | 52.3 | 49.6 | 2.6 | +0.98 | 0.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 183-166 | 52.4 | 49.6 | 2.8 | +1.98 | 0.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 576-577 | 50.0 | 49.9 | 0.0 | -51.97 | -4.5 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 232-228 | 50.4 | 49.6 | 0.9 | -13.74 | -3.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 59-42 | 58.4 | 50.2 | 8.3 | +10.59 | 10.5 |  |  | no edge shown yet |
| consensus_gap+money_level | total | 90-81 | 52.6 | 50.4 | 2.2 | -1.74 | -1.0 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 76-55 | 58.0 | 50.1 | 7.9 | +13.15 | 10.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 47-40 | 54.0 | 50.2 | 3.9 | +1.83 | 2.1 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 84-67 | 55.6 | 50.1 | 5.5 | +7.78 | 5.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 77-56 | 57.9 | 50.1 | 7.8 | +13.06 | 9.8 |  |  | no edge shown yet |
| follow_move+money_level | total | 274-266 | 50.7 | 50.3 | 0.4 | -19.01 | -3.5 |  |  | no edge shown yet |
| follow_move+money_moving | total | 332-326 | 50.5 | 49.9 | 0.5 | -23.09 | -3.5 |  |  | no edge shown yet |
| follow_move+pin_move | total | 286-273 | 51.2 | 50.0 | 1.2 | -12.46 | -2.2 |  |  | no edge shown yet |
| follow_move+pin_value | total | 153-117 | 56.7 | 50.1 | 6.6 | +20.67 | 7.7 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 338-331 | 50.5 | 49.9 | 0.6 | -22.63 | -3.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 286-299 | 48.9 | 50.3 | -1.4 | -41.47 | -7.1 |  |  | DROP: below break-even |
| money_level+pin_move | total | 191-192 | 49.9 | 50.3 | -0.4 | -20.39 | -5.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 194-176 | 52.4 | 50.4 | 2.0 | -3.54 | -1.0 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 286-293 | 49.4 | 50.3 | -0.9 | -35.39 | -6.1 |  |  | DROP: below break-even |
| money_moving+pin_move | total | 224-215 | 51.0 | 49.9 | 1.1 | -10.96 | -2.5 |  |  | no edge shown yet |
| money_moving+pin_value | total | 160-129 | 55.4 | 50.0 | 5.3 | +15.08 | 5.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 173-145 | 54.4 | 50.1 | 4.3 | +10.38 | 3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 222-217 | 50.6 | 49.9 | 0.6 | -14.73 | -3.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 162-134 | 54.7 | 50.0 | 4.7 | +11.82 | 4.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 125-115 | 52.1 | 49.6 | 2.4 | -0.37 | -0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 89-72 | 55.3 | 49.7 | 5.6 | +9.5 | 5.9 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 73-67 | 52.1 | 49.5 | 2.6 | +0.28 | 0.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 116-103 | 53.0 | 49.6 | 3.4 | +4.04 | 1.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 191-169 | 53.1 | 49.6 | 3.4 | +6.48 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 98-83 | 54.1 | 49.6 | 4.5 | +7.12 | 3.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 156-138 | 53.1 | 49.5 | 3.5 | +5.89 | 2.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 187-164 | 53.3 | 49.6 | 3.7 | +7.84 | 2.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 131-121 | 52.0 | 49.5 | 2.4 | -0.14 | -0.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 156-144 | 52.0 | 49.6 | 2.4 | -0.15 | -0.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 191-169 | 53.1 | 49.6 | 3.4 | +6.48 | 1.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 28-8 | 77.8 | 49.8 | 28.0 | +17.31 | 48.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 19-10 | 65.5 | 49.6 | 15.9 | +7.27 | 25.1 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_ratio | total | 19-6 | 76.0 | 49.7 | 26.3 | +11.12 | 44.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | total | 61-36 | 62.9 | 49.7 | 13.2 | +19.34 | 19.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 53-38 | 58.2 | 49.6 | 8.7 | +10.37 | 11.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 44-28 | 61.1 | 49.7 | 11.4 | +11.77 | 16.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 106-82 | 56.4 | 49.6 | 6.8 | +15.57 | 8.3 |  |  | no edge shown yet |
| money_delta+money_level | total | 47-51 | 48.0 | 49.8 | -1.9 | -8.16 | -8.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 64-48 | 57.1 | 49.6 | 7.6 | +10.83 | 9.7 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 23-19 | 54.8 | 49.6 | 5.1 | +2.1 | 5.0 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 45-39 | 53.6 | 49.8 | 3.8 | +1.86 | 2.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 123-94 | 56.7 | 49.6 | 7.1 | +19.17 | 8.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 125-97 | 56.3 | 49.6 | 6.7 | +18.03 | 8.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 110-88 | 55.6 | 49.6 | 6.0 | +13.17 | 6.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 106-82 | 56.4 | 49.6 | 6.8 | +15.57 | 8.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 125-97 | 56.3 | 49.6 | 6.7 | +18.03 | 8.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 72-58 | 55.4 | 49.6 | 5.8 | +8.36 | 6.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.6 | 19.1 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 44-27 | 62.0 | 49.6 | 12.4 | +12.89 | 18.2 |  |  | PROMOTE: beats break-even and its own base rate |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=699 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 23-20 | 53.5 | 34.3 | 19.2 | +14.44 | 33.6 | 0.43 | 48.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| pin_move | both | 3-5 | 37.5 | 41.7 | -4.2 | -2.21 | -27.7 | 0.4 | 62.5 | keep collecting (8/30) |
| money_delta | both | 7-6 | 53.8 | 41.2 | 12.6 | +2.82 | 21.7 | -0.52 | 30.8 | keep collecting (13/30) |
| pin_rlm | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | both | 360-313 | 53.5 | 52.2 | 1.2 | -37.92 | -5.6 | 0.2 | 42.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level | both | 98-70 | 58.3 | 59.5 | -1.2 | -16.17 | -9.6 | -0.43 | 37.5 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | both | 87-75 | 53.7 | 48.0 | 5.7 | -0.75 | -0.5 | 0.19 | 45.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 58-57 | 50.4 | 51.6 | -1.2 | -12.59 | -10.9 | 0.24 | 45.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | both | 21-18 | 53.8 | 49.3 | 4.6 | +0.7 | 1.8 | -0.06 | 35.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 1-3 | 25.0 | 51.4 | -26.4 | -2.09 | -52.3 | -1.0 | 25.0 | keep collecting (4/30) |
| consensus_gap | both | 174-221 | 44.1 | 47.4 | -3.4 | -47.8 | -12.1 | 0.39 | 45.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | both | 19-27 | 41.3 | 50.3 | -9.0 | -10.24 | -22.3 | 0.73 | 56.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 18-15 | 54.5 | 66.9 | -12.4 | -4.32 | -13.1 | -0.22 | 42.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 6-14 | 30.0 | 52.1 | -22.1 | -10.47 | -52.4 | 0.38 | 45.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 14-27 | 34.1 | 47.1 | -12.9 | -17.26 | -42.1 | 0.69 | 46.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+money_moving | both | 32-27 | 54.2 | 59.4 | -5.1 | -8.32 | -14.1 | -0.06 | 52.5 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+sharp_gap | both | 54-36 | 60.0 | 56.4 | 3.6 | -2.97 | -3.3 | -0.2 | 43.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | both | 33-33 | 50.0 | 48.9 | 1.1 | -5.53 | -8.4 | 0.3 | 48.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | both | 55-25 | 68.8 | 60.7 | 8.0 | +1.7 | 2.1 | -0.09 | 45.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | both | 3-4 | 42.9 | 40.1 | 2.8 | +1.25 | 17.8 | 0.34 | 57.1 | keep collecting (7/30) |
| follow_move+money_moving | both | 34-22 | 60.7 | 52.4 | 8.3 | +5.1 | 9.1 | 0.72 | 58.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+sharp_gap | both | 49-22 | 69.0 | 49.0 | 20.1 | +18.14 | 25.6 | 0.48 | 52.1 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 2-2 | 50.0 | 44.3 | 5.7 | +0.55 | 13.7 | 1.7 | 75.0 | keep collecting (4/30) |
| money_delta+money_moving | both | 6-6 | 50.0 | 40.4 | 9.6 | +1.91 | 15.9 | -0.56 | 33.3 | keep collecting (12/30) |
| money_delta+sharp_gap | both | 5-4 | 55.6 | 39.7 | 15.8 | +3.0 | 33.4 | -0.74 | 44.4 | keep collecting (9/30) |
| follow_move+pin_value | both | 7-3 | 70.0 | 49.6 | 20.4 | +3.07 | 30.7 | -0.33 | 40.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | both | 23-20 | 53.5 | 34.3 | 19.2 | +14.44 | 33.6 | 0.43 | 48.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 10-9 | 52.6 | 35.2 | 17.4 | +5.04 | 26.5 | 0.39 | 42.1 | keep collecting (19/30) |
| rlm_quiet+sharp_gap | both | 16-8 | 66.7 | 35.4 | 31.2 | +11.16 | 46.5 | -0.02 | 45.8 | keep collecting (24/30) |
| follow_move+rlm_ratio | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 15-5 | 75.0 | 36.0 | 39.0 | +13.26 | 66.3 | 0.17 | 50.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | both | 23-10 | 69.7 | 37.3 | 32.4 | +16.84 | 51.0 | 0.69 | 60.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 9-5 | 64.3 | 40.0 | 24.3 | +6.85 | 48.9 | 0.23 | 50.0 | keep collecting (14/30) |
| pin_move+pin_value | both | 0-2 | 0.0 | 50.6 | -50.6 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | both | 3-0 | 100.0 | 42.5 | 57.5 | +2.79 | 92.9 | 0.83 | 100.0 | keep collecting (3/30) |
| consensus_gap+pin_value | both | 6-10 | 37.5 | 48.2 | -10.7 | -4.86 | -30.4 | 0.29 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 3-3 | 50.0 | 34.5 | 15.5 | +0.18 | 3.0 | 0.68 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_ratio | both | 4-2 | 66.7 | 38.5 | 28.2 | +2.09 | 34.8 | 0.53 | 50.0 | keep collecting (6/30) |
| follow_move+pin_rlm | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 1-1 | 50.0 | 38.5 | 11.5 | -0.09 | -4.5 | -1.9 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | both | 3-2 | 60.0 | 45.1 | 14.9 | +0.73 | 14.5 | -0.96 | 20.0 | keep collecting (5/30) |
| consensus_gap+pin_move | both | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -0.15 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | both | 3-1 | 75.0 | 49.7 | 25.3 | +1.73 | 43.2 | 0.0 | 25.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.1 | -51.1 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 6-5 | 54.5 | 37.3 | 17.2 | +1.73 | 15.7 | 1.84 | 90.9 | keep collecting (11/30) |
| money_level+pin_move | both | 1-1 | 50.0 | 38.0 | 12.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 1-1 | 50.0 | 38.0 | 12.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_quiet | both | 1-2 | 33.3 | 34.5 | -1.2 | +0.7 | 23.3 | -2.8 | 0.0 | keep collecting (3/30) |
| money_delta+rlm_ratio | both | 2-1 | 66.7 | 34.5 | 32.2 | +3.34 | 111.3 | 0.87 | 66.7 | keep collecting (3/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-17 | 41.4 | 26.5 | 14.9 | +7.39 | 25.5 | 0.25 | 48.3 | keep collecting (29/30) |
| rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | total | 10-3 | 76.9 | 50.5 | 26.4 | +6.13 | 47.2 | 1.0 | 53.8 | keep collecting (13/30) |
| pin_move | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | 0.07 | 66.7 | keep collecting (3/30) |
| pin_move | spread | 0-2 | 0.0 | 51.7 | -51.7 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.86 | 28.7 | 0.67 | 66.7 | keep collecting (3/30) |
| money_delta | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -2.54 | 20.0 | keep collecting (5/30) |
| money_delta | total | 5-3 | 62.5 | 50.4 | 12.1 | +1.48 | 18.5 | 0.75 | 37.5 | keep collecting (8/30) |
| pin_rlm | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | moneyline | 151-104 | 59.2 | 56.0 | 3.2 | -21.12 | -8.3 | 0.25 | 46.3 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | spread | 92-104 | 46.9 | 49.9 | -3.0 | -18.49 | -9.4 | -0.09 | 33.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | total | 117-105 | 52.7 | 50.0 | 2.7 | +1.7 | 0.8 | 0.39 | 46.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | keep collecting (18/30) |
| rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | keep collecting (14/30) |
| money_level | moneyline | 64-25 | 71.9 | 68.2 | 3.7 | -1.98 | -2.2 | -0.6 | 40.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | spread | 4-4 | 50.0 | 49.6 | 0.4 | -0.33 | -4.1 | 1.0 | 75.0 | keep collecting (8/30) |
| money_level | total | 30-41 | 42.3 | 49.7 | -7.5 | -13.86 | -19.5 | -0.38 | 29.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | moneyline | 39-45 | 46.4 | 46.1 | 0.3 | -14.39 | -17.1 | 0.12 | 46.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 6-1 | 85.7 | 48.8 | 36.9 | +4.41 | 63.0 | 0.86 | 71.4 | keep collecting (7/30) |
| sharp_gap | total | 42-29 | 59.2 | 50.1 | 9.0 | +9.23 | 13.0 | 0.2 | 40.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 29-29 | 50.0 | 53.2 | -3.2 | -11.03 | -19.0 | 0.01 | 43.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 4-2 | 66.7 | 48.9 | 17.8 | +1.67 | 27.8 | 1.0 | 83.3 | keep collecting (6/30) |
| money_moving | total | 25-26 | 49.0 | 50.0 | -1.0 | -3.23 | -6.3 | 0.41 | 43.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.77 | 0.0 | keep collecting (3/30) |
| pin_value | spread | 9-9 | 50.0 | 49.8 | 0.2 | -0.85 | -4.7 | 0.22 | 38.9 | keep collecting (18/30) |
| pin_value | total | 11-7 | 61.1 | 49.9 | 11.2 | +2.84 | 15.8 | -0.06 | 38.9 | keep collecting (18/30) |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 71-127 | 35.9 | 45.3 | -9.4 | -45.41 | -22.9 | 0.16 | 42.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | spread | 47-46 | 50.5 | 49.4 | 1.2 | -4.7 | -5.1 | 0.27 | 39.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 56-48 | 53.8 | 49.9 | 3.9 | +2.3 | 2.2 | 0.93 | 55.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | moneyline | 8-17 | 32.0 | 50.9 | -18.9 | -10.32 | -41.3 | 0.23 | 52.0 | keep collecting (25/30) |
| follow_move+money_level | moneyline | 40-9 | 81.6 | 67.7 | 13.9 | +4.13 | 8.4 | -0.43 | 42.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | moneyline | 15-13 | 53.6 | 70.1 | -16.6 | -4.98 | -17.8 | -0.26 | 42.9 | keep collecting (28/30) |
| consensus_gap+money_moving | moneyline | 4-12 | 25.0 | 52.9 | -27.9 | -10.26 | -64.1 | 0.35 | 43.8 | keep collecting (16/30) |
| follow_move+rlm_quiet | moneyline | 12-17 | 41.4 | 26.5 | 14.9 | +7.39 | 25.5 | 0.25 | 48.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 25-14 | 64.1 | 48.2 | 15.9 | +4.24 | 10.9 | 0.19 | 48.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 18-8 | 69.2 | 71.7 | -2.4 | -2.14 | -8.2 | -0.49 | 50.0 | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | moneyline | 7-5 | 58.3 | 26.5 | 31.8 | +5.94 | 49.5 | -0.04 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | moneyline | 7-8 | 46.7 | 26.5 | 20.1 | +2.94 | 19.6 | -0.29 | 46.7 | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 11-7 | 61.1 | 26.5 | 34.6 | +8.81 | 48.9 | 0.65 | 61.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 21-11 | 65.6 | 54.4 | 11.2 | +4.14 | 12.9 | 0.39 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 5-7 | 41.7 | 26.5 | 15.1 | +2.49 | 20.8 | 0.28 | 41.7 | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 4-2 | 66.7 | 26.5 | 40.1 | +5.22 | 87.0 | -0.3 | 33.3 | keep collecting (6/30) |
| money_moving+sharp_gap | moneyline | 12-17 | 41.4 | 47.6 | -6.2 | -8.69 | -30.0 | -0.08 | 44.8 | keep collecting (29/30) |
| consensus_gap+sharp_gap | moneyline | 9-26 | 25.7 | 46.6 | -20.9 | -20.77 | -59.4 | 0.69 | 45.7 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| money_level+sharp_gap | moneyline | 30-15 | 66.7 | 63.0 | 3.6 | -3.78 | -8.4 | -0.37 | 44.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.77 | 0.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.68 | -42.0 | 1.03 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -0.68 | -22.7 | 1.07 | 66.7 | keep collecting (3/30) |
| follow_move+pin_rlm | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -0.15 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 4-2 | 66.7 | 26.5 | 40.1 | +2.87 | 47.8 | 2.03 | 83.3 | keep collecting (6/30) |
| pin_move+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 26.5 | 40.1 | +3.34 | 111.3 | -1.53 | 33.3 | keep collecting (3/30) |
| money_delta+money_moving | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -2.54 | 20.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +1.7 | 85.0 | -4.2 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 2-0 | 100.0 | 26.5 | 73.5 | +4.34 | 217.0 | 0.3 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 2-2 | 50.0 | 26.5 | 23.5 | +2.34 | 58.5 | -3.17 | 25.0 | keep collecting (4/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.64 | 164.0 | 3.8 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 49.1 | 25.9 | +1.71 | 42.8 | 0.25 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.15 | -23.0 | 0.4 | 60.0 | keep collecting (5/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.15 | -3.7 | 0.5 | 75.0 | keep collecting (4/30) |
| follow_move+sharp_gap | spread | 3-1 | 75.0 | 48.3 | 26.7 | +1.76 | 44.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-2 | 60.0 | 49.0 | 11.0 | +0.76 | 15.2 | 1.6 | 100.0 | keep collecting (5/30) |
| money_level+sharp_gap | spread | 4-1 | 80.0 | 49.0 | 31.0 | +2.67 | 53.4 | 1.2 | 80.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 4-1 | 80.0 | 49.0 | 31.0 | +2.67 | 53.4 | 0.8 | 80.0 | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 1-6 | 14.3 | 48.8 | -34.5 | -5.02 | -71.7 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 1-3 | 25.0 | 49.1 | -24.1 | -2.09 | -52.3 | 1.0 | 75.0 | keep collecting (4/30) |
| money_level+pin_value | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.91 | 90.9 | -2.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.74 | 87.1 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | total | 2-1 | 66.7 | 49.5 | 17.2 | +0.75 | 24.9 | -1.33 | 0.0 | keep collecting (3/30) |
| consensus_gap+money_moving | total | 1-1 | 50.0 | 49.5 | 0.5 | -0.12 | -6.2 | -1.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | total | 3-1 | 75.0 | 50.3 | 24.7 | +1.77 | 44.2 | 0.0 | 25.0 | keep collecting (4/30) |
| money_level+money_moving | total | 11-17 | 39.3 | 49.8 | -10.5 | -6.94 | -24.8 | 0.04 | 46.4 | keep collecting (28/30) |
| money_level+sharp_gap | total | 20-20 | 50.0 | 49.9 | 0.1 | -1.85 | -4.6 | -0.17 | 37.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 17-15 | 53.1 | 50.2 | 3.0 | +0.49 | 1.5 | 0.56 | 46.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | total | 1-3 | 25.0 | 50.3 | -25.3 | -2.09 | -52.3 | 1.75 | 75.0 | keep collecting (4/30) |
| follow_move+money_level | total | 13-13 | 50.0 | 49.7 | 0.3 | -1.28 | -4.9 | 0.46 | 46.2 | keep collecting (26/30) |
| follow_move+money_moving | total | 11-9 | 55.0 | 50.1 | 4.9 | +1.1 | 5.5 | 1.3 | 70.0 | keep collecting (20/30) |
| follow_move+sharp_gap | total | 21-7 | 75.0 | 50.1 | 24.9 | +12.14 | 43.4 | 0.96 | 57.1 | keep collecting (28/30) |
| money_delta+money_level | total | 1-2 | 33.3 | 50.2 | -16.8 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_moving | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.57 | 8.2 | 0.86 | 42.9 | keep collecting (7/30) |
| money_delta+sharp_gap | total | 3-2 | 60.0 | 50.3 | 9.7 | +0.67 | 13.3 | 1.2 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_quiet | total | 10-3 | 76.9 | 50.5 | 26.4 | +6.13 | 47.2 | 1.0 | 53.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 4-2 | 66.7 | 50.5 | 16.2 | +1.64 | 27.3 | 1.0 | 50.0 | keep collecting (6/30) |
| rlm_quiet+sharp_gap | total | 8-0 | 100.0 | 50.5 | 49.5 | +7.31 | 91.4 | 0.75 | 50.0 | keep collecting (8/30) |
| follow_move+pin_move | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_value | total | 4-5 | 44.4 | 49.7 | -5.3 | -1.48 | -16.5 | 0.67 | 55.6 | keep collecting (9/30) |
| consensus_gap+follow_move | total | 10-4 | 71.4 | 49.9 | 21.5 | +5.1 | 36.4 | 1.57 | 64.3 | keep collecting (14/30) |
| follow_move+pin_value | total | 3-1 | 75.0 | 49.7 | 25.3 | +1.65 | 41.2 | 0.25 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| follow_move+rlm_ratio | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_level+rlm_ratio | total | 2-3 | 40.0 | 50.3 | -10.3 | -1.14 | -22.8 | 1.6 | 100.0 | keep collecting (5/30) |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 11-3 | 78.6 | 50.4 | 28.1 | +7.13 | 50.9 | 0.93 | 64.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.72 | 10.3 | 1.0 | 71.4 | keep collecting (7/30) |
| consensus_gap+rlm_ratio | total | 3-0 | 100.0 | 50.5 | 49.5 | +2.77 | 92.3 | 0.0 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | total | 7-0 | 100.0 | 50.5 | 49.5 | +6.41 | 91.5 | 0.86 | 57.1 | keep collecting (7/30) |
| money_level+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | both | 501-517 | 49.2 | 49.9 | -0.7 | -45.09 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | both | 322-432 | 42.7 | 43.9 | -1.2 | -59.46 | -7.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | both | 872-776 | 52.9 | 52.0 | 0.9 | -89.52 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | both | 1101-824 | 57.2 | 55.6 | 1.6 | -75.17 | -3.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | both | 863-994 | 46.5 | 47.5 | -1.0 | -120.3 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | both | 863-995 | 46.4 | 47.8 | -1.3 | -129.82 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 362-366 | 49.7 | 47.9 | 1.9 | +3.96 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 334-456 | 42.3 | 47.1 | -4.8 | -92.55 | -11.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | both | 129-127 | 50.4 | 51.2 | -0.8 | -13.45 | -5.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 150-245 | 38.0 | 44.2 | -6.2 | -33.19 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | both | 84-88 | 48.8 | 50.6 | -1.7 | +0.72 | 0.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | both | 23-42 | 35.4 | 36.6 | -1.2 | +7.03 | 10.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | both | 138-148 | 48.3 | 45.5 | 2.7 | +6.96 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | both | 25-43 | 36.8 | 39.6 | -2.8 | -1.66 | -2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | both | 149-249 | 37.4 | 43.6 | -6.2 | -34.18 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 468-494 | 48.6 | 49.5 | -0.8 | -63.33 | -6.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_move | both | 361-364 | 49.8 | 50.3 | -0.5 | -36.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_rlm | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | both | 127-122 | 51.0 | 49.0 | 2.0 | -8.87 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 473-491 | 49.1 | 49.3 | -0.2 | -53.21 | -5.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_move | both | 303-342 | 47.0 | 48.6 | -1.6 | -34.53 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | both | 135-163 | 45.3 | 42.0 | 3.3 | +21.16 | 7.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | both | 160-187 | 46.1 | 47.2 | -1.1 | -13.51 | -3.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | both | 195-221 | 46.9 | 44.6 | 2.2 | +3.18 | 0.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | both | 827-955 | 46.4 | 47.5 | -1.1 | -112.79 | -6.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | both | 130-139 | 48.3 | 44.1 | 4.2 | +18.34 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 160-161 | 49.8 | 49.0 | 0.8 | -7.39 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | both | 117-116 | 50.2 | 45.7 | 4.5 | +11.09 | 4.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | both | 310-342 | 47.5 | 48.5 | -1.0 | -28.29 | -4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | both | 40-42 | 48.8 | 45.7 | 3.1 | +11.58 | 14.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 38-33 | 53.5 | 48.7 | 4.8 | +1.73 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | both | 162-188 | 46.3 | 47.2 | -0.9 | -12.71 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 153-181 | 45.8 | 46.0 | -0.2 | -23.36 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | both | 604-541 | 52.8 | 52.4 | 0.3 | -51.41 | -4.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+sharp_gap | both | 596-532 | 52.8 | 52.2 | 0.6 | -43.04 | -3.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | both | 571-405 | 58.5 | 56.7 | 1.8 | -46.23 | -4.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+rlm_ratio | both | 95-82 | 53.7 | 48.5 | 5.2 | +9.68 | 5.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 206-170 | 54.8 | 57.9 | -3.1 | -25.57 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | both | 295-277 | 51.6 | 53.1 | -1.5 | -35.06 | -6.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | both | 178-162 | 52.4 | 49.9 | 2.5 | -7.27 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-47 | 28.8 | 36.2 | -7.4 | -9.07 | -13.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 103-154 | 40.1 | 42.0 | -2.0 | -17.93 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | both | 231-340 | 40.5 | 42.4 | -2.0 | -51.37 | -9.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | both | 42-112 | 27.3 | 36.5 | -9.2 | -32.77 | -21.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | both | 118-115 | 50.6 | 46.9 | 3.7 | +8.47 | 3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | both | 70-73 | 49.0 | 47.0 | 2.0 | -5.75 | -4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | both | 228-335 | 40.5 | 42.4 | -1.9 | -49.54 | -8.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+rlm_ratio | both | 82-124 | 39.8 | 40.4 | -0.6 | -7.69 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | both | 95-152 | 38.5 | 41.9 | -3.4 | -21.83 | -8.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_quiet | both | 50-90 | 35.7 | 42.8 | -7.1 | -30.59 | -21.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | both | 90-113 | 44.3 | 44.2 | 0.2 | -8.46 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | both | 43-66 | 39.4 | 40.8 | -1.4 | -10.64 | -9.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 119-145 | 45.1 | 46.4 | -1.3 | -15.02 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_rlm | both | 63-46 | 57.8 | 46.6 | 11.2 | +16.25 | 14.9 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_delta+pin_rlm | both | 82-100 | 45.1 | 42.1 | 2.9 | +6.43 | 3.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | both | 111-119 | 48.3 | 45.1 | 3.2 | +0.1 | 0.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 24-37 | 39.3 | 47.4 | -8.0 | -14.58 | -23.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | moneyline | 104-106 | 49.5 | 48.9 | 0.6 | +3.83 | 1.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | spread | 195-216 | 47.4 | 50.1 | -2.7 | -38.32 | -9.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | total | 202-195 | 50.9 | 50.1 | 0.8 | -10.61 | -2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | moneyline | 50-169 | 22.8 | 28.0 | -5.2 | -44.72 | -20.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | spread | 125-128 | 49.4 | 50.6 | -1.2 | -14.21 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | total | 147-135 | 52.1 | 50.3 | 1.9 | -0.52 | -0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | moneyline | 321-205 | 61.0 | 56.5 | 4.5 | -20.13 | -3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | spread | 250-266 | 48.4 | 49.7 | -1.2 | -38.95 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 301-305 | 49.7 | 50.0 | -0.4 | -30.45 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | moneyline | 423-160 | 72.6 | 69.1 | 3.4 | -24.77 | -4.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | spread | 320-335 | 48.9 | 49.4 | -0.6 | -46.44 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | total | 358-329 | 52.1 | 49.9 | 2.2 | -3.96 | -0.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 206-331 | 38.4 | 41.6 | -3.2 | -53.65 | -10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 329-318 | 50.9 | 49.7 | 1.1 | -21.13 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 328-345 | 48.7 | 50.1 | -1.4 | -45.52 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | moneyline | 214-321 | 40.0 | 42.6 | -2.6 | -44.6 | -8.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 326-321 | 50.4 | 49.7 | 0.7 | -27.01 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | total | 323-353 | 47.8 | 50.1 | -2.3 | -58.21 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | moneyline | 18-55 | 24.7 | 30.4 | -5.7 | +9.87 | 13.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | spread | 163-150 | 52.1 | 49.7 | 2.4 | -7.73 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 181-161 | 52.9 | 49.9 | 3.0 | +1.82 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 141-279 | 33.6 | 44.9 | -11.3 | -83.94 | -20.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 86-75 | 53.4 | 49.4 | 4.0 | -1.7 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 107-102 | 51.2 | 49.8 | 1.4 | -6.91 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 148-84 | 63.8 | 63.2 | 0.6 | -7.24 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | moneyline | 139-82 | 62.9 | 62.6 | 0.3 | -6.86 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | moneyline | 192-307 | 38.5 | 41.5 | -3.0 | -40.89 | -8.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | moneyline | 52-67 | 43.7 | 53.4 | -9.7 | -20.43 | -17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-36 | 16.3 | 28.7 | -12.4 | -8.64 | -20.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 96-68 | 58.5 | 68.9 | -10.4 | -19.37 | -11.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_moving | moneyline | 55-157 | 25.9 | 39.6 | -13.6 | -27.75 | -13.1 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.6 pts from its base (39.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 250-79 | 76.0 | 70.6 | 5.4 | -11.21 | -3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | moneyline | 106-109 | 49.3 | 48.4 | 0.9 | -7.16 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | moneyline | 47-152 | 23.6 | 27.7 | -4.1 | -30.69 | -15.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | moneyline | 45-151 | 23.0 | 27.7 | -4.8 | -31.88 | -16.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 53-162 | 24.7 | 38.5 | -13.9 | -30.63 | -14.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.9 pts from its base (38.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | moneyline | 103-108 | 48.8 | 47.4 | 1.4 | -6.58 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 25-67 | 27.2 | 27.5 | -0.4 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 26-68 | 27.7 | 27.5 | 0.1 | -2.41 | -2.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | moneyline | 28-38 | 42.4 | 52.1 | -9.7 | +1.93 | 2.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 10-31 | 24.4 | 28.8 | -4.4 | +6.65 | 16.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 4-30 | 11.8 | 29.3 | -17.5 | -7.04 | -20.7 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 84-68 | 55.3 | 51.2 | 4.0 | +7.19 | 4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 47-66 | 41.6 | 41.9 | -0.3 | +8.53 | 7.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | moneyline | 38-75 | 33.6 | 28.2 | 5.4 | +20.41 | 18.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | moneyline | 38-76 | 33.3 | 29.8 | 3.5 | +4.86 | 4.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | moneyline | 28-49 | 36.4 | 28.3 | 8.0 | +15.03 | 19.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | moneyline | 24-33 | 42.1 | 28.2 | 13.9 | +10.71 | 18.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | moneyline | 22-31 | 41.5 | 30.1 | 11.4 | +9.12 | 17.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | moneyline | 47-67 | 41.2 | 41.3 | -0.1 | +7.35 | 6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 15-33 | 31.2 | 28.5 | 2.8 | -3.34 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 25-65 | 27.8 | 27.6 | 0.2 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 11-84 | 11.6 | 28.0 | -16.4 | -31.62 | -33.3 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 13-45 | 22.4 | 29.8 | -7.3 | +1.38 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_move | moneyline | 16-37 | 30.2 | 30.1 | 0.1 | -1.16 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_rlm | moneyline | 22-47 | 31.9 | 28.6 | 3.3 | +4.63 | 6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | moneyline | 2-18 | 10.0 | 26.5 | -16.5 | -11.18 | -55.9 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 10-33 | 23.3 | 29.8 | -6.5 | +8.44 | 19.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | moneyline | 6-10 | 37.5 | 32.4 | 5.1 | +6.27 | 39.2 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | moneyline | 5-11 | 31.2 | 26.5 | 4.7 | +11.07 | 69.2 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | moneyline | 10-35 | 22.2 | 29.7 | -7.4 | +6.44 | 14.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_delta | moneyline | 24-47 | 33.8 | 30.5 | 3.3 | -6.89 | -9.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | moneyline | 14-24 | 36.8 | 30.2 | 6.6 | +5.11 | 13.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | moneyline | 22-38 | 36.7 | 30.4 | 6.2 | +0.2 | 0.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | moneyline | 67-43 | 60.9 | 66.6 | -5.7 | -7.77 | -7.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_rlm | moneyline | 11-10 | 52.4 | 31.0 | 21.4 | +4.77 | 22.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | moneyline | 13-11 | 54.2 | 38.3 | 15.9 | +6.1 | 25.4 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | moneyline | 16-35 | 31.4 | 29.3 | 2.1 | -6.75 | -13.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | moneyline | 5-2 | 71.4 | 66.8 | 4.7 | +0.68 | 9.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 2-7 | 22.2 | 31.7 | -9.5 | -4.79 | -53.3 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 26.5 | -12.2 | -4.48 | -64.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.48 | -37.0 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 34-27 | 55.7 | 48.9 | 6.8 | +1.9 | 3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | spread | 48-42 | 53.3 | 49.2 | 4.1 | -1.14 | -1.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | spread | 25-28 | 47.2 | 49.4 | -2.2 | -6.73 | -12.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.49 | -8.1 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 61-45 | 57.5 | 49.3 | 8.2 | +6.78 | 6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.67 | -8.3 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 47-42 | 52.8 | 49.4 | 3.4 | -2.03 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | spread | 160-163 | 49.5 | 49.5 | 0.1 | -18.3 | -5.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | spread | 123-141 | 46.6 | 49.9 | -3.3 | -28.95 | -11.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_rlm | spread | 19-20 | 48.7 | 50.6 | -1.9 | -2.65 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | spread | 56-51 | 52.3 | 49.2 | 3.1 | -2.23 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 161-162 | 49.8 | 49.5 | 0.4 | -16.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_move | spread | 117-131 | 47.2 | 49.9 | -2.7 | -25.0 | -10.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | spread | 23-24 | 48.9 | 50.7 | -1.8 | -3.04 | -6.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | spread | 80-80 | 50.0 | 49.4 | 0.6 | -11.0 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | spread | 40-43 | 48.2 | 50.1 | -1.9 | -6.79 | -8.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | spread | 321-313 | 50.6 | 49.7 | 0.9 | -23.51 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 73-81 | 47.4 | 49.8 | -2.4 | -16.7 | -10.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | spread | 22-27 | 44.9 | 50.5 | -5.6 | -6.94 | -14.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | spread | 120-131 | 47.8 | 49.9 | -2.1 | -22.27 | -8.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | spread | 7-10 | 41.2 | 50.5 | -9.3 | -3.88 | -22.8 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | spread | 19-20 | 48.7 | 50.6 | -1.9 | -2.65 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 7-8 | 46.7 | 49.7 | -3.0 | -2.01 | -13.4 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 80-80 | 50.0 | 49.5 | 0.5 | -11.06 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 153-166 | 48.0 | 49.3 | -1.3 | -27.74 | -8.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+rlm_ratio | spread | 21-28 | 42.9 | 49.9 | -7.0 | -9.13 | -18.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | spread | 251-249 | 50.2 | 49.5 | 0.7 | -22.89 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | spread | 57-47 | 54.8 | 49.1 | 5.7 | +1.72 | 1.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | spread | 250-250 | 50.0 | 49.4 | 0.6 | -24.81 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | spread | 107-130 | 45.1 | 49.7 | -4.5 | -33.49 | -14.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_value | spread | 87-88 | 49.7 | 49.3 | 0.5 | -12.92 | -7.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | spread | 14-14 | 50.0 | 50.4 | -0.4 | -2.09 | -7.5 |  |  | keep collecting (28/30) |
| follow_move+money_delta | spread | 38-49 | 43.7 | 50.2 | -6.5 | -14.62 | -16.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | spread | 41-41 | 50.0 | 50.0 | -0.0 | -4.08 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | spread | 70-77 | 47.6 | 50.3 | -2.7 | -13.85 | -9.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | spread | 33-27 | 55.0 | 50.4 | 4.6 | +1.79 | 3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | spread | 69-75 | 47.9 | 50.3 | -2.4 | -12.83 | -8.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 15-5 | 75.0 | 50.7 | 24.3 | +8.68 | 43.4 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | spread | 23-12 | 65.7 | 50.7 | 15.0 | +9.07 | 25.9 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | spread | 14-11 | 56.0 | 50.3 | 5.7 | +1.57 | 6.3 |  |  | keep collecting (25/30) |
| money_delta+pin_move | spread | 36-47 | 43.4 | 50.7 | -7.3 | -14.09 | -17.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | spread | 16-27 | 37.2 | 50.0 | -12.8 | -12.78 | -29.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 13-17 | 43.3 | 50.6 | -7.2 | -5.31 | -17.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_quiet | spread | 14-19 | 42.4 | 50.8 | -8.4 | -6.07 | -18.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | spread | 22-12 | 64.7 | 50.7 | 14.0 | +8.12 | 23.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | spread | 26-23 | 53.1 | 50.8 | 2.3 | +1.15 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_quiet | spread | 6-3 | 66.7 | 51.3 | 15.3 | +2.56 | 28.4 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | spread | 2-3 | 40.0 | 50.3 | -10.3 | -1.33 | -26.7 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | spread | 4-4 | 50.0 | 49.1 | 0.9 | -0.52 | -6.5 |  |  | keep collecting (8/30) |
| follow_move+money_delta | total | 91-85 | 51.7 | 50.3 | 1.5 | -1.85 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | total | 206-207 | 49.9 | 50.0 | -0.1 | -19.36 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 206-201 | 50.6 | 50.0 | 0.6 | -13.29 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 314-335 | 48.4 | 50.1 | -1.7 | -48.4 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | total | 53-55 | 49.1 | 49.6 | -0.6 | -7.92 | -7.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | total | 31-22 | 58.5 | 49.8 | 8.7 | +5.52 | 10.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | total | 64-58 | 52.5 | 49.7 | 2.7 | -1.2 | -1.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_moving | total | 202-222 | 47.6 | 50.1 | -2.4 | -37.87 | -8.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | total | 209-221 | 48.6 | 50.1 | -1.5 | -30.47 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | total | 121-104 | 53.8 | 50.0 | 3.8 | +6.2 | 2.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | total | 86-72 | 54.4 | 49.8 | 4.7 | +4.97 | 3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | total | 81-70 | 53.6 | 50.0 | 3.6 | +3.04 | 2.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 139-145 | 48.9 | 50.2 | -1.2 | -18.06 | -6.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+sharp_gap | total | 54-74 | 42.2 | 50.3 | -8.1 | -24.59 | -19.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | total | 114-111 | 50.7 | 50.3 | 0.4 | -6.83 | -3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | total | 168-160 | 51.2 | 49.9 | 1.3 | -7.29 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 69-64 | 51.9 | 50.0 | 1.9 | -1.84 | -1.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_value | total | 70-74 | 48.6 | 50.0 | -1.4 | -10.95 | -7.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | total | 72-73 | 49.7 | 50.0 | -0.4 | -8.09 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | total | 47-46 | 50.5 | 49.8 | 0.8 | -4.31 | -4.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+sharp_gap | total | 49-45 | 52.1 | 49.8 | 2.3 | -1.52 | -1.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+follow_move | total | 43-33 | 56.6 | 49.7 | 6.9 | +5.08 | 6.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_delta | total | 17-14 | 54.8 | 50.0 | 4.9 | +0.94 | 3.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | total | 10-8 | 55.6 | 50.1 | 5.5 | +0.9 | 5.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_quiet | total | 20-36 | 35.7 | 50.4 | -14.7 | -17.76 | -31.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | total | 114-109 | 51.1 | 50.3 | 0.8 | -4.82 | -2.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | total | 48-73 | 39.7 | 50.3 | -10.6 | -29.08 | -24.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 63-50 | 55.8 | 50.2 | 5.5 | +7.44 | 6.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_move | total | 67-61 | 52.3 | 50.3 | 2.0 | +0.23 | 0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | total | 143-144 | 49.8 | 50.2 | -0.3 | -13.37 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_move | total | 154-155 | 49.8 | 50.1 | -0.3 | -14.42 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | total | 19-27 | 41.3 | 50.2 | -8.9 | -9.58 | -20.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | total | 10-8 | 55.6 | 49.9 | 5.6 | +0.87 | 4.8 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | total | 17-9 | 65.4 | 49.8 | 15.5 | +6.04 | 23.2 |  |  | keep collecting (26/30) |
| follow_move+pin_rlm | total | 65-57 | 53.3 | 50.3 | 3.0 | +2.75 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 38-25 | 60.3 | 50.3 | 10.0 | +9.91 | 15.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+rlm_ratio | total | 61-43 | 58.7 | 50.2 | 8.4 | +12.72 | 12.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+pin_rlm | total | 74-64 | 53.6 | 50.3 | 3.3 | +3.79 | 2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_ratio | total | 117-102 | 53.4 | 50.3 | 3.1 | +5.11 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 73-58 | 55.7 | 50.3 | 5.4 | +8.92 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+pin_value | total | 28-21 | 57.1 | 50.2 | 6.9 | +4.4 | 9.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | total | 65-57 | 53.3 | 50.3 | 3.0 | +2.75 | 2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 30-22 | 57.7 | 50.2 | 7.5 | +5.22 | 10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 47-36 | 56.6 | 50.4 | 6.2 | +7.11 | 8.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+rlm_ratio | total | 73-54 | 57.5 | 50.3 | 7.2 | +12.68 | 10.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | total | 35-28 | 55.6 | 50.2 | 5.4 | +3.64 | 5.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | total | 40-57 | 41.2 | 50.2 | -9.0 | -20.32 | -20.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | total | 22-30 | 42.3 | 50.4 | -8.1 | -9.86 | -19.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet+rlm_ratio | total | 42-54 | 43.8 | 50.4 | -6.6 | -15.5 | -16.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

# Pooled (fit + forward together)

Kept for continuity. **Contaminated** — it mixes the games the engine was built
on with the games testing it. Use the forward table for any decision.

## EARLY  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 75-94 | 44.4 | 37.0 | 7.4 | +27.26 | 16.1 | 0.38 | 42.6 | no edge shown yet |
| pin_move | both | 27-42 | 39.1 | 50.3 | -11.2 | -16.65 | -24.1 | 0.32 | 46.4 | DROP: below break-even |
| money_delta | both | 14-16 | 46.7 | 39.7 | 6.9 | +2.07 | 6.9 | 0.58 | 50.0 | no edge shown yet |
| pin_rlm | both | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | both | 1390-1252 | 52.6 | 50.3 | 2.3 | -58.87 | -2.2 | 0.08 | 39.2 | no edge shown yet |
| rlm_ratio | both | 50-41 | 54.9 | 37.3 | 17.6 | +46.1 | 50.7 | 0.39 | 51.6 | PROMOTE: beats break-even and its own base rate |
| money_level | both | 289-190 | 60.3 | 58.7 | 1.7 | -21.35 | -4.5 | -0.23 | 37.4 | no edge shown yet |
| sharp_gap | both | 237-207 | 53.4 | 48.9 | 4.5 | +15.03 | 3.4 | 0.1 | 41.4 | no edge shown yet |
| money_moving | both | 167-152 | 52.4 | 50.1 | 2.3 | +11.07 | 3.5 | 0.28 | 44.2 | no edge shown yet |
| pin_value | both | 61-65 | 48.4 | 49.9 | -1.4 | -10.65 | -8.5 | 0.08 | 37.3 | no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.1 | -31.1 | -3.09 | -61.8 | -1.4 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 676-690 | 49.5 | 51.3 | -1.8 | -113.06 | -8.3 | 0.45 | 46.8 | DROP: below break-even |
| consensus_gap+follow_move | both | 98-76 | 56.3 | 54.4 | 1.9 | +4.59 | 2.6 | 0.83 | 55.2 | no edge shown yet |
| consensus_gap+money_level | both | 71-48 | 59.7 | 64.5 | -4.8 | -13.59 | -11.4 | -0.12 | 38.7 | DROP: below break-even |
| consensus_gap+money_moving | both | 28-28 | 50.0 | 53.5 | -3.5 | -2.48 | -4.4 | 0.83 | 53.6 | no edge shown yet |
| consensus_gap+sharp_gap | both | 47-54 | 46.5 | 53.0 | -6.5 | -19.59 | -19.4 | 0.26 | 41.6 | DROP: below break-even |
| money_level+money_moving | both | 97-67 | 59.1 | 56.5 | 2.7 | -1.11 | -0.7 | 0.14 | 47.0 | no edge shown yet |
| money_level+sharp_gap | both | 161-102 | 61.2 | 56.0 | 5.2 | -0.54 | -0.2 | -0.11 | 39.2 | no edge shown yet |
| money_moving+sharp_gap | both | 100-89 | 52.9 | 47.5 | 5.4 | +27.46 | 14.5 | 0.35 | 47.6 | no edge shown yet |
| follow_move+money_level | both | 142-60 | 70.3 | 59.3 | 11.0 | +17.48 | 8.7 | 0.06 | 42.6 | no edge shown yet |
| follow_move+money_delta | both | 8-9 | 47.1 | 39.8 | 7.3 | +3.68 | 21.6 | 0.91 | 58.8 | keep collecting (17/30) |
| follow_move+money_moving | both | 85-62 | 57.8 | 49.5 | 8.3 | +35.01 | 23.8 | 0.59 | 50.3 | no edge shown yet |
| follow_move+sharp_gap | both | 124-77 | 61.7 | 48.4 | 13.3 | +49.7 | 24.7 | 0.34 | 45.8 | !! CHECK: follow_move+sharp_gap early both all sits +13.3 pts from its base (48.4%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | both | 3-5 | 37.5 | 41.6 | -4.1 | -1.54 | -19.3 | 1.69 | 87.5 | keep collecting (8/30) |
| money_delta+money_moving | both | 13-16 | 44.8 | 39.4 | 5.4 | +1.16 | 4.0 | 0.6 | 51.7 | keep collecting (29/30) |
| money_delta+sharp_gap | both | 10-13 | 43.5 | 37.4 | 6.1 | +1.38 | 6.0 | 0.76 | 65.2 | keep collecting (23/30) |
| follow_move+pin_value | both | 18-11 | 62.1 | 50.0 | 12.1 | +5.08 | 17.5 | -0.42 | 27.6 | keep collecting (29/30) |
| follow_move+rlm_quiet | both | 75-94 | 44.4 | 37.0 | 7.4 | +27.26 | 16.1 | 0.38 | 42.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | both | 28-31 | 47.5 | 38.0 | 9.5 | +26.56 | 45.0 | 0.49 | 42.4 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 40-37 | 51.9 | 37.0 | 14.9 | +34.8 | 45.2 | 0.13 | 42.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+rlm_ratio | both | 50-41 | 54.9 | 37.3 | 17.6 | +46.1 | 50.7 | 0.39 | 51.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 34-27 | 55.7 | 35.8 | 20.0 | +39.13 | 64.1 | 0.03 | 44.3 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | both | 50-41 | 54.9 | 37.3 | 17.6 | +46.1 | 50.7 | 0.39 | 51.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | both | 25-18 | 58.1 | 36.6 | 21.6 | +39.38 | 91.6 | 0.82 | 55.8 | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.7 | -17.4 | -9.78 | -36.2 | 0.41 | 40.7 | keep collecting (27/30) |
| follow_move+pin_move | both | 14-17 | 45.2 | 49.2 | -4.1 | -3.23 | -10.4 | 0.23 | 45.2 | no edge shown yet |
| consensus_gap+pin_value | both | 23-24 | 48.9 | 48.7 | 0.3 | -3.94 | -8.4 | 0.24 | 38.3 | no edge shown yet |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 6-4 | 60.0 | 36.7 | 23.3 | +10.87 | 108.7 | 0.81 | 70.0 | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 7-2 | 77.8 | 37.6 | 40.2 | +13.26 | 147.3 | 0.42 | 55.6 | keep collecting (9/30) |
| follow_move+pin_rlm | both | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | both | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 42.6 | -9.3 | -1.09 | -36.4 | -2.27 | 0.0 | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 2-1 | 66.7 | 42.5 | 24.1 | +0.82 | 27.3 | -0.93 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | both | 5-9 | 35.7 | 49.9 | -14.2 | -4.49 | -32.1 | 0.14 | 42.9 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 51.7 | -1.7 | -0.97 | -8.1 | 0.31 | 41.7 | keep collecting (12/30) |
| money_level+pin_value | both | 11-8 | 57.9 | 51.1 | 6.8 | +1.92 | 10.1 | 0.35 | 36.8 | keep collecting (19/30) |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 13-14 | 48.1 | 39.4 | 8.7 | +4.16 | 15.4 | 1.31 | 74.1 | keep collecting (27/30) |
| money_level+pin_move | both | 5-8 | 38.5 | 50.1 | -11.6 | -4.1 | -31.5 | -0.23 | 38.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 27.8 | 5.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 2-10 | 16.7 | 44.7 | -28.0 | -8.9 | -74.2 | 0.17 | 50.0 | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 4-6 | 40.0 | 34.7 | 5.3 | +2.26 | 22.6 | 0.16 | 40.0 | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-6 | 45.5 | 35.8 | 9.6 | +3.9 | 35.4 | 1.42 | 72.7 | keep collecting (11/30) |
| money_delta+pin_value | both | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.3 | 11.3 | +2.37 | 21.5 | 0.7 | 63.6 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_delta | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | both | 4-5 | 44.4 | 52.9 | -8.5 | -1.31 | -14.6 | 0.19 | 55.6 | keep collecting (9/30) |
| pin_move+rlm_quiet | both | 1-3 | 25.0 | 45.0 | -20.0 | -2.09 | -52.3 | -1.32 | 25.0 | keep collecting (4/30) |
| money_delta+pin_move | both | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 38-71 | 34.9 | 29.9 | 5.0 | +16.19 | 14.9 | 0.29 | 39.4 | no edge shown yet |
| rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | keep collecting (4/30) |
| rlm_quiet | total | 34-22 | 60.7 | 49.9 | 10.8 | +9.25 | 16.5 | 0.59 | 50.0 | no edge shown yet |
| pin_move | moneyline | 7-12 | 36.8 | 51.2 | -14.3 | -4.96 | -26.1 | 0.49 | 57.9 | keep collecting (19/30) |
| pin_move | spread | 6-15 | 28.6 | 49.9 | -21.3 | -9.55 | -45.5 | 0.19 | 28.6 | keep collecting (21/30) |
| pin_move | total | 14-15 | 48.3 | 50.0 | -1.7 | -2.14 | -7.4 | 0.31 | 51.7 | keep collecting (29/30) |
| money_delta | moneyline | 4-10 | 28.6 | 27.8 | 0.7 | -1.01 | -7.2 | -0.11 | 57.1 | keep collecting (14/30) |
| money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta | total | 8-6 | 57.1 | 49.9 | 7.3 | +1.21 | 8.6 | 1.36 | 50.0 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | keep collecting (10/30) |
| follow_move | moneyline | 527-427 | 55.2 | 50.7 | 4.5 | -29.67 | -3.1 | 0.01 | 41.3 | no edge shown yet |
| follow_move | spread | 378-375 | 50.2 | 50.2 | -0.0 | -22.22 | -3.0 | -0.05 | 30.8 | no edge shown yet |
| follow_move | total | 485-450 | 51.9 | 50.0 | 1.9 | -6.98 | -0.7 | 0.26 | 43.9 | no edge shown yet |
| rlm_ratio | moneyline | 26-30 | 46.4 | 29.4 | 17.0 | +35.03 | 62.5 | 0.15 | 46.4 | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 23-9 | 71.9 | 49.9 | 22.0 | +12.17 | 38.0 | 0.75 | 62.5 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 177-76 | 70.0 | 66.4 | 3.6 | -8.86 | -3.5 | -0.31 | 39.1 | no edge shown yet |
| money_level | spread | 10-13 | 43.5 | 49.2 | -5.7 | -3.81 | -16.6 | 0.52 | 43.5 | keep collecting (23/30) |
| money_level | total | 102-101 | 50.2 | 50.1 | 0.2 | -8.69 | -4.3 | -0.22 | 34.5 | no edge shown yet |
| sharp_gap | moneyline | 120-111 | 51.9 | 48.0 | 4.0 | +4.49 | 1.9 | -0.09 | 41.1 | no edge shown yet |
| sharp_gap | spread | 9-13 | 40.9 | 49.1 | -8.2 | -4.9 | -22.3 | 0.82 | 54.5 | keep collecting (22/30) |
| sharp_gap | total | 108-83 | 56.5 | 50.0 | 6.6 | +15.44 | 8.1 | 0.26 | 40.3 | no edge shown yet |
| money_moving | moneyline | 84-73 | 53.5 | 50.1 | 3.4 | +14.39 | 9.2 | 0.19 | 45.2 | no edge shown yet |
| money_moving | spread | 8-10 | 44.4 | 49.8 | -5.3 | -2.67 | -14.9 | 0.89 | 55.6 | keep collecting (18/30) |
| money_moving | total | 75-69 | 52.1 | 50.0 | 2.1 | -0.65 | -0.4 | 0.29 | 41.7 | no edge shown yet |
| pin_value | moneyline | 1-5 | 16.7 | 50.0 | -33.3 | -4.29 | -71.4 | 0.52 | 50.0 | keep collecting (6/30) |
| pin_value | spread | 26-34 | 43.3 | 49.7 | -6.3 | -10.94 | -18.2 | 0.22 | 35.0 | DROP: below break-even |
| pin_value | total | 34-26 | 56.7 | 50.0 | 6.6 | +4.57 | 7.6 | -0.1 | 38.3 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.0 | -18.7 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 305-351 | 46.5 | 53.0 | -6.5 | -102.55 | -15.6 | 0.41 | 47.4 | DROP: below break-even |
| consensus_gap | spread | 165-141 | 53.9 | 49.3 | 4.6 | +2.04 | 0.7 | 0.28 | 40.2 | no edge shown yet |
| consensus_gap | total | 206-198 | 51.0 | 50.0 | 1.0 | -12.55 | -3.1 | 0.64 | 50.7 | no edge shown yet |
| consensus_gap+follow_move | moneyline | 56-41 | 57.7 | 58.0 | -0.3 | +1.67 | 1.7 | 0.64 | 50.5 | no edge shown yet |
| follow_move+money_level | moneyline | 91-22 | 80.5 | 66.7 | 13.9 | +9.16 | 8.1 | -0.18 | 38.1 | no edge shown yet |
| consensus_gap+money_level | moneyline | 61-33 | 64.9 | 68.4 | -3.5 | -7.49 | -8.0 | -0.15 | 42.6 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 20-19 | 51.3 | 55.1 | -3.8 | -0.73 | -1.9 | 0.81 | 51.3 | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 38-71 | 34.9 | 29.9 | 5.0 | +16.19 | 14.9 | 0.29 | 39.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 26-30 | 46.4 | 29.4 | 17.0 | +35.03 | 62.5 | 0.15 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 65-41 | 61.3 | 47.1 | 14.2 | +31.74 | 29.9 | 0.02 | 39.6 | no edge shown yet |
| money_level+money_moving | moneyline | 53-23 | 69.7 | 64.0 | 5.7 | +2.88 | 3.8 | 0.09 | 46.1 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 18-23 | 43.9 | 28.9 | 15.0 | +28.5 | 69.5 | -0.12 | 41.5 | PROMOTE: beats break-even and its own base rate |
| rlm_quiet+sharp_gap | moneyline | 19-28 | 40.4 | 28.8 | 11.7 | +24.54 | 52.2 | -0.14 | 40.4 | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 26-30 | 46.4 | 29.4 | 17.0 | +35.03 | 62.5 | 0.15 | 46.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | moneyline | 49-32 | 60.5 | 49.2 | 11.3 | +31.97 | 39.5 | 0.36 | 43.2 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 15-23 | 39.5 | 31.3 | 8.1 | +22.66 | 59.6 | 0.53 | 44.7 | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 16-12 | 57.1 | 29.4 | 27.7 | +37.11 | 132.5 | 0.69 | 50.0 | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 47-46 | 50.5 | 45.0 | 5.5 | +22.21 | 23.9 | 0.21 | 47.3 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 36-40 | 47.4 | 54.1 | -6.7 | -15.48 | -20.4 | 0.26 | 43.4 | no edge shown yet |
| money_level+sharp_gap | moneyline | 93-43 | 68.4 | 61.7 | 6.6 | -3.22 | -2.4 | -0.3 | 38.2 | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_value | moneyline | 1-3 | 25.0 | 38.9 | -13.9 | -2.29 | -57.1 | -0.2 | 25.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-4 | 50.0 | 33.4 | 16.6 | +9.0 | 112.6 | 1.01 | 75.0 | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-2 | 60.0 | 27.8 | 32.2 | +9.58 | 191.6 | 0.56 | 60.0 | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.29 | -14.3 | -2.65 | 0.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-9 | 10.0 | 36.7 | -26.7 | -8.07 | -80.7 | 0.04 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_quiet | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 2-3 | 40.0 | 54.4 | -14.4 | -1.54 | -30.8 | 0.34 | 60.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 46.8 | -4.0 | -0.35 | -5.0 | -0.43 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.9 | -22.5 | -0.5 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| money_level+rlm_ratio | moneyline | 8-7 | 53.3 | 30.8 | 22.5 | +6.53 | 43.5 | 0.89 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.8 | 5.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 2-5 | 28.6 | 40.5 | -11.9 | -3.9 | -55.7 | -0.41 | 42.9 | keep collecting (7/30) |
| follow_move+money_delta | moneyline | 4-4 | 50.0 | 27.8 | 22.2 | +4.99 | 62.4 | 0.67 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 4-10 | 28.6 | 27.8 | 0.7 | -1.01 | -7.2 | -0.11 | 57.1 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_quiet | moneyline | 3-4 | 42.9 | 27.8 | 15.0 | +3.35 | 47.9 | 0.23 | 57.1 | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 4-3 | 57.1 | 27.8 | 29.3 | +5.99 | 85.6 | 1.51 | 71.4 | keep collecting (7/30) |
| money_delta+sharp_gap | moneyline | 4-9 | 30.8 | 27.8 | 2.9 | -0.01 | -0.1 | -0.12 | 61.5 | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 27.8 | 5.5 | -0.36 | -12.0 | 2.5 | 100.0 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.3 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.57 | 6.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 2-8 | 20.0 | 49.6 | -29.6 | -6.19 | -61.9 | 0.4 | 30.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 6-7 | 46.2 | 49.2 | -3.1 | -1.48 | -11.4 | 0.46 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | spread | 4-5 | 44.4 | 49.8 | -5.3 | -1.28 | -14.2 | 1.0 | 55.6 | keep collecting (9/30) |
| follow_move+sharp_gap | spread | 5-6 | 45.5 | 49.1 | -3.6 | -1.46 | -13.3 | 0.73 | 45.5 | keep collecting (11/30) |
| money_level+money_moving | spread | 4-7 | 36.4 | 49.1 | -12.7 | -3.33 | -30.3 | 1.36 | 72.7 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 48.9 | -7.8 | -3.64 | -21.4 | 0.82 | 47.1 | keep collecting (17/30) |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 49.5 | -11.1 | -3.42 | -26.3 | 1.08 | 69.2 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 5-11 | 31.2 | 49.3 | -18.0 | -6.57 | -41.0 | 0.75 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_value | spread | 8-10 | 44.4 | 48.9 | -4.4 | -3.19 | -17.7 | 0.28 | 33.3 | keep collecting (18/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.6 | -29.6 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.82 | 45.5 | -0.25 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.82 | 27.3 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 1.5 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-0 | 100.0 | 48.0 | 52.0 | +0.91 | 90.9 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.3 | -1.09 | -36.4 | 1.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | spread | 2-2 | 50.0 | 48.0 | 2.0 | -0.26 | -6.5 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 1-3 | 25.0 | 48.0 | -23.0 | -2.09 | -52.3 | 1.0 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 48.0 | 2.0 | -0.09 | -4.5 | 2.0 | 100.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 2.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 2-5 | 28.6 | 49.7 | -21.1 | -3.15 | -45.0 | -0.14 | 14.3 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.06 | -2.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | spread | 0-2 | 0.0 | 52.0 | -52.0 | -2.0 | -100.0 | 1.0 | 100.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.21 | -5.3 | 0.25 | 25.0 | keep collecting (4/30) |
| pin_move+sharp_gap | spread | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_moving | spread | 2-0 | 100.0 | 52.0 | 48.0 | +1.87 | 93.5 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | total | 9-12 | 42.9 | 50.1 | -7.3 | -4.01 | -19.1 | -0.19 | 19.0 | keep collecting (21/30) |
| consensus_gap+money_moving | total | 7-8 | 46.7 | 50.0 | -3.3 | -1.67 | -11.1 | 0.73 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | total | 9-12 | 42.9 | 50.0 | -7.2 | -3.85 | -18.4 | 0.1 | 33.3 | keep collecting (21/30) |
| money_level+money_moving | total | 40-37 | 51.9 | 50.1 | 1.9 | -0.66 | -0.9 | 0.0 | 44.2 | no edge shown yet |
| money_level+sharp_gap | total | 61-49 | 55.5 | 50.1 | 5.4 | +6.33 | 5.8 | -0.01 | 39.1 | no edge shown yet |
| money_moving+sharp_gap | total | 48-35 | 57.8 | 50.0 | 7.8 | +8.68 | 10.5 | 0.39 | 44.6 | no edge shown yet |
| follow_move+money_delta | total | 2-5 | 28.6 | 49.9 | -21.3 | -3.18 | -45.5 | 1.43 | 71.4 | keep collecting (7/30) |
| follow_move+money_level | total | 45-31 | 59.2 | 50.1 | 9.1 | +9.8 | 12.9 | 0.36 | 50.0 | no edge shown yet |
| follow_move+money_moving | total | 32-25 | 56.1 | 50.0 | 6.2 | +4.32 | 7.6 | 0.86 | 59.6 | no edge shown yet |
| follow_move+sharp_gap | total | 54-30 | 64.3 | 50.0 | 14.3 | +19.42 | 23.1 | 0.7 | 53.6 | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-3 | 40.0 | 49.9 | -9.9 | -1.18 | -23.6 | 1.2 | 80.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 7-6 | 53.8 | 49.9 | 4.0 | +0.3 | 2.3 | 1.46 | 53.8 | keep collecting (13/30) |
| money_delta+sharp_gap | total | 6-4 | 60.0 | 49.9 | 10.1 | +1.39 | 13.9 | 1.9 | 70.0 | keep collecting (10/30) |
| follow_move+rlm_quiet | total | 34-22 | 60.7 | 49.9 | 10.8 | +9.25 | 16.5 | 0.59 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+rlm_quiet | total | 11-7 | 61.1 | 49.9 | 11.2 | +3.08 | 17.1 | 0.5 | 38.9 | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 20-8 | 71.4 | 49.9 | 21.6 | +10.35 | 37.0 | 0.61 | 46.4 | keep collecting (28/30) |
| follow_move+pin_move | total | 9-8 | 52.9 | 50.0 | 2.9 | +0.27 | 1.6 | 0.65 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_value | total | 14-11 | 56.0 | 50.1 | 5.9 | +1.54 | 6.1 | 0.28 | 44.0 | keep collecting (25/30) |
| consensus_gap+follow_move | total | 37-24 | 60.7 | 50.0 | 10.7 | +9.49 | 15.6 | 1.16 | 63.9 | no edge shown yet |
| follow_move+pin_value | total | 12-6 | 66.7 | 50.0 | 16.6 | +4.79 | 26.6 | -0.28 | 33.3 | keep collecting (18/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm_ratio | total | 23-9 | 71.9 | 49.9 | 22.0 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | total | 9-4 | 69.2 | 50.1 | 19.2 | +4.06 | 31.3 | 0.38 | 38.5 | keep collecting (13/30) |
| money_level+rlm_ratio | total | 5-5 | 50.0 | 49.9 | 0.1 | -0.37 | -3.7 | 1.7 | 100.0 | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.6 | 8.5 | 0.43 | 42.9 | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 23-9 | 71.9 | 49.9 | 22.0 | +12.17 | 38.0 | 0.75 | 62.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_ratio | total | 8-5 | 61.5 | 49.9 | 11.6 | +2.36 | 18.1 | 1.0 | 69.2 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 4-0 | 100.0 | 49.9 | 50.1 | +3.68 | 92.0 | 0.25 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | total | 15-4 | 78.9 | 49.9 | 29.1 | +9.72 | 51.2 | 0.47 | 52.6 | keep collecting (19/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.1 | -21.6 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | total | 7-9 | 43.8 | 50.0 | -6.3 | -2.59 | -16.2 | 0.31 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 0-4 | 0.0 | 50.1 | -50.1 | -4.0 | -100.0 | 1.0 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.82 | 90.9 | 0.0 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 7-1 | 87.5 | 49.9 | 37.6 | +5.37 | 67.1 | 0.5 | 50.0 | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| consensus_gap+rlm_quiet | total | 2-0 | 100.0 | 49.9 | 50.1 | +1.86 | 93.0 | 0.0 | 50.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 49.9 | -24.9 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.1 | 24.9 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 678-966 | 41.2 | 41.4 | -0.1 | -103.73 | -6.3 |  |  | DROP: below break-even |
| pin_move | both | 1462-1469 | 49.9 | 49.5 | 0.4 | -53.17 | -1.8 |  |  | DROP: below break-even |
| money_delta | both | 861-1087 | 44.2 | 43.7 | 0.5 | -86.16 | -4.4 |  |  | no edge shown yet |
| pin_rlm | both | 385-492 | 43.9 | 41.1 | 2.8 | +24.39 | 2.8 |  |  | no edge shown yet |
| follow_move | both | 2376-2259 | 51.3 | 50.4 | 0.9 | -212.38 | -4.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 546-694 | 44.0 | 42.5 | 1.5 | -29.66 | -2.4 |  |  | no edge shown yet |
| money_level | both | 3088-2328 | 57.0 | 55.6 | 1.4 | -220.56 | -4.1 |  |  | DROP: below break-even |
| sharp_gap | both | 2455-2730 | 47.3 | 47.9 | -0.5 | -337.37 | -6.5 |  |  | DROP: below break-even |
| money_moving | both | 2461-2728 | 47.4 | 48.1 | -0.7 | -347.95 | -6.7 |  |  | DROP: below break-even |
| pin_value | both | 1039-988 | 51.3 | 48.8 | 2.5 | +24.89 | 1.2 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 897-918 | 49.4 | 51.1 | -1.7 | -139.05 | -7.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 315-261 | 54.7 | 53.6 | 1.1 | -18.63 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 387-469 | 45.2 | 48.5 | -3.3 | -54.94 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 224-196 | 53.3 | 52.3 | 1.1 | +12.0 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-73 | 39.2 | 38.6 | 0.6 | +0.88 | 0.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 312-305 | 50.6 | 47.3 | 3.3 | +26.3 | 4.3 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 56-74 | 43.1 | 39.8 | 3.3 | -1.52 | -1.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 385-474 | 44.8 | 48.0 | -3.2 | -55.15 | -6.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1235-1323 | 48.3 | 48.5 | -0.2 | -141.63 | -5.5 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1068-1059 | 50.2 | 49.6 | 0.7 | -30.8 | -1.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 312-355 | 46.8 | 42.2 | 4.6 | +40.58 | 6.1 |  |  | no edge shown yet |
| follow_move+pin_value | both | 374-316 | 54.2 | 49.6 | 4.6 | +27.9 | 4.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 546-694 | 44.0 | 42.5 | 1.5 | -29.66 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1239-1329 | 48.2 | 48.3 | -0.0 | -137.33 | -5.3 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 811-880 | 48.0 | 48.0 | -0.0 | -31.63 | -1.9 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 376-477 | 44.1 | 41.1 | 3.0 | +30.26 | 3.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 469-483 | 49.3 | 48.1 | 1.1 | -6.35 | -0.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 532-674 | 44.1 | 42.6 | 1.5 | -24.24 | -2.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 2374-2646 | 47.3 | 47.9 | -0.6 | -319.02 | -6.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 363-395 | 47.9 | 43.0 | 4.8 | +68.48 | 9.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 474-443 | 51.7 | 49.6 | 2.1 | -8.8 | -1.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 322-335 | 49.0 | 43.9 | 5.1 | +58.98 | 9.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 811-888 | 47.7 | 47.8 | -0.1 | -36.55 | -2.2 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 104-100 | 51.0 | 46.1 | 4.9 | +13.07 | 6.4 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 312-355 | 46.8 | 42.2 | 4.6 | +40.58 | 6.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 385-492 | 43.9 | 41.1 | 2.8 | +24.39 | 2.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 97-78 | 55.4 | 48.4 | 7.1 | +10.97 | 6.3 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 474-492 | 49.1 | 48.2 | 0.9 | -10.98 | -1.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 546-694 | 44.0 | 42.5 | 1.5 | -29.66 | -2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 415-524 | 44.2 | 44.2 | -0.0 | -65.17 | -6.9 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1620-1418 | 53.3 | 52.9 | 0.4 | -156.03 | -5.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | both | 1606-1407 | 53.3 | 52.7 | 0.6 | -147.77 | -4.9 |  |  | DROP: below break-even |
| follow_move+money_level | both | 1373-994 | 58.0 | 56.3 | 1.7 | -93.79 | -4.0 |  |  | DROP: below break-even |
| money_level+rlm_ratio | both | 188-182 | 50.8 | 47.4 | 3.5 | -2.94 | -0.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 602-396 | 60.3 | 60.0 | 0.3 | -33.63 | -3.4 |  |  | no edge shown yet |
| money_level+pin_move | both | 775-702 | 52.5 | 53.3 | -0.8 | -73.79 | -5.0 |  |  | DROP: below break-even |
| money_level+pin_value | both | 521-474 | 52.4 | 50.2 | 2.2 | -20.13 | -2.0 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 51-100 | 33.8 | 38.3 | -4.6 | -30.68 | -20.3 |  |  | no edge shown yet |
| follow_move+rlm_quiet | both | 678-966 | 41.2 | 41.4 | -0.1 | -103.73 | -6.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 375-546 | 40.7 | 40.9 | -0.2 | -45.0 | -4.9 |  |  | no edge shown yet |
| money_delta+money_moving | both | 633-876 | 41.9 | 42.4 | -0.5 | -87.39 | -5.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 99-166 | 37.4 | 38.4 | -1.1 | -8.33 | -3.1 |  |  | no edge shown yet |
| money_delta+money_level | both | 242-254 | 48.8 | 47.0 | 1.7 | -11.55 | -2.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 183-164 | 52.7 | 47.0 | 5.7 | +26.62 | 7.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+sharp_gap | both | 628-865 | 42.1 | 42.4 | -0.3 | -81.21 | -5.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 305-460 | 39.9 | 39.6 | 0.2 | -24.93 | -3.3 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 367-537 | 40.6 | 40.9 | -0.3 | -42.52 | -4.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 208-319 | 39.5 | 40.8 | -1.4 | -55.03 | -10.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 343-403 | 46.0 | 42.9 | 3.1 | +31.52 | 4.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 180-241 | 42.8 | 39.4 | 3.3 | +27.24 | 6.5 |  |  | no edge shown yet |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 300-348 | 46.3 | 45.3 | 1.0 | -8.6 | -1.3 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 121-101 | 54.5 | 46.4 | 8.1 | +15.41 | 6.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 203-278 | 42.2 | 40.9 | 1.3 | -12.73 | -2.6 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 281-369 | 43.2 | 42.5 | 0.7 | -34.52 | -5.3 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 96-105 | 47.8 | 48.1 | -0.4 | -6.5 | -3.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 200-469 | 29.9 | 28.5 | 1.4 | -48.33 | -7.2 |  |  | no edge shown yet |
| rlm_quiet | spread | 158-161 | 49.5 | 50.9 | -1.4 | -14.31 | -4.5 |  |  | no edge shown yet |
| rlm_quiet | total | 320-336 | 48.8 | 49.9 | -1.1 | -41.1 | -6.3 |  |  | DROP: below break-even |
| pin_move | moneyline | 332-355 | 48.3 | 47.5 | 0.8 | +31.43 | 4.6 |  |  | no edge shown yet |
| pin_move | spread | 550-565 | 49.3 | 50.2 | -0.9 | -63.73 | -5.7 |  |  | DROP: below break-even |
| pin_move | total | 580-549 | 51.4 | 50.0 | 1.4 | -20.88 | -1.8 |  |  | no edge shown yet |
| money_delta | moneyline | 174-439 | 28.4 | 29.5 | -1.1 | -65.33 | -10.7 |  |  | DROP: below break-even |
| money_delta | spread | 301-307 | 49.5 | 50.6 | -1.1 | -33.55 | -5.5 |  |  | no edge shown yet |
| money_delta | total | 386-341 | 53.1 | 49.9 | 3.2 | +12.71 | 1.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 111-268 | 29.3 | 29.2 | 0.1 | -2.59 | -0.7 |  |  | no edge shown yet |
| pin_rlm | spread | 72-61 | 54.1 | 50.6 | 3.5 | +4.42 | 3.3 |  |  | no edge shown yet |
| pin_rlm | total | 202-163 | 55.3 | 49.9 | 5.4 | +22.55 | 6.2 |  |  | no edge shown yet |
| follow_move | moneyline | 838-742 | 53.0 | 51.2 | 1.9 | -99.87 | -6.3 |  |  | DROP: below break-even |
| follow_move | spread | 690-692 | 49.9 | 50.1 | -0.1 | -60.68 | -4.4 |  |  | DROP: below break-even |
| follow_move | total | 848-825 | 50.7 | 50.0 | 0.7 | -51.84 | -3.1 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 133-318 | 29.5 | 29.4 | 0.1 | -31.94 | -7.1 |  |  | no edge shown yet |
| rlm_ratio | spread | 100-103 | 49.3 | 50.4 | -1.2 | -11.89 | -5.9 |  |  | no edge shown yet |
| rlm_ratio | total | 313-273 | 53.4 | 49.9 | 3.5 | +14.17 | 2.4 |  |  | no edge shown yet |
| money_level | moneyline | 1214-507 | 70.5 | 68.1 | 2.4 | -88.87 | -5.2 |  |  | DROP: below break-even |
| money_level | spread | 903-863 | 51.1 | 49.5 | 1.7 | -49.29 | -2.8 |  |  | no edge shown yet |
| money_level | total | 971-958 | 50.3 | 50.1 | 0.3 | -82.41 | -4.3 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 659-929 | 41.5 | 43.4 | -1.9 | -166.29 | -10.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 873-866 | 50.2 | 49.8 | 0.4 | -77.78 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | total | 923-935 | 49.7 | 50.0 | -0.3 | -93.29 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 672-910 | 42.5 | 44.1 | -1.6 | -153.35 | -9.7 |  |  | DROP: below break-even |
| money_moving | spread | 874-865 | 50.3 | 49.8 | 0.5 | -75.98 | -4.4 |  |  | DROP: below break-even |
| money_moving | total | 915-953 | 49.0 | 50.0 | -1.0 | -118.62 | -6.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 45-118 | 27.6 | 35.2 | -7.6 | +15.15 | 9.3 |  |  | no edge shown yet |
| pin_value | spread | 461-418 | 52.4 | 49.9 | 2.6 | -16.87 | -1.9 |  |  | no edge shown yet |
| pin_value | total | 533-452 | 54.1 | 50.0 | 4.1 | +26.6 | 2.7 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 447-527 | 45.9 | 52.2 | -6.3 | -142.66 | -14.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 190-167 | 53.2 | 49.5 | 3.7 | -3.97 | -1.1 |  |  | no edge shown yet |
| consensus_gap | total | 260-224 | 53.7 | 50.1 | 3.7 | +7.58 | 1.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 454-264 | 63.2 | 63.2 | 0.1 | -54.7 | -7.6 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 438-261 | 62.7 | 62.7 | -0.1 | -56.34 | -8.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | moneyline | 621-879 | 41.4 | 43.3 | -1.9 | -142.75 | -9.5 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 151-143 | 51.4 | 57.2 | -5.9 | -44.5 | -15.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-73 | 15.1 | 29.4 | -14.3 | -37.61 | -43.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 200-469 | 29.9 | 28.5 | 1.4 | -48.33 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 353-171 | 67.4 | 69.4 | -2.0 | -25.89 | -4.9 |  |  | DROP: below break-even |
| consensus_gap+money_moving | moneyline | 168-278 | 37.7 | 47.4 | -9.7 | -56.15 | -12.6 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 581-230 | 71.6 | 68.7 | 2.9 | -47.48 | -5.9 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 330-416 | 44.2 | 44.9 | -0.7 | -58.92 | -7.9 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 154-401 | 27.7 | 29.2 | -1.4 | -48.82 | -8.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | moneyline | 153-397 | 27.8 | 29.1 | -1.3 | -45.97 | -8.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 163-283 | 36.5 | 46.3 | -9.8 | -58.99 | -13.2 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 322-415 | 43.7 | 44.2 | -0.5 | -58.78 | -8.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 105-277 | 27.5 | 28.3 | -0.8 | -23.49 | -6.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 108-278 | 28.0 | 28.2 | -0.2 | -22.55 | -5.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 86-74 | 53.8 | 56.1 | -2.3 | +12.93 | 8.1 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-51 | 25.0 | 29.8 | -4.8 | -3.65 | -5.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | moneyline | 11-53 | 17.2 | 29.2 | -12.0 | -20.33 | -31.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 269-266 | 50.3 | 48.0 | 2.3 | +32.68 | 6.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 88-168 | 34.4 | 29.6 | 4.8 | +21.88 | 8.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 133-318 | 29.5 | 29.4 | 0.1 | -31.94 | -7.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 146-218 | 40.1 | 40.6 | -0.5 | +26.13 | 7.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 109-258 | 29.7 | 29.2 | 0.5 | +4.71 | 1.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | moneyline | 130-306 | 29.8 | 29.5 | 0.4 | -24.36 | -5.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | moneyline | 89-171 | 34.2 | 29.5 | 4.7 | +41.5 | 16.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 100-155 | 39.2 | 28.7 | 10.5 | +55.0 | 21.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_ratio | moneyline | 75-128 | 36.9 | 30.0 | 6.9 | +39.63 | 19.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | moneyline | 143-224 | 39.0 | 40.0 | -1.1 | +20.39 | 5.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | moneyline | 66-140 | 32.0 | 28.3 | 3.8 | +23.32 | 11.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | moneyline | 88-168 | 34.4 | 29.6 | 4.8 | +21.88 | 8.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | moneyline | 111-268 | 29.3 | 29.2 | 0.1 | -2.59 | -0.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 99-263 | 27.3 | 28.1 | -0.7 | -17.53 | -4.8 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 133-318 | 29.5 | 29.4 | 0.1 | -31.94 | -7.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-121 | 18.8 | 29.3 | -10.5 | -25.95 | -17.4 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 28-72 | 28.0 | 34.0 | -6.0 | +11.17 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_move | moneyline | 52-114 | 31.3 | 30.8 | 0.6 | -0.95 | -0.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 58-158 | 26.9 | 29.7 | -2.8 | -25.45 | -11.8 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-40 | 18.4 | 27.8 | -9.5 | -4.8 | -9.8 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 24-70 | 25.5 | 32.5 | -7.0 | +13.43 | 14.3 |  |  | no edge shown yet |
| pin_move+pin_value | moneyline | 14-28 | 33.3 | 40.5 | -7.2 | -2.86 | -6.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 8-29 | 21.6 | 27.8 | -6.2 | -2.29 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | moneyline | 24-74 | 24.5 | 33.3 | -8.8 | +9.43 | 9.6 |  |  | no edge shown yet |
| follow_move+money_delta | moneyline | 88-204 | 30.1 | 31.0 | -0.9 | -44.36 | -15.2 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 35-56 | 38.5 | 33.7 | 4.8 | -1.11 | -1.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | moneyline | 70-176 | 28.5 | 30.2 | -1.7 | -34.39 | -14.0 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 182-120 | 60.3 | 66.3 | -6.0 | -27.22 | -9.0 |  |  | DROP: below break-even |
| money_level+pin_rlm | moneyline | 22-30 | 42.3 | 34.7 | 7.7 | -3.87 | -7.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 28-42 | 40.0 | 36.1 | 3.9 | -8.45 | -12.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | moneyline | 68-165 | 29.2 | 29.0 | 0.2 | -29.93 | -12.8 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 13-16 | 44.8 | 63.0 | -18.2 | -8.38 | -28.9 |  |  | keep collecting (29/30) |
| follow_move+pin_value | moneyline | 7-21 | 25.0 | 40.5 | -15.5 | -3.86 | -13.8 |  |  | keep collecting (28/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.8 | -5.6 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.8 | -4.8 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 62-43 | 59.0 | 49.2 | 9.8 | +10.2 | 9.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 96-90 | 51.6 | 49.4 | 2.3 | -7.64 | -4.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 60-60 | 50.0 | 49.8 | 0.2 | -8.27 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 136-108 | 55.7 | 49.5 | 6.2 | +8.54 | 3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-6 | 60.0 | 50.4 | 9.6 | +1.65 | 11.0 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 96-90 | 51.6 | 49.4 | 2.2 | -7.7 | -4.1 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 371-359 | 50.8 | 49.8 | 1.0 | -21.76 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 359-365 | 49.6 | 50.2 | -0.6 | -36.6 | -5.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 53-48 | 52.5 | 50.6 | 1.9 | +0.38 | 0.4 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 145-114 | 56.0 | 49.8 | 6.2 | +12.93 | 5.0 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 100-103 | 49.3 | 50.4 | -1.2 | -11.89 | -5.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 370-362 | 50.5 | 49.8 | 0.7 | -25.45 | -3.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 302-302 | 50.0 | 50.0 | -0.0 | -28.74 | -4.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 70-61 | 53.4 | 50.6 | 2.8 | +2.6 | 2.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 215-210 | 50.6 | 49.6 | 0.9 | -23.92 | -5.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 98-102 | 49.0 | 50.4 | -1.4 | -12.82 | -6.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 863-855 | 50.2 | 49.8 | 0.5 | -75.9 | -4.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 72-61 | 54.1 | 50.6 | 3.5 | +4.42 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 206-200 | 50.7 | 50.1 | 0.6 | -19.36 | -4.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 64-61 | 51.2 | 50.6 | 0.6 | -2.74 | -2.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 303-303 | 50.0 | 50.0 | -0.0 | -28.83 | -4.8 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 24-23 | 51.1 | 50.6 | 0.4 | -1.93 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 53-48 | 52.5 | 50.6 | 1.9 | +0.38 | 0.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 72-61 | 54.1 | 50.6 | 3.5 | +4.42 | 3.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-18 | 52.6 | 50.3 | 2.3 | -0.54 | -1.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 216-211 | 50.6 | 49.7 | 0.9 | -24.15 | -5.7 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 100-103 | 49.3 | 50.4 | -1.2 | -11.89 | -5.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 350-338 | 50.9 | 49.6 | 1.3 | -20.01 | -2.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 54-58 | 48.2 | 50.1 | -1.9 | -9.08 | -8.1 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 676-652 | 50.9 | 49.5 | 1.4 | -42.75 | -3.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 106-89 | 54.4 | 49.1 | 5.3 | +1.91 | 1.0 |  |  | no edge shown yet |
| money_level+money_moving | spread | 674-648 | 51.0 | 49.5 | 1.5 | -40.5 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 281-286 | 49.6 | 49.8 | -0.2 | -32.38 | -5.7 |  |  | no edge shown yet |
| money_level+pin_value | spread | 228-210 | 52.1 | 49.4 | 2.7 | -13.18 | -3.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 26-23 | 53.1 | 50.4 | 2.6 | -0.62 | -1.3 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 111-120 | 48.1 | 50.6 | -2.6 | -18.59 | -8.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 97-97 | 50.0 | 50.1 | -0.1 | -9.72 | -5.0 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 182-197 | 48.0 | 50.4 | -2.4 | -32.72 | -8.6 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 78-60 | 56.5 | 50.5 | 6.0 | +8.44 | 6.1 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 178-193 | 48.0 | 50.4 | -2.4 | -32.38 | -8.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 158-161 | 49.5 | 50.9 | -1.4 | -14.31 | -4.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 33-22 | 60.0 | 51.0 | 9.0 | +8.24 | 15.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 57-50 | 53.3 | 51.0 | 2.3 | +2.28 | 2.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 38-27 | 58.5 | 50.2 | 8.2 | +7.28 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 92-101 | 47.7 | 50.8 | -3.1 | -17.38 | -9.0 |  |  | no edge shown yet |
| money_delta+rlm_ratio | spread | 40-56 | 41.7 | 50.5 | -8.8 | -19.93 | -20.8 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.0 | 48.0 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 34-36 | 48.6 | 50.8 | -2.2 | -5.22 | -7.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 47-51 | 48.0 | 51.0 | -3.0 | -7.61 | -7.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 58-49 | 54.2 | 51.0 | 3.3 | +4.15 | 3.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 87-88 | 49.7 | 51.0 | -1.3 | -7.2 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 20-13 | 60.6 | 51.3 | 9.3 | +5.41 | 16.4 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | spread | 9-9 | 50.0 | 50.9 | -0.9 | -1.24 | -6.9 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | spread | 20-26 | 43.5 | 50.9 | -7.4 | -8.41 | -18.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 216-200 | 51.9 | 49.9 | 2.0 | -2.22 | -0.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 492-506 | 49.3 | 50.0 | -0.7 | -60.82 | -6.1 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 492-494 | 49.9 | 50.0 | -0.1 | -48.68 | -4.9 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 890-912 | 49.4 | 50.0 | -0.6 | -100.37 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 143-136 | 51.3 | 50.1 | 1.1 | -9.66 | -3.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 78-62 | 55.7 | 50.0 | 5.7 | +7.35 | 5.2 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 148-125 | 54.2 | 50.1 | 4.2 | +6.58 | 2.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 534-548 | 49.4 | 50.0 | -0.6 | -60.96 | -5.6 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 547-552 | 49.8 | 50.0 | -0.2 | -53.1 | -4.8 |  |  | DROP: below break-even |
| money_level+pin_move | total | 312-296 | 51.3 | 50.1 | 1.3 | -14.2 | -2.3 |  |  | no edge shown yet |
| money_level+pin_value | total | 280-248 | 53.0 | 50.1 | 2.9 | +1.43 | 0.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 254-215 | 54.2 | 50.0 | 4.1 | +13.42 | 2.9 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 320-336 | 48.8 | 49.9 | -1.1 | -41.1 | -6.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 363-360 | 50.2 | 50.0 | 0.2 | -29.02 | -4.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 210-218 | 49.1 | 49.9 | -0.8 | -24.73 | -5.8 |  |  | no edge shown yet |
| money_delta+money_moving | total | 297-278 | 51.7 | 49.9 | 1.7 | -5.85 | -1.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 442-426 | 50.9 | 50.1 | 0.9 | -26.3 | -3.0 |  |  | no edge shown yet |
| follow_move+pin_value | total | 222-181 | 55.1 | 50.0 | 5.1 | +18.83 | 4.7 |  |  | no edge shown yet |
| money_moving+pin_value | total | 230-203 | 53.1 | 50.0 | 3.1 | +4.13 | 1.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 234-207 | 53.1 | 50.0 | 3.1 | +3.73 | 0.8 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 123-101 | 54.9 | 50.0 | 4.9 | +8.85 | 4.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 126-101 | 55.5 | 50.0 | 5.5 | +11.54 | 5.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 102-75 | 57.6 | 50.1 | 7.6 | +15.67 | 8.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | total | 45-22 | 67.2 | 50.0 | 17.2 | +18.24 | 27.2 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 29-18 | 61.7 | 49.9 | 11.8 | +8.17 | 17.4 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 93-103 | 47.4 | 49.9 | -2.4 | -17.49 | -8.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 297-275 | 51.9 | 49.9 | 2.0 | -2.85 | -0.5 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 204-211 | 49.2 | 49.9 | -0.7 | -23.18 | -5.6 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 110-101 | 52.1 | 49.9 | 2.2 | -0.72 | -0.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 156-133 | 54.0 | 49.9 | 4.1 | +9.73 | 3.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 365-361 | 50.3 | 50.0 | 0.3 | -28.11 | -3.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 440-428 | 50.7 | 50.0 | 0.7 | -26.87 | -3.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 72-65 | 52.6 | 49.9 | 2.7 | +0.79 | 0.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 50.0 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-15 | 70.6 | 50.0 | 20.6 | +17.16 | 33.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 171-139 | 55.2 | 49.9 | 5.3 | +18.32 | 5.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 313-273 | 53.4 | 49.9 | 3.5 | +14.17 | 2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 61-44 | 58.1 | 49.9 | 8.2 | +12.0 | 11.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 106-82 | 56.4 | 49.9 | 6.4 | +14.58 | 7.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 197-158 | 55.5 | 49.9 | 5.6 | +22.95 | 6.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 304-266 | 53.3 | 49.9 | 3.4 | +12.95 | 2.3 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 202-163 | 55.3 | 49.9 | 5.4 | +22.55 | 6.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 183-146 | 55.6 | 49.9 | 5.7 | +22.09 | 6.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 72-48 | 60.0 | 49.9 | 10.1 | +17.29 | 14.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_rlm+rlm_ratio | total | 171-139 | 55.2 | 49.9 | 5.3 | +18.32 | 5.9 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 202-163 | 55.3 | 49.9 | 5.4 | +22.55 | 6.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 74-50 | 59.7 | 49.9 | 9.7 | +16.99 | 13.7 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 313-273 | 53.4 | 49.9 | 3.5 | +14.17 | 2.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 111-84 | 56.9 | 49.9 | 7.0 | +17.94 | 9.2 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 171-137 | 55.5 | 49.9 | 5.6 | +19.8 | 6.4 |  |  | no edge shown yet |
| money_delta+pin_value | total | 96-64 | 60.0 | 49.9 | 10.1 | +22.98 | 14.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 156-160 | 49.4 | 49.9 | -0.5 | -16.28 | -5.2 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 94-88 | 51.6 | 49.9 | 1.8 | -1.5 | -0.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 173-175 | 49.7 | 49.9 | -0.2 | -15.63 | -4.5 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 398-600 | 39.9 | -1.3 | -8.6 |  |
| rlm_quiet | close | 3k+ bets | 173-238 | 42.1 | 0.4 | -7.4 |  |
| rlm_quiet | close | <1k bets | 107-128 | 45.5 | 3.8 | 5.3 |  |
| rlm_quiet | close | pin $1-2k | 218-294 | 42.6 | -0.9 | -4.7 |  |
| rlm_quiet | close | pin $2k+ | 189-258 | 42.3 | 5.3 | 0.5 |  |
| rlm_quiet | close | pin limit <$1k | 116-107 | 52.0 | 2.4 | 3.2 |  |
| pin_move | close | 1-3k bets | 907-874 | 50.9 | 1.7 | 0.3 |  |
| pin_move | close | 3k+ bets | 368-414 | 47.1 | -2.9 | -8.4 |  |
| pin_move | close | <1k bets | 187-178 | 51.2 | 1.3 | 2.8 |  |
| pin_move | close | pin $1-2k | 690-668 | 50.8 | 0.9 | 0.5 |  |
| pin_move | close | pin $2k+ | 532-573 | 48.1 | -0.7 | -5.6 |  |
| pin_move | close | pin limit <$1k | 240-228 | 51.3 | 1.4 | 0.4 |  |
| money_delta | close | 1-3k bets | 522-658 | 44.2 | 0.2 | -6.9 |  |
| money_delta | close | 3k+ bets | 232-286 | 44.8 | 1.5 | -1.0 |  |
| money_delta | close | <1k bets | 107-143 | 42.8 | -0.2 | 0.0 |  |
| money_delta | close | pin $1-2k | 311-335 | 48.1 | 2.8 | 2.4 |  |
| money_delta | close | pin $2k+ | 228-320 | 41.6 | 1.2 | -7.0 |  |
| money_delta | close | pin limit <$1k | 132-115 | 53.4 | 3.7 | 4.3 |  |
| pin_rlm | close | 1-3k bets | 236-298 | 44.2 | 3.1 | 4.3 |  |
| pin_rlm | close | 3k+ bets | 95-140 | 40.4 | -0.7 | -9.7 |  |
| pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.0 | 22.6 |  |
| pin_rlm | close | pin $1-2k | 174-205 | 45.9 | 2.6 | 7.5 |  |
| pin_rlm | close | pin $2k+ | 119-219 | 35.2 | 0.5 | -10.8 |  |
| pin_rlm | close | pin limit <$1k | 92-68 | 57.5 | 8.2 | 20.4 |  |
| follow_move | close | 1-3k bets | 1462-1373 | 51.6 | 1.5 | -3.9 |  |
| follow_move | close | 3k+ bets | 552-575 | 49.0 | -1.8 | -8.1 |  |
| follow_move | close | <1k bets | 362-308 | 54.0 | 2.8 | -1.1 |  |
| follow_move | close | pin $1-2k | 769-777 | 49.7 | -0.3 | -4.9 |  |
| follow_move | close | pin $2k+ | 665-596 | 52.7 | 2.2 | -1.4 |  |
| follow_move | close | pin limit <$1k | 290-276 | 51.2 | 1.2 | -1.2 |  |
| rlm_ratio | close | 1-3k bets | 339-440 | 43.5 | 0.9 | -3.3 |  |
| rlm_ratio | close | 3k+ bets | 126-174 | 42.0 | -0.4 | -8.6 |  |
| rlm_ratio | close | <1k bets | 81-80 | 50.3 | 7.9 | 13.8 |  |
| rlm_ratio | close | pin $1-2k | 206-226 | 47.7 | 3.3 | 5.1 |  |
| rlm_ratio | close | pin $2k+ | 116-181 | 39.1 | 2.7 | -7.2 |  |
| rlm_ratio | close | pin limit <$1k | 111-88 | 55.8 | 6.2 | 10.9 |  |
| money_level | close | 1-3k bets | 1927-1375 | 58.4 | 2.7 | -2.0 |  |
| money_level | close | 3k+ bets | 718-617 | 53.8 | -1.5 | -6.8 |  |
| money_level | close | <1k bets | 443-331 | 57.2 | 0.9 | -7.6 |  |
| money_level | close | pin $1-2k | 926-824 | 52.9 | -0.9 | -6.5 |  |
| money_level | close | pin $2k+ | 855-648 | 56.9 | -0.9 | -5.7 |  |
| money_level | close | pin limit <$1k | 329-326 | 50.2 | -0.1 | -4.9 |  |
| sharp_gap | close | 1-3k bets | 1499-1658 | 47.5 | -0.4 | -6.9 |  |
| sharp_gap | close | 3k+ bets | 590-704 | 45.6 | -1.8 | -6.9 |  |
| sharp_gap | close | <1k bets | 366-364 | 50.1 | 1.5 | -3.5 |  |
| sharp_gap | close | pin $1-2k | 789-889 | 47.0 | -1.1 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 651-796 | 45.0 | -1.1 | -7.0 |  |
| sharp_gap | close | pin limit <$1k | 326-302 | 51.9 | 2.1 | 1.8 |  |
| money_moving | close | 1-3k bets | 1510-1655 | 47.7 | -0.4 | -6.9 |  |
| money_moving | close | 3k+ bets | 593-705 | 45.7 | -2.2 | -7.9 |  |
| money_moving | close | <1k bets | 358-364 | 49.6 | 1.2 | -3.1 |  |
| money_moving | close | pin $1-2k | 791-891 | 47.0 | -1.4 | -5.3 |  |
| money_moving | close | pin $2k+ | 662-786 | 45.7 | -0.4 | -6.1 |  |
| money_moving | close | pin limit <$1k | 318-315 | 50.2 | 0.5 | -1.3 |  |
| pin_value | close | 1-3k bets | 658-602 | 52.2 | 3.6 | 3.3 |  |
| pin_value | close | 3k+ bets | 230-262 | 46.7 | -2.5 | -9.5 |  |
| pin_value | close | <1k bets | 149-123 | 54.8 | 6.4 | 10.4 |  |
| pin_value | close | pin $1-2k | 489-487 | 50.1 | 1.2 | -1.8 |  |
| pin_value | close | pin $2k+ | 293-312 | 48.4 | 0.8 | -0.6 |  |
| pin_value | close | pin limit <$1k | 257-189 | 57.6 | 7.7 | 10.3 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 542-542 | 50.0 | -0.9 | -8.7 |  |
| consensus_gap | close | 3k+ bets | 239-219 | 52.2 | -0.5 | 1.6 |  |
| consensus_gap | close | <1k bets | 115-154 | 42.8 | -6.7 | -18.8 |  |
| consensus_gap | close | pin $1-2k | 270-250 | 51.9 | 0.3 | 2.3 |  |
| consensus_gap | close | pin $2k+ | 277-239 | 53.7 | -0.9 | -0.5 |  |
| consensus_gap | close | pin limit <$1k | 98-83 | 54.1 | 4.2 | 4.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 183-161 | 53.2 | 1.3 | -3.4 |  |
| consensus_gap+money_level | close | 1-3k bets | 375-212 | 63.9 | 3.8 | 2.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 236-276 | 46.1 | -2.0 | -8.0 |  |
| consensus_gap+pin_move | close | 1-3k bets | 136-114 | 54.4 | 3.4 | 7.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 197-191 | 50.8 | 3.8 | 3.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 235-280 | 45.6 | -2.0 | -8.5 |  |
| follow_move+money_level | close | 1-3k bets | 870-599 | 59.2 | 3.4 | -1.4 |  |
| follow_move+money_moving | close | 1-3k bets | 780-816 | 48.9 | 0.6 | -4.2 |  |
| follow_move+pin_move | close | 1-3k bets | 656-641 | 50.6 | 1.4 | -1.2 |  |
| follow_move+pin_value | close | 1-3k bets | 237-193 | 55.1 | 5.6 | 6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 784-821 | 48.8 | 0.7 | -3.9 |  |
| money_level+money_moving | close | 1-3k bets | 1026-852 | 54.6 | 1.8 | -2.7 |  |
| money_level+pin_move | close | 1-3k bets | 497-420 | 54.2 | 1.3 | -1.4 |  |
| money_level+pin_value | close | 1-3k bets | 342-276 | 55.3 | 5.3 | 3.6 |  |
| money_level+sharp_gap | close | 1-3k bets | 1010-847 | 54.4 | 1.7 | -2.7 |  |
| money_moving+pin_move | close | 1-3k bets | 523-530 | 49.7 | 1.8 | 1.3 |  |
| money_moving+pin_value | close | 1-3k bets | 298-292 | 50.5 | 2.5 | 1.0 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1456-1607 | 47.5 | -0.4 | -6.6 |  |
| pin_move+pin_value | close | 1-3k bets | 300-261 | 53.5 | 3.8 | 2.5 |  |
| pin_move+sharp_gap | close | 1-3k bets | 526-534 | 49.6 | 1.9 | 1.4 |  |
| pin_value+sharp_gap | close | 1-3k bets | 302-301 | 50.1 | 2.1 | 0.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 398-600 | 39.9 | -1.3 | -8.6 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 219-343 | 39.0 | -1.7 | -7.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 54-100 | 35.1 | -3.6 | -15.9 |  |
| follow_move+money_delta | close | 1-3k bets | 263-318 | 45.3 | 0.7 | -6.8 |  |
| money_delta+money_level | close | 1-3k bets | 161-152 | 51.4 | 3.6 | 3.1 |  |
| money_delta+money_moving | close | 1-3k bets | 381-535 | 41.6 | -1.1 | -9.6 |  |
| money_delta+pin_value | close | 1-3k bets | 114-98 | 53.8 | 6.8 | 9.5 |  |
| money_delta+sharp_gap | close | 1-3k bets | 380-531 | 41.7 | -0.9 | -9.3 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 193-206 | 48.4 | 3.0 | 0.7 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-49 | 39.5 | 1.3 | 2.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 81-60 | 57.4 | 10.1 | 11.0 |  |
| pin_move+pin_rlm | close | 1-3k bets | 223-239 | 48.3 | 5.3 | 9.6 |  |
| pin_rlm+pin_value | close | 1-3k bets | 65-63 | 50.8 | 5.0 | 8.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 236-298 | 44.2 | 3.1 | 4.3 |  |
| money_delta+pin_rlm | close | 1-3k bets | 123-169 | 42.1 | 1.1 | -5.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 231-290 | 44.3 | 3.2 | 4.9 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 38-52 | 42.2 | 2.5 | -0.3 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 339-440 | 43.5 | 0.9 | -3.3 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 172-235 | 42.3 | -0.5 | -10.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 129-116 | 52.7 | 4.8 | 2.0 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 331-428 | 43.6 | 1.0 | -2.9 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 196-204 | 49.0 | 5.1 | 7.9 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 61-50 | 55.0 | 6.7 | 5.2 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 339-440 | 43.5 | 0.9 | -3.3 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 29-67 | 30.2 | -7.0 | -23.6 |  |
| follow_move+pin_rlm | close | 1-3k bets | 185-219 | 45.8 | 3.6 | 2.9 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 213-338 | 38.7 | -1.9 | -7.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 199-249 | 44.4 | 1.6 | -0.1 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 101-153 | 39.8 | 0.7 | -0.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 185-219 | 45.8 | 3.6 | 2.9 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 176-293 | 37.5 | -1.9 | -6.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 122-198 | 38.1 | -2.9 | -15.9 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 54-61 | 47.0 | -0.5 | -1.1 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 96-72 | 57.1 | 1.2 | 0.5 |  |
| consensus_gap+money_moving | close | 3k+ bets | 104-121 | 46.2 | -3.4 | 4.2 |  |
| consensus_gap+pin_move | close | 3k+ bets | 71-60 | 54.2 | -0.1 | -0.4 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.3 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 82-77 | 51.6 | 3.2 | 4.7 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 8.5 | 11.0 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 104-121 | 46.2 | -2.6 | 5.9 |  |
| follow_move+money_moving | close | 3k+ bets | 280-352 | 44.3 | -4.3 | -13.5 |  |
| follow_move+pin_move | close | 3k+ bets | 285-295 | 49.1 | -1.0 | -4.1 |  |
| follow_move+pin_rlm | close | 3k+ bets | 84-100 | 45.7 | 3.3 | 0.9 |  |
| follow_move+pin_value | close | 3k+ bets | 84-93 | 47.5 | -2.4 | -10.5 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 126-174 | 42.0 | -0.4 | -8.6 |  |
| follow_move+sharp_gap | close | 3k+ bets | 278-352 | 44.1 | -3.9 | -12.6 |  |
| money_moving+pin_move | close | 3k+ bets | 192-252 | 43.2 | -5.2 | -13.5 |  |
| money_moving+pin_rlm | close | 3k+ bets | 91-133 | 40.6 | -0.4 | -8.9 |  |
| money_moving+pin_value | close | 3k+ bets | 107-142 | 43.0 | -5.5 | -13.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 120-168 | 41.7 | -0.8 | -9.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 569-679 | 45.6 | -2.0 | -7.3 |  |
| pin_move+pin_rlm | close | 3k+ bets | 90-115 | 43.9 | 0.8 | -2.6 |  |
| pin_move+pin_value | close | 3k+ bets | 105-127 | 45.3 | -4.4 | -14.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 84-97 | 46.4 | 2.6 | 0.8 |  |
| pin_move+sharp_gap | close | 3k+ bets | 189-256 | 42.5 | -5.6 | -14.0 |  |
| pin_rlm+pin_value | close | 3k+ bets | 24-30 | 44.4 | -2.9 | -15.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 84-100 | 45.7 | 3.3 | 0.9 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 95-140 | 40.4 | -0.7 | -9.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 23-24 | 48.9 | 0.3 | -7.0 |  |
| pin_value+sharp_gap | close | 3k+ bets | 109-143 | 43.3 | -5.3 | -13.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 126-174 | 42.0 | -0.4 | -8.6 |  |
| follow_move+money_delta | close | 3k+ bets | 99-144 | 40.7 | -2.8 | -12.2 |  |
| money_level+money_moving | close | 3k+ bets | 365-372 | 49.5 | -3.1 | -9.4 |  |
| money_level+sharp_gap | close | 3k+ bets | 356-366 | 49.3 | -2.9 | -8.9 |  |
| follow_move+money_level | close | 3k+ bets | 303-270 | 52.9 | -3.6 | -10.5 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-42 | 46.2 | -0.4 | -7.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 151-119 | 55.9 | -3.9 | -8.1 |  |
| money_level+pin_move | close | 3k+ bets | 181-190 | 48.8 | -5.4 | -12.6 |  |
| money_level+pin_value | close | 3k+ bets | 114-135 | 45.8 | -4.7 | -14.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 20-25 | 44.4 | 3.2 | -4.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 173-238 | 42.1 | 0.4 | -7.4 |  |
| money_delta+money_moving | close | 3k+ bets | 175-228 | 43.4 | 1.0 | -0.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 76-118 | 39.2 | -0.8 | -10.2 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 94-145 | 39.3 | -1.9 | -12.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 90-143 | 38.6 | -2.7 | -14.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 34-38 | 47.2 | 8.0 | 28.7 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 53-83 | 39.0 | -1.4 | -10.2 |  |
| money_delta+sharp_gap | close | 3k+ bets | 171-221 | 43.6 | 1.4 | 0.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 100-117 | 46.1 | 3.3 | 1.9 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 49-69 | 41.5 | 1.5 | -3.1 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 25-34 | 42.4 | -6.6 | -19.5 |  |
| money_delta+money_level | close | 3k+ bets | 61-70 | 46.6 | 0.7 | -6.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-26 | 49.0 | 4.5 | 1.3 |  |
| money_delta+pin_value | close | 3k+ bets | 48-53 | 47.5 | 0.4 | -6.5 |  |
| money_delta+pin_move | close | 3k+ bets | 81-103 | 44.0 | -1.2 | -5.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 57-74 | 43.5 | 2.5 | -0.0 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 68-88 | 43.6 | 1.7 | -2.1 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 229-190 | 54.7 | 1.0 | -7.6 |  |
| money_level+sharp_gap | close | <1k bets | 240-190 | 55.8 | 1.8 | -6.9 |  |
| money_moving+sharp_gap | close | <1k bets | 349-356 | 49.5 | 1.2 | -3.1 |  |
| consensus_gap+money_level | close | <1k bets | 76-64 | 54.3 | -5.9 | -19.2 |  |
| consensus_gap+money_moving | close | <1k bets | 47-72 | 39.5 | -8.7 | -19.7 |  |
| consensus_gap+pin_move | close | <1k bets | 17-22 | 43.6 | -10.0 | -14.7 |  |
| consensus_gap+pin_value | close | <1k bets | 32-37 | 46.4 | 0.1 | 7.3 |  |
| consensus_gap+sharp_gap | close | <1k bets | 46-73 | 38.7 | -9.0 | -20.6 |  |
| money_level+pin_move | close | <1k bets | 97-89 | 52.2 | -1.3 | -6.0 |  |
| money_level+pin_value | close | <1k bets | 65-62 | 51.2 | 1.1 | -3.9 |  |
| money_moving+pin_move | close | <1k bets | 96-95 | 50.3 | 2.6 | 9.3 |  |
| money_moving+pin_value | close | <1k bets | 64-48 | 57.1 | 9.3 | 20.5 |  |
| pin_move+pin_value | close | <1k bets | 69-54 | 56.1 | 6.7 | 9.6 |  |
| pin_move+sharp_gap | close | <1k bets | 96-95 | 50.3 | 2.4 | 7.6 |  |
| pin_value+sharp_gap | close | <1k bets | 63-47 | 57.3 | 9.3 | 20.9 |  |
| follow_move+money_delta | close | <1k bets | 53-62 | 46.1 | 2.3 | 3.7 |  |
| follow_move+money_moving | close | <1k bets | 175-152 | 53.5 | 4.4 | 4.2 |  |
| follow_move+pin_move | close | <1k bets | 127-120 | 51.4 | 1.4 | 4.6 |  |
| follow_move+sharp_gap | close | <1k bets | 177-153 | 53.6 | 4.2 | 2.4 |  |
| money_delta+money_moving | close | <1k bets | 77-113 | 40.5 | -0.9 | 1.3 |  |
| money_delta+pin_move | close | <1k bets | 26-39 | 40.0 | -4.5 | -2.6 |  |
| money_delta+sharp_gap | close | <1k bets | 77-113 | 40.5 | -0.9 | 1.3 |  |
| follow_move+rlm_quiet | close | <1k bets | 107-128 | 45.5 | 3.8 | 5.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 81-80 | 50.3 | 7.9 | 13.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 33-38 | 46.5 | 5.5 | 13.9 |  |
| money_delta+rlm_ratio | close | <1k bets | 41-46 | 47.1 | 4.7 | 10.7 |  |
| money_moving+rlm_quiet | close | <1k bets | 64-56 | 53.3 | 11.7 | 26.9 |  |
| money_moving+rlm_ratio | close | <1k bets | 81-78 | 50.9 | 8.3 | 15.2 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 53-49 | 52.0 | 11.8 | 26.2 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 62-58 | 51.7 | 10.0 | 21.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 81-80 | 50.3 | 7.9 | 13.8 |  |
| follow_move+money_level | close | <1k bets | 200-122 | 62.1 | 4.0 | -2.9 |  |
| consensus_gap+money_delta | close | <1k bets | 11-28 | 28.2 | -8.0 | -11.7 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.7 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 23-35 | 39.7 | -0.6 | 3.7 |  |
| money_moving+pin_rlm | close | <1k bets | 54-54 | 50.0 | 9.0 | 22.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 54-54 | 50.0 | 9.0 | 22.6 |  |
| money_delta+pin_value | close | <1k bets | 21-13 | 61.8 | 14.7 | 38.1 |  |
| consensus_gap+follow_move | close | <1k bets | 36-28 | 56.2 | -0.4 | -12.3 |  |
| follow_move+pin_rlm | close | <1k bets | 43-36 | 54.4 | 12.4 | 34.3 |  |
| follow_move+pin_value | close | <1k bets | 53-29 | 64.6 | 15.4 | 23.6 |  |
| pin_move+pin_rlm | close | <1k bets | 50-41 | 54.9 | 11.4 | 32.5 |  |
| pin_move+rlm_quiet | close | <1k bets | 44-37 | 54.3 | 10.5 | 34.7 |  |
| pin_move+rlm_ratio | close | <1k bets | 42-34 | 55.3 | 11.2 | 34.3 |  |
| pin_rlm+pin_value | close | <1k bets | 15-7 | 68.2 | 23.5 | 48.3 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 30-19 | 61.2 | 21.6 | 64.5 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 43-36 | 54.4 | 12.4 | 34.3 |  |
| pin_value+rlm_quiet | close | <1k bets | 17-10 | 63.0 | 13.9 | 23.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 13-4 | 76.5 | 28.0 | 50.1 |  |
| money_delta+money_level | close | <1k bets | 20-32 | 38.5 | -6.7 | -24.1 |  |
| money_level+pin_rlm | close | <1k bets | 15-15 | 50.0 | 4.8 | -2.6 |  |
| money_level+rlm_ratio | close | <1k bets | 23-24 | 48.9 | 3.0 | -4.6 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.5 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.5 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 103-82 | 55.7 | 1.9 | 0.2 |  |
| consensus_gap+money_moving | close | pin $1-2k | 116-126 | 47.9 | -1.5 | 2.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 102-87 | 54.0 | 1.2 | 6.9 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-25 | 45.7 | 4.3 | 20.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 142-144 | 49.7 | 2.2 | 0.6 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 114-123 | 48.1 | -0.5 | 4.1 |  |
| follow_move+money_moving | close | pin $1-2k | 433-473 | 47.8 | -0.8 | -4.0 |  |
| follow_move+pin_move | close | pin $1-2k | 496-503 | 49.6 | -0.2 | -2.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 146-162 | 47.4 | 3.0 | 7.9 |  |
| follow_move+pin_value | close | pin $1-2k | 181-170 | 51.6 | 1.8 | -2.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 206-226 | 47.7 | 3.3 | 5.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 436-474 | 47.9 | -0.6 | -3.8 |  |
| money_moving+pin_move | close | pin $1-2k | 381-410 | 48.2 | -0.6 | -0.4 |  |
| money_moving+pin_rlm | close | pin $1-2k | 169-196 | 46.3 | 2.7 | 8.7 |  |
| money_moving+pin_value | close | pin $1-2k | 207-231 | 47.3 | -1.2 | -6.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 202-216 | 48.3 | 3.6 | 6.5 |  |
| money_moving+sharp_gap | close | pin $1-2k | 765-864 | 47.0 | -1.2 | -4.9 |  |
| pin_move+pin_rlm | close | pin $1-2k | 168-177 | 48.7 | 3.9 | 12.7 |  |
| pin_move+pin_value | close | pin $1-2k | 223-223 | 50.0 | 0.1 | -4.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 157-158 | 49.8 | 4.1 | 11.0 |  |
| pin_move+sharp_gap | close | pin $1-2k | 384-415 | 48.1 | -0.4 | -0.7 |  |
| pin_rlm+pin_value | close | pin $1-2k | 43-52 | 45.3 | -2.2 | -9.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 146-162 | 47.4 | 3.0 | 7.9 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 174-205 | 45.9 | 2.6 | 7.5 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 43-43 | 50.0 | 0.8 | -4.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 209-229 | 47.7 | -0.7 | -5.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 206-226 | 47.7 | 3.3 | 5.1 |  |
| follow_move+money_level | close | pin $1-2k | 443-381 | 53.8 | -0.2 | -5.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 75-66 | 53.2 | 5.9 | 3.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 493-504 | 49.4 | -1.9 | -8.5 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 14-23 | 37.8 | -4.5 | -16.5 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 218-294 | 42.6 | -0.9 | -4.7 |  |
| money_level+money_moving | close | pin $1-2k | 498-508 | 49.5 | -2.1 | -8.7 |  |
| consensus_gap+money_level | close | pin $1-2k | 171-133 | 56.2 | -1.1 | -4.7 |  |
| money_level+pin_value | close | pin $1-2k | 247-226 | 52.2 | 2.1 | -2.3 |  |
| money_level+pin_move | close | pin $1-2k | 369-342 | 51.9 | -0.7 | -5.1 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 131-164 | 44.4 | 1.0 | 4.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 146-178 | 45.1 | 0.2 | 3.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 81-108 | 42.9 | 0.1 | 8.7 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 106-140 | 43.1 | 0.7 | 5.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 131-168 | 43.8 | 0.6 | 3.2 |  |
| money_level+pin_rlm | close | pin $1-2k | 54-49 | 52.4 | 6.3 | 2.7 |  |
| follow_move+money_delta | close | pin $1-2k | 160-178 | 47.3 | 2.0 | 0.0 |  |
| money_delta+money_moving | close | pin $1-2k | 223-272 | 45.1 | 0.9 | -0.5 |  |
| money_delta+pin_move | close | pin $1-2k | 148-151 | 49.5 | 3.1 | 5.8 |  |
| money_delta+pin_rlm | close | pin $1-2k | 98-118 | 45.4 | 2.4 | 4.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 110-127 | 46.4 | 2.4 | 2.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 222-268 | 45.3 | 1.2 | 0.1 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.0 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 93-87 | 51.7 | 4.1 | 0.3 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-36 | 47.8 | 6.6 | 27.1 |  |
| money_delta+pin_value | close | pin $1-2k | 91-81 | 52.9 | 4.8 | 5.7 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 72-106 | 40.4 | -2.0 | -5.9 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 38-63 | 37.6 | -11.3 | -27.7 |  |
| consensus_gap+follow_move | close | pin $2k+ | 92-63 | 59.4 | 1.6 | -2.3 |  |
| consensus_gap+money_delta | close | pin $2k+ | 22-51 | 30.1 | -5.2 | -31.7 |  |
| consensus_gap+money_level | close | pin $2k+ | 188-118 | 61.4 | -3.2 | -5.9 |  |
| consensus_gap+money_moving | close | pin $2k+ | 101-139 | 42.1 | -6.3 | -8.1 |  |
| consensus_gap+pin_move | close | pin $2k+ | 84-79 | 51.5 | -1.4 | -5.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 96-98 | 49.5 | 4.2 | 9.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.9 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 101-143 | 41.4 | -6.9 | -8.1 |  |
| follow_move+money_delta | close | pin $2k+ | 95-134 | 41.5 | 1.2 | -8.3 |  |
| follow_move+money_level | close | pin $2k+ | 369-244 | 60.2 | 0.6 | -3.0 |  |
| follow_move+money_moving | close | pin $2k+ | 302-341 | 47.0 | 0.6 | -5.9 |  |
| follow_move+pin_move | close | pin $2k+ | 407-392 | 50.9 | 1.9 | -0.4 |  |
| follow_move+pin_value | close | pin $2k+ | 86-76 | 53.1 | 4.6 | 6.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 116-181 | 39.1 | 2.7 | -7.2 |  |
| follow_move+sharp_gap | close | pin $2k+ | 296-343 | 46.3 | 0.1 | -6.5 |  |
| money_delta+money_level | close | pin $2k+ | 62-59 | 51.2 | 6.1 | 3.3 |  |
| money_delta+money_moving | close | pin $2k+ | 165-254 | 39.4 | 1.1 | -7.5 |  |
| money_delta+pin_move | close | pin $2k+ | 89-139 | 39.0 | -2.4 | -13.3 |  |
| money_delta+pin_value | close | pin $2k+ | 48-63 | 43.2 | -0.7 | -6.7 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 55-94 | 36.9 | 0.3 | -11.4 |  |
| money_delta+sharp_gap | close | pin $2k+ | 163-251 | 39.4 | 1.1 | -7.4 |  |
| money_level+money_moving | close | pin $2k+ | 444-411 | 51.9 | -1.1 | -5.5 |  |
| money_level+pin_move | close | pin $2k+ | 275-231 | 54.3 | -1.5 | -5.2 |  |
| money_level+pin_value | close | pin $2k+ | 135-137 | 49.6 | -0.7 | -8.0 |  |
| money_level+rlm_ratio | close | pin $2k+ | 39-39 | 50.0 | 5.0 | 0.5 |  |
| money_level+sharp_gap | close | pin $2k+ | 438-416 | 51.3 | -1.6 | -6.1 |  |
| money_moving+pin_move | close | pin $2k+ | 275-325 | 45.8 | -0.2 | -6.0 |  |
| money_moving+pin_value | close | pin $2k+ | 142-168 | 45.8 | -0.7 | -1.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 116-179 | 39.3 | 3.0 | -6.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 643-778 | 45.2 | -0.8 | -6.5 |  |
| pin_move+pin_value | close | pin $2k+ | 129-133 | 49.2 | 0.4 | -5.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 92-121 | 43.2 | 5.5 | 2.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 271-329 | 45.2 | -0.9 | -6.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-18 | 45.5 | 1.9 | -10.1 |  |
| pin_value+sharp_gap | close | pin $2k+ | 142-172 | 45.2 | -1.4 | -2.9 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 116-181 | 39.1 | 2.7 | -7.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -9.2 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-24 | 33.3 | -0.9 | -28.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 94-140 | 40.2 | 4.8 | -1.8 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 189-258 | 42.3 | 5.3 | 0.5 |  |
| money_moving+pin_rlm | close | pin $2k+ | 119-216 | 35.5 | 0.9 | -10.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 91-147 | 38.2 | 4.2 | -5.5 |  |
| pin_move+pin_rlm | close | pin $2k+ | 104-150 | 40.9 | 4.3 | -1.0 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 133-169 | 44.0 | 5.8 | 3.5 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 59-107 | 35.5 | 3.7 | -4.4 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 94-140 | 40.2 | 4.8 | -1.8 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 119-219 | 35.2 | 0.5 | -10.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 69-126 | 35.4 | 3.5 | -7.1 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 90-148 | 37.8 | 3.6 | -6.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 57-122 | 31.8 | -2.6 | -18.1 |  |
| money_level+pin_rlm | close | pin $2k+ | 38-28 | 57.6 | 13.8 | 15.3 |  |
| pin_rlm+pin_value | close | pin $2k+ | 22-33 | 40.0 | -0.2 | -4.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 55-89 | 38.2 | 1.9 | -9.8 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 18-24 | 42.9 | -0.9 | 7.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 70-72 | 49.3 | -0.5 | -5.3 |  |
| money_level+money_moving | close | pin limit <$1k | 166-170 | 49.4 | -0.6 | -5.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 166-161 | 50.8 | 0.7 | -3.4 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 302-286 | 51.4 | 1.6 | 1.0 |  |
| consensus_gap+money_level | close | pin limit <$1k | 53-52 | 50.5 | 0.1 | -6.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 38-30 | 55.9 | 6.5 | 12.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 74-63 | 54.0 | 4.4 | 5.1 |  |
| follow_move+money_moving | close | pin limit <$1k | 178-174 | 50.6 | 0.8 | -1.0 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 188-175 | 51.8 | 1.9 | 1.0 |  |
| money_level+pin_move | close | pin limit <$1k | 131-129 | 50.4 | 0.2 | -4.2 |  |
| money_level+pin_value | close | pin limit <$1k | 139-111 | 55.6 | 5.5 | 5.0 |  |
| pin_move+pin_value | close | pin limit <$1k | 122-87 | 58.4 | 8.4 | 12.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 40-23 | 63.5 | 13.6 | 18.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 48-44 | 52.2 | 3.0 | 3.7 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 50-46 | 52.1 | 2.8 | 3.4 |  |
| follow_move+money_level | close | pin limit <$1k | 148-145 | 50.5 | 0.1 | -4.5 |  |
| follow_move+pin_move | close | pin limit <$1k | 165-164 | 50.2 | 0.3 | -1.9 |  |
| follow_move+pin_value | close | pin limit <$1k | 107-70 | 60.5 | 10.4 | 14.7 |  |
| money_moving+pin_move | close | pin limit <$1k | 155-145 | 51.7 | 1.9 | 2.6 |  |
| money_moving+pin_value | close | pin limit <$1k | 120-84 | 58.8 | 9.0 | 13.9 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 156-144 | 52.0 | 2.2 | 3.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 123-91 | 57.5 | 7.6 | 11.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 116-107 | 52.0 | 2.4 | 3.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 79-65 | 54.9 | 5.4 | 10.4 |  |
| money_delta+money_moving | close | pin limit <$1k | 109-98 | 52.7 | 2.9 | 3.2 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 19-12 | 61.3 | 12.7 | 30.8 |  |
| money_delta+money_level | close | pin limit <$1k | 35-38 | 47.9 | -2.3 | -8.1 |  |
| money_delta+pin_value | close | pin limit <$1k | 44-20 | 68.8 | 19.1 | 37.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 107-96 | 52.7 | 3.0 | 3.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 63-58 | 52.1 | 2.5 | 3.5 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.2 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 48-38 | 55.8 | 6.4 | 12.4 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 88-65 | 57.5 | 8.2 | 20.9 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 91-68 | 57.2 | 7.7 | 17.1 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 39-15 | 72.2 | 22.7 | 46.0 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 92-68 | 57.5 | 8.2 | 20.4 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 40-18 | 69.0 | 19.0 | 31.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 36-32 | 52.9 | 3.6 | 1.9 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 64-56 | 53.3 | 3.9 | 8.5 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 72-53 | 57.6 | 8.1 | 16.4 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 111-88 | 55.8 | 6.2 | 10.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 58-51 | 53.2 | 3.5 | 2.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 72-62 | 53.7 | 4.3 | 8.7 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 104-83 | 55.6 | 6.1 | 10.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 73-56 | 56.6 | 7.0 | 14.3 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 40-26 | 60.6 | 11.7 | 27.4 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 72-53 | 57.6 | 8.1 | 16.4 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 68-51 | 57.1 | 7.8 | 15.8 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 111-88 | 55.8 | 6.2 | 10.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 29-24 | 54.7 | 4.4 | 4.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 36-32 | 52.9 | 3.0 | 2.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 39-17 | 69.6 | 19.7 | 33.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-7 | 63.2 | 14.4 | 20.7 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| rlm_quiet | early | <1k bets | 72-91 | 44.2 | 7.4 | 16.7 | 0.38 |
| rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.6 | -22.3 | -0.01 |
| rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.7 | -20.0 | -0.43 |
| rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.0 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 27-35 | 43.5 | -6.4 | -15.6 | 0.17 |
| pin_move | early | first seen late | 5-6 | 45.5 | -9.7 | -19.6 | 0.16 |
| pin_move | early | pin $1-2k | 9-20 | 31.0 | -21.7 | -40.5 | 0.31 |
| pin_move | early | pin limit <$1k | 18-22 | 45.0 | -3.5 | -12.3 | 0.34 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 14-15 | 48.3 | 8.9 | 10.6 | 0.6 |
| money_delta | early | first seen late | 5-3 | 62.5 | 21.0 | 72.7 | 0.42 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 5-1 | 83.3 | 32.8 | 60.0 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 15-3 | 83.3 | 36.0 | 56.5 | 0.37 |
| follow_move | early | <1k bets | 1162-1035 | 52.9 | 2.5 | -1.6 | 0.08 |
| follow_move | early | first seen late | 159-134 | 54.3 | 2.1 | -6.8 | 0.2 |
| follow_move | early | pin $1-2k | 42-37 | 53.2 | 4.1 | -1.4 | -0.52 |
| follow_move | early | pin limit <$1k | 62-44 | 58.5 | 9.1 | 12.5 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| rlm_ratio | early | <1k bets | 47-39 | 54.7 | 17.3 | 52.4 | 0.41 |
| rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| money_level | early | 1-3k bets | 12-5 | 70.6 | 15.5 | 25.9 | 0.46 |
| money_level | early | <1k bets | 275-185 | 59.8 | 1.0 | -6.0 | -0.25 |
| money_level | early | first seen late | 90-50 | 64.3 | 7.0 | 5.9 | 0.36 |
| money_level | early | pin $1-2k | 20-11 | 64.5 | 0.3 | -1.4 | 0.05 |
| money_level | early | pin limit <$1k | 30-20 | 60.0 | 10.6 | 13.2 | 0.05 |
| sharp_gap | early | 1-3k bets | 8-9 | 47.1 | 2.6 | -8.2 | 0.29 |
| sharp_gap | early | <1k bets | 228-198 | 53.5 | 4.4 | 3.6 | 0.1 |
| sharp_gap | early | first seen late | 70-61 | 53.4 | 6.0 | 15.1 | 0.38 |
| sharp_gap | early | pin $1-2k | 14-16 | 46.7 | -10.1 | -30.9 | -0.21 |
| sharp_gap | early | pin limit <$1k | 23-23 | 50.0 | 3.6 | -1.8 | 0.29 |
| money_moving | early | 1-3k bets | 7-6 | 53.8 | 1.8 | -3.9 | 0.56 |
| money_moving | early | <1k bets | 159-146 | 52.1 | 2.2 | 3.5 | 0.27 |
| money_moving | early | first seen late | 61-31 | 66.3 | 16.2 | 23.8 | -0.18 |
| money_moving | early | pin $1-2k | 7-11 | 38.9 | -13.6 | -38.4 | 0.89 |
| money_moving | early | pin limit <$1k | 27-12 | 69.2 | 17.9 | 30.0 | 0.16 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.0 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 58-62 | 48.3 | -1.5 | -8.6 | 0.1 |
| pin_value | early | first seen late | 35-39 | 47.3 | -0.9 | -10.8 | 0.17 |
| pin_value | early | pin $1-2k | 15-28 | 34.9 | -14.6 | -34.5 | 0.1 |
| pin_value | early | pin limit <$1k | 46-37 | 55.4 | 5.4 | 5.1 | 0.07 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.1 | -61.8 | -1.4 |
| book_lag | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 5-5 | 50.0 | -6.5 | -20.5 | 0.22 |
| consensus_gap | early | <1k bets | 566-585 | 49.2 | -2.2 | -10.1 | 0.45 |
| consensus_gap | early | first seen late | 75-98 | 43.4 | -5.5 | -13.5 | 0.26 |
| consensus_gap | early | pin $1-2k | 23-27 | 46.0 | -4.6 | -12.8 | 0.33 |
| consensus_gap | early | pin limit <$1k | 22-25 | 46.8 | -4.1 | -13.8 | 0.2 |
| follow_move+money_level | early | 1-3k bets | 10-1 | 90.9 | 39.2 | 66.5 | 0.73 |
| follow_move+money_moving | early | 1-3k bets | 6-1 | 85.7 | 38.9 | 61.0 | 0.71 |
| follow_move+sharp_gap | early | 1-3k bets | 8-3 | 72.7 | 29.3 | 41.9 | 0.58 |
| money_level+money_moving | early | 1-3k bets | 6-3 | 66.7 | 11.5 | 15.7 | 0.53 |
| money_level+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 17.1 | 29.1 | 0.72 |
| money_moving+sharp_gap | early | 1-3k bets | 4-3 | 57.1 | 10.0 | 13.9 | 1.14 |
| consensus_gap+money_level | early | 1-3k bets | 5-1 | 83.3 | 22.2 | 32.5 | 0.37 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-2 | 60.0 | 19.3 | 19.8 | 0.32 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 4.0 | 0.25 |
| money_moving+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.5 | 38.0 | -0.57 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.1 | -0.3 | 0.65 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 23.4 | 21.0 | 0.08 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.5 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.6 | 61.8 | 1.33 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -62.1 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.3 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.7 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.0 | -100.0 | 1.0 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.2 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.2 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.6 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 48.0 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.9 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.2 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.1 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 72.2 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| consensus_gap+follow_move | early | <1k bets | 89-73 | 54.9 | 0.9 | 1.3 | 0.9 |
| consensus_gap+money_level | early | <1k bets | 66-47 | 58.4 | -6.3 | -13.7 | -0.14 |
| consensus_gap+money_moving | early | <1k bets | 25-27 | 48.1 | -5.3 | -6.0 | 0.92 |
| consensus_gap+sharp_gap | early | <1k bets | 46-53 | 46.5 | -6.8 | -19.9 | 0.27 |
| money_level+money_moving | early | <1k bets | 90-64 | 58.4 | 1.9 | -2.2 | 0.12 |
| money_level+sharp_gap | early | <1k bets | 154-99 | 60.9 | 4.6 | -1.6 | -0.13 |
| money_moving+sharp_gap | early | <1k bets | 95-86 | 52.5 | 5.0 | 14.2 | 0.32 |
| follow_move+money_level | early | <1k bets | 132-59 | 69.1 | 9.4 | 5.3 | 0.02 |
| follow_move+money_delta | early | <1k bets | 8-8 | 50.0 | 10.9 | 29.2 | 0.96 |
| follow_move+money_moving | early | <1k bets | 79-61 | 56.4 | 6.8 | 22.0 | 0.59 |
| follow_move+sharp_gap | early | <1k bets | 116-74 | 61.1 | 12.4 | 23.7 | 0.33 |
| money_delta+money_level | early | <1k bets | 3-5 | 37.5 | -4.1 | -19.3 | 1.69 |
| money_delta+money_moving | early | <1k bets | 13-15 | 46.4 | 7.4 | 7.7 | 0.62 |
| money_delta+sharp_gap | early | <1k bets | 10-12 | 45.5 | 8.6 | 10.8 | 0.79 |
| follow_move+pin_value | early | <1k bets | 17-11 | 60.7 | 10.8 | 14.7 | -0.4 |
| follow_move+rlm_quiet | early | <1k bets | 72-91 | 44.2 | 7.4 | 16.7 | 0.38 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.4 | 46.5 | 0.5 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-35 | 52.1 | 15.2 | 47.7 | 0.11 |
| follow_move+rlm_ratio | early | <1k bets | 47-39 | 54.7 | 17.3 | 52.4 | 0.41 |
| rlm_quiet+rlm_ratio | early | <1k bets | 32-25 | 56.1 | 20.6 | 68.7 | -0.01 |
| rlm_ratio+sharp_gap | early | <1k bets | 47-39 | 54.7 | 17.3 | 52.4 | 0.41 |
| pin_move+pin_value | early | <1k bets | 9-16 | 36.0 | -14.8 | -31.1 | 0.33 |
| follow_move+pin_move | early | <1k bets | 14-16 | 46.7 | -2.5 | -7.4 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 22-24 | 47.8 | -0.8 | -10.5 | 0.24 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-4 | 60.0 | 23.3 | 108.7 | 0.81 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-2 | 75.0 | 36.1 | 152.5 | 0.75 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_value+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -9.3 | -36.4 | -2.27 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.1 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 4-8 | 33.3 | -16.3 | -36.4 | 0.16 |
| consensus_gap+pin_move | early | <1k bets | 6-6 | 50.0 | -1.7 | -8.1 | 0.31 |
| money_level+pin_value | early | <1k bets | 8-7 | 53.3 | 2.2 | 1.6 | 0.51 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.6 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 12-14 | 46.2 | 6.3 | 11.9 | 1.45 |
| money_level+pin_move | early | <1k bets | 5-6 | 45.5 | -2.4 | -19.1 | -0.52 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.3 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.8 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.5 | -35.8 | -1.27 |
| pin_move+sharp_gap | early | <1k bets | 2-7 | 22.2 | -20.4 | -65.6 | -0.02 |
| money_moving+rlm_ratio | early | <1k bets | 23-17 | 57.5 | 20.8 | 95.6 | 0.92 |
| money_delta+rlm_quiet | early | <1k bets | 4-5 | 44.4 | 11.5 | 36.2 | 0.18 |
| money_delta+rlm_ratio | early | <1k bets | 5-5 | 50.0 | 15.6 | 49.0 | 1.56 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_value | early | <1k bets | 6-3 | 66.7 | 14.1 | 27.7 | 0.86 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.0 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| consensus_gap+money_level | early | first seen late | 19-14 | 57.6 | -2.6 | -12.2 | 0.83 |
| consensus_gap+money_moving | early | first seen late | 13-10 | 56.5 | 13.7 | 18.0 | 0.04 |
| consensus_gap+pin_value | early | first seen late | 17-23 | 42.5 | -4.1 | -20.7 | 0.44 |
| follow_move+rlm_quiet | early | first seen late | 10-22 | 31.2 | -9.6 | -22.3 | -0.01 |
| follow_move+rlm_ratio | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| follow_move+sharp_gap | early | first seen late | 33-24 | 57.9 | 7.7 | 4.8 | 0.34 |
| money_level+money_moving | early | first seen late | 45-17 | 72.6 | 17.4 | 24.4 | -0.14 |
| money_level+pin_value | early | first seen late | 10-9 | 52.6 | 3.0 | -1.1 | 0.42 |
| money_moving+pin_value | early | first seen late | 9-6 | 60.0 | 10.4 | 12.1 | 0.33 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-8 | 20.0 | -14.7 | -11.0 | 0.01 |
| rlm_quiet+sharp_gap | early | first seen late | 3-9 | 25.0 | -12.2 | -9.9 | 0.26 |
| rlm_ratio+sharp_gap | early | first seen late | 9-13 | 40.9 | 0.7 | 2.1 | 0.25 |
| money_level+sharp_gap | early | first seen late | 53-31 | 63.1 | 10.1 | 13.9 | 0.56 |
| money_moving+sharp_gap | early | first seen late | 37-21 | 63.8 | 16.9 | 29.1 | 0.07 |
| money_delta+money_level | early | first seen late | 3-1 | 75.0 | 30.5 | 152.7 | 0.53 |
| money_delta+money_moving | early | first seen late | 5-3 | 62.5 | 21.0 | 72.7 | 0.42 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 4-3 | 57.1 | 16.6 | 71.1 | 0.49 |
| pin_value+sharp_gap | early | first seen late | 12-8 | 60.0 | 10.1 | 13.3 | 0.05 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 19-20 | 48.7 | -5.3 | -18.1 | 0.85 |
| consensus_gap+rlm_quiet | early | first seen late | 2-4 | 33.3 | -12.6 | -38.0 | 1.37 |
| follow_move+pin_value | early | first seen late | 15-17 | 46.9 | -1.9 | -12.3 | -0.03 |
| pin_value+rlm_quiet | early | first seen late | 1-5 | 16.7 | -29.7 | -69.5 | 0.17 |
| consensus_gap+sharp_gap | early | first seen late | 14-21 | 40.0 | -2.6 | 16.2 | 0.96 |
| follow_move+money_level | early | first seen late | 47-26 | 64.4 | 5.9 | -3.4 | 0.31 |
| money_level+rlm_ratio | early | first seen late | 7-5 | 58.3 | 13.6 | 13.1 | 0.46 |
| pin_value+rlm_ratio | early | first seen late | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| follow_move+money_moving | early | first seen late | 26-11 | 70.3 | 16.4 | 9.2 | -0.15 |
| consensus_gap+money_delta | early | first seen late | 3-1 | 75.0 | 31.0 | 40.3 | -0.68 |
| follow_move+money_delta | early | first seen late | 3-0 | 100.0 | 51.3 | 90.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 52.0 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-3 | 25.0 | -13.4 | -54.2 | 1.52 |
| money_moving+rlm_ratio | early | first seen late | 4-6 | 40.0 | 1.1 | -21.9 | 1.06 |
| consensus_gap+rlm_ratio | early | first seen late | 1-2 | 33.3 | -9.3 | -37.7 | 0.77 |
| consensus_gap+pin_move | early | first seen late | 2-3 | 40.0 | -17.7 | -25.4 | 0.7 |
| follow_move+pin_move | early | first seen late | 5-5 | 50.0 | -5.7 | -11.6 | 0.28 |
| pin_move+pin_value | early | first seen late | 2-4 | 33.3 | -15.4 | -37.4 | 0.17 |
| money_level+pin_move | early | first seen late | 3-2 | 60.0 | 1.9 | 1.0 | -0.02 |
| pin_move+sharp_gap | early | first seen late | 3-2 | 60.0 | 6.3 | 1.0 | -0.14 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.1 | -5.8 | 0.95 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.0 | 92.3 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.0 | 100.0 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 10-5 | 66.7 | -0.9 | -5.4 | -0.47 |
| follow_move+sharp_gap | early | pin $1-2k | 6-6 | 50.0 | -11.1 | -35.5 | -0.93 |
| money_level+sharp_gap | early | pin $1-2k | 14-10 | 58.3 | -4.6 | -13.7 | -0.11 |
| consensus_gap+follow_move | early | pin $1-2k | 4-6 | 40.0 | -12.0 | -17.4 | -0.14 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 6-9 | 40.0 | -7.5 | -27.0 | -0.22 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-2 | 50.0 | 11.1 | 12.1 | -0.9 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-4 | 55.6 | -1.8 | -8.3 | -0.84 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| follow_move+pin_value | early | pin $1-2k | 3-3 | 50.0 | 0.7 | -8.1 | -1.05 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-7 | 36.4 | 2.7 | -20.0 | -0.43 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| money_level+money_moving | early | pin $1-2k | 6-6 | 50.0 | -11.1 | -23.3 | 0.99 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -61.8 | -0.22 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -45.0 | -100.0 | -1.9 |
| consensus_gap+money_level | early | pin $1-2k | 6-2 | 75.0 | 8.4 | 26.9 | 0.27 |
| consensus_gap+money_moving | early | pin $1-2k | 2-3 | 40.0 | -14.4 | -28.1 | 1.04 |
| follow_move+money_moving | early | pin $1-2k | 2-3 | 40.0 | -23.3 | -55.9 | 0.7 |
| money_moving+sharp_gap | early | pin $1-2k | 4-8 | 33.3 | -22.4 | -45.1 | 0.72 |
| consensus_gap+pin_move | early | pin $1-2k | 3-4 | 42.9 | -9.7 | -24.4 | 0.24 |
| money_level+pin_value | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -36.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.9 | -73.8 | 0.43 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.7 | -100.0 | 1.23 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.2 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -62.1 | -100.0 | 0.75 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.4 | -39.4 | -0.41 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -11.1 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 1.5 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -24.1 | -37.4 | 0.9 |
| consensus_gap+money_level | early | pin limit <$1k | 7-5 | 58.3 | 4.9 | 1.9 | -0.21 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 15.6 | 23.1 | 0.05 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -12.3 | -33.8 | -0.03 |
| money_level+money_moving | early | pin limit <$1k | 16-7 | 69.6 | 18.6 | 29.9 | -0.03 |
| money_level+sharp_gap | early | pin limit <$1k | 17-12 | 58.6 | 12.0 | 13.6 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 19.1 | 30.1 | 0.08 |
| follow_move+pin_value | early | pin limit <$1k | 15-8 | 65.2 | 15.1 | 24.2 | -0.26 |
| follow_move+money_moving | early | pin limit <$1k | 17-6 | 73.9 | 24.7 | 41.6 | 0.36 |
| follow_move+rlm_quiet | early | pin limit <$1k | 8-6 | 57.1 | 10.1 | 14.6 | 0.42 |
| follow_move+sharp_gap | early | pin limit <$1k | 16-9 | 64.0 | 19.5 | 27.4 | 0.4 |
| money_moving+rlm_quiet | early | pin limit <$1k | 5-3 | 62.5 | 12.1 | 19.3 | 0.62 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-4 | 50.0 | 5.4 | 5.1 | 0.49 |
| follow_move+rlm_ratio | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-2 | 60.0 | 18.9 | 30.0 | 0.38 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 10-3 | 76.9 | 37.2 | 56.8 | 0.38 |
| pin_move+pin_value | early | pin limit <$1k | 8-12 | 40.0 | -11.2 | -23.1 | 0.41 |
| follow_move+pin_move | early | pin limit <$1k | 11-9 | 55.0 | 7.1 | 5.5 | 0.57 |
| consensus_gap+pin_value | early | pin limit <$1k | 17-15 | 53.1 | 3.9 | 0.3 | 0.45 |
| consensus_gap+follow_move | early | pin limit <$1k | 5-2 | 71.4 | 21.4 | 29.4 | 0.64 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 18-6 | 75.0 | 27.9 | 43.4 | 0.07 |
| money_level+pin_value | early | pin limit <$1k | 10-6 | 62.5 | 12.6 | 18.9 | 0.25 |
| money_level+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 48.6 | 73.6 | 0.38 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -5.1 | -15.6 | 0.33 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 3-6 | 33.3 | -11.8 | -35.7 | -0.06 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-6 | 14.3 | -26.3 | -72.5 | 0.59 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+money_moving | early | pin limit <$1k | 4-1 | 80.0 | 29.3 | 53.8 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 27.3 | 0.0 |
| money_moving+pin_value | early | pin limit <$1k | 7-1 | 87.5 | 37.6 | 67.1 | 0.5 |
| money_moving+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 38.9 | 62.8 | -0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.5 | 14.6 | 0.4 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.1 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.1 | 98.5 | -0.6 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.3 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 48.0 | 90.9 | 0.0 |
| rlm_quiet | close | 1-3k bets | 119-173 | 40.8 | -1.0 | -8.1 |  |
| rlm_quiet | close | 3k+ bets | 46-62 | 42.6 | -0.1 | -5.9 |  |
| rlm_quiet | close | <1k bets | 24-30 | 44.4 | 2.2 | -5.9 |  |
| rlm_quiet | close | pin $1-2k | 47-85 | 35.6 | -7.7 | -19.0 |  |
| rlm_quiet | close | pin $2k+ | 55-65 | 45.8 | 8.1 | -1.0 |  |
| rlm_quiet | close | pin limit <$1k | 37-37 | 50.0 | 0.0 | -4.2 |  |
| pin_move | close | 1-3k bets | 312-316 | 49.7 | -0.1 | -3.1 |  |
| pin_move | close | 3k+ bets | 122-129 | 48.6 | -1.1 | -6.1 |  |
| pin_move | close | <1k bets | 67-72 | 48.2 | -2.4 | -7.3 |  |
| pin_move | close | pin $1-2k | 235-238 | 49.7 | -0.7 | -2.6 |  |
| pin_move | close | pin $2k+ | 177-194 | 47.7 | -1.5 | -8.9 |  |
| pin_move | close | pin limit <$1k | 89-85 | 51.1 | 1.3 | 0.3 |  |
| money_delta | close | 1-3k bets | 202-260 | 43.7 | -0.9 | -7.4 |  |
| money_delta | close | 3k+ bets | 81-110 | 42.4 | -0.6 | -1.6 |  |
| money_delta | close | <1k bets | 39-62 | 38.6 | -3.8 | -21.8 |  |
| money_delta | close | pin $1-2k | 116-118 | 49.6 | 3.7 | 3.5 |  |
| money_delta | close | pin $2k+ | 83-117 | 41.5 | 0.4 | -11.6 |  |
| money_delta | close | pin limit <$1k | 50-54 | 48.1 | -1.8 | -3.7 |  |
| pin_rlm | close | 1-3k bets | 88-97 | 47.6 | 5.3 | 16.0 |  |
| pin_rlm | close | 3k+ bets | 32-48 | 40.0 | -2.2 | -12.5 |  |
| pin_rlm | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| pin_rlm | close | pin $1-2k | 61-68 | 47.3 | 3.2 | 9.2 |  |
| pin_rlm | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| pin_rlm | close | pin limit <$1k | 41-29 | 58.6 | 9.2 | 24.9 |  |
| follow_move | close | 1-3k bets | 555-485 | 53.4 | 1.7 | -4.4 |  |
| follow_move | close | 3k+ bets | 193-180 | 51.7 | -0.2 | -4.6 |  |
| follow_move | close | <1k bets | 124-111 | 52.8 | -0.6 | -11.3 |  |
| follow_move | close | pin $1-2k | 262-289 | 47.5 | -3.7 | -11.5 |  |
| follow_move | close | pin $2k+ | 224-186 | 54.6 | 2.5 | -3.6 |  |
| follow_move | close | pin limit <$1k | 108-105 | 50.7 | 0.6 | -3.3 |  |
| rlm_ratio | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| rlm_ratio | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| rlm_ratio | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| rlm_ratio | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_level | close | 1-3k bets | 705-503 | 58.4 | 2.7 | -2.1 |  |
| money_level | close | 3k+ bets | 247-196 | 55.8 | 0.6 | -3.1 |  |
| money_level | close | <1k bets | 149-124 | 54.6 | -1.4 | -12.6 |  |
| money_level | close | pin $1-2k | 325-283 | 53.5 | -0.5 | -4.9 |  |
| money_level | close | pin $2k+ | 285-222 | 56.2 | -1.2 | -7.4 |  |
| money_level | close | pin limit <$1k | 127-122 | 51.0 | 0.9 | -3.0 |  |
| sharp_gap | close | 1-3k bets | 532-630 | 45.8 | -1.6 | -8.3 |  |
| sharp_gap | close | 3k+ bets | 214-220 | 49.3 | 1.9 | 4.2 |  |
| sharp_gap | close | <1k bets | 117-143 | 45.0 | -3.2 | -16.0 |  |
| sharp_gap | close | pin $1-2k | 281-309 | 47.6 | -1.2 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 227-263 | 46.3 | 0.1 | -3.5 |  |
| sharp_gap | close | pin limit <$1k | 119-122 | 49.4 | -0.4 | -1.6 |  |
| money_moving | close | 1-3k bets | 535-629 | 46.0 | -1.9 | -8.8 |  |
| money_moving | close | 3k+ bets | 213-222 | 49.0 | 1.3 | 2.7 |  |
| money_moving | close | <1k bets | 115-143 | 44.6 | -3.2 | -15.0 |  |
| money_moving | close | pin $1-2k | 277-314 | 46.9 | -2.2 | -6.4 |  |
| money_moving | close | pin $2k+ | 228-261 | 46.6 | 0.3 | -3.4 |  |
| money_moving | close | pin limit <$1k | 113-129 | 46.7 | -3.0 | -6.8 |  |
| pin_value | close | 1-3k bets | 222-235 | 48.6 | 0.8 | -0.3 |  |
| pin_value | close | 3k+ bets | 84-86 | 49.4 | 0.9 | -3.4 |  |
| pin_value | close | <1k bets | 56-45 | 55.4 | 8.2 | 11.1 |  |
| pin_value | close | pin $1-2k | 167-188 | 47.0 | -1.2 | -4.9 |  |
| pin_value | close | pin $2k+ | 101-114 | 47.0 | 1.0 | -1.6 |  |
| pin_value | close | pin limit <$1k | 94-64 | 59.5 | 9.9 | 15.6 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 212-280 | 43.1 | -4.7 | -12.9 |  |
| consensus_gap | close | 3k+ bets | 82-97 | 45.8 | -1.8 | 4.4 |  |
| consensus_gap | close | <1k bets | 40-78 | 33.9 | -9.6 | -30.7 |  |
| consensus_gap | close | pin $1-2k | 111-121 | 47.8 | -1.1 | -0.9 |  |
| consensus_gap | close | pin $2k+ | 84-109 | 43.5 | -5.4 | -8.2 |  |
| consensus_gap | close | pin limit <$1k | 51-43 | 54.3 | 4.1 | 5.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 89-80 | 52.7 | 0.8 | -0.8 |  |
| consensus_gap+money_level | close | 1-3k bets | 142-97 | 59.4 | 0.6 | 1.7 |  |
| consensus_gap+money_moving | close | 1-3k bets | 99-153 | 39.3 | -5.5 | -10.5 |  |
| consensus_gap+pin_move | close | 1-3k bets | 55-56 | 49.5 | -1.2 | 1.3 |  |
| consensus_gap+pin_value | close | 1-3k bets | 88-101 | 46.6 | 0.8 | -1.1 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 97-156 | 38.3 | -5.7 | -11.6 |  |
| follow_move+money_level | close | 1-3k bets | 374-254 | 59.6 | 3.2 | -2.8 |  |
| follow_move+money_moving | close | 1-3k bets | 307-321 | 48.9 | -0.6 | -6.5 |  |
| follow_move+pin_move | close | 1-3k bets | 226-226 | 50.0 | -0.1 | -4.8 |  |
| follow_move+pin_value | close | 1-3k bets | 75-77 | 49.3 | 0.7 | -6.5 |  |
| follow_move+sharp_gap | close | 1-3k bets | 308-319 | 49.1 | -0.1 | -5.1 |  |
| money_level+money_moving | close | 1-3k bets | 383-337 | 53.2 | 0.7 | -3.4 |  |
| money_level+pin_move | close | 1-3k bets | 194-177 | 52.3 | -0.4 | -4.6 |  |
| money_level+pin_value | close | 1-3k bets | 112-101 | 52.6 | 3.0 | -1.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 373-331 | 53.0 | 0.8 | -2.9 |  |
| money_moving+pin_move | close | 1-3k bets | 195-213 | 47.8 | -1.1 | -3.5 |  |
| money_moving+pin_value | close | 1-3k bets | 102-122 | 45.5 | -1.9 | -5.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 508-601 | 45.8 | -1.7 | -7.9 |  |
| pin_move+pin_value | close | 1-3k bets | 101-101 | 50.0 | 1.0 | -1.6 |  |
| pin_move+sharp_gap | close | 1-3k bets | 202-212 | 48.8 | 0.0 | -1.2 |  |
| pin_value+sharp_gap | close | 1-3k bets | 104-125 | 45.4 | -1.8 | -5.9 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 119-173 | 40.8 | -1.0 | -8.1 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 64-106 | 37.6 | -4.2 | -10.3 |  |
| consensus_gap+money_delta | close | 1-3k bets | 26-68 | 27.7 | -9.4 | -25.3 |  |
| follow_move+money_delta | close | 1-3k bets | 96-112 | 46.2 | -0.9 | -8.3 |  |
| money_delta+money_level | close | 1-3k bets | 75-75 | 50.0 | 2.1 | 3.4 |  |
| money_delta+money_moving | close | 1-3k bets | 142-210 | 40.3 | -2.7 | -11.3 |  |
| money_delta+pin_value | close | 1-3k bets | 45-46 | 49.5 | 1.9 | -1.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 141-208 | 40.4 | -2.7 | -11.1 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 71-84 | 45.8 | -1.6 | -1.9 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 17-29 | 37.0 | -0.2 | 11.4 |  |
| money_level+pin_rlm | close | 1-3k bets | 39-30 | 56.5 | 8.4 | 8.8 |  |
| pin_move+pin_rlm | close | 1-3k bets | 80-80 | 50.0 | 5.6 | 11.9 |  |
| pin_rlm+pin_value | close | 1-3k bets | 29-24 | 54.7 | 8.5 | 30.7 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 88-97 | 47.6 | 5.3 | 16.0 |  |
| money_delta+pin_rlm | close | 1-3k bets | 49-57 | 46.2 | 3.1 | 11.0 |  |
| money_moving+pin_rlm | close | 1-3k bets | 83-94 | 46.9 | 4.6 | 15.6 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 19-30 | 38.8 | -1.6 | 4.1 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 66-78 | 45.8 | -0.2 | -7.5 |  |
| money_level+rlm_ratio | close | 1-3k bets | 59-57 | 50.9 | 1.2 | -1.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 122-151 | 44.7 | -0.2 | -3.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 68-68 | 50.0 | 4.1 | 3.7 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 25-22 | 53.2 | 5.2 | 2.3 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 128-156 | 45.1 | 0.3 | -2.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 12-30 | 28.6 | -7.0 | -7.2 |  |
| follow_move+pin_rlm | close | 1-3k bets | 63-72 | 46.7 | 2.2 | -2.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 57-106 | 35.0 | -6.8 | -15.3 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 54-70 | 43.5 | -0.4 | -6.2 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 25-42 | 37.3 | -2.4 | -13.0 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 63-72 | 46.7 | 2.2 | -2.6 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 52-88 | 37.1 | -3.0 | -7.8 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 31-55 | 36.0 | -7.6 | -23.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 14-21 | 40.0 | -5.5 | -22.1 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 49.5 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 31-27 | 53.4 | 3.7 | 4.8 |  |
| consensus_gap+money_moving | close | 3k+ bets | 34-52 | 39.5 | -4.5 | 15.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 23-19 | 54.8 | 4.5 | 10.3 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 3-6 | 33.3 | -6.3 | 6.1 |  |
| consensus_gap+pin_value | close | 3k+ bets | 36-33 | 52.2 | 5.7 | 6.8 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 4-6 | 40.0 | -0.6 | 14.9 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 35-52 | 40.2 | -3.7 | 18.4 |  |
| follow_move+money_moving | close | 3k+ bets | 104-108 | 49.1 | -0.1 | -2.6 |  |
| follow_move+pin_move | close | 3k+ bets | 93-93 | 50.0 | -0.1 | -2.9 |  |
| follow_move+pin_rlm | close | 3k+ bets | 30-33 | 47.6 | 3.2 | 5.1 |  |
| follow_move+pin_value | close | 3k+ bets | 34-33 | 50.7 | 0.8 | -4.7 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 106-107 | 49.8 | 1.1 | -0.5 |  |
| money_moving+pin_move | close | 3k+ bets | 72-85 | 45.9 | -2.2 | -8.8 |  |
| money_moving+pin_rlm | close | 3k+ bets | 31-47 | 39.7 | -2.2 | -12.8 |  |
| money_moving+pin_value | close | 3k+ bets | 41-49 | 45.6 | -1.9 | -6.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 47-44 | 51.6 | 7.1 | 13.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 206-212 | 49.3 | 1.8 | 4.1 |  |
| pin_move+pin_rlm | close | 3k+ bets | 31-42 | 42.5 | -1.2 | -6.9 |  |
| pin_move+pin_value | close | 3k+ bets | 34-40 | 45.9 | -3.6 | -13.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 33-34 | 49.3 | 3.7 | 7.0 |  |
| pin_move+sharp_gap | close | 3k+ bets | 72-85 | 45.9 | -1.9 | -8.1 |  |
| pin_rlm+pin_value | close | 3k+ bets | 6-15 | 28.6 | -17.5 | -45.5 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 30-33 | 47.6 | 3.2 | 5.1 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 32-48 | 40.0 | -2.2 | -12.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 9-10 | 47.4 | -2.9 | -10.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 41-48 | 46.1 | -1.5 | -5.7 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 49-46 | 51.6 | 7.0 | 12.7 |  |
| follow_move+money_delta | close | 3k+ bets | 39-48 | 44.8 | -0.2 | -4.5 |  |
| money_level+money_moving | close | 3k+ bets | 143-121 | 54.2 | 2.0 | 0.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 142-118 | 54.6 | 2.7 | 1.9 |  |
| follow_move+money_level | close | 3k+ bets | 120-91 | 56.9 | 0.5 | -3.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 23-12 | 65.7 | 18.8 | 35.2 |  |
| consensus_gap+money_level | close | 3k+ bets | 45-46 | 49.5 | -7.1 | -14.1 |  |
| money_level+pin_move | close | 3k+ bets | 67-62 | 51.9 | -1.5 | -4.5 |  |
| money_level+pin_value | close | 3k+ bets | 48-43 | 52.7 | 2.5 | -2.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -0.8 | -5.4 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 46-62 | 42.6 | -0.1 | -5.9 |  |
| money_delta+money_moving | close | 3k+ bets | 62-84 | 42.5 | 0.4 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 20-26 | 43.5 | 1.9 | 4.7 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 25-34 | 42.4 | 0.0 | -2.0 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 23-33 | 41.1 | -1.3 | -3.6 |  |
| consensus_gap+money_delta | close | 3k+ bets | 12-23 | 34.3 | -3.9 | 18.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 11-25 | 30.6 | -11.9 | -26.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 60-81 | 42.6 | 0.6 | 4.3 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 26-32 | 44.8 | 0.6 | -2.8 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 11-19 | 36.7 | -5.9 | -12.9 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 7-12 | 36.8 | -13.2 | -29.6 |  |
| money_delta+money_level | close | 3k+ bets | 31-22 | 58.5 | 12.7 | 18.5 |  |
| money_level+pin_rlm | close | 3k+ bets | 15-9 | 62.5 | 17.9 | 34.6 |  |
| money_delta+pin_value | close | 3k+ bets | 18-19 | 48.6 | 2.8 | -8.3 |  |
| money_delta+pin_move | close | 3k+ bets | 35-43 | 44.9 | -0.4 | -8.2 |  |
| money_delta+pin_rlm | close | 3k+ bets | 21-28 | 42.9 | 1.0 | -8.5 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 29-25 | 53.7 | 9.5 | 18.4 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 48.3 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 78-82 | 48.8 | -4.0 | -16.8 |  |
| money_level+sharp_gap | close | <1k bets | 81-82 | 49.7 | -3.4 | -16.2 |  |
| money_moving+sharp_gap | close | <1k bets | 113-141 | 44.5 | -3.5 | -16.1 |  |
| consensus_gap+money_level | close | <1k bets | 19-27 | 41.3 | -14.5 | -36.5 |  |
| consensus_gap+money_moving | close | <1k bets | 17-40 | 29.8 | -11.7 | -34.9 |  |
| consensus_gap+pin_move | close | <1k bets | 6-13 | 31.6 | -18.3 | -26.5 |  |
| consensus_gap+pin_value | close | <1k bets | 14-14 | 50.0 | 8.0 | 15.4 |  |
| consensus_gap+sharp_gap | close | <1k bets | 17-41 | 29.3 | -12.0 | -36.0 |  |
| money_level+pin_move | close | <1k bets | 34-38 | 47.2 | -7.0 | -17.1 |  |
| money_level+pin_value | close | <1k bets | 18-18 | 50.0 | -0.3 | -6.8 |  |
| money_moving+pin_move | close | <1k bets | 36-44 | 45.0 | -3.0 | -7.8 |  |
| money_moving+pin_value | close | <1k bets | 17-16 | 51.5 | 6.1 | 14.9 |  |
| pin_move+pin_value | close | <1k bets | 25-20 | 55.6 | 7.3 | 12.9 |  |
| pin_move+sharp_gap | close | <1k bets | 36-45 | 44.4 | -4.2 | -12.9 |  |
| pin_value+sharp_gap | close | <1k bets | 17-15 | 53.1 | 7.1 | 18.5 |  |
| follow_move+money_delta | close | <1k bets | 18-21 | 46.2 | 3.4 | -5.7 |  |
| follow_move+money_moving | close | <1k bets | 57-65 | 46.7 | -3.4 | -14.0 |  |
| follow_move+pin_move | close | <1k bets | 42-45 | 48.3 | -3.1 | -10.4 |  |
| follow_move+sharp_gap | close | <1k bets | 59-65 | 47.6 | -3.3 | -16.2 |  |
| money_delta+money_moving | close | <1k bets | 27-46 | 37.0 | -3.4 | -23.1 |  |
| money_delta+pin_move | close | <1k bets | 13-18 | 41.9 | -2.2 | -18.2 |  |
| money_delta+sharp_gap | close | <1k bets | 27-46 | 37.0 | -3.4 | -23.1 |  |
| follow_move+rlm_quiet | close | <1k bets | 24-30 | 44.4 | 2.2 | -5.9 |  |
| follow_move+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| money_delta+rlm_quiet | close | <1k bets | 8-10 | 44.4 | 4.9 | -4.3 |  |
| money_delta+rlm_ratio | close | <1k bets | 16-16 | 50.0 | 8.0 | 3.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 15-13 | 53.6 | 11.9 | 18.4 |  |
| money_moving+rlm_ratio | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 10-10 | 50.0 | 10.3 | 5.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 14-14 | 50.0 | 7.5 | 2.7 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 26-26 | 50.0 | 6.8 | 0.8 |  |
| follow_move+money_level | close | <1k bets | 77-60 | 56.2 | -2.3 | -15.4 |  |
| consensus_gap+money_delta | close | <1k bets | 4-21 | 16.0 | -16.1 | -61.6 |  |
| consensus_gap+pin_rlm | close | <1k bets | 3-7 | 30.0 | -1.2 | 12.2 |  |
| money_delta+pin_rlm | close | <1k bets | 12-15 | 44.4 | 5.7 | -3.9 |  |
| money_moving+pin_rlm | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| pin_rlm+sharp_gap | close | <1k bets | 21-22 | 48.8 | 8.0 | 8.4 |  |
| money_delta+pin_value | close | <1k bets | 7-8 | 46.7 | 0.3 | -12.0 |  |
| consensus_gap+follow_move | close | <1k bets | 9-20 | 31.0 | -19.2 | -51.4 |  |
| follow_move+pin_rlm | close | <1k bets | 16-12 | 57.1 | 13.7 | 13.1 |  |
| follow_move+pin_value | close | <1k bets | 18-12 | 60.0 | 11.1 | 13.8 |  |
| pin_move+pin_rlm | close | <1k bets | 19-17 | 52.8 | 9.1 | 11.8 |  |
| pin_move+rlm_quiet | close | <1k bets | 10-11 | 47.6 | 2.1 | 4.4 |  |
| pin_move+rlm_ratio | close | <1k bets | 16-14 | 53.3 | 8.0 | 4.2 |  |
| pin_rlm+pin_value | close | <1k bets | 5-3 | 62.5 | 21.3 | 60.8 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 7-5 | 58.3 | 15.9 | 15.8 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 16-12 | 57.1 | 13.7 | 13.1 |  |
| pin_value+rlm_quiet | close | <1k bets | 3-4 | 42.9 | -6.7 | -17.6 |  |
| pin_value+rlm_ratio | close | <1k bets | 4-1 | 80.0 | 30.4 | 51.7 |  |
| money_delta+money_level | close | <1k bets | 12-18 | 40.0 | -3.8 | -21.6 |  |
| money_level+pin_rlm | close | <1k bets | 9-7 | 56.2 | 13.3 | 11.6 |  |
| money_level+rlm_ratio | close | <1k bets | 13-13 | 50.0 | 4.5 | -1.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-7 | 22.2 | -11.9 | -57.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 0-5 | 0.0 | -35.7 | -100.0 |  |
| consensus_gap+follow_move | close | pin $1-2k | 42-46 | 47.7 | -4.5 | -8.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 55-65 | 45.8 | -2.5 | -2.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 44-44 | 50.0 | -2.5 | 5.3 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 13-18 | 41.9 | 1.1 | 25.8 |  |
| consensus_gap+pin_value | close | pin $1-2k | 67-71 | 48.6 | 2.6 | -2.9 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 14-14 | 50.0 | 4.5 | 9.0 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 53-63 | 45.7 | -1.4 | -1.7 |  |
| follow_move+money_moving | close | pin $1-2k | 155-190 | 44.9 | -5.1 | -12.1 |  |
| follow_move+pin_move | close | pin $1-2k | 166-177 | 48.4 | -2.3 | -7.1 |  |
| follow_move+pin_rlm | close | pin $1-2k | 49-52 | 48.5 | 2.2 | 2.4 |  |
| follow_move+pin_value | close | pin $1-2k | 57-68 | 45.6 | -3.9 | -14.0 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| follow_move+sharp_gap | close | pin $1-2k | 158-187 | 45.8 | -4.1 | -10.8 |  |
| money_moving+pin_move | close | pin $1-2k | 146-167 | 46.6 | -2.7 | -5.2 |  |
| money_moving+pin_rlm | close | pin $1-2k | 58-66 | 46.8 | 2.4 | 8.5 |  |
| money_moving+pin_value | close | pin $1-2k | 67-98 | 40.6 | -7.4 | -20.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 68-72 | 48.6 | 1.5 | 1.6 |  |
| money_moving+sharp_gap | close | pin $1-2k | 269-301 | 47.2 | -1.7 | -5.6 |  |
| pin_move+pin_rlm | close | pin $1-2k | 58-62 | 48.3 | 2.9 | 9.1 |  |
| pin_move+pin_value | close | pin $1-2k | 72-91 | 44.2 | -5.4 | -14.7 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 57-56 | 50.4 | 3.2 | 4.5 |  |
| pin_move+sharp_gap | close | pin $1-2k | 149-166 | 47.3 | -1.9 | -4.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 15-25 | 37.5 | -10.9 | -21.7 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 49-52 | 48.5 | 2.2 | 2.4 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 61-68 | 47.3 | 3.2 | 9.2 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 18-21 | 46.2 | -3.8 | -12.9 |  |
| pin_value+sharp_gap | close | pin $1-2k | 67-95 | 41.4 | -6.5 | -19.0 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 70-75 | 48.3 | 1.6 | 1.1 |  |
| follow_move+money_level | close | pin $1-2k | 181-171 | 51.4 | -3.1 | -10.1 |  |
| money_level+rlm_ratio | close | pin $1-2k | 40-34 | 54.1 | 5.3 | 5.4 |  |
| money_level+sharp_gap | close | pin $1-2k | 200-194 | 50.8 | -1.1 | -5.8 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 3-11 | 21.4 | -20.4 | -31.6 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 47-85 | 35.6 | -7.7 | -19.0 |  |
| money_level+money_moving | close | pin $1-2k | 199-198 | 50.1 | -1.9 | -7.0 |  |
| consensus_gap+money_level | close | pin $1-2k | 65-57 | 53.3 | -3.4 | -5.6 |  |
| money_level+pin_value | close | pin $1-2k | 76-78 | 49.4 | -0.6 | -7.7 |  |
| money_level+pin_move | close | pin $1-2k | 143-137 | 51.1 | -1.8 | -6.8 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 23-41 | 35.9 | -8.4 | -10.8 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 34-49 | 41.0 | -4.6 | -6.8 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 15-27 | 35.7 | -8.9 | -12.8 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 20-33 | 37.7 | -5.9 | -6.9 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 24-42 | 36.4 | -7.8 | -12.8 |  |
| money_level+pin_rlm | close | pin $1-2k | 29-24 | 54.7 | 8.0 | 7.6 |  |
| follow_move+money_delta | close | pin $1-2k | 55-59 | 48.2 | 1.8 | -0.5 |  |
| money_delta+money_moving | close | pin $1-2k | 80-95 | 45.7 | 1.2 | -1.1 |  |
| money_delta+pin_move | close | pin $1-2k | 59-65 | 47.6 | 0.1 | 0.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 37-43 | 46.2 | 2.5 | 7.2 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 42-42 | 50.0 | 3.8 | 5.3 |  |
| money_delta+sharp_gap | close | pin $1-2k | 80-93 | 46.2 | 1.6 | 0.0 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 48.3 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 42-38 | 52.5 | 4.5 | 2.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 17-26 | 39.5 | -1.3 | -7.7 |  |
| money_delta+pin_value | close | pin $1-2k | 39-43 | 47.6 | -1.0 | -10.0 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 12-26 | 31.6 | -11.2 | -22.0 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 8-23 | 25.8 | -23.6 | -50.4 |  |
| consensus_gap+follow_move | close | pin $2k+ | 27-28 | 49.1 | -2.0 | -17.0 |  |
| consensus_gap+money_delta | close | pin $2k+ | 7-28 | 20.0 | -12.0 | -60.6 |  |
| consensus_gap+money_level | close | pin $2k+ | 55-48 | 53.4 | -9.2 | -16.7 |  |
| consensus_gap+money_moving | close | pin $2k+ | 31-63 | 33.0 | -9.6 | -10.6 |  |
| consensus_gap+pin_move | close | pin $2k+ | 24-34 | 41.4 | -7.1 | -21.3 |  |
| consensus_gap+pin_value | close | pin $2k+ | 34-46 | 42.5 | 0.9 | 6.1 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 0-13 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 33-66 | 33.3 | -9.8 | -9.9 |  |
| follow_move+money_delta | close | pin $2k+ | 31-40 | 43.7 | 1.1 | -9.3 |  |
| follow_move+money_level | close | pin $2k+ | 140-89 | 61.1 | 1.6 | -2.4 |  |
| follow_move+money_moving | close | pin $2k+ | 110-107 | 50.7 | 2.7 | -3.0 |  |
| follow_move+pin_move | close | pin $2k+ | 134-127 | 51.3 | 1.5 | -2.9 |  |
| follow_move+pin_value | close | pin $2k+ | 33-31 | 51.6 | 4.2 | -2.4 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| follow_move+sharp_gap | close | pin $2k+ | 111-108 | 50.7 | 2.8 | -2.7 |  |
| money_delta+money_level | close | pin $2k+ | 25-22 | 53.2 | 9.2 | 7.5 |  |
| money_delta+money_moving | close | pin $2k+ | 57-85 | 40.1 | 1.5 | -10.8 |  |
| money_delta+pin_move | close | pin $2k+ | 31-50 | 38.3 | -4.1 | -21.1 |  |
| money_delta+pin_value | close | pin $2k+ | 18-22 | 45.0 | 2.3 | -14.0 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 19-25 | 43.2 | 3.8 | -6.2 |  |
| money_delta+sharp_gap | close | pin $2k+ | 55-84 | 39.6 | 0.9 | -11.9 |  |
| money_level+money_moving | close | pin $2k+ | 152-137 | 52.6 | -0.2 | -4.7 |  |
| money_level+pin_move | close | pin $2k+ | 101-92 | 52.3 | -2.6 | -7.5 |  |
| money_level+pin_value | close | pin $2k+ | 55-51 | 51.9 | 1.9 | -4.1 |  |
| money_level+rlm_ratio | close | pin $2k+ | 14-13 | 51.9 | 5.3 | 8.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 152-138 | 52.4 | -0.4 | -4.7 |  |
| money_moving+pin_move | close | pin $2k+ | 97-113 | 46.2 | -0.6 | -7.4 |  |
| money_moving+pin_value | close | pin $2k+ | 56-64 | 46.7 | 1.6 | 6.4 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 40-53 | 43.0 | 4.4 | -4.5 |  |
| money_moving+sharp_gap | close | pin $2k+ | 222-257 | 46.3 | 0.2 | -3.4 |  |
| pin_move+pin_value | close | pin $2k+ | 46-45 | 50.5 | 2.8 | -0.7 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 28-38 | 42.4 | 2.7 | -2.4 |  |
| pin_move+sharp_gap | close | pin $2k+ | 97-114 | 46.0 | -0.8 | -7.4 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 4-7 | 36.4 | -5.5 | -26.4 |  |
| pin_value+sharp_gap | close | pin $2k+ | 56-65 | 46.3 | 1.3 | 5.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 40-54 | 42.6 | 4.1 | -5.5 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 4-22 | 15.4 | -13.0 | -33.5 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 4-13 | 23.5 | -4.3 | -49.8 |  |
| follow_move+pin_rlm | close | pin $2k+ | 28-43 | 39.4 | 2.0 | -9.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 55-65 | 45.8 | 8.1 | -1.0 |  |
| money_moving+pin_rlm | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 28-38 | 42.4 | 6.7 | -4.2 |  |
| pin_move+pin_rlm | close | pin $2k+ | 32-48 | 40.0 | 2.6 | -5.7 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 36-43 | 45.6 | 5.8 | -0.2 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 14-29 | 32.6 | 0.3 | -18.9 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 28-43 | 39.4 | 2.0 | -9.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 39-70 | 35.8 | 0.8 | -5.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 22-34 | 39.3 | 6.3 | -7.7 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 28-39 | 41.8 | 6.2 | -5.7 |  |
| money_delta+pin_rlm | close | pin $2k+ | 21-40 | 34.4 | -0.8 | -14.3 |  |
| money_level+pin_rlm | close | pin $2k+ | 15-10 | 60.0 | 18.3 | 27.1 |  |
| pin_rlm+pin_value | close | pin $2k+ | 6-13 | 31.6 | -4.1 | 13.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 16-22 | 42.1 | 2.9 | -12.4 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 4-7 | 36.4 | -0.6 | -26.4 |  |
| follow_move+money_delta | close | pin limit <$1k | 31-37 | 45.6 | -4.4 | -12.5 |  |
| money_level+money_moving | close | pin limit <$1k | 70-77 | 47.6 | -2.2 | -8.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 70-71 | 49.6 | -0.2 | -4.8 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 106-113 | 48.4 | -1.3 | -3.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 29-25 | 53.7 | 3.2 | -0.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 16-10 | 61.5 | 12.8 | 32.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 37-31 | 54.4 | 5.2 | 8.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 67-74 | 47.5 | -2.2 | -8.7 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 72-73 | 49.7 | -0.1 | -4.7 |  |
| money_level+pin_move | close | pin limit <$1k | 51-48 | 51.5 | 1.5 | -1.7 |  |
| money_level+pin_value | close | pin limit <$1k | 47-33 | 58.8 | 9.1 | 11.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 42-25 | 62.7 | 13.2 | 25.6 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 19-10 | 65.5 | 15.3 | 20.3 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 23-17 | 57.5 | 8.4 | 19.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 25-18 | 58.1 | 8.9 | 19.9 |  |
| follow_move+money_level | close | pin limit <$1k | 55-54 | 50.5 | 0.2 | -4.0 |  |
| follow_move+pin_move | close | pin limit <$1k | 61-60 | 50.4 | 0.5 | -3.6 |  |
| follow_move+pin_value | close | pin limit <$1k | 37-23 | 61.7 | 12.0 | 16.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 60-62 | 49.2 | -0.6 | -2.3 |  |
| money_moving+pin_value | close | pin limit <$1k | 37-25 | 59.7 | 10.3 | 20.3 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 64-62 | 50.8 | 1.0 | 0.6 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 39-28 | 58.2 | 8.7 | 17.1 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 37-37 | 50.0 | 0.0 | -4.2 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 26-26 | 50.0 | 0.1 | -4.2 |  |
| money_delta+money_moving | close | pin limit <$1k | 43-45 | 48.9 | -0.9 | -1.4 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 7-6 | 53.8 | 5.8 | 35.2 |  |
| money_delta+money_level | close | pin limit <$1k | 25-19 | 56.8 | 6.6 | 8.8 |  |
| money_delta+pin_value | close | pin limit <$1k | 13-8 | 61.9 | 13.0 | 38.5 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 42-43 | 49.4 | -0.4 | -0.3 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 29-30 | 49.2 | -0.5 | 1.6 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-2 | 75.0 | 28.1 | 96.7 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 24-17 | 58.5 | 9.3 | 23.0 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 38-27 | 58.5 | 9.2 | 25.7 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 40-29 | 58.0 | 8.3 | 17.5 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 19-4 | 82.6 | 33.5 | 76.8 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 41-29 | 58.6 | 9.2 | 24.9 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 4-1 | 80.0 | 29.9 | 51.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 12-7 | 63.2 | 13.0 | 20.9 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 9-17 | 34.6 | -15.0 | -33.8 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 20-21 | 48.8 | -1.0 | -6.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 25-21 | 54.3 | 4.5 | 4.4 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 20-26 | 43.5 | -6.4 | -16.6 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 40-32 | 55.6 | 5.9 | 7.4 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 14-10 | 58.3 | 8.9 | 11.9 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 32-22 | 59.3 | 9.3 | 14.0 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 21-18 | 53.8 | 4.1 | 3.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 44-34 | 56.4 | 6.7 | 8.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 19-12 | 61.3 | 10.9 | 17.6 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 21-14 | 60.0 | 10.3 | 16.8 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 16-5 | 76.2 | 26.0 | 46.1 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 5-3 | 62.5 | 12.6 | 18.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 49.5 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet | early | <1k bets | 22-20 | 52.4 | 17.9 | 31.8 | 0.42 |
| rlm_quiet | early | first seen late | 8-17 | 32.0 | -6.7 | -15.8 | -0.32 |
| rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| rlm_quiet | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 115.3 | 1.93 |
| pin_move | early | <1k bets | 3-5 | 37.5 | -4.2 | -27.7 | 0.4 |
| pin_move | early | first seen late | 2-4 | 33.3 | -23.5 | -48.1 | -0.02 |
| pin_move | early | pin $1-2k | 0-3 | 0.0 | -34.9 | -100.0 | 0.23 |
| pin_move | early | pin limit <$1k | 3-2 | 60.0 | 14.3 | 15.7 | 0.5 |
| money_delta | early | <1k bets | 7-6 | 53.8 | 12.6 | 21.7 | -0.52 |
| money_delta | early | first seen late | 3-2 | 60.0 | 14.9 | 12.2 | 1.0 |
| money_delta | early | pin limit <$1k | 2-0 | 100.0 | 49.5 | 90.9 | -0.5 |
| pin_rlm | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| follow_move | early | 1-3k bets | 3-0 | 100.0 | 57.1 | 98.9 | 1.17 |
| follow_move | early | <1k bets | 299-256 | 53.9 | 2.0 | -5.8 | 0.19 |
| follow_move | early | first seen late | 121-102 | 54.3 | 1.3 | -6.9 | 0.13 |
| follow_move | early | pin $1-2k | 12-8 | 60.0 | 2.2 | -6.2 | -0.2 |
| follow_move | early | pin limit <$1k | 20-10 | 66.7 | 17.4 | 27.4 | 0.24 |
| rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_ratio | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| rlm_ratio | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_ratio | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| money_level | early | 1-3k bets | 1-1 | 50.0 | -12.0 | -3.7 | 1.8 |
| money_level | early | <1k bets | 97-69 | 58.4 | -1.0 | -9.7 | -0.46 |
| money_level | early | first seen late | 75-42 | 64.1 | 5.7 | 2.7 | 0.4 |
| money_level | early | pin $1-2k | 9-2 | 81.8 | 10.6 | 14.5 | 0.57 |
| money_level | early | pin limit <$1k | 4-5 | 44.4 | -5.4 | -14.5 | -0.46 |
| sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| sharp_gap | early | <1k bets | 85-75 | 53.1 | 5.0 | -1.7 | 0.16 |
| sharp_gap | early | first seen late | 60-48 | 55.6 | 6.6 | 18.1 | 0.42 |
| sharp_gap | early | pin $1-2k | 6-4 | 60.0 | 3.1 | -17.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 21.9 | 36.1 | 0.14 |
| money_moving | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| money_moving | early | <1k bets | 56-57 | 49.6 | -2.3 | -12.9 | 0.2 |
| money_moving | early | first seen late | 46-26 | 63.9 | 13.0 | 16.3 | -0.21 |
| money_moving | early | pin $1-2k | 3-3 | 50.0 | -7.8 | -38.2 | 1.13 |
| money_moving | early | pin limit <$1k | 4-2 | 66.7 | 12.7 | 28.0 | 0.07 |
| pin_value | early | <1k bets | 21-18 | 53.8 | 4.6 | 1.8 | -0.06 |
| pin_value | early | first seen late | 30-31 | 49.2 | 1.3 | -7.2 | 0.19 |
| pin_value | early | pin $1-2k | 6-8 | 42.9 | -5.1 | -19.2 | -0.38 |
| pin_value | early | pin limit <$1k | 15-10 | 60.0 | 10.0 | 13.6 | 0.12 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -26.4 | -52.3 | -1.0 |
| book_lag | early | first seen late | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| book_lag | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| consensus_gap | early | 1-3k bets | 0-3 | 0.0 | -57.1 | -100.0 | -1.13 |
| consensus_gap | early | <1k bets | 139-180 | 43.6 | -4.1 | -15.6 | 0.35 |
| consensus_gap | early | first seen late | 51-72 | 41.5 | -4.9 | -10.3 | 0.35 |
| consensus_gap | early | pin $1-2k | 4-11 | 26.7 | -15.3 | -37.8 | 0.38 |
| consensus_gap | early | pin limit <$1k | 5-12 | 29.4 | -21.7 | -44.5 | 0.14 |
| follow_move+money_level | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| follow_move+money_moving | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| follow_move+sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| money_level+money_moving | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| money_level+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 92.6 | 4.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-0 | 100.0 | 61.5 | 100.3 | 2.25 |
| consensus_gap+money_level | early | 1-3k bets | 0-1 | 0.0 | -73.5 | -100.0 | -0.4 |
| follow_move+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| follow_move+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| money_moving+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 1-0 | 100.0 | 73.5 | 108.0 | 0.5 |
| consensus_gap+follow_move | early | <1k bets | 18-25 | 41.9 | -7.9 | -21.4 | 0.81 |
| consensus_gap+money_level | early | <1k bets | 18-14 | 56.2 | -10.5 | -10.4 | -0.22 |
| consensus_gap+money_moving | early | <1k bets | 6-14 | 30.0 | -22.1 | -52.4 | 0.38 |
| consensus_gap+sharp_gap | early | <1k bets | 14-27 | 34.1 | -12.9 | -42.1 | 0.69 |
| money_level+money_moving | early | <1k bets | 31-27 | 53.4 | -6.1 | -15.9 | -0.13 |
| money_level+sharp_gap | early | <1k bets | 53-36 | 59.6 | 3.1 | -4.4 | -0.24 |
| money_moving+sharp_gap | early | <1k bets | 31-33 | 48.4 | -0.8 | -11.8 | 0.24 |
| follow_move+money_level | early | <1k bets | 54-25 | 68.4 | 7.5 | 1.0 | -0.14 |
| follow_move+money_delta | early | <1k bets | 3-4 | 42.9 | 2.8 | 17.8 | 0.34 |
| follow_move+money_moving | early | <1k bets | 32-22 | 59.3 | 6.3 | 5.7 | 0.67 |
| follow_move+sharp_gap | early | <1k bets | 47-22 | 68.1 | 18.9 | 23.4 | 0.43 |
| money_delta+money_level | early | <1k bets | 2-2 | 50.0 | 5.7 | 13.7 | 1.7 |
| money_delta+money_moving | early | <1k bets | 6-6 | 50.0 | 9.6 | 15.9 | -0.56 |
| money_delta+sharp_gap | early | <1k bets | 5-4 | 55.6 | 15.8 | 33.4 | -0.74 |
| follow_move+pin_value | early | <1k bets | 7-3 | 70.0 | 20.4 | 30.7 | -0.33 |
| follow_move+rlm_quiet | early | <1k bets | 22-20 | 52.4 | 17.9 | 31.8 | 0.42 |
| money_moving+rlm_quiet | early | <1k bets | 9-9 | 50.0 | 14.3 | 22.0 | 0.38 |
| rlm_quiet+sharp_gap | early | <1k bets | 15-8 | 65.2 | 29.4 | 43.8 | -0.04 |
| follow_move+rlm_ratio | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| rlm_quiet+rlm_ratio | early | <1k bets | 14-5 | 73.7 | 37.2 | 64.1 | 0.16 |
| rlm_ratio+sharp_gap | early | <1k bets | 22-10 | 68.8 | 31.1 | 49.3 | 0.69 |
| pin_move+pin_value | early | <1k bets | 0-2 | 0.0 | -50.6 | -100.0 | 0.0 |
| follow_move+pin_move | early | <1k bets | 3-0 | 100.0 | 57.5 | 92.9 | 0.83 |
| consensus_gap+pin_value | early | <1k bets | 6-10 | 37.5 | -10.7 | -30.4 | 0.29 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 15.5 | 3.0 | 0.68 |
| consensus_gap+rlm_ratio | early | <1k bets | 4-2 | 66.7 | 28.2 | 34.8 | 0.53 |
| follow_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_value+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 11.5 | -4.5 | -1.9 |
| pin_value+sharp_gap | early | <1k bets | 3-2 | 60.0 | 14.9 | 14.5 | -0.96 |
| consensus_gap+pin_move | early | <1k bets | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_level+pin_value | early | <1k bets | 3-1 | 75.0 | 25.3 | 43.2 | 0.0 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| money_level+rlm_ratio | early | <1k bets | 6-5 | 54.5 | 17.2 | 15.7 | 1.84 |
| money_level+pin_move | early | <1k bets | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_moving+rlm_ratio | early | <1k bets | 8-5 | 61.5 | 20.5 | 44.4 | 0.21 |
| money_delta+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -1.2 | 23.3 | -2.8 |
| money_delta+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 32.2 | 111.3 | 0.87 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | first seen late | 15-13 | 53.6 | -6.8 | -18.9 | 1.01 |
| consensus_gap+money_moving | early | first seen late | 11-9 | 55.0 | 13.6 | 20.3 | 0.12 |
| consensus_gap+pin_value | early | first seen late | 14-18 | 43.8 | -2.1 | -18.3 | 0.43 |
| follow_move+rlm_quiet | early | first seen late | 8-17 | 32.0 | -6.7 | -15.8 | -0.32 |
| follow_move+rlm_ratio | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| follow_move+sharp_gap | early | first seen late | 28-17 | 62.2 | 10.3 | 13.6 | 0.18 |
| money_level+money_moving | early | first seen late | 34-14 | 70.8 | 14.2 | 15.4 | -0.19 |
| money_level+pin_value | early | first seen late | 8-8 | 50.0 | 0.1 | -5.7 | 0.5 |
| money_moving+pin_value | early | first seen late | 8-6 | 57.1 | 7.3 | 6.9 | 0.36 |
| rlm_quiet+rlm_ratio | early | first seen late | 2-6 | 25.0 | -10.5 | 11.2 | -0.85 |
| rlm_quiet+sharp_gap | early | first seen late | 3-6 | 33.3 | -3.9 | 20.1 | -0.42 |
| rlm_ratio+sharp_gap | early | first seen late | 7-8 | 46.7 | 5.5 | 24.0 | -0.33 |
| money_level+sharp_gap | early | first seen late | 45-25 | 64.3 | 9.4 | 10.1 | 0.62 |
| money_moving+sharp_gap | early | first seen late | 29-16 | 64.4 | 15.5 | 23.3 | 0.09 |
| money_delta+money_level | early | first seen late | 1-1 | 50.0 | -0.6 | -4.5 | 0.5 |
| money_delta+money_moving | early | first seen late | 3-2 | 60.0 | 14.9 | 12.2 | 1.0 |
| money_delta+pin_value | early | first seen late | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | first seen late | 2-2 | 50.0 | 5.7 | -5.5 | 1.25 |
| pin_value+sharp_gap | early | first seen late | 10-6 | 62.5 | 12.4 | 18.3 | 0.06 |
| book_lag+pin_move | early | first seen late | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | first seen late | 13-15 | 46.4 | -6.3 | -20.6 | 0.75 |
| consensus_gap+rlm_quiet | early | first seen late | 1-4 | 20.0 | -20.5 | -63.3 | 1.26 |
| follow_move+pin_value | early | first seen late | 13-15 | 46.4 | -2.3 | -13.1 | -0.04 |
| pin_value+rlm_quiet | early | first seen late | 1-4 | 20.0 | -25.3 | -63.3 | 0.2 |
| consensus_gap+sharp_gap | early | first seen late | 12-19 | 38.7 | -4.2 | 19.2 | 1.05 |
| follow_move+money_level | early | first seen late | 38-21 | 64.4 | 4.8 | -3.6 | 0.19 |
| money_level+rlm_ratio | early | first seen late | 5-2 | 71.4 | 23.8 | 38.6 | 0.26 |
| pin_value+rlm_ratio | early | first seen late | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| follow_move+money_moving | early | first seen late | 20-8 | 71.4 | 16.8 | 13.3 | -0.53 |
| consensus_gap+money_delta | early | first seen late | 3-0 | 100.0 | 50.9 | 87.1 | 0.0 |
| follow_move+money_delta | early | first seen late | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | first seen late | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | first seen late | 1-2 | 33.3 | -8.1 | -38.9 | -0.57 |
| money_moving+rlm_ratio | early | first seen late | 3-3 | 50.0 | 7.5 | -3.1 | 0.02 |
| consensus_gap+rlm_ratio | early | first seen late | 0-2 | 0.0 | -38.5 | -100.0 | 1.15 |
| consensus_gap+pin_move | early | first seen late | 0-3 | 0.0 | -56.7 | -100.0 | 0.53 |
| follow_move+pin_move | early | first seen late | 2-3 | 40.0 | -18.4 | -37.7 | 0.18 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -14.9 | -36.4 | 0.33 |
| money_level+pin_move | early | first seen late | 1-1 | 50.0 | -23.5 | -39.8 | -0.05 |
| pin_move+sharp_gap | early | first seen late | 1-0 | 100.0 | 26.5 | 20.4 | -0.7 |
| follow_move+money_level | early | pin $1-2k | 6-2 | 75.0 | 4.7 | 4.0 | -0.05 |
| follow_move+sharp_gap | early | pin $1-2k | 4-2 | 66.7 | 5.2 | -8.9 | -0.77 |
| money_level+sharp_gap | early | pin $1-2k | 6-1 | 85.7 | 15.8 | 17.7 | 0.3 |
| consensus_gap+follow_move | early | pin $1-2k | 1-4 | 20.0 | -29.7 | -65.7 | 0.08 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+pin_value | early | pin $1-2k | 1-4 | 20.0 | -24.6 | -65.7 | -0.66 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -25.0 | -57.4 | 0.05 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| follow_move+pin_value | early | pin $1-2k | 3-1 | 75.0 | 25.9 | 37.9 | -1.57 |
| follow_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.95 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| money_level+money_moving | early | pin $1-2k | 3-1 | 75.0 | 1.5 | -7.4 | 2.07 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_value+sharp_gap | early | pin $1-2k | 1-1 | 50.0 | 12.6 | -4.5 | -2.4 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+money_level | early | pin $1-2k | 1-1 | 50.0 | -23.5 | -14.8 | 2.85 |
| consensus_gap+money_moving | early | pin $1-2k | 0-1 | 0.0 | -73.5 | -100.0 | 2.8 |
| follow_move+money_moving | early | pin $1-2k | 2-1 | 66.7 | -6.8 | -26.5 | 1.17 |
| money_moving+sharp_gap | early | pin $1-2k | 1-2 | 33.3 | -24.5 | -63.9 | 1.37 |
| consensus_gap+pin_move | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_level+pin_value | early | pin $1-2k | 1-0 | 100.0 | 51.7 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | pin limit <$1k | 0-2 | 0.0 | -61.5 | -100.0 | -1.3 |
| consensus_gap+money_moving | early | pin limit <$1k | 0-2 | 0.0 | -61.5 | -100.0 | -1.3 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_level+money_moving | early | pin limit <$1k | 2-2 | 50.0 | -5.7 | -3.5 | -0.65 |
| money_level+sharp_gap | early | pin limit <$1k | 4-3 | 57.1 | 10.6 | 9.9 | -0.21 |
| money_moving+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 44.2 | 0.0 |
| follow_move+pin_value | early | pin limit <$1k | 4-2 | 66.7 | 16.8 | 26.0 | 0.5 |
| follow_move+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 49.8 | 92.3 | 1.33 |
| follow_move+rlm_quiet | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 115.3 | 1.93 |
| follow_move+sharp_gap | early | pin limit <$1k | 5-0 | 100.0 | 59.3 | 106.7 | 1.06 |
| money_moving+rlm_quiet | early | pin limit <$1k | 2-0 | 100.0 | 49.5 | 90.9 | 1.5 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 61.5 | 127.5 | 1.4 |
| follow_move+rlm_ratio | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 164.0 | 2.8 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 4-0 | 100.0 | 61.7 | 110.7 | 1.32 |
| pin_move+pin_value | early | pin limit <$1k | 0-2 | 0.0 | -50.6 | -100.0 | 0.0 |
| follow_move+pin_move | early | pin limit <$1k | 3-0 | 100.0 | 57.5 | 92.9 | 0.83 |
| consensus_gap+pin_value | early | pin limit <$1k | 5-6 | 45.5 | -4.3 | -14.3 | 0.73 |
| consensus_gap+follow_move | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -6.5 | 1.0 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| follow_move+money_level | early | pin limit <$1k | 3-0 | 100.0 | 57.8 | 92.9 | 0.83 |
| money_level+pin_value | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | 0.0 |
| money_level+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.8 | 92.9 | 0.83 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | 0.0 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_level+pin_move | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| money_level+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+money_moving | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 95.2 | 1.0 |
| rlm_quiet | close | 1-3k bets | 279-427 | 39.5 | -1.4 | -8.8 |  |
| rlm_quiet | close | 3k+ bets | 127-176 | 41.9 | 0.5 | -7.9 |  |
| rlm_quiet | close | <1k bets | 83-98 | 45.9 | 4.3 | 8.7 |  |
| rlm_quiet | close | pin $1-2k | 171-209 | 45.0 | 1.5 | 0.3 |  |
| rlm_quiet | close | pin $2k+ | 134-193 | 41.0 | 4.1 | 1.1 |  |
| rlm_quiet | close | pin limit <$1k | 79-70 | 53.0 | 3.7 | 6.9 |  |
| pin_move | close | 1-3k bets | 595-558 | 51.6 | 2.6 | 2.1 |  |
| pin_move | close | 3k+ bets | 246-285 | 46.3 | -3.7 | -9.4 |  |
| pin_move | close | <1k bets | 120-106 | 53.1 | 3.5 | 9.0 |  |
| pin_move | close | pin $1-2k | 455-430 | 51.4 | 1.7 | 2.1 |  |
| pin_move | close | pin $2k+ | 355-379 | 48.4 | -0.3 | -3.9 |  |
| pin_move | close | pin limit <$1k | 151-143 | 51.4 | 1.4 | 0.5 |  |
| money_delta | close | 1-3k bets | 320-398 | 44.6 | 0.9 | -6.5 |  |
| money_delta | close | 3k+ bets | 151-176 | 46.2 | 2.8 | -0.6 |  |
| money_delta | close | <1k bets | 68-81 | 45.6 | 2.4 | 14.8 |  |
| money_delta | close | pin $1-2k | 195-217 | 47.3 | 2.3 | 1.8 |  |
| money_delta | close | pin $2k+ | 145-203 | 41.7 | 1.7 | -4.3 |  |
| money_delta | close | pin limit <$1k | 82-61 | 57.3 | 7.7 | 10.0 |  |
| pin_rlm | close | 1-3k bets | 148-201 | 42.4 | 1.9 | -2.0 |  |
| pin_rlm | close | 3k+ bets | 63-92 | 40.6 | 0.1 | -8.2 |  |
| pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.6 | 32.0 |  |
| pin_rlm | close | pin $1-2k | 113-137 | 45.2 | 2.3 | 6.6 |  |
| pin_rlm | close | pin $2k+ | 80-149 | 34.9 | 0.3 | -13.3 |  |
| pin_rlm | close | pin limit <$1k | 51-39 | 56.7 | 7.3 | 16.9 |  |
| follow_move | close | 1-3k bets | 907-888 | 50.5 | 1.3 | -3.6 |  |
| follow_move | close | 3k+ bets | 359-395 | 47.6 | -2.7 | -9.9 |  |
| follow_move | close | <1k bets | 238-197 | 54.7 | 4.5 | 4.5 |  |
| follow_move | close | pin $1-2k | 507-488 | 51.0 | 1.5 | -1.2 |  |
| follow_move | close | pin $2k+ | 441-410 | 51.8 | 2.0 | -0.3 |  |
| follow_move | close | pin limit <$1k | 182-171 | 51.6 | 1.5 | 0.1 |  |
| rlm_ratio | close | 1-3k bets | 211-284 | 42.6 | 1.2 | -3.6 |  |
| rlm_ratio | close | 3k+ bets | 77-128 | 37.6 | -3.9 | -18.5 |  |
| rlm_ratio | close | <1k bets | 55-54 | 50.5 | 8.3 | 20.0 |  |
| rlm_ratio | close | pin $1-2k | 136-151 | 47.4 | 4.0 | 7.1 |  |
| rlm_ratio | close | pin $2k+ | 76-127 | 37.4 | 1.9 | -7.9 |  |
| rlm_ratio | close | pin limit <$1k | 67-54 | 55.4 | 6.0 | 12.2 |  |
| money_level | close | 1-3k bets | 1222-872 | 58.4 | 2.7 | -1.9 |  |
| money_level | close | 3k+ bets | 471-421 | 52.8 | -2.6 | -8.6 |  |
| money_level | close | <1k bets | 294-207 | 58.7 | 2.1 | -4.9 |  |
| money_level | close | pin $1-2k | 601-541 | 52.6 | -1.2 | -7.3 |  |
| money_level | close | pin $2k+ | 570-426 | 57.2 | -0.8 | -4.9 |  |
| money_level | close | pin limit <$1k | 202-204 | 49.8 | -0.9 | -6.0 |  |
| sharp_gap | close | 1-3k bets | 967-1028 | 48.5 | 0.3 | -6.2 |  |
| sharp_gap | close | 3k+ bets | 376-484 | 43.7 | -3.7 | -12.5 |  |
| sharp_gap | close | <1k bets | 249-221 | 53.0 | 4.1 | 3.5 |  |
| sharp_gap | close | pin $1-2k | 508-580 | 46.7 | -1.1 | -5.1 |  |
| sharp_gap | close | pin $2k+ | 424-533 | 44.3 | -1.7 | -8.9 |  |
| sharp_gap | close | pin limit <$1k | 207-180 | 53.5 | 3.6 | 3.9 |  |
| money_moving | close | 1-3k bets | 975-1026 | 48.7 | 0.5 | -5.8 |  |
| money_moving | close | 3k+ bets | 380-483 | 44.0 | -4.0 | -13.3 |  |
| money_moving | close | <1k bets | 243-221 | 52.4 | 3.6 | 3.5 |  |
| money_moving | close | pin $1-2k | 514-577 | 47.1 | -1.0 | -4.7 |  |
| money_moving | close | pin $2k+ | 434-525 | 45.3 | -0.9 | -7.5 |  |
| money_moving | close | pin limit <$1k | 205-186 | 52.4 | 2.6 | 2.1 |  |
| pin_value | close | 1-3k bets | 436-367 | 54.3 | 5.1 | 5.4 |  |
| pin_value | close | 3k+ bets | 146-176 | 45.3 | -4.3 | -12.7 |  |
| pin_value | close | <1k bets | 93-78 | 54.4 | 5.4 | 10.0 |  |
| pin_value | close | pin $1-2k | 322-299 | 51.9 | 2.5 | 0.0 |  |
| pin_value | close | pin $2k+ | 192-198 | 49.2 | 0.7 | -0.1 |  |
| pin_value | close | pin limit <$1k | 163-125 | 56.6 | 6.5 | 7.4 |  |
| consensus_gap | close | 1-3k bets | 330-262 | 55.7 | 2.4 | -5.2 |  |
| consensus_gap | close | 3k+ bets | 157-122 | 56.3 | 0.6 | -0.2 |  |
| consensus_gap | close | <1k bets | 75-76 | 49.7 | -4.1 | -9.4 |  |
| consensus_gap | close | pin $1-2k | 159-129 | 55.2 | 1.6 | 4.8 |  |
| consensus_gap | close | pin $2k+ | 193-130 | 59.8 | 2.0 | 4.1 |  |
| consensus_gap | close | pin limit <$1k | 47-40 | 54.0 | 4.4 | 2.5 |  |
| follow_move+pin_move | close | 1-3k bets | 430-415 | 50.9 | 2.1 | 0.8 |  |
| money_delta+money_moving | close | 1-3k bets | 239-325 | 42.4 | -0.0 | -8.6 |  |
| money_delta+sharp_gap | close | 1-3k bets | 239-323 | 42.5 | 0.2 | -8.2 |  |
| money_moving+sharp_gap | close | 1-3k bets | 948-1006 | 48.5 | 0.4 | -5.9 |  |
| consensus_gap+money_level | close | 1-3k bets | 233-115 | 67.0 | 5.9 | 3.4 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 279-427 | 39.5 | -1.4 | -8.8 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 145-179 | 44.8 | 2.3 | 2.2 |  |
| consensus_gap+follow_move | close | 1-3k bets | 94-81 | 53.7 | 1.8 | -5.9 |  |
| follow_move+money_level | close | 1-3k bets | 496-345 | 59.0 | 3.4 | -0.4 |  |
| money_level+money_moving | close | 1-3k bets | 643-515 | 55.5 | 2.4 | -2.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 637-516 | 55.2 | 2.2 | -2.6 |  |
| consensus_gap+money_moving | close | 1-3k bets | 137-123 | 52.7 | 1.7 | -5.6 |  |
| consensus_gap+pin_move | close | 1-3k bets | 81-58 | 58.3 | 7.0 | 12.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 109-90 | 54.8 | 6.8 | 7.5 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 138-124 | 52.7 | 1.9 | -5.5 |  |
| follow_move+money_moving | close | 1-3k bets | 473-495 | 48.9 | 1.3 | -2.7 |  |
| follow_move+pin_value | close | 1-3k bets | 162-116 | 58.3 | 8.3 | 13.7 |  |
| follow_move+sharp_gap | close | 1-3k bets | 476-502 | 48.7 | 1.1 | -3.2 |  |
| money_level+pin_move | close | 1-3k bets | 303-243 | 55.5 | 2.4 | 0.7 |  |
| money_level+pin_value | close | 1-3k bets | 230-175 | 56.8 | 6.4 | 6.2 |  |
| money_moving+pin_move | close | 1-3k bets | 328-317 | 50.9 | 3.6 | 4.4 |  |
| money_moving+pin_value | close | 1-3k bets | 196-170 | 53.6 | 5.1 | 5.0 |  |
| pin_move+pin_value | close | 1-3k bets | 199-160 | 55.4 | 5.4 | 4.9 |  |
| pin_move+sharp_gap | close | 1-3k bets | 324-322 | 50.2 | 3.0 | 3.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 198-176 | 52.9 | 4.4 | 3.7 |  |
| follow_move+money_delta | close | 1-3k bets | 167-206 | 44.8 | 1.5 | -6.0 |  |
| money_delta+pin_move | close | 1-3k bets | 122-122 | 50.0 | 5.7 | 2.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 91-143 | 38.9 | -1.3 | -13.2 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 211-284 | 42.6 | 1.2 | -3.6 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 156-232 | 40.2 | 0.1 | -4.3 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 209-277 | 43.0 | 1.5 | -2.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 124-205 | 37.7 | -1.4 | -6.3 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 155-237 | 39.5 | -0.6 | -6.0 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 211-284 | 42.6 | 1.2 | -3.6 |  |
| money_delta+money_level | close | 1-3k bets | 86-77 | 52.8 | 4.9 | 2.7 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 17-37 | 31.5 | -6.6 | -36.3 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 19-22 | 46.3 | 7.9 | -5.5 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 106-157 | 40.3 | -0.8 | -11.3 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-20 | 42.9 | 4.0 | -8.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 42-30 | 58.3 | 11.6 | 13.1 |  |
| money_moving+pin_rlm | close | 1-3k bets | 148-196 | 43.0 | 2.4 | -0.5 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 148-201 | 42.4 | 1.9 | -2.0 |  |
| money_level+rlm_ratio | close | 1-3k bets | 70-59 | 54.3 | 7.8 | 5.4 |  |
| consensus_gap+money_delta | close | 1-3k bets | 28-32 | 46.7 | 6.3 | -1.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 122-147 | 45.4 | 4.2 | 5.7 |  |
| money_delta+pin_rlm | close | 1-3k bets | 74-112 | 39.8 | -0.2 | -14.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 143-159 | 47.4 | 5.1 | 8.4 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 128-136 | 48.5 | 5.6 | 10.0 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 76-111 | 40.6 | 1.7 | 4.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 122-147 | 45.4 | 4.2 | 5.7 |  |
| money_delta+pin_value | close | 1-3k bets | 69-52 | 57.0 | 10.4 | 17.4 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 40-40 | 50.0 | 1.8 | 8.1 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-28 | 56.2 | 7.8 | 7.3 |  |
| pin_rlm+pin_value | close | 1-3k bets | 36-39 | 48.0 | 2.6 | -7.2 |  |
| money_level+money_moving | close | 3k+ bets | 222-251 | 46.9 | -6.0 | -14.8 |  |
| money_level+sharp_gap | close | 3k+ bets | 214-248 | 46.3 | -6.1 | -14.9 |  |
| money_moving+sharp_gap | close | 3k+ bets | 363-467 | 43.7 | -3.9 | -13.0 |  |
| follow_move+money_delta | close | 3k+ bets | 60-96 | 38.5 | -4.3 | -16.6 |  |
| follow_move+money_level | close | 3k+ bets | 183-179 | 50.6 | -6.1 | -14.7 |  |
| follow_move+money_moving | close | 3k+ bets | 176-244 | 41.9 | -6.4 | -19.1 |  |
| follow_move+pin_move | close | 3k+ bets | 192-202 | 48.7 | -1.4 | -4.7 |  |
| follow_move+pin_rlm | close | 3k+ bets | 54-67 | 44.6 | 3.4 | -1.3 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 77-128 | 37.6 | -3.9 | -18.5 |  |
| follow_move+sharp_gap | close | 3k+ bets | 172-245 | 41.2 | -6.5 | -18.7 |  |
| money_delta+money_level | close | 3k+ bets | 30-48 | 38.5 | -7.4 | -23.5 |  |
| money_delta+money_moving | close | 3k+ bets | 113-144 | 44.0 | 1.4 | -2.7 |  |
| money_delta+pin_move | close | 3k+ bets | 46-60 | 43.4 | -1.8 | -3.3 |  |
| money_delta+pin_rlm | close | 3k+ bets | 36-46 | 43.9 | 3.4 | 5.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 39-63 | 38.2 | -2.5 | -12.9 |  |
| money_delta+sharp_gap | close | 3k+ bets | 111-140 | 44.2 | 1.9 | -1.9 |  |
| money_level+pin_move | close | 3k+ bets | 114-128 | 47.1 | -7.6 | -16.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-17 | 37.0 | -7.3 | -28.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-30 | 30.2 | -16.0 | -41.8 |  |
| money_moving+pin_move | close | 3k+ bets | 120-167 | 41.8 | -6.8 | -16.1 |  |
| money_moving+pin_rlm | close | 3k+ bets | 60-86 | 41.1 | 0.7 | -6.8 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 73-124 | 37.1 | -4.5 | -19.7 |  |
| pin_move+pin_rlm | close | 3k+ bets | 59-73 | 44.7 | 2.0 | -0.3 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 51-63 | 44.7 | 1.9 | -2.9 |  |
| pin_move+sharp_gap | close | 3k+ bets | 117-171 | 40.6 | -7.6 | -17.3 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 54-67 | 44.6 | 3.4 | -1.3 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 63-92 | 40.6 | 0.1 | -8.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 77-128 | 37.6 | -3.9 | -18.5 |  |
| consensus_gap+money_level | close | 3k+ bets | 106-73 | 59.2 | -2.2 | -5.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 70-69 | 50.4 | -2.4 | -2.6 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 69-69 | 50.0 | -1.7 | -2.1 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 127-176 | 41.9 | 0.5 | -7.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 74-85 | 46.5 | 4.2 | 3.6 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 42-58 | 42.0 | 2.3 | -4.2 |  |
| money_level+pin_value | close | 3k+ bets | 66-92 | 41.8 | -9.0 | -21.8 |  |
| money_moving+pin_value | close | 3k+ bets | 66-93 | 41.5 | -7.5 | -17.6 |  |
| pin_value+sharp_gap | close | 3k+ bets | 68-95 | 41.7 | -7.5 | -17.3 |  |
| consensus_gap+follow_move | close | 3k+ bets | 65-45 | 59.1 | 0.3 | -1.7 |  |
| consensus_gap+pin_value | close | 3k+ bets | 46-44 | 51.1 | 1.6 | 3.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 67-110 | 37.9 | -3.2 | -17.5 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 69-111 | 38.3 | -2.5 | -16.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 38-50 | 43.2 | 3.9 | 0.2 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 56-92 | 37.8 | -1.7 | -14.9 |  |
| pin_move+pin_value | close | 3k+ bets | 71-87 | 44.9 | -4.9 | -15.1 |  |
| follow_move+pin_value | close | 3k+ bets | 50-60 | 45.5 | -4.4 | -14.0 |  |
| consensus_gap+money_delta | close | 3k+ bets | 22-15 | 59.5 | 19.7 | 38.4 |  |
| consensus_gap+pin_move | close | 3k+ bets | 48-41 | 53.9 | -2.0 | -5.4 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 13-13 | 50.0 | 6.5 | -3.1 |  |
| money_delta+pin_value | close | 3k+ bets | 30-34 | 46.9 | -0.9 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 18-22 | 45.0 | -3.6 | -14.8 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | -0.2 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-8 | 55.6 | 13.8 | 8.9 |  |
| pin_rlm+pin_value | close | 3k+ bets | 18-15 | 54.5 | 6.6 | 3.5 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 14-14 | 50.0 | 2.6 | -4.8 |  |
| consensus_gap+money_level | close | <1k bets | 57-37 | 60.6 | -1.5 | -10.7 |  |
| consensus_gap+money_moving | close | <1k bets | 30-32 | 48.4 | -5.4 | -5.7 |  |
| consensus_gap+pin_value | close | <1k bets | 18-23 | 43.9 | -5.0 | 1.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 29-32 | 47.5 | -5.6 | -6.0 |  |
| follow_move+pin_move | close | <1k bets | 85-75 | 53.1 | 3.7 | 12.8 |  |
| follow_move+rlm_quiet | close | <1k bets | 83-98 | 45.9 | 4.3 | 8.7 |  |
| money_level+money_moving | close | <1k bets | 151-108 | 58.3 | 4.1 | -2.0 |  |
| money_level+pin_value | close | <1k bets | 47-44 | 51.6 | 1.5 | -2.8 |  |
| money_level+sharp_gap | close | <1k bets | 159-108 | 59.6 | 5.0 | -1.2 |  |
| money_moving+pin_value | close | <1k bets | 47-32 | 59.5 | 10.8 | 22.8 |  |
| money_moving+sharp_gap | close | <1k bets | 236-215 | 52.3 | 3.8 | 4.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 34-26 | 56.7 | 13.4 | 45.2 |  |
| pin_value+sharp_gap | close | <1k bets | 46-32 | 59.0 | 10.3 | 21.9 |  |
| follow_move+money_moving | close | <1k bets | 118-87 | 57.6 | 9.0 | 15.0 |  |
| follow_move+sharp_gap | close | <1k bets | 118-88 | 57.3 | 8.6 | 13.7 |  |
| money_level+pin_move | close | <1k bets | 63-51 | 55.3 | 2.0 | 1.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 49-43 | 53.3 | 11.6 | 29.5 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 48-44 | 52.2 | 10.7 | 27.5 |  |
| follow_move+money_delta | close | <1k bets | 35-41 | 46.1 | 1.8 | 8.6 |  |
| follow_move+pin_rlm | close | <1k bets | 27-24 | 52.9 | 11.5 | 45.9 |  |
| follow_move+pin_value | close | <1k bets | 35-17 | 67.3 | 17.8 | 29.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 55-54 | 50.5 | 8.3 | 20.0 |  |
| money_delta+money_moving | close | <1k bets | 50-67 | 42.7 | 0.8 | 16.5 |  |
| money_delta+pin_move | close | <1k bets | 13-21 | 38.2 | -6.6 | 11.6 |  |
| money_delta+pin_rlm | close | <1k bets | 11-20 | 35.5 | -5.9 | 10.2 |  |
| money_delta+pin_value | close | <1k bets | 14-5 | 73.7 | 26.5 | 77.7 |  |
| money_delta+rlm_quiet | close | <1k bets | 25-28 | 47.2 | 5.8 | 20.1 |  |
| money_delta+rlm_ratio | close | <1k bets | 25-30 | 45.5 | 2.8 | 15.1 |  |
| money_delta+sharp_gap | close | <1k bets | 50-67 | 42.7 | 0.8 | 16.5 |  |
| money_moving+pin_move | close | <1k bets | 60-51 | 54.1 | 6.5 | 21.6 |  |
| money_moving+pin_rlm | close | <1k bets | 33-32 | 50.8 | 9.6 | 32.0 |  |
| money_moving+rlm_ratio | close | <1k bets | 55-52 | 51.4 | 9.0 | 22.3 |  |
| pin_move+pin_rlm | close | <1k bets | 31-24 | 56.4 | 12.9 | 46.0 |  |
| pin_move+pin_value | close | <1k bets | 44-34 | 56.4 | 6.3 | 7.8 |  |
| pin_move+rlm_ratio | close | <1k bets | 26-20 | 56.5 | 13.2 | 53.9 |  |
| pin_move+sharp_gap | close | <1k bets | 60-50 | 54.5 | 7.0 | 22.7 |  |
| pin_rlm+pin_value | close | <1k bets | 10-4 | 71.4 | 25.0 | 41.2 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 23-14 | 62.2 | 23.3 | 80.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 27-24 | 52.9 | 11.5 | 45.9 |  |
| pin_rlm+sharp_gap | close | <1k bets | 33-32 | 50.8 | 9.6 | 32.0 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-6 | 70.0 | 21.3 | 37.7 |  |
| pin_value+rlm_ratio | close | <1k bets | 9-3 | 75.0 | 27.0 | 49.4 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 43-39 | 52.4 | 12.1 | 31.3 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 55-54 | 50.5 | 8.3 | 20.0 |  |
| consensus_gap+follow_move | close | <1k bets | 27-8 | 77.1 | 15.5 | 20.0 |  |
| consensus_gap+pin_move | close | <1k bets | 11-9 | 55.0 | -2.0 | -3.5 |  |
| follow_move+money_level | close | <1k bets | 123-62 | 66.5 | 8.4 | 6.3 |  |
| money_delta+money_level | close | <1k bets | 8-14 | 36.4 | -10.7 | -27.6 |  |
| money_level+pin_rlm | close | <1k bets | 6-8 | 42.9 | -4.9 | -18.7 |  |
| money_level+rlm_ratio | close | <1k bets | 10-11 | 47.6 | 1.0 | -8.0 |  |
| consensus_gap+money_delta | close | <1k bets | 7-7 | 50.0 | 7.9 | 77.3 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.1 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.1 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.2 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 143-177 | 44.7 | 0.8 | -0.2 |  |
| money_delta+sharp_gap | close | pin $1-2k | 142-175 | 44.8 | 1.0 | 0.2 |  |
| money_moving+sharp_gap | close | pin $1-2k | 496-563 | 46.8 | -1.1 | -4.4 |  |
| consensus_gap+follow_move | close | pin $1-2k | 61-36 | 62.9 | 7.7 | 8.2 |  |
| consensus_gap+money_level | close | pin $1-2k | 106-76 | 58.2 | 0.4 | -4.1 |  |
| consensus_gap+money_moving | close | pin $1-2k | 61-61 | 50.0 | -0.5 | 7.9 |  |
| consensus_gap+pin_move | close | pin $1-2k | 58-43 | 57.4 | 4.4 | 8.2 |  |
| consensus_gap+pin_value | close | pin $1-2k | 75-73 | 50.7 | 2.1 | 3.8 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 61-60 | 50.4 | 0.5 | 9.7 |  |
| follow_move+money_level | close | pin $1-2k | 262-210 | 55.5 | 1.7 | -2.2 |  |
| follow_move+money_moving | close | pin $1-2k | 278-283 | 49.6 | 1.7 | 0.9 |  |
| follow_move+pin_move | close | pin $1-2k | 330-326 | 50.3 | 0.9 | 0.5 |  |
| follow_move+pin_value | close | pin $1-2k | 124-102 | 54.9 | 4.8 | 3.8 |  |
| follow_move+sharp_gap | close | pin $1-2k | 278-287 | 49.2 | 1.5 | 0.4 |  |
| money_level+money_moving | close | pin $1-2k | 299-310 | 49.1 | -2.4 | -9.8 |  |
| money_level+pin_move | close | pin $1-2k | 226-205 | 52.4 | -0.1 | -4.1 |  |
| money_level+pin_value | close | pin $1-2k | 171-148 | 53.6 | 3.3 | 0.3 |  |
| money_level+sharp_gap | close | pin $1-2k | 293-310 | 48.6 | -2.6 | -10.3 |  |
| money_moving+pin_move | close | pin $1-2k | 235-243 | 49.2 | 0.8 | 2.7 |  |
| money_moving+pin_value | close | pin $1-2k | 140-133 | 51.3 | 2.5 | 1.5 |  |
| pin_move+pin_value | close | pin $1-2k | 151-132 | 53.4 | 3.2 | 1.2 |  |
| pin_move+sharp_gap | close | pin $1-2k | 235-249 | 48.6 | 0.4 | 1.6 |  |
| pin_value+sharp_gap | close | pin $1-2k | 142-134 | 51.4 | 2.6 | 1.8 |  |
| follow_move+money_delta | close | pin $1-2k | 105-119 | 46.9 | 2.1 | 0.3 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 171-209 | 45.0 | 1.5 | 0.3 |  |
| money_delta+pin_move | close | pin $1-2k | 89-86 | 50.9 | 5.2 | 9.3 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 60-80 | 42.9 | 0.4 | -1.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 112-129 | 46.5 | 1.8 | 6.7 |  |
| follow_move+pin_rlm | close | pin $1-2k | 97-110 | 46.9 | 3.3 | 10.5 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 136-151 | 47.4 | 4.0 | 7.1 |  |
| pin_move+pin_rlm | close | pin $1-2k | 110-115 | 48.9 | 4.4 | 14.6 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 100-102 | 49.5 | 4.6 | 14.6 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 66-81 | 44.9 | 2.6 | 14.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 97-110 | 46.9 | 3.3 | 10.5 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 113-137 | 45.2 | 2.3 | 6.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 86-107 | 44.6 | 2.5 | 9.0 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 107-126 | 45.9 | 3.0 | 7.7 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 136-151 | 47.4 | 4.0 | 7.1 |  |
| money_delta+money_level | close | pin $1-2k | 51-49 | 51.0 | 3.8 | -1.2 |  |
| money_delta+pin_rlm | close | pin $1-2k | 61-75 | 44.9 | 2.3 | 2.4 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 68-85 | 44.4 | 1.5 | 0.5 |  |
| money_level+pin_rlm | close | pin $1-2k | 25-25 | 50.0 | 4.4 | -2.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 35-32 | 52.2 | 6.5 | 1.0 |  |
| money_moving+pin_rlm | close | pin $1-2k | 111-130 | 46.1 | 2.8 | 8.8 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 134-144 | 48.2 | 4.5 | 9.0 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 108-123 | 46.8 | 3.6 | 9.2 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 11-12 | 47.8 | 5.3 | -7.3 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 30-40 | 42.9 | -5.9 | -17.7 |  |
| money_delta+pin_value | close | pin $1-2k | 52-38 | 57.8 | 10.1 | 20.1 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-10 | 61.5 | 20.2 | 84.7 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.9 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 28-27 | 50.9 | 4.1 | -1.1 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 25-22 | 53.2 | 4.5 | 1.8 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-7 | 53.3 | 11.9 | 10.3 |  |
| follow_move+pin_move | close | pin $2k+ | 273-265 | 50.7 | 2.0 | 0.8 |  |
| consensus_gap+money_level | close | pin $2k+ | 133-70 | 65.5 | 0.0 | -0.3 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 134-193 | 41.0 | 4.1 | 1.1 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 97-126 | 43.5 | 5.6 | 4.9 |  |
| money_level+money_moving | close | pin $2k+ | 292-274 | 51.6 | -1.6 | -5.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 286-278 | 50.7 | -2.3 | -6.9 |  |
| money_moving+sharp_gap | close | pin $2k+ | 421-521 | 44.7 | -1.3 | -8.0 |  |
| consensus_gap+pin_value | close | pin $2k+ | 62-52 | 54.4 | 6.7 | 11.2 |  |
| follow_move+money_level | close | pin $2k+ | 229-155 | 59.6 | -0.1 | -3.4 |  |
| follow_move+money_moving | close | pin $2k+ | 192-234 | 45.1 | -0.6 | -7.4 |  |
| follow_move+sharp_gap | close | pin $2k+ | 185-235 | 44.0 | -1.3 | -8.5 |  |
| money_level+pin_move | close | pin $2k+ | 174-139 | 55.6 | -0.8 | -3.9 |  |
| money_moving+pin_move | close | pin $2k+ | 178-212 | 45.6 | -0.1 | -5.3 |  |
| pin_move+sharp_gap | close | pin $2k+ | 174-215 | 44.7 | -0.9 | -6.5 |  |
| money_delta+money_level | close | pin $2k+ | 37-37 | 50.0 | 4.2 | 0.6 |  |
| money_delta+money_moving | close | pin $2k+ | 108-169 | 39.0 | 0.9 | -5.8 |  |
| money_delta+sharp_gap | close | pin $2k+ | 108-167 | 39.3 | 1.2 | -5.1 |  |
| consensus_gap+money_moving | close | pin $2k+ | 70-76 | 47.9 | -3.9 | -6.5 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 68-77 | 46.9 | -4.6 | -6.8 |  |
| money_level+pin_value | close | pin $2k+ | 80-86 | 48.2 | -2.4 | -10.5 |  |
| money_moving+pin_value | close | pin $2k+ | 86-104 | 45.3 | -2.0 | -6.7 |  |
| pin_value+sharp_gap | close | pin $2k+ | 86-107 | 44.6 | -3.0 | -8.2 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -5.3 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 23-18 | 56.1 | 11.2 | 8.1 |  |
| money_moving+pin_rlm | close | pin $2k+ | 80-146 | 35.4 | 0.9 | -12.1 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 80-149 | 34.9 | 0.3 | -13.3 |  |
| follow_move+money_delta | close | pin $2k+ | 64-94 | 40.5 | 1.1 | -7.8 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 76-127 | 37.4 | 1.9 | -7.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 36-69 | 34.3 | -1.3 | -13.6 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 76-126 | 37.6 | 2.1 | -7.5 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 76-127 | 37.4 | 1.9 | -7.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 25-26 | 49.0 | 4.8 | -4.0 |  |
| consensus_gap+follow_move | close | pin $2k+ | 65-35 | 65.0 | 3.8 | 5.9 |  |
| consensus_gap+pin_move | close | pin $2k+ | 60-45 | 57.1 | 1.9 | 3.1 |  |
| follow_move+pin_value | close | pin $2k+ | 53-45 | 54.1 | 4.9 | 12.4 |  |
| pin_move+pin_value | close | pin $2k+ | 83-88 | 48.5 | -0.9 | -8.5 |  |
| follow_move+pin_rlm | close | pin $2k+ | 66-97 | 40.5 | 5.9 | 1.5 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 66-97 | 40.5 | 5.9 | 1.5 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 14-17 | 45.2 | -1.0 | 19.0 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 63-109 | 36.6 | 3.0 | -6.0 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 62-109 | 36.3 | 2.3 | -7.0 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 39-67 | 36.8 | 1.3 | -8.8 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 47-92 | 33.8 | 2.2 | -6.9 |  |
| money_delta+pin_move | close | pin $2k+ | 58-89 | 39.5 | -1.6 | -9.0 |  |
| money_delta+pin_rlm | close | pin $2k+ | 36-82 | 30.5 | -3.6 | -20.1 |  |
| pin_move+pin_rlm | close | pin $2k+ | 72-102 | 41.4 | 5.0 | 1.2 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 64-83 | 43.5 | 6.6 | 5.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 45-78 | 36.6 | 4.7 | 0.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 15-23 | 39.5 | 1.6 | -5.1 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-11 | 42.1 | 2.9 | -9.7 |  |
| money_delta+pin_value | close | pin $2k+ | 30-41 | 42.3 | -2.3 | -2.6 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 16.0 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 11-11 | 50.0 | 5.7 | -2.0 |  |
| pin_rlm+pin_value | close | pin $2k+ | 16-20 | 44.4 | 2.0 | -14.1 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 21-13 | 61.8 | 12.2 | 17.1 |  |
| consensus_gap+money_level | close | pin limit <$1k | 24-27 | 47.1 | -3.3 | -11.6 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 25-27 | 48.1 | -1.2 | -8.4 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 37-32 | 53.6 | 3.8 | 1.4 |  |
| follow_move+money_level | close | pin limit <$1k | 93-91 | 50.5 | -0.2 | -4.8 |  |
| follow_move+money_moving | close | pin limit <$1k | 111-100 | 52.6 | 2.7 | 4.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 70-47 | 59.8 | 9.5 | 13.6 |  |
| money_level+money_moving | close | pin limit <$1k | 96-93 | 50.8 | 0.4 | -3.5 |  |
| money_level+pin_value | close | pin limit <$1k | 92-78 | 54.1 | 3.6 | 2.2 |  |
| money_moving+pin_value | close | pin limit <$1k | 83-59 | 58.5 | 8.4 | 11.1 |  |
| follow_move+pin_move | close | pin limit <$1k | 104-104 | 50.0 | 0.0 | -1.0 |  |
| money_level+pin_move | close | pin limit <$1k | 80-81 | 49.7 | -0.8 | -5.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 196-173 | 53.1 | 3.3 | 3.5 |  |
| pin_move+pin_value | close | pin limit <$1k | 80-62 | 56.3 | 6.1 | 6.9 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 79-70 | 53.0 | 3.7 | 6.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 95-83 | 53.4 | 3.5 | 6.1 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.6 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 22-20 | 52.4 | 2.7 | -0.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.4 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.9 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-4 | 63.6 | 15.9 | 22.3 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 25-28 | 47.2 | -2.1 | -10.1 |  |
| follow_move+money_delta | close | pin limit <$1k | 39-35 | 52.7 | 3.0 | 1.4 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 40-31 | 56.3 | 7.1 | 18.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 67-54 | 55.4 | 6.0 | 12.2 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 116-102 | 53.2 | 3.2 | 4.7 |  |
| money_delta+money_moving | close | pin limit <$1k | 66-53 | 55.5 | 5.8 | 6.5 |  |
| money_delta+pin_move | close | pin limit <$1k | 34-28 | 54.8 | 5.1 | 5.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 24-21 | 53.3 | 3.8 | 2.8 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 27-15 | 64.3 | 15.2 | 24.0 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 33-30 | 52.4 | 2.8 | 0.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 65-53 | 55.1 | 5.5 | 5.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 50-38 | 56.8 | 7.5 | 17.3 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 52-36 | 59.1 | 10.0 | 21.9 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 64-51 | 55.7 | 6.3 | 13.1 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 51-39 | 56.7 | 7.3 | 16.9 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 44-35 | 55.7 | 6.6 | 16.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 41-34 | 54.7 | 5.4 | 14.5 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 92-82 | 52.9 | 3.0 | 5.2 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 26-16 | 61.9 | 13.4 | 36.2 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 40-31 | 56.3 | 7.1 | 18.2 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 51-39 | 56.7 | 7.3 | 16.9 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 47-33 | 58.8 | 9.7 | 22.0 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 53-39 | 57.6 | 8.5 | 18.6 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 67-54 | 55.4 | 6.0 | 12.2 |  |
| money_delta+pin_value | close | pin limit <$1k | 31-12 | 72.1 | 22.3 | 37.5 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 28-11 | 71.8 | 22.2 | 37.3 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 23-12 | 65.7 | 16.1 | 25.3 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 84-63 | 57.1 | 7.1 | 8.6 |  |
| money_level+sharp_gap | close | pin limit <$1k | 96-90 | 51.6 | 1.1 | -2.3 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 20-11 | 64.5 | 15.0 | 23.2 |  |
| money_delta+money_level | close | pin limit <$1k | 10-19 | 34.5 | -16.0 | -33.9 |  |
| money_level+pin_rlm | close | pin limit <$1k | 10-12 | 45.5 | -5.1 | -13.2 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 15-18 | 45.5 | -4.9 | -13.1 |  |
| rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| rlm_quiet | early | <1k bets | 50-71 | 41.3 | 3.7 | 11.5 | 0.36 |
| rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.9 | -45.8 | 1.11 |
| rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.0 | -2.2 | -0.09 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.7 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 0-4 | 0.0 | -51.1 | -100.0 | 0.57 |
| pin_move | early | <1k bets | 24-30 | 44.4 | -6.6 | -13.8 | 0.13 |
| pin_move | early | first seen late | 3-2 | 60.0 | 6.4 | 14.6 | 0.38 |
| pin_move | early | pin $1-2k | 9-17 | 34.6 | -19.8 | -33.6 | 0.32 |
| pin_move | early | pin limit <$1k | 15-20 | 42.9 | -6.2 | -16.3 | 0.31 |
| money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_delta | early | <1k bets | 7-9 | 43.8 | 5.7 | 1.6 | 1.51 |
| money_delta | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-3 | 0.0 | -42.8 | -100.0 | 0.8 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.5 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 12-3 | 80.0 | 31.8 | 48.0 | 0.21 |
| follow_move | early | <1k bets | 863-779 | 52.6 | 2.7 | -0.2 | 0.05 |
| follow_move | early | first seen late | 38-32 | 54.3 | 4.0 | -6.5 | 0.45 |
| follow_move | early | pin $1-2k | 30-29 | 50.8 | 4.4 | 0.3 | -0.63 |
| follow_move | early | pin limit <$1k | 42-34 | 55.3 | 5.9 | 6.6 | -0.12 |
| rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| rlm_ratio | early | <1k bets | 25-29 | 46.3 | 9.1 | 54.2 | 0.24 |
| rlm_ratio | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| money_level | early | 1-3k bets | 11-4 | 73.3 | 19.0 | 29.9 | 0.29 |
| money_level | early | <1k bets | 178-116 | 60.5 | 2.0 | -3.9 | -0.14 |
| money_level | early | first seen late | 15-8 | 65.2 | 11.5 | 21.8 | 0.17 |
| money_level | early | pin $1-2k | 11-9 | 55.0 | -5.7 | -10.1 | -0.24 |
| money_level | early | pin limit <$1k | 26-15 | 63.4 | 14.0 | 19.2 | 0.17 |
| sharp_gap | early | 1-3k bets | 6-9 | 40.0 | -5.2 | -22.6 | 0.03 |
| sharp_gap | early | <1k bets | 143-123 | 53.8 | 4.1 | 6.9 | 0.06 |
| sharp_gap | early | first seen late | 10-13 | 43.5 | 2.9 | 0.8 | 0.14 |
| sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -16.7 | -37.6 | -0.21 |
| sharp_gap | early | pin limit <$1k | 17-20 | 45.9 | -0.8 | -11.0 | 0.33 |
| money_moving | early | 1-3k bets | 5-6 | 45.5 | -8.9 | -22.9 | 0.25 |
| money_moving | early | <1k bets | 103-89 | 53.6 | 4.7 | 13.2 | 0.31 |
| money_moving | early | first seen late | 15-5 | 75.0 | 27.4 | 51.0 | -0.07 |
| money_moving | early | pin $1-2k | 4-8 | 33.3 | -16.7 | -38.5 | 0.78 |
| money_moving | early | pin limit <$1k | 23-10 | 69.7 | 18.8 | 30.4 | 0.18 |
| pin_value | early | 1-3k bets | 2-2 | 50.0 | -1.1 | -4.5 | -0.75 |
| pin_value | early | <1k bets | 37-44 | 45.7 | -4.4 | -13.6 | 0.18 |
| pin_value | early | first seen late | 5-8 | 38.5 | -11.2 | -27.9 | 0.08 |
| pin_value | early | pin $1-2k | 9-20 | 31.0 | -19.1 | -41.9 | 0.33 |
| pin_value | early | pin limit <$1k | 31-27 | 53.4 | 3.3 | 1.4 | 0.05 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.5 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 5-2 | 71.4 | 15.4 | 13.5 | 0.8 |
| consensus_gap | early | <1k bets | 427-405 | 51.3 | -1.3 | -8.0 | 0.49 |
| consensus_gap | early | first seen late | 24-26 | 48.0 | -6.5 | -21.4 | 0.02 |
| consensus_gap | early | pin $1-2k | 19-16 | 54.3 | 0.4 | -2.1 | 0.31 |
| consensus_gap | early | pin limit <$1k | 17-13 | 56.7 | 5.9 | 3.6 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 9-1 | 90.0 | 38.1 | 63.9 | 0.4 |
| follow_move+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 22.2 | 29.0 | 0.21 |
| money_level+sharp_gap | early | 1-3k bets | 5-3 | 62.5 | 12.9 | 21.2 | 0.31 |
| consensus_gap+money_moving | early | 1-3k bets | 3-1 | 75.0 | 19.7 | 15.8 | -0.23 |
| consensus_gap+follow_move | early | 1-3k bets | 3-0 | 100.0 | 42.8 | 61.8 | 1.33 |
| consensus_gap+money_level | early | 1-3k bets | 5-0 | 100.0 | 41.3 | 58.9 | 0.52 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 6.2 | -2.3 | 0.28 |
| money_level+money_moving | early | 1-3k bets | 5-3 | 62.5 | 6.7 | 6.1 | 0.1 |
| money_level+pin_move | early | 1-3k bets | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+pin_value | early | 1-3k bets | 2-1 | 66.7 | 15.1 | 27.4 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 0-3 | 0.0 | -58.6 | -100.0 | 0.9 |
| money_moving+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| money_moving+sharp_gap | early | 1-3k bets | 2-3 | 40.0 | -10.4 | -20.6 | 0.7 |
| pin_move+pin_value | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -50.7 | -100.0 | 0.77 |
| pin_value+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -52.2 | -100.0 | 1.0 |
| follow_move+money_moving | early | 1-3k bets | 4-1 | 80.0 | 29.9 | 45.3 | 0.1 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-3 | 0.0 | -42.8 | -100.0 | 0.8 |
| follow_move+pin_value | early | 1-3k bets | 1-0 | 100.0 | 47.8 | 95.2 | -1.0 |
| consensus_gap+pin_value | early | 1-3k bets | 1-0 | 100.0 | 49.5 | 87.0 | 0.0 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| money_delta+money_moving | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_delta+sharp_gap | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 11.0 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 11.0 | -0.8 | -0.03 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.5 | 106.0 | -2.2 |
| consensus_gap+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | 11.0 | 3.0 | -0.6 |
| money_level+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 71.5 | 106.0 | -2.2 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| follow_move+money_level | early | <1k bets | 78-34 | 69.6 | 10.5 | 8.4 | 0.14 |
| follow_move+sharp_gap | early | <1k bets | 69-52 | 57.0 | 8.6 | 23.9 | 0.27 |
| money_level+sharp_gap | early | <1k bets | 101-63 | 61.6 | 5.3 | -0.1 | -0.07 |
| follow_move+money_moving | early | <1k bets | 47-39 | 54.7 | 6.8 | 32.2 | 0.54 |
| money_level+money_moving | early | <1k bets | 59-37 | 61.5 | 6.4 | 6.1 | 0.27 |
| consensus_gap+money_level | early | <1k bets | 48-33 | 59.3 | -4.6 | -15.1 | -0.11 |
| follow_move+rlm_quiet | early | <1k bets | 50-71 | 41.3 | 3.7 | 11.5 | 0.36 |
| follow_move+rlm_ratio | early | <1k bets | 25-29 | 46.3 | 9.1 | 54.2 | 0.24 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-20 | 47.4 | 12.2 | 71.0 | -0.1 |
| rlm_quiet+sharp_gap | early | <1k bets | 23-27 | 46.0 | 8.6 | 49.5 | 0.17 |
| rlm_ratio+sharp_gap | early | <1k bets | 25-29 | 46.3 | 9.1 | 54.2 | 0.24 |
| consensus_gap+follow_move | early | <1k bets | 71-48 | 59.7 | 4.3 | 9.6 | 0.93 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.2 | 57.8 | 0.56 |
| money_moving+rlm_ratio | early | <1k bets | 15-12 | 55.6 | 20.7 | 120.2 | 1.27 |
| money_moving+sharp_gap | early | <1k bets | 64-53 | 54.7 | 8.0 | 28.3 | 0.37 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.3 | 23.0 | 1.25 |
| consensus_gap+sharp_gap | early | <1k bets | 32-26 | 55.2 | -2.2 | -4.1 | -0.02 |
| money_level+rlm_ratio | early | <1k bets | 6-9 | 40.0 | -1.5 | 9.1 | 1.16 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-4 | 55.6 | 17.1 | 38.1 | 1.44 |
| money_delta+money_level | early | <1k bets | 1-3 | 25.0 | -14.0 | -52.3 | 1.68 |
| money_delta+money_moving | early | <1k bets | 7-9 | 43.8 | 5.7 | 1.6 | 1.51 |
| money_delta+rlm_ratio | early | <1k bets | 3-4 | 42.9 | 8.3 | 22.3 | 1.86 |
| money_delta+sharp_gap | early | <1k bets | 5-8 | 38.5 | 3.5 | -4.8 | 1.85 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.4 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.7 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 16-14 | 53.3 | 4.5 | 0.2 | 0.22 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.4 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 9-14 | 39.1 | -11.6 | -25.1 | 0.36 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.8 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.5 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 61.0 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.8 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.8 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-3 | 50.0 | 17.6 | 42.6 | 1.67 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.7 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.5 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.4 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.5 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
| follow_move+rlm_quiet | early | first seen late | 2-5 | 28.6 | -17.9 | -45.8 | 1.11 |
| money_level+money_moving | early | first seen late | 11-3 | 78.6 | 27.3 | 55.5 | 0.04 |
| money_level+sharp_gap | early | first seen late | 8-6 | 57.1 | 11.8 | 33.2 | 0.28 |
| money_moving+sharp_gap | early | first seen late | 8-5 | 61.5 | 21.7 | 49.2 | 0.01 |
| follow_move+pin_move | early | first seen late | 3-2 | 60.0 | 6.4 | 14.6 | 0.38 |
| follow_move+pin_value | early | first seen late | 2-2 | 50.0 | 0.2 | -7.1 | 0.0 |
| follow_move+sharp_gap | early | first seen late | 5-7 | 41.7 | -2.6 | -28.1 | 0.97 |
| pin_move+pin_value | early | first seen late | 1-2 | 33.3 | -16.3 | -38.4 | 0.0 |
| pin_move+rlm_quiet | early | first seen late | 1-1 | 50.0 | -11.0 | -5.8 | 0.95 |
| pin_move+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.8 | -3.8 | 0.0 |
| pin_value+rlm_quiet | early | first seen late | 0-1 | 0.0 | -50.5 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | first seen late | 2-2 | 50.0 | 0.2 | -7.1 | 0.0 |
| rlm_quiet+sharp_gap | early | first seen late | 0-3 | 0.0 | -35.8 | -100.0 | 2.3 |
| consensus_gap+money_delta | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | first seen late | 2-1 | 66.7 | 17.4 | 2.7 | -0.5 |
| consensus_gap+pin_rlm | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | first seen late | 2-2 | 50.0 | 11.2 | -7.1 | 0.27 |
| follow_move+money_level | early | first seen late | 9-5 | 64.3 | 8.5 | -2.7 | 0.84 |
| money_delta+money_moving | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_delta+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | first seen late | 2-1 | 66.7 | 31.7 | 173.3 | -0.53 |
| money_moving+pin_rlm | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | first seen late | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| consensus_gap+follow_move | early | first seen late | 6-5 | 54.5 | -3.1 | -11.5 | 1.12 |
| consensus_gap+money_level | early | first seen late | 4-1 | 80.0 | 17.4 | 25.1 | -0.2 |
| consensus_gap+pin_move | early | first seen late | 2-0 | 100.0 | 40.3 | 86.6 | 0.95 |
| consensus_gap+pin_value | early | first seen late | 3-5 | 37.5 | -11.5 | -30.6 | 0.5 |
| follow_move+money_moving | early | first seen late | 6-3 | 66.7 | 14.8 | -3.7 | 1.02 |
| money_level+pin_move | early | first seen late | 2-1 | 66.7 | 17.9 | 28.2 | 0.0 |
| money_level+pin_value | early | first seen late | 2-1 | 66.7 | 17.1 | 23.9 | 0.0 |
| money_moving+pin_move | early | first seen late | 2-0 | 100.0 | 52.2 | 92.3 | 0.0 |
| money_moving+pin_value | early | first seen late | 1-0 | 100.0 | 52.2 | 84.7 | 0.0 |
| consensus_gap+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.5 | 87.0 | 0.0 |
| follow_move+rlm_ratio | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| money_level+rlm_ratio | early | first seen late | 2-3 | 40.0 | -1.2 | -22.6 | 0.74 |
| pin_value+rlm_ratio | early | first seen late | 1-0 | 100.0 | 49.5 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | first seen late | 2-5 | 28.6 | -9.0 | -44.7 | 1.51 |
| follow_move+money_delta | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| follow_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+money_level | early | first seen late | 2-0 | 100.0 | 61.8 | 310.0 | 0.55 |
| money_delta+pin_move | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_level+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | first seen late | 1-3 | 25.0 | -8.3 | -50.0 | 2.62 |
| pin_move+pin_rlm | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | first seen late | 1-0 | 100.0 | 52.2 | 100.0 | 0.0 |
| consensus_gap+rlm_quiet | early | first seen late | 1-0 | 100.0 | 28.5 | 88.5 | 1.9 |
| rlm_quiet+rlm_ratio | early | first seen late | 0-2 | 0.0 | -28.5 | -100.0 | 3.45 |
| money_moving+rlm_quiet | early | first seen late | 0-1 | 0.0 | -28.5 | -100.0 | 7.8 |
| pin_move+pin_value | early | pin $1-2k | 1-6 | 14.3 | -34.8 | -73.8 | 0.43 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-5 | 44.4 | 9.0 | -2.2 | -0.09 |
| money_level+money_moving | early | pin $1-2k | 3-5 | 37.5 | -17.9 | -31.2 | 0.45 |
| money_level+pin_value | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 1.35 |
| money_level+sharp_gap | early | pin $1-2k | 8-9 | 47.1 | -13.2 | -26.6 | -0.28 |
| money_moving+pin_value | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| money_moving+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -21.7 | -38.8 | 0.51 |
| pin_value+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -58.6 | -100.0 | 1.23 |
| consensus_gap+pin_value | early | pin $1-2k | 5-5 | 50.0 | 1.3 | -7.6 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 4-3 | 57.1 | -8.2 | -16.2 | -0.96 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -27.8 | -62.2 | -1.1 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.5 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.7 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 3-2 | 60.0 | 5.7 | 30.9 | -0.36 |
| follow_move+pin_move | early | pin $1-2k | 3-8 | 27.3 | -24.3 | -39.4 | -0.41 |
| follow_move+pin_value | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 5-1 | 83.3 | 19.0 | 40.8 | -0.58 |
| consensus_gap+sharp_gap | early | pin $1-2k | 4-1 | 80.0 | 17.1 | 31.0 | -1.56 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 2-2 | 50.0 | 0.0 | -10.1 | 0.6 |
| follow_move+money_moving | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 2-2 | 50.0 | -10.7 | -22.1 | -0.62 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 3-2 | 60.0 | -2.0 | 5.9 | 0.4 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.8 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 1-4 | 20.0 | -30.4 | -76.6 | -0.4 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | -4.3 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 1-2 | 33.3 | -23.8 | -37.4 | 0.9 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.5 | -100.0 | 1.7 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.8 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 11-6 | 64.7 | 14.5 | 23.6 | -0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 7-3 | 70.0 | 18.1 | 22.3 | 0.01 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.4 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 12-9 | 57.1 | 8.2 | 8.0 | 0.31 |
| follow_move+money_moving | early | pin limit <$1k | 14-6 | 70.0 | 20.9 | 34.0 | 0.21 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.7 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 11-9 | 55.0 | 9.6 | 7.5 | 0.23 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.8 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 8-5 | 61.5 | 11.4 | 16.9 | 0.31 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.4 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-5 | 64.3 | 17.4 | 26.1 | 0.11 |
| pin_move+pin_value | early | pin limit <$1k | 8-10 | 44.4 | -6.9 | -14.5 | 0.46 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.1 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 4-1 | 80.0 | 29.9 | 43.8 | 0.5 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-1 | 87.5 | 35.0 | 53.9 | 0.39 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 61.0 | 98.5 | -0.6 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 2-3 | 40.0 | -4.6 | -20.6 | -0.04 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 15-6 | 71.4 | 23.5 | 36.3 | -0.04 |
| follow_move+rlm_ratio | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.2 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.5 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 14-5 | 73.7 | 23.5 | 37.0 | 0.09 |
| money_level+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 43.1 | 62.0 | 0.1 |
| money_level+sharp_gap | early | pin limit <$1k | 13-9 | 59.1 | 12.4 | 14.7 | 0.43 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.9 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 36.0 | 54.7 | -0.88 |
| pin_value+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 50.5 | 90.9 | 1.0 |
| pin_value+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -16.1 | -37.0 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 6-3 | 66.7 | 26.5 | 32.9 | -0.04 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.7 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.5 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.5 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.8 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.5 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.8 | 90.9 | 0.0 |
