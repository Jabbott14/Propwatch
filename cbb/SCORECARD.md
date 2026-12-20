# CBB scorecard

Generated 2026-12-20 05:42 UTC. 1847 graded games (6 finished games had no final score matched and are not graded).

## Read this first: fit vs forward

**699 games before 2026-11-21 (fit) · 1148 on or after it (forward).**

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
last number before tip. Break-even at -110 is 52.4%. CLV = points of closing-line
value; positive means the number you would have taken beat the close.

`expected %` is the base rate of the sides that signal actually picked, measured
on this sample. `edge` is hit% minus that. A signal that is structurally long
favourites or overs beats 50% whenever those run, which is not an edge -- this
sample ran **47.9% favourites** (n=1844) and **50.1% overs** (n=1847) and **72.2% moneyline favourites** (n=1652).

Moneyline has no handicap: `follow_move` reads price, CLV is percentage points
of implied probability, and `pin_value` is a pure price comparison.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

# FORWARD (out-of-sample — this is the evidence)

Games tipping on or after 2026-11-21. Nothing in the engine was chosen using these. n=1148 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 52-73 | 41.6 | 38.2 | 3.4 | +13.76 | 11.0 | 0.38 | 39.2 | DROP: below break-even |
| pin_move | both | 25-39 | 39.1 | 51.8 | -12.8 | -16.1 | -25.2 | 0.31 | 42.2 | DROP: below break-even |
| money_delta | both | 8-8 | 50.0 | 38.0 | 12.0 | +6.54 | 40.9 | 1.67 | 68.8 | keep collecting (16/30) |
| pin_rlm | both | 1-8 | 11.1 | 40.2 | -29.1 | -7.0 | -77.8 | 0.08 | 44.4 | keep collecting (9/30) |
| follow_move | both | 979-889 | 52.4 | 49.7 | 2.8 | -21.68 | -1.2 | 0.08 | 38.5 | no edge shown yet |
| rlm_ratio | both | 28-33 | 45.9 | 38.0 | 7.9 | +24.33 | 39.9 | 0.36 | 47.5 | no edge shown yet |
| money_level | both | 189-121 | 61.0 | 58.0 | 2.9 | -6.27 | -2.0 | -0.09 | 39.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 148-135 | 52.3 | 49.0 | 3.3 | +13.51 | 4.8 | 0.07 | 39.6 | no edge shown yet |
| money_moving | both | 114-88 | 56.4 | 49.1 | 7.3 | +36.1 | 17.9 | 0.36 | 45.5 | no edge shown yet |
| pin_value | both | 44-55 | 44.4 | 50.0 | -5.6 | -15.97 | -16.1 | 0.14 | 36.4 | DROP: below break-even |
| book_lag | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | both | 483-454 | 51.5 | 52.9 | -1.4 | -77.68 | -8.3 | 0.45 | 46.2 | no edge shown yet |
| follow_move+money_level | both | 87-35 | 71.3 | 58.3 | 13.0 | +12.86 | 10.5 | 0.25 | 43.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 74-56 | 56.9 | 47.9 | 9.0 | +26.64 | 20.5 | 0.3 | 41.5 | no edge shown yet |
| money_level+sharp_gap | both | 106-69 | 60.6 | 55.4 | 5.2 | +0.4 | 0.2 | -0.03 | 38.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 54-38 | 58.7 | 48.1 | 10.6 | +29.77 | 32.4 | 0.61 | 46.7 | no edge shown yet |
| money_level+money_moving | both | 67-37 | 64.4 | 54.8 | 9.6 | +12.12 | 11.7 | 0.34 | 47.1 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | both | 56-34 | 62.2 | 63.3 | -1.1 | -8.05 | -8.9 | -0.1 | 36.7 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 52-73 | 41.6 | 38.2 | 3.4 | +13.76 | 11.0 | 0.38 | 39.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 28-33 | 45.9 | 38.0 | 7.9 | +24.33 | 39.9 | 0.36 | 47.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | both | 19-22 | 46.3 | 35.8 | 10.6 | +25.87 | 63.1 | 0.13 | 41.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 22-29 | 43.1 | 37.3 | 5.8 | +21.78 | 42.7 | 0.26 | 39.2 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 28-33 | 45.9 | 38.0 | 7.9 | +24.33 | 39.9 | 0.36 | 47.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | both | 78-47 | 62.4 | 56.1 | 6.3 | +16.12 | 12.9 | 1.07 | 56.0 | PROMOTE: beats break-even and its own base rate |
| money_moving+rlm_quiet | both | 18-22 | 45.0 | 39.3 | 5.7 | +21.53 | 53.8 | 0.78 | 45.0 | no edge shown yet |
| money_moving+rlm_ratio | both | 16-14 | 53.3 | 35.6 | 17.7 | +27.73 | 92.4 | 1.44 | 63.3 | no edge shown yet |
| money_moving+sharp_gap | both | 67-54 | 55.4 | 46.3 | 9.1 | +37.59 | 31.1 | 0.44 | 47.9 | no edge shown yet |
| consensus_gap+money_moving | both | 23-15 | 60.5 | 53.3 | 7.2 | +8.03 | 21.1 | 0.95 | 55.3 | no edge shown yet |
| consensus_gap+sharp_gap | both | 34-29 | 54.0 | 55.4 | -1.4 | -2.66 | -4.2 | -0.04 | 36.5 | no edge shown yet |
| money_level+rlm_ratio | both | 8-11 | 42.1 | 42.2 | -0.1 | -2.5 | -13.2 | 0.94 | 63.2 | keep collecting (19/30) |
| follow_move+pin_move | both | 14-19 | 42.4 | 50.5 | -8.1 | -5.28 | -16.0 | 0.19 | 36.4 | no edge shown yet |
| follow_move+money_delta | both | 6-4 | 60.0 | 41.5 | 18.5 | +4.43 | 44.3 | 1.48 | 60.0 | keep collecting (10/30) |
| money_delta+money_level | both | 3-3 | 50.0 | 38.8 | 11.2 | +4.11 | 68.5 | 1.3 | 83.3 | keep collecting (6/30) |
| money_delta+money_moving | both | 8-8 | 50.0 | 38.0 | 12.0 | +6.54 | 40.9 | 1.67 | 68.8 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | both | 4-4 | 50.0 | 38.8 | 11.2 | +2.56 | 32.0 | 1.85 | 75.0 | keep collecting (8/30) |
| money_delta+sharp_gap | both | 6-8 | 42.9 | 35.9 | 6.9 | +4.67 | 33.3 | 1.91 | 78.6 | keep collecting (14/30) |
| follow_move+pin_value | both | 13-10 | 56.5 | 50.1 | 6.4 | +1.72 | 7.5 | -0.39 | 17.4 | keep collecting (23/30) |
| consensus_gap+pin_move | both | 8-4 | 66.7 | 56.8 | 9.8 | +2.76 | 23.0 | 0.49 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | both | 20-19 | 51.3 | 48.9 | 2.4 | -1.53 | -3.9 | 0.27 | 30.8 | no edge shown yet |
| money_level+pin_move | both | 6-8 | 42.9 | 51.4 | -8.6 | -3.18 | -22.7 | -0.25 | 28.6 | keep collecting (14/30) |
| money_level+pin_value | both | 10-8 | 55.6 | 51.3 | 4.2 | +0.92 | 5.1 | 0.37 | 33.3 | keep collecting (18/30) |
| pin_move+pin_value | both | 9-18 | 33.3 | 50.5 | -17.2 | -9.91 | -36.7 | 0.41 | 40.7 | keep collecting (27/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 52.0 | 11.6 | +2.31 | 21.0 | 0.79 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | both | 4-9 | 30.8 | 51.6 | -20.9 | -5.5 | -42.3 | 0.52 | 38.5 | keep collecting (13/30) |
| consensus_gap+money_delta | both | 1-1 | 50.0 | 39.1 | 10.9 | -0.09 | -4.5 | -0.85 | 50.0 | keep collecting (2/30) |
| consensus_gap+rlm_ratio | both | 4-0 | 100.0 | 39.3 | 60.7 | +12.04 | 301.0 | 0.15 | 50.0 | keep collecting (4/30) |
| money_delta+pin_value | both | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-3 | 25.0 | 54.8 | -29.8 | -2.0 | -50.0 | 0.8 | 50.0 | keep collecting (4/30) |
| pin_rlm+rlm_ratio | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.0 | -60.0 | -0.34 | 40.0 | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 1-8 | 11.1 | 40.2 | -29.1 | -7.0 | -77.8 | 0.08 | 44.4 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+sharp_gap | both | 3-11 | 21.4 | 46.9 | -25.5 | -8.98 | -64.2 | 0.11 | 35.7 | keep collecting (14/30) |
| money_delta+rlm_quiet | both | 3-3 | 50.0 | 36.0 | 14.0 | +2.56 | 42.6 | 1.97 | 66.7 | keep collecting (6/30) |
| consensus_gap+rlm_quiet | both | 4-1 | 80.0 | 45.7 | 34.3 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 51.9 | 2.6 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+pin_rlm | both | 1-5 | 16.7 | 38.9 | -22.2 | -4.0 | -66.7 | 0.13 | 33.3 | keep collecting (6/30) |
| pin_move+rlm_ratio | both | 1-2 | 33.3 | 35.0 | -1.6 | -1.0 | -33.3 | -1.43 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 2-4 | 33.3 | 50.5 | -17.1 | -2.21 | -36.8 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_value+rlm_quiet | both | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_rlm+rlm_quiet | both | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 38.2 | 11.8 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_moving+pin_rlm | both | 1-2 | 33.3 | 49.2 | -15.9 | -1.0 | -33.3 | -0.33 | 33.3 | keep collecting (3/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 27-53 | 33.8 | 31.8 | 2.0 | +10.68 | 13.3 | 0.44 | 37.5 | DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.82 | 16.4 | 0.2 | 40.0 | keep collecting (5/30) |
| rlm_quiet | total | 22-18 | 55.0 | 49.6 | 5.4 | +2.26 | 5.6 | 0.28 | 42.5 | no edge shown yet |
| pin_move | moneyline | 6-10 | 37.5 | 58.0 | -20.5 | -4.42 | -27.6 | 0.62 | 56.2 | keep collecting (16/30) |
| pin_move | spread | 7-13 | 35.0 | 49.3 | -14.3 | -6.68 | -33.4 | 0.15 | 25.0 | keep collecting (20/30) |
| pin_move | total | 12-16 | 42.9 | 50.1 | -7.2 | -5.0 | -17.9 | 0.25 | 46.4 | keep collecting (28/30) |
| money_delta | moneyline | 3-6 | 33.3 | 28.6 | 4.7 | +3.85 | 42.8 | 1.74 | 88.9 | keep collecting (9/30) |
| money_delta | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | keep collecting (3/30) |
| money_delta | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | keep collecting (4/30) |
| pin_rlm | moneyline | 0-8 | 0.0 | 39.3 | -39.3 | -8.0 | -100.0 | 0.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 363-314 | 53.6 | 48.8 | 4.9 | -15.55 | -2.3 | 0.01 | 40.6 | no edge shown yet |
| follow_move | spread | 271-252 | 51.8 | 50.4 | 1.4 | +1.62 | 0.3 | 0.0 | 31.0 | no edge shown yet |
| follow_move | total | 345-323 | 51.6 | 50.0 | 1.7 | -7.75 | -1.2 | 0.21 | 42.4 | no edge shown yet |
| rlm_ratio | moneyline | 14-24 | 36.8 | 30.8 | 6.0 | +20.42 | 53.7 | 0.13 | 42.1 | DROP: below break-even |
| rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio | total | 13-7 | 65.0 | 49.7 | 15.3 | +4.91 | 24.5 | 0.6 | 60.0 | keep collecting (20/30) |
| money_level | moneyline | 110-53 | 67.5 | 65.1 | 2.4 | -10.02 | -6.1 | -0.14 | 41.1 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 10-10 | 50.0 | 49.1 | 0.9 | -0.81 | -4.1 | 0.25 | 30.0 | keep collecting (20/30) |
| money_level | total | 69-58 | 54.3 | 50.3 | 4.0 | +4.57 | 3.6 | -0.06 | 37.8 | no edge shown yet |
| sharp_gap | moneyline | 79-69 | 53.4 | 48.3 | 5.1 | +16.59 | 11.2 | -0.18 | 39.2 | no edge shown yet |
| sharp_gap | spread | 7-13 | 35.0 | 49.3 | -14.3 | -6.65 | -33.2 | 0.65 | 45.0 | keep collecting (20/30) |
| sharp_gap | total | 62-53 | 53.9 | 50.0 | 3.9 | +3.57 | 3.1 | 0.3 | 39.1 | no edge shown yet |
| money_moving | moneyline | 56-44 | 56.0 | 48.3 | 7.7 | +26.98 | 27.0 | 0.39 | 51.0 | no edge shown yet |
| money_moving | spread | 7-8 | 46.7 | 50.2 | -3.5 | -1.59 | -10.6 | 0.6 | 33.3 | keep collecting (15/30) |
| money_moving | total | 51-36 | 58.6 | 50.0 | 8.7 | +10.7 | 12.3 | 0.3 | 41.4 | no edge shown yet |
| pin_value | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 2.8 | 100.0 | keep collecting (3/30) |
| pin_value | spread | 18-28 | 39.1 | 49.4 | -10.3 | -12.38 | -26.9 | 0.2 | 32.6 | DROP: below break-even |
| pin_value | total | 26-24 | 52.0 | 50.2 | 1.8 | -0.59 | -1.2 | -0.08 | 36.0 | no edge shown yet |
| book_lag | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 232-223 | 51.0 | 56.4 | -5.4 | -68.33 | -15.0 | 0.48 | 48.1 | no edge shown yet |
| consensus_gap | spread | 110-90 | 55.0 | 49.2 | 5.8 | +4.68 | 2.3 | 0.29 | 40.0 | no edge shown yet |
| consensus_gap | total | 141-141 | 50.0 | 50.0 | -0.0 | -14.03 | -5.0 | 0.52 | 47.5 | no edge shown yet |
| consensus_gap+money_level | moneyline | 47-21 | 69.1 | 67.6 | 1.5 | -3.02 | -4.4 | -0.13 | 42.6 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | moneyline | 27-53 | 33.8 | 31.8 | 2.0 | +10.68 | 13.3 | 0.44 | 37.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 14-24 | 36.8 | 30.8 | 6.0 | +20.42 | 53.7 | 0.13 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 38-28 | 57.6 | 46.1 | 11.5 | +21.69 | 32.9 | 0.05 | 36.4 | no edge shown yet |
| rlm_quiet+rlm_ratio | moneyline | 11-18 | 37.9 | 30.1 | 7.9 | +22.56 | 77.8 | 0.08 | 37.9 | keep collecting (29/30) |
| rlm_quiet+sharp_gap | moneyline | 12-20 | 37.5 | 29.9 | 7.6 | +21.6 | 67.5 | 0.14 | 37.5 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 14-24 | 36.8 | 30.8 | 6.0 | +20.42 | 53.7 | 0.13 | 42.1 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 48-26 | 64.9 | 60.4 | 4.4 | +10.29 | 13.9 | 0.99 | 52.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 16-8 | 66.7 | 55.4 | 11.3 | +8.72 | 36.3 | 0.97 | 54.2 | keep collecting (24/30) |
| consensus_gap+sharp_gap | moneyline | 26-16 | 61.9 | 58.2 | 3.7 | +3.25 | 7.7 | -0.11 | 40.5 | no edge shown yet |
| money_level+money_moving | moneyline | 35-16 | 68.6 | 59.7 | 9.0 | +3.97 | 7.8 | 0.45 | 51.0 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | moneyline | 60-30 | 66.7 | 60.5 | 6.2 | -2.35 | -2.6 | -0.27 | 36.7 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 33-30 | 52.4 | 42.9 | 9.5 | +30.6 | 48.6 | 0.45 | 52.4 | no edge shown yet |
| follow_move+money_level | moneyline | 49-14 | 77.8 | 66.0 | 11.8 | -0.74 | -1.2 | 0.17 | 41.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 29-21 | 58.0 | 46.6 | 11.4 | +23.84 | 47.7 | 0.57 | 46.0 | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 10-16 | 38.5 | 33.5 | 4.9 | +20.17 | 77.6 | 1.02 | 50.0 | keep collecting (26/30) |
| money_moving+rlm_ratio | moneyline | 11-11 | 50.0 | 30.5 | 19.5 | +26.09 | 118.6 | 1.46 | 63.6 | keep collecting (22/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| money_level+pin_rlm | moneyline | 0-3 | 0.0 | 57.1 | -57.1 | -3.0 | -100.0 | 1.07 | 66.7 | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 3-6 | 33.3 | 33.3 | -0.0 | -2.14 | -23.8 | 0.31 | 55.6 | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 39.3 | -39.3 | -4.0 | -100.0 | -0.42 | 50.0 | keep collecting (4/30) |
| pin_rlm+sharp_gap | moneyline | 0-8 | 0.0 | 39.3 | -39.3 | -8.0 | -100.0 | 0.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-6 | 33.3 | 28.6 | 4.7 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 3-6 | 33.3 | 28.6 | 4.7 | +3.85 | 42.8 | 1.74 | 88.9 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-2 | 33.3 | 28.6 | 4.7 | +3.2 | 106.7 | 1.6 | 100.0 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-2 | 50.0 | 28.6 | 21.4 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-2 | 50.0 | 28.6 | 21.4 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 2-2 | 50.0 | 28.6 | 21.4 | +2.65 | 66.3 | 2.95 | 100.0 | keep collecting (4/30) |
| consensus_gap+rlm_quiet | moneyline | 4-1 | 80.0 | 45.7 | 34.3 | +11.57 | 231.4 | 1.18 | 80.0 | keep collecting (5/30) |
| follow_move+pin_move | moneyline | 3-4 | 42.9 | 53.1 | -10.2 | -0.39 | -5.6 | -0.23 | 42.9 | keep collecting (7/30) |
| money_level+pin_move | moneyline | 1-2 | 33.3 | 57.1 | -23.8 | -1.83 | -60.9 | -0.83 | 33.3 | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 37.2 | -37.2 | -5.0 | -100.0 | 0.16 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -2.15 | 0.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 1-5 | 16.7 | 42.9 | -26.2 | -4.83 | -80.5 | -0.57 | 33.3 | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | moneyline | 3-1 | 75.0 | 71.4 | 3.6 | +1.35 | 33.7 | 0.97 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | moneyline | 2-0 | 100.0 | 28.6 | 71.4 | +10.26 | 513.0 | -0.2 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 28.6 | -28.6 | -2.0 | -100.0 | -1.6 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_value | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | 4.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 28.6 | -28.6 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.4 | -71.4 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | spread | 7-4 | 63.6 | 49.0 | 14.7 | +2.43 | 22.1 | 0.45 | 27.3 | keep collecting (11/30) |
| follow_move+money_moving | spread | 4-3 | 57.1 | 50.3 | 6.8 | +0.72 | 10.3 | 1.0 | 28.6 | keep collecting (7/30) |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 5-5 | 50.0 | 49.1 | 0.9 | -0.47 | -4.7 | 0.9 | 40.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 4-5 | 44.4 | 49.2 | -4.8 | -1.33 | -14.8 | 0.67 | 33.3 | keep collecting (9/30) |
| money_level+rlm_ratio | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.65 | -21.5 | 0.53 | 35.3 | keep collecting (17/30) |
| money_moving+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 2.5 | 50.0 | keep collecting (2/30) |
| money_moving+sharp_gap | spread | 4-7 | 36.4 | 49.8 | -13.4 | -3.33 | -30.3 | 0.82 | 45.5 | keep collecting (11/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.0 | -33.3 | 1.67 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.29 | -4.9 | -0.5 | 0.0 | keep collecting (6/30) |
| pin_move+pin_value | spread | 2-7 | 22.2 | 48.7 | -26.5 | -5.32 | -59.1 | 0.44 | 33.3 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 9-9 | 50.0 | 48.5 | 1.5 | -1.42 | -7.9 | 0.17 | 22.2 | keep collecting (18/30) |
| follow_move+pin_move | spread | 4-5 | 44.4 | 49.2 | -4.8 | -1.3 | -14.5 | -0.11 | 11.1 | keep collecting (9/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 48.9 | 1.1 | -0.32 | -8.0 | 0.0 | 0.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 4-6 | 40.0 | 50.0 | -10.0 | -2.58 | -25.8 | 1.0 | 50.0 | keep collecting (10/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 48.9 | 26.1 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.15 | -38.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 1-4 | 20.0 | 49.5 | -29.5 | -3.15 | -63.1 | 0.4 | 40.0 | keep collecting (5/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.82 | 16.4 | 0.2 | 40.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | spread | 1-2 | 33.3 | 47.7 | -14.4 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.85 | 84.7 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+sharp_gap | spread | 1-2 | 33.3 | 47.7 | -14.4 | -1.15 | -38.4 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level+pin_value | spread | 2-3 | 40.0 | 49.5 | -9.5 | -1.2 | -24.0 | 0.0 | 20.0 | keep collecting (5/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.2 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 3-0 | 100.0 | 50.8 | 49.2 | +2.87 | 95.7 | 0.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+sharp_gap | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.7 | 52.3 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 52.3 | -2.3 | -0.09 | -4.5 | 1.0 | 50.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |
| follow_move+money_level | total | 31-17 | 64.6 | 50.3 | 14.3 | +11.17 | 23.3 | 0.31 | 50.0 | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 31-23 | 57.4 | 50.0 | 7.4 | +5.42 | 10.0 | 0.5 | 48.1 | no edge shown yet |
| money_level+sharp_gap | total | 39-29 | 57.4 | 50.3 | 7.1 | +6.4 | 9.4 | 0.15 | 41.2 | no edge shown yet |
| follow_move+money_moving | total | 21-14 | 60.0 | 49.9 | 10.1 | +5.22 | 14.9 | 0.6 | 51.4 | no edge shown yet |
| money_level+money_moving | total | 28-16 | 63.6 | 50.3 | 13.3 | +9.49 | 21.6 | 0.14 | 45.5 | no edge shown yet |
| follow_move+rlm_quiet | total | 22-18 | 55.0 | 49.6 | 5.4 | +2.26 | 5.6 | 0.28 | 42.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-7 | 65.0 | 49.7 | 15.3 | +4.91 | 24.5 | 0.6 | 60.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 49.6 | 17.1 | +3.32 | 27.6 | 0.25 | 50.0 | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 10-8 | 55.6 | 49.6 | 5.9 | +1.18 | 6.5 | 0.39 | 38.9 | keep collecting (18/30) |
| rlm_ratio+sharp_gap | total | 13-7 | 65.0 | 49.7 | 15.3 | +4.91 | 24.5 | 0.6 | 60.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | total | 7-5 | 58.3 | 49.6 | 8.8 | +1.45 | 12.1 | 0.25 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 49.6 | 17.1 | +1.64 | 27.3 | 1.0 | 66.7 | keep collecting (6/30) |
| money_moving+sharp_gap | total | 30-17 | 63.8 | 50.0 | 13.8 | +10.32 | 21.9 | 0.34 | 42.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 7-10 | 41.2 | 50.1 | -8.9 | -3.59 | -21.1 | 0.53 | 47.1 | keep collecting (17/30) |
| consensus_gap+follow_move | total | 26-15 | 63.4 | 49.9 | 13.5 | +8.41 | 20.5 | 1.22 | 63.4 | no edge shown yet |
| consensus_gap+money_level | total | 8-11 | 42.1 | 50.4 | -8.3 | -3.88 | -20.4 | 0.0 | 21.1 | keep collecting (19/30) |
| consensus_gap+sharp_gap | total | 7-11 | 38.9 | 50.1 | -11.3 | -4.75 | -26.4 | 0.11 | 33.3 | keep collecting (18/30) |
| follow_move+money_delta | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | total | 1-1 | 50.0 | 49.6 | 0.4 | -0.09 | -4.5 | 1.5 | 100.0 | keep collecting (2/30) |
| money_delta+money_moving | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+rlm_ratio | total | 1-2 | 33.3 | 49.6 | -16.2 | -1.09 | -36.4 | 1.0 | 66.7 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-2 | 50.0 | 49.6 | 0.4 | -0.18 | -4.5 | 2.75 | 75.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+rlm_ratio | total | 4-3 | 57.1 | 49.8 | 7.3 | +0.64 | 9.1 | 1.43 | 85.7 | keep collecting (7/30) |
| follow_move+pin_value | total | 10-7 | 58.8 | 50.2 | 8.6 | +2.02 | 11.9 | -0.35 | 23.5 | keep collecting (17/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.2 | 24.8 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | total | 11-9 | 55.0 | 50.2 | 4.8 | +0.89 | 4.4 | 0.15 | 35.0 | keep collecting (20/30) |
| money_level+pin_move | total | 2-5 | 28.6 | 50.4 | -21.9 | -3.14 | -44.8 | -0.14 | 28.6 | keep collecting (7/30) |
| money_level+pin_value | total | 8-4 | 66.7 | 50.4 | 16.3 | +3.12 | 26.0 | 0.42 | 33.3 | keep collecting (12/30) |
| pin_move+pin_value | total | 7-10 | 41.2 | 50.2 | -9.0 | -3.59 | -21.1 | 0.29 | 41.2 | keep collecting (17/30) |
| consensus_gap+money_delta | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.54 | -11.9 | 1.0 | 61.5 | keep collecting (13/30) |
| consensus_gap+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+pin_value | total | 1-0 | 100.0 | 49.6 | 50.4 | +0.91 | 90.9 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 6-1 | 85.7 | 49.8 | 35.9 | +4.46 | 63.7 | 0.71 | 57.1 | keep collecting (7/30) |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 3-4 | 42.9 | 50.3 | -7.5 | -1.35 | -19.3 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+sharp_gap | total | 0-5 | 0.0 | 50.4 | -50.4 | -5.0 | -100.0 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-3 | 0.0 | 50.1 | -50.1 | -3.0 | -100.0 | -0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | total | 1-2 | 33.3 | 50.1 | -16.8 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 49.6 | -49.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 451-645 | 41.1 | 41.2 | -0.0 | -75.52 | -6.9 |  |  | DROP: below break-even |
| pin_move | both | 886-866 | 50.6 | 49.3 | 1.2 | -5.52 | -0.3 |  |  | DROP: below break-even |
| money_delta | both | 477-599 | 44.3 | 43.5 | 0.8 | -41.57 | -3.9 |  |  | DROP: below break-even |
| pin_rlm | both | 223-296 | 43.0 | 40.6 | 2.3 | -8.17 | -1.6 |  |  | DROP: below break-even |
| follow_move | both | 1381-1360 | 50.4 | 49.6 | 0.8 | -118.07 | -4.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 318-422 | 43.0 | 41.5 | 1.4 | -27.06 | -3.7 |  |  | DROP: below break-even |
| money_level | both | 1815-1378 | 56.8 | 55.7 | 1.1 | -136.29 | -4.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 1449-1591 | 47.7 | 48.1 | -0.4 | -213.94 | -7.0 |  |  | DROP: below break-even |
| money_moving | both | 1454-1588 | 47.8 | 48.3 | -0.5 | -215.26 | -7.1 |  |  | DROP: below break-even |
| pin_value | both | 615-576 | 51.6 | 49.2 | 2.4 | +8.98 | 0.8 |  |  | no edge shown yet |
| consensus_gap | both | 530-426 | 55.4 | 54.1 | 1.3 | -34.56 | -3.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | both | 658-634 | 50.9 | 49.3 | 1.7 | +12.45 | 1.0 |  |  | no edge shown yet |
| money_delta+money_moving | both | 357-489 | 42.2 | 42.3 | -0.1 | -44.11 | -5.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 355-483 | 42.4 | 42.2 | 0.2 | -39.76 | -4.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 1406-1548 | 47.6 | 48.1 | -0.5 | -204.22 | -6.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | both | 372-208 | 64.1 | 61.4 | 2.8 | -3.13 | -0.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_quiet | both | 451-645 | 41.1 | 41.2 | -0.0 | -75.52 | -6.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | both | 235-270 | 46.5 | 42.6 | 4.0 | +31.2 | 6.2 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 175-122 | 58.9 | 55.2 | 3.7 | -0.74 | -0.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_level | both | 732-537 | 57.7 | 56.2 | 1.5 | -39.56 | -3.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+money_moving | both | 922-802 | 53.5 | 53.2 | 0.2 | -97.51 | -5.7 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 917-801 | 53.4 | 53.1 | 0.3 | -98.37 | -5.7 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 221-207 | 51.6 | 52.0 | -0.4 | -19.79 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 131-100 | 56.7 | 53.3 | 3.4 | +12.82 | 5.6 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 161-148 | 52.1 | 48.5 | 3.6 | +13.98 | 4.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | both | 221-209 | 51.4 | 51.4 | -0.1 | -19.14 | -4.5 |  |  | no edge shown yet |
| follow_move+money_moving | both | 701-758 | 48.0 | 47.9 | 0.2 | -71.18 | -4.9 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 224-172 | 56.6 | 49.9 | 6.7 | +38.15 | 9.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | both | 698-765 | 47.7 | 47.7 | 0.0 | -75.86 | -5.2 |  |  | DROP: below break-even |
| money_level+pin_move | both | 439-381 | 53.5 | 53.6 | -0.0 | -29.33 | -3.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 308-286 | 51.9 | 50.4 | 1.5 | -17.7 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_move | both | 465-491 | 48.6 | 47.7 | 1.0 | -6.82 | -0.7 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 278-276 | 50.2 | 48.6 | 1.5 | -3.32 | -0.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 284-256 | 52.6 | 49.9 | 2.7 | -2.19 | -0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 458-500 | 47.8 | 47.5 | 0.3 | -18.98 | -2.0 |  |  | DROP: below break-even |
| pin_value+sharp_gap | both | 282-284 | 49.8 | 48.7 | 1.1 | -7.88 | -1.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 237-318 | 42.7 | 43.3 | -0.6 | -49.45 | -8.9 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 161-188 | 46.1 | 44.4 | 1.7 | -5.04 | -1.4 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 142-212 | 40.1 | 40.3 | -0.2 | -31.88 | -9.0 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | both | 318-422 | 43.0 | 41.5 | 1.4 | -27.06 | -3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | both | 251-352 | 41.6 | 40.6 | 1.0 | -21.19 | -3.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 312-411 | 43.2 | 41.6 | 1.5 | -22.72 | -3.1 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 207-306 | 40.4 | 39.5 | 0.9 | -16.06 | -3.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 251-357 | 41.3 | 40.6 | 0.7 | -25.57 | -4.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 318-422 | 43.0 | 41.5 | 1.4 | -27.06 | -3.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | both | 107-128 | 45.5 | 46.9 | -1.4 | -24.35 | -10.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 30-51 | 37.0 | 39.5 | -2.5 | -21.41 | -26.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | both | 30-28 | 51.7 | 39.7 | 12.0 | +1.94 | 3.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 154-230 | 40.1 | 41.1 | -1.0 | -38.82 | -10.1 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 24-31 | 43.6 | 40.3 | 3.4 | -6.15 | -11.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 51-49 | 51.0 | 46.1 | 4.9 | -1.22 | -1.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 220-285 | 43.6 | 40.7 | 2.9 | -0.34 | -0.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 223-296 | 43.0 | 40.6 | 2.3 | -8.17 | -1.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm_ratio | both | 84-92 | 47.7 | 46.5 | 1.2 | -13.1 | -7.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 53-48 | 52.5 | 40.3 | 12.1 | +26.84 | 26.6 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 187-215 | 46.5 | 41.3 | 5.2 | +32.59 | 8.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 110-162 | 40.4 | 40.1 | 0.3 | -22.81 | -8.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 214-235 | 47.7 | 42.4 | 5.2 | +35.85 | 8.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 189-200 | 48.6 | 42.9 | 5.7 | +40.64 | 10.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 125-161 | 43.7 | 39.2 | 4.5 | +27.98 | 9.8 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 187-215 | 46.5 | 41.3 | 5.2 | +32.59 | 8.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 102-85 | 54.5 | 47.0 | 7.5 | +28.37 | 15.2 |  |  | no edge shown yet |
| pin_value+rlm_quiet | both | 66-62 | 51.6 | 48.3 | 3.3 | +8.59 | 6.7 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 55-40 | 57.9 | 47.9 | 10.0 | +10.64 | 11.2 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 58-53 | 52.3 | 46.3 | 6.0 | +1.09 | 1.0 |  |  | no edge shown yet |
| rlm_quiet | moneyline | 135-333 | 28.8 | 29.2 | -0.4 | -56.06 | -12.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 101-103 | 49.5 | 51.2 | -1.7 | -9.06 | -4.4 |  |  | no edge shown yet |
| rlm_quiet | total | 215-209 | 50.7 | 49.6 | 1.1 | -10.4 | -2.5 |  |  | no edge shown yet |
| pin_move | moneyline | 217-228 | 48.8 | 47.0 | 1.8 | +22.91 | 5.1 |  |  | DROP: below break-even |
| pin_move | spread | 325-311 | 51.1 | 50.3 | 0.8 | -14.37 | -2.3 |  |  | no edge shown yet |
| pin_move | total | 344-327 | 51.3 | 50.0 | 1.3 | -14.06 | -2.1 |  |  | no edge shown yet |
| money_delta | moneyline | 113-248 | 31.3 | 30.4 | 0.9 | -23.29 | -6.5 |  |  | DROP: below break-even |
| money_delta | spread | 149-163 | 47.8 | 50.7 | -2.9 | -27.47 | -8.8 |  |  | DROP: below break-even |
| money_delta | total | 215-188 | 53.3 | 49.7 | 3.7 | +9.18 | 2.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 66-173 | 27.6 | 29.8 | -2.2 | -29.15 | -12.2 |  |  | DROP: below break-even |
| pin_rlm | spread | 42-31 | 57.5 | 50.6 | 6.9 | +7.09 | 9.7 |  |  | no edge shown yet |
| pin_rlm | total | 115-92 | 55.6 | 49.6 | 5.9 | +13.89 | 6.7 |  |  | no edge shown yet |
| follow_move | moneyline | 475-498 | 48.8 | 48.7 | 0.2 | -85.51 | -8.8 |  |  | DROP: below break-even |
| follow_move | spread | 402-389 | 50.8 | 50.3 | 0.5 | -19.04 | -2.4 |  |  | no edge shown yet |
| follow_move | total | 504-473 | 51.6 | 50.0 | 1.6 | -13.51 | -1.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 87-217 | 28.6 | 29.6 | -1.0 | -34.06 | -11.2 |  |  | DROP: below break-even |
| rlm_ratio | spread | 53-50 | 51.5 | 50.7 | 0.8 | -1.57 | -1.5 |  |  | no edge shown yet |
| rlm_ratio | total | 178-155 | 53.5 | 49.6 | 3.8 | +8.57 | 2.6 |  |  | no edge shown yet |
| money_level | moneyline | 730-321 | 69.5 | 67.5 | 2.0 | -55.13 | -5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 527-478 | 52.4 | 49.5 | 2.9 | -3.1 | -0.3 |  |  | no edge shown yet |
| money_level | total | 558-579 | 49.1 | 50.3 | -1.2 | -78.06 | -6.9 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 412-556 | 42.6 | 44.2 | -1.6 | -120.16 | -12.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 492-496 | 49.8 | 49.8 | -0.0 | -51.48 | -5.2 |  |  | DROP: below break-even |
| sharp_gap | total | 545-539 | 50.3 | 49.9 | 0.4 | -42.3 | -3.9 |  |  | no edge shown yet |
| money_moving | moneyline | 416-548 | 43.2 | 44.8 | -1.6 | -117.52 | -12.2 |  |  | DROP: below break-even |
| money_moving | spread | 496-492 | 50.2 | 49.9 | 0.3 | -43.81 | -4.4 |  |  | no edge shown yet |
| money_moving | total | 542-548 | 49.7 | 49.9 | -0.2 | -53.94 | -4.9 |  |  | DROP: below break-even |
| pin_value | moneyline | 26-60 | 30.2 | 38.5 | -8.3 | +4.43 | 5.2 |  |  | DROP: below break-even |
| pin_value | spread | 272-246 | 52.5 | 50.0 | 2.5 | -9.69 | -1.9 |  |  | no edge shown yet |
| pin_value | total | 317-270 | 54.0 | 50.1 | 3.9 | +14.24 | 2.4 |  |  | no edge shown yet |
| consensus_gap | moneyline | 288-234 | 55.2 | 57.5 | -2.4 | -55.59 | -10.6 |  |  | no edge shown yet |
| consensus_gap | spread | 100-83 | 54.6 | 49.7 | 4.9 | +3.25 | 1.8 |  |  | no edge shown yet |
| consensus_gap | total | 142-109 | 56.6 | 50.1 | 6.4 | +17.78 | 7.1 |  |  | no edge shown yet |
| consensus_gap+money_level | moneyline | 240-100 | 70.6 | 69.4 | 1.2 | -10.53 | -3.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+pin_move | moneyline | 176-182 | 49.2 | 46.9 | 2.3 | +23.66 | 6.6 |  |  | no edge shown yet |
| follow_move+rlm_quiet | moneyline | 135-333 | 28.8 | 29.2 | -0.4 | -56.06 | -12.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_quiet | moneyline | 72-112 | 39.1 | 29.3 | 9.8 | +38.3 | 20.8 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 92-72 | 56.1 | 59.4 | -3.3 | -24.04 | -14.7 |  |  | no edge shown yet |
| follow_move+money_level | moneyline | 302-139 | 68.5 | 67.6 | 0.9 | -31.54 | -7.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 389-531 | 42.3 | 44.1 | -1.8 | -110.37 | -12.0 |  |  | DROP: below break-even |
| follow_move+money_moving | moneyline | 201-285 | 41.4 | 43.6 | -2.2 | -54.75 | -11.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 195-284 | 40.7 | 42.9 | -2.2 | -54.2 | -11.3 |  |  | DROP: below break-even |
| money_level+money_moving | moneyline | 279-169 | 62.3 | 62.9 | -0.6 | -44.05 | -9.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 273-168 | 61.9 | 62.5 | -0.6 | -45.82 | -10.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+rlm_ratio | moneyline | 87-217 | 28.6 | 29.6 | -1.0 | -34.06 | -11.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+rlm_quiet | moneyline | 74-193 | 27.7 | 28.9 | -1.2 | -25.28 | -9.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 85-210 | 28.8 | 29.6 | -0.8 | -30.08 | -10.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | moneyline | 69-181 | 27.6 | 28.6 | -1.0 | -18.36 | -7.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 76-192 | 28.4 | 28.7 | -0.4 | -21.8 | -8.1 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 87-217 | 28.6 | 29.6 | -1.0 | -34.06 | -11.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 106-117 | 47.5 | 53.9 | -6.4 | -31.49 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 6-36 | 14.3 | 29.6 | -15.3 | -27.97 | -66.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| consensus_gap+rlm_ratio | moneyline | 6-22 | 21.4 | 28.6 | -7.2 | -13.49 | -48.2 |  |  | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 103-117 | 46.8 | 52.9 | -6.1 | -31.45 | -14.3 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.2 | -4.2 | -10.3 | -38.1 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | moneyline | 10-18 | 35.7 | 36.2 | -0.5 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | moneyline | 65-165 | 28.3 | 29.7 | -1.4 | -22.45 | -9.8 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 66-173 | 27.6 | 29.8 | -2.2 | -29.15 | -12.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 14-27 | 34.1 | 39.0 | -4.9 | +5.94 | 14.5 |  |  | DROP: below break-even |
| money_level+rlm_ratio | moneyline | 13-28 | 31.7 | 34.9 | -3.1 | -13.69 | -33.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 55-34 | 61.8 | 58.4 | 3.4 | +11.86 | 13.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | moneyline | 111-68 | 62.0 | 65.9 | -3.9 | -11.8 | -6.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_delta | moneyline | 17-33 | 34.0 | 30.3 | 3.7 | +9.66 | 19.3 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 59-145 | 28.9 | 31.5 | -2.6 | -39.9 | -19.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | moneyline | 58-114 | 33.7 | 29.8 | 3.9 | +15.03 | 8.7 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 99-229 | 30.2 | 30.0 | 0.2 | -19.54 | -6.0 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 35-70 | 33.3 | 31.0 | 2.3 | -1.98 | -1.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 34-101 | 25.2 | 30.2 | -5.0 | -31.48 | -23.3 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 47-120 | 28.1 | 29.4 | -1.2 | -27.6 | -16.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 46-127 | 26.6 | 30.3 | -3.7 | -34.99 | -20.2 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 100-226 | 30.7 | 29.9 | 0.8 | -15.5 | -4.8 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 94-140 | 40.2 | 40.3 | -0.1 | +7.26 | 3.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 57-112 | 33.7 | 30.1 | 3.6 | +14.87 | 8.8 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 50-88 | 36.2 | 30.1 | 6.1 | +25.11 | 18.2 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 91-145 | 38.6 | 39.7 | -1.1 | +2.7 | 1.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 47-96 | 32.9 | 28.6 | 4.3 | +21.06 | 14.7 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 58-114 | 33.7 | 29.8 | 3.9 | +15.03 | 8.7 |  |  | DROP: below break-even |
| follow_move+pin_value | moneyline | 5-13 | 27.8 | 42.9 | -15.1 | +1.94 | 10.8 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | moneyline | 3-8 | 27.3 | 28.6 | -1.3 | +5.6 | 50.9 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 21-29 | 42.0 | 35.4 | 6.6 | -3.21 | -6.4 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 8-13 | 38.1 | 61.2 | -23.1 | -8.06 | -38.4 |  |  | keep collecting (21/30) |
| pin_move+pin_value | moneyline | 8-17 | 32.0 | 44.0 | -12.0 | -8.13 | -32.5 |  |  | keep collecting (25/30) |
| money_delta+pin_value | moneyline | 7-20 | 25.9 | 28.6 | -2.7 | +8.38 | 31.0 |  |  | keep collecting (27/30) |
| money_moving+pin_value | moneyline | 13-35 | 27.1 | 34.8 | -7.7 | +3.14 | 6.5 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 13-37 | 26.0 | 36.3 | -10.3 | +1.14 | 2.3 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 3-16 | 15.8 | 28.6 | -12.8 | -11.36 | -59.8 |  |  | keep collecting (19/30) |
| pin_value+rlm_ratio | moneyline | 2-7 | 22.2 | 28.6 | -6.4 | -4.0 | -44.4 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 220-202 | 52.1 | 50.5 | 1.7 | -0.02 | -0.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 490-490 | 50.0 | 49.8 | 0.2 | -47.22 | -4.8 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 101-103 | 49.5 | 51.2 | -1.7 | -9.06 | -4.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | spread | 384-360 | 51.6 | 49.6 | 2.0 | -13.58 | -1.8 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 385-365 | 51.3 | 49.6 | 1.8 | -17.74 | -2.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 56-60 | 48.3 | 51.2 | -3.0 | -7.92 | -6.8 |  |  | no edge shown yet |
| consensus_gap+pin_value | spread | 71-60 | 54.2 | 49.8 | 4.4 | +1.28 | 1.0 |  |  | no edge shown yet |
| follow_move+money_level | spread | 181-157 | 53.6 | 49.9 | 3.6 | +8.59 | 2.5 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 194-176 | 52.4 | 50.3 | 2.2 | +1.31 | 0.4 |  |  | no edge shown yet |
| follow_move+sharp_gap | spread | 192-180 | 51.6 | 50.2 | 1.4 | -4.51 | -1.2 |  |  | no edge shown yet |
| money_level+pin_move | spread | 158-139 | 53.2 | 49.9 | 3.3 | +3.83 | 1.3 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 169-153 | 52.5 | 50.2 | 2.3 | -0.24 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 167-154 | 52.0 | 50.2 | 1.8 | -3.05 | -1.0 |  |  | no edge shown yet |
| money_delta+money_level | spread | 46-52 | 46.9 | 50.2 | -3.3 | -10.53 | -10.7 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 94-110 | 46.1 | 50.6 | -4.5 | -25.06 | -12.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 91-108 | 45.7 | 50.6 | -4.8 | -25.74 | -12.9 |  |  | DROP: below break-even |
| consensus_gap+money_level | spread | 47-37 | 56.0 | 49.2 | 6.7 | +3.49 | 4.2 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 45-42 | 51.7 | 49.7 | 2.0 | -3.11 | -3.6 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 46-42 | 52.3 | 49.7 | 2.6 | -2.28 | -2.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 128-113 | 53.1 | 49.5 | 3.6 | -2.41 | -1.0 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 124-120 | 50.8 | 49.9 | 1.0 | -12.42 | -5.1 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 125-121 | 50.8 | 49.8 | 1.0 | -12.59 | -5.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 64-68 | 48.5 | 51.0 | -2.5 | -9.09 | -6.9 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 53-50 | 51.5 | 50.7 | 0.8 | -1.57 | -1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 20-27 | 42.6 | 51.0 | -8.5 | -8.78 | -18.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 53-50 | 51.5 | 50.7 | 0.8 | -1.57 | -1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | spread | 53-50 | 51.5 | 50.7 | 0.8 | -1.57 | -1.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_value | spread | 82-54 | 60.3 | 50.4 | 9.9 | +18.04 | 13.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+pin_value | spread | 120-105 | 53.3 | 50.4 | 3.0 | -0.11 | -0.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 33-30 | 52.4 | 50.2 | 2.2 | -1.32 | -2.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | spread | 27-14 | 65.9 | 50.1 | 15.8 | +9.38 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | spread | 7-5 | 58.3 | 51.5 | 6.8 | +1.09 | 9.1 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | spread | 16-17 | 48.5 | 51.6 | -3.1 | -2.89 | -8.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 28-31 | 47.5 | 51.2 | -3.7 | -5.05 | -8.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 32-33 | 49.2 | 51.2 | -2.0 | -3.71 | -5.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | spread | 15-13 | 53.6 | 51.5 | 2.1 | +0.76 | 2.7 |  |  | keep collecting (28/30) |
| rlm_quiet+sharp_gap | spread | 30-34 | 46.9 | 51.2 | -4.3 | -6.53 | -10.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 11-8 | 57.9 | 50.8 | 7.1 | +1.56 | 8.2 |  |  | keep collecting (19/30) |
| money_delta+pin_move | spread | 49-50 | 49.5 | 50.9 | -1.4 | -5.6 | -5.7 |  |  | no edge shown yet |
| money_delta+pin_value | spread | 42-31 | 57.5 | 50.7 | 6.9 | +6.01 | 8.2 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 42-31 | 57.5 | 50.6 | 6.9 | +7.09 | 9.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 42-31 | 57.5 | 50.6 | 6.9 | +7.09 | 9.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | spread | 16-11 | 59.3 | 50.6 | 8.7 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| pin_rlm+sharp_gap | spread | 42-31 | 57.5 | 50.6 | 6.9 | +7.09 | 9.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+rlm_ratio | spread | 5-1 | 83.3 | 51.5 | 31.8 | +3.31 | 55.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | spread | 31-29 | 51.7 | 50.3 | 1.4 | -0.69 | -1.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 39-29 | 57.4 | 50.6 | 6.8 | +6.46 | 9.5 |  |  | no edge shown yet |
| pin_value+rlm_ratio | spread | 13-7 | 65.0 | 50.7 | 14.3 | +4.47 | 22.3 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 32-23 | 58.2 | 50.6 | 7.6 | +6.19 | 11.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | spread | 20-16 | 55.6 | 51.0 | 4.5 | +2.16 | 6.0 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 12-8 | 60.0 | 51.4 | 8.6 | +3.02 | 15.1 |  |  | keep collecting (20/30) |
| pin_rlm+rlm_ratio | spread | 32-23 | 58.2 | 50.6 | 7.6 | +6.19 | 11.3 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 22-14 | 61.1 | 50.1 | 11.0 | +5.95 | 16.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 6-6 | 50.0 | 50.4 | -0.4 | -0.79 | -6.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 164-150 | 52.2 | 49.7 | 2.6 | +0.48 | 0.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 164-149 | 52.4 | 49.7 | 2.7 | +1.48 | 0.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | total | 527-527 | 50.0 | 49.9 | 0.1 | -46.63 | -4.4 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | total | 215-209 | 50.7 | 49.6 | 1.1 | -10.4 | -2.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+follow_move | total | 56-36 | 60.9 | 50.1 | 10.7 | +13.92 | 15.1 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | total | 85-71 | 54.5 | 50.4 | 4.1 | +3.91 | 2.5 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 70-48 | 59.3 | 50.1 | 9.3 | +14.82 | 12.6 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pin_move | total | 43-36 | 54.4 | 50.1 | 4.3 | +2.29 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 76-61 | 55.5 | 50.1 | 5.4 | +6.76 | 4.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 72-50 | 59.0 | 50.1 | 9.0 | +14.6 | 12.0 |  |  | no edge shown yet |
| follow_move+money_level | total | 249-241 | 50.8 | 50.3 | 0.5 | -16.61 | -3.4 |  |  | no edge shown yet |
| follow_move+money_moving | total | 306-297 | 50.7 | 49.9 | 0.8 | -17.74 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_move | total | 262-250 | 51.2 | 50.0 | 1.2 | -11.2 | -2.2 |  |  | no edge shown yet |
| follow_move+pin_value | total | 137-105 | 56.6 | 50.1 | 6.5 | +18.17 | 7.5 |  |  | no edge shown yet |
| follow_move+sharp_gap | total | 311-301 | 50.8 | 49.9 | 0.9 | -17.15 | -2.8 |  |  | no edge shown yet |
| money_level+money_moving | total | 259-273 | 48.7 | 50.2 | -1.6 | -39.88 | -7.5 |  |  | DROP: below break-even |
| money_level+pin_move | total | 170-174 | 49.4 | 50.3 | -0.9 | -21.37 | -6.2 |  |  | no edge shown yet |
| money_level+pin_value | total | 172-160 | 51.8 | 50.4 | 1.4 | -7.23 | -2.2 |  |  | no edge shown yet |
| money_level+sharp_gap | total | 259-268 | 49.1 | 50.2 | -1.1 | -34.81 | -6.6 |  |  | no edge shown yet |
| money_moving+pin_move | total | 202-198 | 50.5 | 49.9 | 0.6 | -13.85 | -3.5 |  |  | no edge shown yet |
| money_moving+pin_value | total | 141-121 | 53.8 | 50.0 | 3.8 | +5.96 | 2.3 |  |  | no edge shown yet |
| pin_move+pin_value | total | 156-134 | 53.8 | 50.1 | 3.7 | +6.05 | 2.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 200-201 | 49.9 | 49.9 | -0.0 | -18.63 | -4.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 144-126 | 53.3 | 50.0 | 3.3 | +3.57 | 1.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 114-105 | 52.1 | 49.7 | 2.4 | -0.46 | -0.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 77-68 | 53.1 | 49.7 | 3.4 | +2.55 | 1.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 67-61 | 52.3 | 49.6 | 2.8 | +0.77 | 0.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 107-98 | 52.2 | 49.6 | 2.6 | +0.82 | 0.4 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 178-155 | 53.5 | 49.6 | 3.8 | +8.57 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+rlm_ratio | total | 88-76 | 53.7 | 49.6 | 4.0 | +4.95 | 3.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 145-126 | 53.5 | 49.6 | 3.9 | +7.8 | 2.9 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 174-151 | 53.5 | 49.6 | 3.9 | +8.93 | 2.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 123-112 | 52.3 | 49.6 | 2.8 | +1.54 | 0.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 145-131 | 52.5 | 49.6 | 2.9 | +2.76 | 1.0 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | total | 178-155 | 53.5 | 49.6 | 3.8 | +8.57 | 2.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | total | 25-7 | 78.1 | 49.8 | 28.3 | +15.62 | 48.8 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 17-10 | 63.0 | 49.6 | 13.3 | +5.47 | 20.3 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | total | 19-5 | 79.2 | 49.7 | 29.5 | +12.12 | 50.5 |  |  | keep collecting (24/30) |
| money_delta+pin_value | total | 53-34 | 60.9 | 49.7 | 11.2 | +13.98 | 16.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | total | 47-37 | 56.0 | 49.6 | 6.3 | +5.88 | 7.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | total | 40-26 | 60.6 | 49.7 | 10.9 | +10.17 | 15.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | total | 97-78 | 55.4 | 49.6 | 5.8 | +11.38 | 6.5 |  |  | no edge shown yet |
| money_delta+money_level | total | 40-47 | 46.0 | 49.8 | -3.9 | -10.61 | -12.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | total | 56-45 | 55.4 | 49.6 | 5.9 | +6.51 | 6.4 |  |  | no edge shown yet |
| money_level+pin_rlm | total | 19-17 | 52.8 | 49.7 | 3.1 | +0.42 | 1.2 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 40-35 | 53.3 | 49.8 | 3.5 | +1.28 | 1.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 113-89 | 55.9 | 49.6 | 6.3 | +15.03 | 7.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 115-92 | 55.6 | 49.6 | 5.9 | +13.89 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 100-83 | 54.6 | 49.6 | 5.0 | +9.07 | 5.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 97-78 | 55.4 | 49.6 | 5.8 | +11.38 | 6.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 115-92 | 55.6 | 49.6 | 5.9 | +13.89 | 6.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 66-57 | 53.7 | 49.6 | 4.1 | +3.9 | 3.2 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 11-5 | 68.8 | 49.7 | 19.1 | +4.94 | 30.9 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 39-26 | 60.0 | 49.6 | 10.4 | +9.34 | 14.4 |  |  | no edge shown yet |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The engine was built by looking at these, so a strong record here is expected and proves nothing. n=699 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-37 | 45.6 | 35.9 | 9.7 | +10.5 | 15.4 | 0.15 | 42.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | both | 5-9 | 35.7 | 48.2 | -12.5 | -5.1 | -36.4 | 0.22 | 50.0 | keep collecting (14/30) |
| money_delta | both | 10-8 | 55.6 | 42.3 | 13.3 | +3.43 | 19.1 | -0.09 | 33.3 | keep collecting (18/30) |
| pin_rlm | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | both | 481-415 | 53.7 | 52.4 | 1.3 | -53.26 | -5.9 | 0.18 | 41.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | both | 173-112 | 60.7 | 59.1 | 1.6 | -12.99 | -4.6 | -0.09 | 40.0 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 147-123 | 54.4 | 48.4 | 6.1 | +18.81 | 7.0 | 0.28 | 43.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 104-83 | 55.6 | 51.3 | 4.3 | -0.88 | -0.5 | 0.06 | 42.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | both | 51-49 | 51.0 | 48.4 | 2.6 | -3.69 | -3.7 | 0.09 | 37.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 1-4 | 20.0 | 51.0 | -31.0 | -3.09 | -61.8 | -1.0 | 20.0 | keep collecting (5/30) |
| consensus_gap | both | 225-293 | 43.4 | 47.2 | -3.8 | -60.45 | -11.7 | 0.38 | 45.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_level | both | 33-28 | 54.1 | 63.9 | -9.8 | -9.61 | -15.8 | 0.35 | 49.2 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 17-23 | 42.5 | 46.8 | -4.3 | -6.42 | -16.1 | 0.25 | 42.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_value | both | 20-28 | 41.7 | 46.6 | -5.0 | -10.7 | -22.3 | 0.38 | 47.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_quiet | both | 31-37 | 45.6 | 35.9 | 9.7 | +10.5 | 15.4 | 0.15 | 42.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 77-39 | 66.4 | 50.1 | 16.3 | +24.25 | 20.9 | 0.36 | 47.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 66-41 | 61.7 | 58.1 | 3.5 | -0.93 | -0.9 | -0.12 | 47.7 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_value | both | 11-9 | 55.0 | 49.9 | 5.1 | +0.81 | 4.0 | 0.4 | 45.0 | keep collecting (20/30) |
| money_moving+pin_value | both | 9-6 | 60.0 | 49.9 | 10.1 | +1.88 | 12.5 | 0.27 | 33.3 | keep collecting (15/30) |
| rlm_quiet+rlm_ratio | both | 17-11 | 60.7 | 35.9 | 24.8 | +14.16 | 50.6 | -0.12 | 46.4 | keep collecting (28/30) |
| rlm_quiet+sharp_gap | both | 19-14 | 57.6 | 35.9 | 21.7 | +12.97 | 39.3 | -0.13 | 45.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio+sharp_gap | both | 30-18 | 62.5 | 38.5 | 24.0 | +20.45 | 42.6 | 0.37 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 99-61 | 61.9 | 55.7 | 6.1 | +4.1 | 2.6 | 0.16 | 43.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 62-49 | 55.9 | 48.9 | 6.9 | +4.94 | 4.4 | 0.22 | 45.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_level | both | 3-3 | 50.0 | 46.4 | 3.6 | +0.46 | 7.6 | 1.3 | 66.7 | keep collecting (6/30) |
| money_delta+money_moving | both | 9-8 | 52.9 | 41.8 | 11.1 | +2.53 | 14.9 | -0.1 | 35.3 | keep collecting (17/30) |
| money_delta+pin_value | both | 3-1 | 75.0 | 50.0 | 25.0 | +1.61 | 40.3 | 0.0 | 25.0 | keep collecting (4/30) |
| money_delta+sharp_gap | both | 7-6 | 53.8 | 41.1 | 12.7 | +2.78 | 21.4 | -0.13 | 46.2 | keep collecting (13/30) |
| pin_value+sharp_gap | both | 13-8 | 61.9 | 48.9 | 13.0 | +3.66 | 17.4 | -0.18 | 33.3 | keep collecting (21/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 32-42 | 43.2 | 51.2 | -8.0 | -16.02 | -21.6 | 0.74 | 55.4 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | both | 4-7 | 36.4 | 37.2 | -0.9 | -2.99 | -27.1 | 0.95 | 72.7 | keep collecting (11/30) |
| follow_move+pin_value | both | 20-18 | 52.6 | 48.9 | 3.7 | -0.59 | -1.6 | -0.11 | 28.9 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 1-5 | 16.7 | 42.2 | -25.5 | -4.17 | -69.5 | -0.63 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 26-46 | 36.1 | 45.3 | -9.2 | -11.29 | -15.7 | 0.84 | 48.6 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | both | 93-46 | 66.9 | 60.3 | 6.7 | -0.42 | -0.3 | 0.03 | 43.9 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 11-7 | 61.1 | 41.3 | 19.8 | +4.43 | 24.6 | 1.22 | 61.1 | keep collecting (18/30) |
| pin_value+rlm_ratio | both | 2-2 | 50.0 | 44.3 | 5.7 | -0.18 | -4.5 | -1.7 | 25.0 | keep collecting (4/30) |
| follow_move+money_moving | both | 54-30 | 64.3 | 53.2 | 11.1 | +8.83 | 10.5 | 0.31 | 51.2 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 3-0 | 100.0 | 49.1 | 50.9 | +2.61 | 87.1 | 0.0 | 0.0 | keep collecting (3/30) |
| follow_move+money_delta | both | 5-4 | 55.6 | 42.0 | 13.5 | +2.95 | 32.8 | 0.27 | 44.4 | keep collecting (9/30) |
| money_delta+rlm_quiet | both | 2-2 | 50.0 | 38.0 | 12.0 | +1.53 | 38.3 | -2.1 | 0.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | both | 11-11 | 50.0 | 36.1 | 13.9 | +3.87 | 17.6 | 0.26 | 40.9 | keep collecting (22/30) |
| money_moving+rlm_ratio | both | 12-8 | 60.0 | 40.8 | 19.2 | +6.66 | 33.3 | 0.16 | 45.0 | keep collecting (20/30) |
| consensus_gap+rlm_ratio | both | 4-4 | 50.0 | 38.5 | 11.5 | +0.09 | 1.1 | 0.69 | 62.5 | keep collecting (8/30) |
| pin_move+pin_value | both | 1-4 | 20.0 | 49.2 | -29.2 | -3.09 | -61.8 | 0.2 | 20.0 | keep collecting (5/30) |
| follow_move+pin_move | both | 5-3 | 62.5 | 52.4 | 10.1 | +0.9 | 11.2 | 0.42 | 62.5 | keep collecting (8/30) |
| consensus_gap+pin_move | both | 0-5 | 0.0 | 44.6 | -44.6 | -5.0 | -100.0 | 0.26 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | both | 2-2 | 50.0 | 55.7 | -5.7 | -0.87 | -21.8 | 0.1 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | both | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | both | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-2 | 0.0 | 51.1 | -51.1 | -2.0 | -100.0 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 2-1 | 66.7 | 49.8 | 16.8 | +0.13 | 4.3 | -0.07 | 33.3 | keep collecting (3/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | both | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | both | 2-1 | 66.7 | 34.5 | 32.2 | +3.34 | 111.3 | 0.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 16-25 | 39.0 | 26.5 | 12.5 | +8.89 | 21.7 | -0.07 | 43.9 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.65 | 13.0 | -0.8 | 0.0 | keep collecting (5/30) |
| rlm_quiet | total | 12-10 | 54.5 | 50.3 | 4.2 | +0.95 | 4.3 | 0.77 | 50.0 | keep collecting (22/30) |
| pin_move | moneyline | 2-3 | 40.0 | 45.3 | -5.3 | -1.87 | -37.4 | 0.02 | 60.0 | keep collecting (5/30) |
| pin_move | spread | 1-4 | 20.0 | 49.7 | -29.7 | -3.09 | -61.8 | 0.4 | 40.0 | keep collecting (5/30) |
| pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.14 | -3.5 | 0.25 | 50.0 | keep collecting (4/30) |
| money_delta | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | +0.34 | 5.7 | -1.45 | 33.3 | keep collecting (6/30) |
| money_delta | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta | total | 7-3 | 70.0 | 50.2 | 19.8 | +3.26 | 32.6 | 0.6 | 30.0 | keep collecting (10/30) |
| pin_rlm | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | keep collecting (3/30) |
| follow_move | moneyline | 198-128 | 60.7 | 56.9 | 3.8 | -25.62 | -7.9 | 0.18 | 45.7 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 131-144 | 47.6 | 49.8 | -2.1 | -23.37 | -8.5 | 0.0 | 34.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 152-143 | 51.5 | 50.0 | 1.6 | -4.27 | -1.4 | 0.34 | 44.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | keep collecting (5/30) |
| rlm_ratio | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | keep collecting (19/30) |
| money_level | moneyline | 99-39 | 71.7 | 69.1 | 2.7 | -7.07 | -5.1 | -0.22 | 44.9 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 18-17 | 51.4 | 49.5 | 2.0 | -0.78 | -2.2 | 0.91 | 51.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | total | 56-56 | 50.0 | 49.8 | 0.2 | -5.14 | -4.6 | -0.24 | 30.4 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 62-63 | 49.6 | 46.4 | 3.2 | +1.62 | 1.3 | 0.3 | 48.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 21-14 | 60.0 | 49.9 | 10.1 | +4.91 | 14.0 | 0.69 | 40.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 64-46 | 58.2 | 50.1 | 8.1 | +12.28 | 11.2 | 0.14 | 37.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 45-42 | 51.7 | 53.0 | -1.2 | -13.37 | -15.4 | -0.15 | 46.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 19-5 | 79.2 | 49.4 | 29.7 | +12.09 | 50.4 | 0.38 | 45.8 | keep collecting (24/30) |
| money_moving | total | 40-36 | 52.6 | 50.0 | 2.6 | +0.41 | 0.5 | 0.21 | 36.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 2-6 | 25.0 | 32.4 | -7.4 | -4.31 | -53.8 | -0.08 | 50.0 | keep collecting (8/30) |
| pin_value | spread | 25-20 | 55.6 | 49.6 | 6.0 | +1.99 | 4.4 | 0.24 | 37.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 24-23 | 51.1 | 50.0 | 1.1 | -1.38 | -2.9 | -0.02 | 34.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 91-167 | 35.3 | 44.7 | -9.5 | -53.07 | -20.6 | 0.15 | 42.2 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 66-61 | 52.0 | 49.3 | 2.6 | -3.34 | -2.6 | 0.37 | 41.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 68-65 | 51.1 | 49.9 | 1.2 | -4.04 | -3.0 | 0.85 | 54.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | moneyline | 47-19 | 71.2 | 64.2 | 7.0 | -1.07 | -1.6 | 0.04 | 53.0 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 11-22 | 33.3 | 53.6 | -20.2 | -14.69 | -44.5 | 0.2 | 54.5 | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 32.4 | -7.4 | -4.31 | -53.8 | -0.08 | 50.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-5 | 16.7 | 26.5 | -9.9 | -3.68 | -61.3 | 1.07 | 83.3 | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.2 | -8.8 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 16-25 | 39.0 | 26.5 | 12.5 | +8.89 | 21.7 | -0.07 | 43.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 31-13 | 70.5 | 70.3 | 0.2 | -4.88 | -11.1 | -0.65 | 50.0 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 26.5 | -26.5 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 15-37 | 28.8 | 43.7 | -14.8 | -12.03 | -23.1 | 0.86 | 50.0 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 60-16 | 78.9 | 69.2 | 9.8 | -0.41 | -0.5 | -0.24 | 46.1 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 29-13 | 69.0 | 56.7 | 12.3 | +2.95 | 7.0 | 0.07 | 52.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 24-19 | 55.8 | 70.2 | -14.4 | -8.46 | -19.7 | 0.12 | 48.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+sharp_gap | moneyline | 37-18 | 67.3 | 50.4 | 16.8 | +8.83 | 16.1 | 0.22 | 52.7 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 23-26 | 46.9 | 47.6 | -0.7 | -7.51 | -15.3 | 0.02 | 51.0 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | moneyline | 8-21 | 27.6 | 46.0 | -18.4 | -12.26 | -42.3 | 0.24 | 48.3 | keep collecting (29/30) |
| follow_move+rlm_ratio | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 9-8 | 52.9 | 26.5 | 26.4 | +9.84 | 57.9 | -0.25 | 47.1 | keep collecting (17/30) |
| rlm_quiet+sharp_gap | moneyline | 9-11 | 45.0 | 26.5 | 18.5 | +6.84 | 34.2 | -0.41 | 45.0 | keep collecting (20/30) |
| rlm_ratio+sharp_gap | moneyline | 13-11 | 54.2 | 26.5 | 27.6 | +11.71 | 48.8 | 0.4 | 58.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 1-3 | 25.0 | 26.5 | -1.5 | -1.68 | -42.0 | 1.12 | 75.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | moneyline | 5-8 | 38.5 | 26.5 | 11.9 | +1.49 | 11.5 | 0.36 | 46.2 | keep collecting (13/30) |
| money_moving+rlm_ratio | moneyline | 4-4 | 50.0 | 26.5 | 23.5 | +3.22 | 40.2 | 0.16 | 50.0 | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 2-4 | 33.3 | 26.5 | 6.8 | +0.34 | 5.7 | -1.45 | 33.3 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 2-3 | 40.0 | 26.5 | 13.5 | +1.34 | 26.8 | -1.74 | 40.0 | keep collecting (5/30) |
| consensus_gap+pin_move | moneyline | 0-3 | 0.0 | 42.2 | -42.2 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| follow_move+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.8 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 2-1 | 66.7 | 57.8 | 8.8 | +0.13 | 4.3 | 0.13 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| follow_move+pin_rlm | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | -0.07 | -3.7 | -2.15 | 50.0 | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-2 | 33.3 | 26.5 | 6.8 | -1.07 | -35.8 | -1.0 | 66.7 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.13 | 56.5 | -0.1 | 50.0 | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 4-3 | 57.1 | 26.5 | 30.6 | +1.87 | 26.7 | 2.0 | 85.7 | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_ratio | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| follow_move+money_delta | moneyline | 2-1 | 66.7 | 26.5 | 40.1 | +3.34 | 111.3 | -1.53 | 33.3 | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 26.5 | 23.5 | +1.7 | 85.0 | -4.2 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 2-0 | 100.0 | 26.5 | 73.5 | +4.34 | 217.0 | 0.3 | 50.0 | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 0-1 | 0.0 | 26.5 | -26.5 | -1.0 | -100.0 | 1.3 | 100.0 | keep collecting (1/30) |
| money_delta+money_level | moneyline | 1-0 | 100.0 | 26.5 | 73.5 | +1.64 | 164.0 | 3.8 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6 | 45.5 | 48.3 | -2.8 | -1.68 | -15.3 | 1.73 | 72.7 | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 5-1 | 83.3 | 48.3 | 35.1 | +3.32 | 55.3 | 0.83 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 11-8 | 57.9 | 49.0 | 8.9 | +1.43 | 7.6 | 0.47 | 47.4 | keep collecting (19/30) |
| follow_move+rlm_quiet | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.65 | 13.0 | -0.8 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-6 | 62.5 | 49.1 | 13.4 | +3.09 | 19.3 | 0.62 | 37.5 | keep collecting (16/30) |
| money_level+money_moving | spread | 11-5 | 68.8 | 49.1 | 19.6 | +5.03 | 31.4 | 1.0 | 68.8 | keep collecting (16/30) |
| money_level+pin_value | spread | 3-4 | 42.9 | 49.3 | -6.4 | -1.43 | -20.4 | 0.71 | 71.4 | keep collecting (7/30) |
| money_moving+pin_value | spread | 4-2 | 66.7 | 49.4 | 17.2 | +1.41 | 23.5 | 0.5 | 50.0 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.84 | 16.8 | -0.6 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-11 | 57.7 | 49.5 | 8.2 | +2.53 | 9.7 | 1.04 | 46.2 | keep collecting (26/30) |
| money_moving+sharp_gap | spread | 11-3 | 78.6 | 49.5 | 29.1 | +6.94 | 49.6 | 0.64 | 50.0 | keep collecting (14/30) |
| pin_value+sharp_gap | spread | 2-1 | 66.7 | 49.4 | 17.2 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 9-12 | 42.9 | 48.8 | -5.9 | -4.2 | -20.0 | 0.9 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | spread | 5-3 | 62.5 | 48.3 | 14.2 | +1.32 | 16.5 | 2.12 | 75.0 | keep collecting (8/30) |
| follow_move+money_level | spread | 11-9 | 55.0 | 49.0 | 6.0 | +1.04 | 5.2 | 0.7 | 45.0 | keep collecting (20/30) |
| follow_move+pin_value | spread | 12-7 | 63.2 | 49.2 | 14.0 | +3.45 | 18.2 | 0.26 | 31.6 | keep collecting (19/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | spread | 9-2 | 81.8 | 48.6 | 33.2 | +6.22 | 56.6 | 0.36 | 45.5 | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.74 | 87.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.93 | 31.1 | 0.0 | 0.0 | keep collecting (3/30) |
| money_moving+rlm_ratio | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.86 | 93.0 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_move+pin_value | spread | 1-3 | 25.0 | 49.1 | -24.1 | -2.09 | -52.3 | 0.25 | 25.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 0-2 | 0.0 | 48.3 | -48.3 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 1-2 | 33.3 | 48.3 | -14.9 | -1.09 | -36.4 | 0.33 | 33.3 | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 12-10 | 54.5 | 50.3 | 4.2 | +0.95 | 4.3 | 0.77 | 50.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 24-23 | 51.1 | 49.8 | 1.2 | -1.08 | -2.3 | 0.0 | 38.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | total | 37-31 | 54.4 | 49.9 | 4.5 | +2.65 | 3.9 | -0.06 | 33.8 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+sharp_gap | total | 28-20 | 58.3 | 50.1 | 8.2 | +5.5 | 11.5 | 0.29 | 37.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-5 | 61.5 | 50.2 | 11.3 | +2.23 | 17.2 | 0.23 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 5-4 | 55.6 | 50.2 | 5.4 | +0.47 | 5.2 | 0.11 | 22.2 | keep collecting (9/30) |
| pin_value+sharp_gap | total | 11-6 | 64.7 | 50.1 | 14.6 | +3.92 | 23.1 | -0.06 | 29.4 | keep collecting (17/30) |
| follow_move+money_level | total | 22-21 | 51.2 | 49.8 | 1.4 | -1.06 | -2.5 | 0.19 | 39.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | total | 7-9 | 43.8 | 49.9 | -6.2 | -2.75 | -17.2 | -0.31 | 25.0 | keep collecting (16/30) |
| follow_move+rlm_ratio | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 30-15 | 66.7 | 50.1 | 16.6 | +12.33 | 27.4 | 0.44 | 44.4 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 5-3 | 62.5 | 50.4 | 12.1 | +1.63 | 20.4 | 1.0 | 62.5 | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 50.2 | 16.5 | +0.82 | 27.3 | -0.67 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 14-5 | 73.7 | 50.4 | 23.3 | +7.9 | 41.6 | 0.58 | 52.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 16-15 | 51.6 | 50.0 | 1.6 | -0.35 | -1.1 | 0.61 | 51.6 | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | total | 4-3 | 57.1 | 49.8 | 7.4 | +0.53 | 7.5 | -0.43 | 14.3 | keep collecting (7/30) |
| consensus_gap+money_moving | total | 4-1 | 80.0 | 49.7 | 30.3 | +2.53 | 50.5 | -0.4 | 0.0 | keep collecting (5/30) |
| consensus_gap+pin_value | total | 7-14 | 33.3 | 49.9 | -16.5 | -7.83 | -37.3 | 0.48 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | total | 6-6 | 50.0 | 50.2 | -0.2 | -0.58 | -4.8 | -0.08 | 25.0 | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 6-4 | 60.0 | 50.3 | 9.7 | +1.58 | 15.8 | 0.4 | 50.0 | keep collecting (10/30) |
| consensus_gap+follow_move | total | 12-8 | 60.0 | 49.9 | 10.1 | +2.88 | 14.4 | 1.45 | 65.0 | keep collecting (20/30) |
| consensus_gap+money_delta | total | 2-0 | 100.0 | 49.5 | 50.5 | +1.78 | 88.9 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+money_delta | total | 2-3 | 40.0 | 50.1 | -10.1 | -1.22 | -24.4 | 1.4 | 60.0 | keep collecting (5/30) |
| money_delta+money_moving | total | 6-3 | 66.7 | 50.2 | 16.5 | +2.35 | 26.1 | 0.67 | 33.3 | keep collecting (9/30) |
| money_delta+pin_value | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_delta+sharp_gap | total | 5-2 | 71.4 | 50.1 | 21.4 | +2.44 | 34.9 | 0.86 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 4-3 | 57.1 | 50.4 | 6.8 | +0.64 | 9.1 | 0.43 | 42.9 | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.0 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | total | 7-2 | 77.8 | 50.4 | 27.4 | +4.41 | 49.0 | 0.44 | 55.6 | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 9-2 | 81.8 | 50.4 | 31.4 | +6.22 | 56.6 | 0.64 | 54.5 | keep collecting (11/30) |
| money_delta+money_level | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | 0.75 | 50.0 | keep collecting (4/30) |
| follow_move+pin_move | total | 2-0 | 100.0 | 50.5 | 49.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| book_lag+consensus_gap | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 50.5 | -0.5 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 3-1 | 75.0 | 50.5 | 24.5 | +1.77 | 44.2 | 0.25 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 0-1 | 0.0 | 49.5 | -49.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_quiet | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+rlm_ratio | total | 0-1 | 0.0 | 50.5 | -50.5 | -1.0 | -100.0 | 2.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | both | 501-517 | 49.2 | 49.9 | -0.7 | -45.09 | -4.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | both | 322-432 | 42.7 | 43.9 | -1.2 | -59.46 | -7.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | both | 872-776 | 52.9 | 52.0 | 0.9 | -89.52 | -5.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | both | 1101-824 | 57.2 | 55.6 | 1.6 | -75.17 | -3.9 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 863-994 | 46.5 | 47.5 | -1.0 | -120.3 | -6.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | both | 863-995 | 46.4 | 47.8 | -1.3 | -129.82 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 362-366 | 49.7 | 47.9 | 1.9 | +3.96 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 334-456 | 42.3 | 47.1 | -4.8 | -92.55 | -11.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | both | 129-127 | 50.4 | 51.2 | -0.8 | -13.45 | -5.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_moving | both | 150-245 | 38.0 | 44.2 | -6.2 | -33.19 | -8.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | both | 84-88 | 48.8 | 50.6 | -1.7 | +0.72 | 0.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_rlm | both | 23-42 | 35.4 | 36.6 | -1.2 | +7.03 | 10.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_value | both | 138-148 | 48.3 | 45.5 | 2.7 | +6.96 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_ratio | both | 25-43 | 36.8 | 39.6 | -2.8 | -1.66 | -2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | both | 149-249 | 37.4 | 43.6 | -6.2 | -34.18 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 468-494 | 48.6 | 49.5 | -0.8 | -63.33 | -6.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+pin_move | both | 361-364 | 49.8 | 50.3 | -0.5 | -36.17 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_value | both | 127-122 | 51.0 | 49.0 | 2.0 | -8.87 | -3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+rlm_ratio | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 473-491 | 49.1 | 49.3 | -0.2 | -53.21 | -5.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_move | both | 303-342 | 47.0 | 48.6 | -1.6 | -34.53 | -5.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | both | 135-163 | 45.3 | 42.0 | 3.3 | +21.16 | 7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_value | both | 160-187 | 46.1 | 47.2 | -1.1 | -13.51 | -3.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | both | 195-221 | 46.9 | 44.6 | 2.2 | +3.18 | 0.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+sharp_gap | both | 827-955 | 46.4 | 47.5 | -1.1 | -112.79 | -6.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | both | 130-139 | 48.3 | 44.1 | 4.2 | +18.34 | 6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 160-161 | 49.8 | 49.0 | 0.8 | -7.39 | -2.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_ratio | both | 117-116 | 50.2 | 45.7 | 4.5 | +11.09 | 4.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+sharp_gap | both | 310-342 | 47.5 | 48.5 | -1.0 | -28.29 | -4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+pin_value | both | 40-42 | 48.8 | 45.7 | 3.1 | +11.58 | 14.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+rlm_ratio | both | 109-117 | 48.2 | 44.4 | 3.9 | +3.41 | 1.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm+sharp_gap | both | 141-167 | 45.8 | 42.0 | 3.7 | +23.12 | 7.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 38-33 | 53.5 | 48.7 | 4.8 | +1.73 | 2.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+sharp_gap | both | 162-188 | 46.3 | 47.2 | -0.9 | -12.71 | -3.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | both | 203-228 | 47.1 | 44.6 | 2.5 | +4.1 | 1.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 153-181 | 45.8 | 46.0 | -0.2 | -23.36 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+money_moving | both | 604-541 | 52.8 | 52.4 | 0.3 | -51.41 | -4.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+sharp_gap | both | 596-532 | 52.8 | 52.2 | 0.6 | -43.04 | -3.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+money_level | both | 571-405 | 58.5 | 56.7 | 1.8 | -46.23 | -4.7 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 95-82 | 53.7 | 48.5 | 5.2 | +9.68 | 5.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 206-170 | 54.8 | 57.9 | -3.1 | -25.57 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | both | 295-277 | 51.6 | 53.1 | -1.5 | -35.06 | -6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | both | 178-162 | 52.4 | 49.9 | 2.5 | -7.27 | -2.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+rlm_quiet | both | 19-47 | 28.8 | 36.2 | -7.4 | -9.07 | -13.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | both | 189-265 | 41.6 | 42.0 | -0.4 | -33.25 | -7.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 103-154 | 40.1 | 42.0 | -2.0 | -17.93 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_moving | both | 231-340 | 40.5 | 42.4 | -2.0 | -51.37 | -9.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+money_delta | both | 42-112 | 27.3 | 36.5 | -9.2 | -32.77 | -21.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | both | 118-115 | 50.6 | 46.9 | 3.7 | +8.47 | 3.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_value | both | 70-73 | 49.0 | 47.0 | 2.0 | -5.75 | -4.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+sharp_gap | both | 228-335 | 40.5 | 42.4 | -1.9 | -49.54 | -8.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 82-124 | 39.8 | 40.4 | -0.6 | -7.69 | -3.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_quiet | both | 95-152 | 38.5 | 41.9 | -3.4 | -21.83 | -8.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_quiet | both | 50-90 | 35.7 | 42.8 | -7.1 | -30.59 | -21.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | both | 90-113 | 44.3 | 44.2 | 0.2 | -8.46 | -4.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | both | 43-66 | 39.4 | 40.8 | -1.4 | -10.64 | -9.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.6 | 16.1 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 119-145 | 45.1 | 46.4 | -1.3 | -15.02 | -5.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_rlm | both | 63-46 | 57.8 | 46.6 | 11.2 | +16.25 | 14.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+pin_rlm | both | 82-100 | 45.1 | 42.1 | 2.9 | +6.43 | 3.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | both | 111-119 | 48.3 | 45.1 | 3.2 | +0.1 | 0.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value+rlm_quiet | both | 24-37 | 39.3 | 47.4 | -8.0 | -14.58 | -23.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 50.5 | 49.5 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet | spread | 47-47 | 50.0 | 50.6 | -0.6 | -3.47 | -3.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_quiet | total | 88-108 | 44.9 | 50.2 | -5.3 | -27.36 | -14.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | moneyline | 104-106 | 49.5 | 48.9 | 0.6 | +3.83 | 1.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move | spread | 195-216 | 47.4 | 50.1 | -2.7 | -38.32 | -9.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move | total | 202-195 | 50.9 | 50.1 | 0.8 | -10.61 | -2.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | moneyline | 50-169 | 22.8 | 28.0 | -5.2 | -44.72 | -20.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta | spread | 125-128 | 49.4 | 50.6 | -1.2 | -14.21 | -5.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | total | 147-135 | 52.1 | 50.3 | 1.9 | -0.52 | -0.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | spread | 25-24 | 51.0 | 50.7 | 0.3 | -1.21 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_rlm | total | 77-66 | 53.8 | 50.3 | 3.5 | +4.52 | 3.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | moneyline | 321-205 | 61.0 | 56.5 | 4.5 | -20.13 | -3.8 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 250-266 | 48.4 | 49.7 | -1.2 | -38.95 | -7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move | total | 301-305 | 49.7 | 50.0 | -0.4 | -30.45 | -5.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | spread | 42-44 | 48.8 | 50.2 | -1.3 | -5.85 | -6.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm_ratio | total | 122-104 | 54.0 | 50.3 | 3.7 | +7.69 | 3.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | moneyline | 423-160 | 72.6 | 69.1 | 3.4 | -24.77 | -4.2 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 320-335 | 48.9 | 49.4 | -0.6 | -46.44 | -7.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level | total | 358-329 | 52.1 | 49.9 | 2.2 | -3.96 | -0.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 206-331 | 38.4 | 41.6 | -3.2 | -53.65 | -10.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | spread | 329-318 | 50.9 | 49.7 | 1.1 | -21.13 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 328-345 | 48.7 | 50.1 | -1.4 | -45.52 | -6.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | moneyline | 214-321 | 40.0 | 42.6 | -2.6 | -44.6 | -8.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | spread | 326-321 | 50.4 | 49.7 | 0.7 | -27.01 | -4.2 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | total | 323-353 | 47.8 | 50.1 | -2.3 | -58.21 | -8.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | moneyline | 18-55 | 24.7 | 30.4 | -5.7 | +9.87 | 13.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | spread | 163-150 | 52.1 | 49.7 | 2.4 | -7.73 | -2.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | total | 181-161 | 52.9 | 49.9 | 3.0 | +1.82 | 0.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 141-279 | 33.6 | 44.9 | -11.3 | -83.94 | -20.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 86-75 | 53.4 | 49.4 | 4.0 | -1.7 | -1.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap | total | 107-102 | 51.2 | 49.8 | 1.4 | -6.91 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+money_moving | moneyline | 148-84 | 63.8 | 63.2 | 0.6 | -7.24 | -3.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 139-82 | 62.9 | 62.6 | 0.3 | -6.86 | -3.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 192-307 | 38.5 | 41.5 | -3.0 | -40.89 | -8.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+follow_move | moneyline | 52-67 | 43.7 | 53.4 | -9.7 | -20.43 | -17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-36 | 16.3 | 28.7 | -12.4 | -8.64 | -20.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 54-110 | 32.9 | 27.4 | 5.5 | -2.42 | -1.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 96-68 | 58.5 | 68.9 | -10.4 | -19.37 | -11.8 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 55-157 | 25.9 | 39.6 | -13.6 | -27.75 | -13.1 |  |  | !! CHECK: consensus_gap+money_moving close moneyline all sits -13.6 pts from its base (39.6%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_level | moneyline | 250-79 | 76.0 | 70.6 | 5.4 | -11.21 | -3.4 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 106-109 | 49.3 | 48.4 | 0.9 | -7.16 | -3.3 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta+money_moving | moneyline | 47-152 | 23.6 | 27.7 | -4.1 | -30.69 | -15.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+sharp_gap | moneyline | 45-151 | 23.0 | 27.7 | -4.8 | -31.88 | -16.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 53-162 | 24.7 | 38.5 | -13.9 | -30.63 | -14.2 |  |  | !! CHECK: consensus_gap+sharp_gap close moneyline all sits -13.9 pts from its base (38.5%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+sharp_gap | moneyline | 103-108 | 48.8 | 47.4 | 1.4 | -6.58 | -3.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving+rlm_quiet | moneyline | 25-67 | 27.2 | 27.5 | -0.4 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 26-68 | 27.7 | 27.5 | 0.1 | -2.41 | -2.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_move | moneyline | 28-38 | 42.4 | 52.1 | -9.7 | +1.93 | 2.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 10-31 | 24.4 | 28.8 | -4.4 | +6.65 | 16.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 4-30 | 11.8 | 29.3 | -17.5 | -7.04 | -20.7 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | moneyline | 84-68 | 55.3 | 51.2 | 4.0 | +7.19 | 4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move+pin_rlm | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 47-66 | 41.6 | 41.9 | -0.3 | +8.53 | 7.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+pin_rlm | moneyline | 38-75 | 33.6 | 28.2 | 5.4 | +20.41 | 18.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 38-76 | 33.3 | 29.8 | 3.5 | +4.86 | 4.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_rlm | moneyline | 28-49 | 36.4 | 28.3 | 8.0 | +15.03 | 19.5 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 24-33 | 42.1 | 28.2 | 13.9 | +10.71 | 18.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 22-31 | 41.5 | 30.1 | 11.4 | +9.12 | 17.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+sharp_gap | moneyline | 47-67 | 41.2 | 41.3 | -0.1 | +7.35 | 6.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 15-33 | 31.2 | 28.5 | 2.8 | -3.34 | -7.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 25-40 | 38.5 | 29.4 | 9.1 | +3.3 | 5.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 39-77 | 33.6 | 28.1 | 5.5 | +19.81 | 17.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 25-65 | 27.8 | 27.6 | 0.2 | -0.87 | -1.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 39-80 | 32.8 | 29.7 | 3.1 | +2.26 | 1.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 11-84 | 11.6 | 28.0 | -16.4 | -31.62 | -33.3 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| consensus_gap+pin_value | moneyline | 13-45 | 22.4 | 29.8 | -7.3 | +1.38 | 2.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_move | moneyline | 16-37 | 30.2 | 30.1 | 0.1 | -1.16 | -2.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_rlm | moneyline | 22-47 | 31.9 | 28.6 | 3.3 | +4.63 | 6.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_value | moneyline | 2-18 | 10.0 | 26.5 | -16.5 | -11.18 | -55.9 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 10-33 | 23.3 | 29.8 | -6.5 | +8.44 | 19.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_move+pin_value | moneyline | 6-10 | 37.5 | 32.4 | 5.1 | +6.27 | 39.2 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | moneyline | 5-11 | 31.2 | 26.5 | 4.7 | +11.07 | 69.2 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | moneyline | 10-35 | 22.2 | 29.7 | -7.4 | +6.44 | 14.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_delta | moneyline | 24-47 | 33.8 | 30.5 | 3.3 | -6.89 | -9.7 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+money_level | moneyline | 14-24 | 36.8 | 30.2 | 6.6 | +5.11 | 13.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 22-38 | 36.7 | 30.4 | 6.2 | +0.2 | 0.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_move | moneyline | 67-43 | 60.9 | 66.6 | -5.7 | -7.77 | -7.1 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 11-10 | 52.4 | 31.0 | 21.4 | +4.77 | 22.7 |  |  | keep collecting (21/30) |
| money_level+rlm_ratio | moneyline | 13-11 | 54.2 | 38.3 | 15.9 | +6.1 | 25.4 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | moneyline | 16-35 | 31.4 | 29.3 | 2.1 | -6.75 | -13.2 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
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
| pin_move+sharp_gap | spread | 120-131 | 47.8 | 49.9 | -2.1 | -22.27 | -8.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| pin_value+rlm_quiet | total | 19-27 | 41.3 | 50.2 | -8.9 | -9.58 | -20.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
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
| rlm_quiet | both | 83-110 | 43.0 | 37.4 | 5.6 | +24.25 | 12.6 | 0.3 | 40.4 | DROP: below break-even |
| pin_move | both | 30-48 | 38.5 | 51.2 | -12.8 | -21.2 | -27.2 | 0.3 | 43.6 | DROP: below break-even |
| money_delta | both | 18-16 | 52.9 | 40.3 | 12.7 | +9.97 | 29.3 | 0.74 | 50.0 | no edge shown yet |
| pin_rlm | both | 2-10 | 16.7 | 36.9 | -20.2 | -8.07 | -67.3 | -0.19 | 50.0 | keep collecting (12/30) |
| follow_move | both | 1460-1304 | 52.8 | 50.5 | 2.3 | -74.94 | -2.7 | 0.11 | 39.6 | no edge shown yet |
| rlm_ratio | both | 58-51 | 53.2 | 38.3 | 14.9 | +44.77 | 41.1 | 0.36 | 48.6 | no edge shown yet |
| money_level | both | 362-233 | 60.8 | 58.4 | 2.4 | -19.26 | -3.2 | -0.09 | 39.5 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 295-258 | 53.3 | 48.7 | 4.6 | +32.32 | 5.8 | 0.17 | 41.2 | no edge shown yet |
| money_moving | both | 218-171 | 56.0 | 50.1 | 5.9 | +35.22 | 9.1 | 0.22 | 44.0 | no edge shown yet |
| pin_value | both | 95-104 | 47.7 | 49.2 | -1.5 | -19.66 | -9.9 | 0.11 | 36.7 | no edge shown yet |
| book_lag | both | 1-5 | 16.7 | 51.0 | -34.4 | -4.09 | -68.2 | -1.33 | 16.7 | keep collecting (6/30) |
| consensus_gap | both | 708-747 | 48.7 | 51.0 | -2.3 | -138.13 | -9.5 | 0.43 | 45.8 | DROP: below break-even |
| consensus_gap+money_level | both | 89-62 | 58.9 | 63.5 | -4.5 | -17.67 | -11.7 | 0.08 | 41.7 | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | both | 40-38 | 51.3 | 50.1 | 1.2 | +1.61 | 2.1 | 0.59 | 48.7 | no edge shown yet |
| consensus_gap+pin_value | both | 40-47 | 46.0 | 47.7 | -1.7 | -12.23 | -14.1 | 0.33 | 40.2 | no edge shown yet |
| follow_move+rlm_quiet | both | 83-110 | 43.0 | 37.4 | 5.6 | +24.25 | 12.6 | 0.3 | 40.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 58-51 | 53.2 | 38.3 | 14.9 | +44.77 | 41.1 | 0.36 | 48.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 151-95 | 61.4 | 48.9 | 12.5 | +50.89 | 20.7 | 0.33 | 44.3 | !! CHECK: follow_move+sharp_gap early both all sits +12.5 pts from its base (48.9%). Verify the base is the right comparison and the sample is not a composition artifact.  ||  PROMOTE: beats break-even and its own base rate |
| money_level+money_moving | both | 133-78 | 63.0 | 56.3 | 6.7 | +11.19 | 5.3 | 0.11 | 47.4 | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | both | 21-17 | 55.3 | 50.4 | 4.9 | +1.72 | 4.5 | 0.39 | 39.5 | no edge shown yet |
| money_moving+pin_value | both | 16-10 | 61.5 | 50.8 | 10.8 | +4.18 | 16.1 | 0.49 | 46.2 | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | both | 36-33 | 52.2 | 35.8 | 16.3 | +40.03 | 58.0 | 0.03 | 43.5 | no edge shown yet |
| rlm_quiet+sharp_gap | both | 41-43 | 48.8 | 36.8 | 12.0 | +34.75 | 41.4 | 0.11 | 41.7 | no edge shown yet |
| rlm_ratio+sharp_gap | both | 58-51 | 53.2 | 38.3 | 14.9 | +44.77 | 41.1 | 0.36 | 48.6 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 205-130 | 61.2 | 55.5 | 5.7 | +4.5 | 1.3 | 0.06 | 40.9 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | both | 129-103 | 55.6 | 47.5 | 8.1 | +42.52 | 18.3 | 0.33 | 46.6 | no edge shown yet |
| money_delta+money_level | both | 6-6 | 50.0 | 42.6 | 7.4 | +4.57 | 38.1 | 1.3 | 75.0 | keep collecting (12/30) |
| money_delta+money_moving | both | 17-16 | 51.5 | 40.0 | 11.5 | +9.06 | 27.5 | 0.76 | 51.5 | no edge shown yet |
| money_delta+pin_value | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | 0.2 | 40.0 | keep collecting (5/30) |
| money_delta+sharp_gap | both | 13-14 | 48.1 | 38.5 | 9.7 | +7.45 | 27.6 | 0.93 | 63.0 | keep collecting (27/30) |
| pin_value+sharp_gap | both | 17-17 | 50.0 | 49.9 | 0.1 | -1.84 | -5.4 | 0.09 | 35.3 | no edge shown yet |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+follow_move | both | 110-89 | 55.3 | 54.4 | 0.9 | +0.1 | 0.1 | 0.94 | 55.8 | no edge shown yet |
| consensus_gap+rlm_quiet | both | 8-8 | 50.0 | 40.2 | 9.8 | +8.58 | 53.6 | 1.02 | 75.0 | keep collecting (16/30) |
| follow_move+pin_value | both | 33-28 | 54.1 | 49.3 | 4.8 | +1.13 | 1.9 | -0.22 | 24.6 | no edge shown yet |
| pin_value+rlm_quiet | both | 2-7 | 22.2 | 45.1 | -22.9 | -5.26 | -58.4 | -0.64 | 22.2 | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 60-75 | 44.4 | 50.2 | -5.7 | -13.95 | -10.3 | 0.43 | 43.0 | DROP: below break-even |
| follow_move+money_level | both | 180-81 | 69.0 | 59.1 | 9.8 | +12.44 | 4.8 | 0.13 | 43.7 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | both | 19-18 | 51.4 | 41.8 | 9.5 | +1.93 | 5.2 | 1.08 | 62.2 | no edge shown yet |
| pin_value+rlm_ratio | both | 4-2 | 66.7 | 46.3 | 20.4 | +1.6 | 26.6 | -0.97 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | both | 108-68 | 61.4 | 50.4 | 11.0 | +38.6 | 21.9 | 0.47 | 48.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | both | 4-1 | 80.0 | 45.2 | 34.8 | +2.52 | 50.4 | -0.34 | 20.0 | keep collecting (5/30) |
| follow_move+money_delta | both | 11-8 | 57.9 | 41.8 | 16.1 | +7.38 | 38.9 | 0.91 | 52.6 | keep collecting (19/30) |
| money_delta+rlm_quiet | both | 5-5 | 50.0 | 36.7 | 13.3 | +4.09 | 40.9 | 0.34 | 40.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | both | 29-33 | 46.8 | 38.2 | 8.6 | +25.4 | 41.0 | 0.6 | 43.5 | no edge shown yet |
| money_moving+rlm_ratio | both | 28-22 | 56.0 | 37.6 | 18.4 | +34.39 | 68.8 | 0.93 | 56.0 | no edge shown yet |
| consensus_gap+rlm_ratio | both | 8-4 | 66.7 | 38.9 | 27.8 | +12.13 | 101.1 | 0.51 | 58.3 | keep collecting (12/30) |
| pin_move+pin_value | both | 10-22 | 31.2 | 50.3 | -19.0 | -13.0 | -40.6 | 0.38 | 37.5 | INVERT candidate: wrong well beyond its base rate |
| follow_move+pin_move | both | 19-22 | 46.3 | 50.8 | -4.4 | -4.38 | -10.7 | 0.24 | 41.5 | no edge shown yet |
| consensus_gap+pin_move | both | 8-9 | 47.1 | 53.4 | -6.4 | -2.24 | -13.2 | 0.42 | 47.1 | keep collecting (17/30) |
| money_level+pin_move | both | 8-10 | 44.4 | 52.3 | -7.8 | -4.05 | -22.5 | -0.17 | 33.3 | keep collecting (18/30) |
| consensus_gap+pin_rlm | both | 0-2 | 0.0 | 27.8 | -27.8 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | both | 2-5 | 28.6 | 37.0 | -8.5 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | both | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | both | 2-5 | 28.6 | 37.0 | -8.5 | -3.07 | -43.9 | -0.86 | 42.9 | keep collecting (7/30) |
| pin_rlm+sharp_gap | both | 2-10 | 16.7 | 36.9 | -20.2 | -8.07 | -67.3 | -0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | both | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.33 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | both | 5-12 | 29.4 | 47.3 | -17.9 | -8.85 | -52.1 | 0.08 | 35.3 | keep collecting (17/30) |
| money_level+pin_rlm | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.07 | -21.5 | 0.74 | 60.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 2-5 | 28.6 | 37.0 | -8.5 | -3.07 | -43.9 | 0.19 | 42.9 | keep collecting (7/30) |
| pin_move+rlm_ratio | both | 2-2 | 50.0 | 32.9 | 17.1 | -0.07 | -1.8 | -0.95 | 25.0 | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 6-5 | 54.5 | 37.7 | 16.8 | +5.9 | 53.6 | 1.58 | 72.7 | keep collecting (11/30) |
| money_moving+pin_rlm | both | 1-3 | 25.0 | 43.9 | -18.9 | -2.0 | -50.0 | 0.07 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | both | 6-5 | 54.5 | 52.0 | 2.5 | +0.54 | 4.9 | 0.15 | 45.5 | keep collecting (11/30) |
| pin_move+rlm_quiet | both | 2-4 | 33.3 | 50.4 | -17.0 | -2.21 | -36.8 | -0.57 | 33.3 | keep collecting (6/30) |
| money_delta+pin_rlm | both | 1-1 | 50.0 | 37.9 | 12.1 | +0.0 | 0.0 | -1.35 | 0.0 | keep collecting (2/30) |
| money_delta+pin_move | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet | moneyline | 43-78 | 35.5 | 30.0 | 5.5 | +19.57 | 16.2 | 0.27 | 39.7 | DROP: below break-even |
| rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | keep collecting (10/30) |
| rlm_quiet | total | 34-28 | 54.8 | 49.9 | 4.9 | +3.21 | 5.2 | 0.45 | 45.2 | no edge shown yet |
| pin_move | moneyline | 8-13 | 38.1 | 55.3 | -17.2 | -6.29 | -29.9 | 0.48 | 57.1 | keep collecting (21/30) |
| pin_move | spread | 8-17 | 32.0 | 49.4 | -17.4 | -9.77 | -39.1 | 0.2 | 28.0 | keep collecting (25/30) |
| pin_move | total | 14-18 | 43.8 | 50.0 | -6.3 | -5.14 | -16.1 | 0.25 | 46.9 | no edge shown yet |
| money_delta | moneyline | 5-10 | 33.3 | 27.8 | 5.5 | +4.19 | 27.9 | 0.47 | 66.7 | keep collecting (15/30) |
| money_delta | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | keep collecting (5/30) |
| money_delta | total | 9-5 | 64.3 | 50.0 | 14.3 | +3.08 | 22.0 | 1.21 | 42.9 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-10 | 9.1 | 35.9 | -26.8 | -9.07 | -82.5 | -0.21 | 54.5 | keep collecting (11/30) |
| pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move | moneyline | 561-442 | 55.9 | 51.3 | 4.7 | -41.16 | -4.1 | 0.07 | 42.3 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move | spread | 402-396 | 50.4 | 50.1 | 0.3 | -21.76 | -2.7 | 0.0 | 32.1 | no edge shown yet |
| follow_move | total | 497-466 | 51.6 | 50.0 | 1.6 | -12.02 | -1.2 | 0.25 | 43.1 | no edge shown yet |
| rlm_ratio | moneyline | 27-35 | 43.5 | 29.3 | 14.3 | +32.13 | 51.8 | 0.24 | 48.4 | no edge shown yet |
| rlm_ratio | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | keep collecting (8/30) |
| rlm_ratio | total | 27-12 | 69.2 | 49.9 | 19.3 | +12.81 | 32.8 | 0.59 | 56.4 | PROMOTE: beats break-even and its own base rate |
| money_level | moneyline | 209-92 | 69.4 | 66.7 | 2.7 | -17.09 | -5.7 | -0.18 | 42.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 28-27 | 50.9 | 49.3 | 1.6 | -1.59 | -2.9 | 0.67 | 43.6 | no edge shown yet |
| money_level | total | 125-114 | 52.3 | 50.1 | 2.2 | -0.57 | -0.2 | -0.15 | 34.3 | no edge shown yet |
| sharp_gap | moneyline | 141-132 | 51.6 | 47.5 | 4.2 | +18.21 | 6.7 | 0.04 | 43.6 | no edge shown yet |
| sharp_gap | spread | 28-27 | 50.9 | 49.7 | 1.2 | -1.74 | -3.2 | 0.67 | 41.8 | no edge shown yet |
| sharp_gap | total | 126-99 | 56.0 | 50.0 | 6.0 | +15.85 | 7.0 | 0.22 | 38.2 | no edge shown yet |
| money_moving | moneyline | 101-86 | 54.0 | 50.4 | 3.7 | +13.61 | 7.3 | 0.14 | 48.7 | no edge shown yet |
| money_moving | spread | 26-13 | 66.7 | 49.6 | 17.0 | +10.5 | 26.9 | 0.46 | 41.0 | PROMOTE: beats break-even and its own base rate |
| money_moving | total | 91-72 | 55.8 | 50.0 | 5.8 | +11.11 | 6.8 | 0.26 | 39.3 | no edge shown yet |
| pin_value | moneyline | 2-9 | 18.2 | 39.9 | -21.7 | -7.31 | -66.4 | 0.71 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 43-48 | 47.3 | 49.5 | -2.2 | -10.39 | -11.4 | 0.22 | 35.2 | no edge shown yet |
| pin_value | total | 50-47 | 51.5 | 50.0 | 1.5 | -1.96 | -2.0 | -0.05 | 35.1 | no edge shown yet |
| book_lag | spread | 1-2 | 33.3 | 52.1 | -18.7 | -1.09 | -36.4 | -1.67 | 0.0 | keep collecting (3/30) |
| book_lag | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap | moneyline | 323-390 | 45.3 | 52.4 | -7.1 | -121.4 | -17.0 | 0.36 | 46.0 | DROP: below break-even |
| consensus_gap | spread | 176-151 | 53.8 | 49.2 | 4.6 | +1.34 | 0.4 | 0.32 | 40.7 | no edge shown yet |
| consensus_gap | total | 209-206 | 50.4 | 50.0 | 0.4 | -18.07 | -4.4 | 0.63 | 49.6 | no edge shown yet |
| money_level+sharp_gap | moneyline | 107-49 | 68.6 | 61.9 | 6.7 | -3.42 | -2.2 | -0.14 | 43.6 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+follow_move | moneyline | 59-48 | 55.1 | 58.5 | -3.3 | -4.4 | -4.1 | 0.75 | 53.3 | no edge shown yet |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.8 | -10.5 | -5.31 | -59.0 | 0.43 | 55.6 | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 5-6 | 45.5 | 35.9 | 9.6 | +7.89 | 71.7 | 1.12 | 81.8 | keep collecting (11/30) |
| follow_move+pin_value | moneyline | 1-2 | 33.3 | 42.6 | -9.3 | -1.29 | -42.9 | -1.43 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | moneyline | 43-78 | 35.5 | 30.0 | 5.5 | +19.57 | 16.2 | 0.27 | 39.7 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | moneyline | 66-29 | 69.5 | 64.2 | 5.2 | -0.92 | -1.0 | -0.06 | 50.5 | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 27.8 | -27.8 | -2.0 | -100.0 | -1.9 | 50.0 | keep collecting (2/30) |
| consensus_gap+sharp_gap | moneyline | 41-53 | 43.6 | 50.5 | -6.9 | -8.78 | -9.3 | 0.43 | 45.7 | DROP: below break-even |
| follow_move+money_level | moneyline | 109-30 | 78.4 | 67.4 | 11.0 | -1.14 | -0.8 | -0.05 | 43.9 | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | moneyline | 58-34 | 63.0 | 51.0 | 12.1 | +26.79 | 29.1 | 0.34 | 48.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_level | moneyline | 71-40 | 64.0 | 68.6 | -4.6 | -11.47 | -10.3 | -0.03 | 45.0 | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 75-46 | 62.0 | 48.0 | 14.0 | +30.53 | 25.2 | 0.13 | 43.8 | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | moneyline | 56-56 | 50.0 | 44.9 | 5.1 | +23.09 | 20.6 | 0.26 | 51.8 | no edge shown yet |
| consensus_gap+money_moving | moneyline | 24-29 | 45.3 | 50.4 | -5.1 | -3.54 | -6.7 | 0.57 | 50.9 | no edge shown yet |
| follow_move+rlm_ratio | moneyline | 27-35 | 43.5 | 29.3 | 14.3 | +32.13 | 51.8 | 0.24 | 48.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 20-26 | 43.5 | 28.8 | 14.7 | +32.4 | 70.4 | -0.05 | 41.3 | no edge shown yet |
| rlm_quiet+sharp_gap | moneyline | 21-31 | 40.4 | 28.7 | 11.7 | +28.44 | 54.7 | -0.07 | 40.4 | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 27-35 | 43.5 | 29.3 | 14.3 | +32.13 | 51.8 | 0.24 | 48.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 3-3 | 50.0 | 27.8 | 22.2 | +8.58 | 143.0 | 0.68 | 66.7 | keep collecting (6/30) |
| money_moving+rlm_quiet | moneyline | 15-24 | 38.5 | 31.3 | 7.2 | +21.66 | 55.5 | 0.8 | 48.7 | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 15-15 | 50.0 | 29.3 | 20.7 | +29.31 | 97.7 | 1.12 | 60.0 | no edge shown yet |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 27.8 | 5.5 | +4.19 | 27.9 | 0.47 | 66.7 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 27.8 | 7.9 | +5.19 | 37.1 | 0.5 | 71.4 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 3-4 | 42.9 | 59.5 | -16.6 | -1.65 | -23.6 | 0.6 | 71.4 | keep collecting (7/30) |
| follow_move+pin_move | moneyline | 5-5 | 50.0 | 54.4 | -4.4 | -0.26 | -2.6 | -0.12 | 50.0 | keep collecting (10/30) |
| money_level+pin_move | moneyline | 3-3 | 50.0 | 57.4 | -7.4 | -1.7 | -28.3 | -0.35 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_rlm | moneyline | 0-2 | 0.0 | 27.8 | -27.8 | -2.0 | -100.0 | -3.75 | 0.0 | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 27.8 | -27.8 | -3.0 | -100.0 | -2.67 | 33.3 | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | -1.0 | 50.0 | keep collecting (6/30) |
| pin_rlm+sharp_gap | moneyline | 1-10 | 9.1 | 35.9 | -26.8 | -9.07 | -82.5 | -0.21 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -4.8 | 0.0 | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.55 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 3-5 | 37.5 | 44.5 | -7.0 | -3.7 | -46.2 | -0.45 | 37.5 | keep collecting (8/30) |
| money_level+rlm_ratio | moneyline | 7-9 | 43.8 | 30.6 | 13.1 | -0.27 | -1.7 | 1.05 | 68.8 | keep collecting (16/30) |
| money_level+pin_rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -2.07 | -51.8 | 0.93 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | moneyline | 1-5 | 16.7 | 35.2 | -18.6 | -4.07 | -67.9 | 0.22 | 50.0 | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-2 | 33.3 | 27.8 | 5.5 | -1.07 | -35.8 | -1.27 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 4-3 | 57.1 | 27.8 | 29.3 | +5.99 | 85.6 | 1.03 | 71.4 | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-3 | 50.0 | 27.8 | 22.2 | +4.35 | 72.5 | 0.57 | 66.7 | keep collecting (6/30) |
| money_delta+rlm_ratio | moneyline | 4-2 | 66.7 | 27.8 | 38.8 | +6.99 | 116.5 | 2.07 | 83.3 | keep collecting (6/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 42.6 | -42.6 | -3.0 | -100.0 | 0.1 | 66.7 | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 27.8 | 22.2 | +4.84 | 121.0 | 2.15 | 100.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 2.2 | 100.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 | -1.2 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_delta | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_delta+pin_rlm | moneyline | 0-1 | 0.0 | 27.8 | -27.8 | -1.0 | -100.0 | -2.7 | 0.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 72.2 | -72.2 | -1.0 | -100.0 | 1.7 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-8 | 42.9 | 47.9 | -5.1 | -2.84 | -20.3 | 1.36 | 57.1 | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 6-1 | 85.7 | 47.9 | 37.8 | +4.16 | 59.5 | 0.71 | 42.9 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 20-17 | 54.1 | 48.7 | 5.3 | +0.02 | 0.1 | 0.32 | 35.1 | no edge shown yet |
| follow_move+rlm_quiet | spread | 6-4 | 60.0 | 49.6 | 10.4 | +1.47 | 14.7 | -0.3 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-11 | 57.7 | 49.0 | 8.6 | +2.62 | 10.1 | 0.73 | 38.5 | keep collecting (26/30) |
| money_level+money_moving | spread | 15-10 | 60.0 | 49.1 | 10.9 | +3.69 | 14.8 | 0.88 | 56.0 | keep collecting (25/30) |
| money_level+pin_value | spread | 5-7 | 41.7 | 49.3 | -7.6 | -2.63 | -21.9 | 0.42 | 50.0 | keep collecting (12/30) |
| money_moving+pin_value | spread | 5-4 | 55.6 | 49.8 | 5.8 | +0.25 | 2.8 | 0.56 | 55.6 | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.09 | -4.5 | -1.5 | 0.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.09 | -36.4 | -0.33 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 4-4 | 50.0 | 51.0 | -1.0 | -0.16 | -2.0 | 0.25 | 12.5 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+money_moving | spread | 4-1 | 80.0 | 50.4 | 29.6 | +2.7 | 54.1 | 0.2 | 20.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| money_level+sharp_gap | spread | 22-21 | 51.2 | 49.3 | 1.9 | -1.12 | -2.6 | 0.84 | 41.9 | no edge shown yet |
| money_moving+sharp_gap | spread | 15-10 | 60.0 | 49.6 | 10.4 | +3.61 | 14.4 | 0.72 | 48.0 | keep collecting (25/30) |
| pin_value+sharp_gap | spread | 3-5 | 37.5 | 49.5 | -12.0 | -2.41 | -30.1 | 0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 13-18 | 41.9 | 49.0 | -7.1 | -6.78 | -21.9 | 0.94 | 48.4 | no edge shown yet |
| consensus_gap+sharp_gap | spread | 6-5 | 54.5 | 47.9 | 6.6 | +0.16 | 1.5 | 1.55 | 54.5 | keep collecting (11/30) |
| follow_move+money_level | spread | 18-13 | 58.1 | 48.9 | 9.2 | +3.46 | 11.2 | 0.61 | 38.7 | no edge shown yet |
| follow_move+pin_value | spread | 15-10 | 60.0 | 49.3 | 10.7 | +3.16 | 12.6 | 0.08 | 24.0 | keep collecting (25/30) |
| consensus_gap+money_delta | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 1-0 | 100.0 | 47.9 | 52.1 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+money_delta | spread | 4-0 | 100.0 | 50.0 | 50.0 | +3.7 | 92.6 | 0.0 | 0.0 | keep collecting (4/30) |
| follow_move+money_moving | spread | 13-5 | 72.2 | 49.1 | 23.1 | +6.94 | 38.6 | 0.61 | 38.9 | keep collecting (18/30) |
| money_delta+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.74 | 87.1 | 0.0 | 0.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.65 | 41.3 | 0.0 | 25.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 3-3 | 50.0 | 51.4 | -1.4 | -0.07 | -1.1 | 0.83 | 16.7 | keep collecting (6/30) |
| money_moving+rlm_ratio | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.86 | 46.5 | 0.75 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-10 | 23.1 | 48.9 | -25.8 | -7.41 | -57.0 | 0.38 | 30.8 | keep collecting (13/30) |
| consensus_gap+pin_move | spread | 2-4 | 33.3 | 48.6 | -15.3 | -2.32 | -38.7 | 0.17 | 16.7 | keep collecting (6/30) |
| follow_move+pin_move | spread | 5-7 | 41.7 | 49.0 | -7.3 | -2.39 | -19.9 | 0.0 | 16.7 | keep collecting (12/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | spread | 3-1 | 75.0 | 49.0 | 26.0 | +1.79 | 44.8 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+pin_move | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_move+sharp_gap | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.85 | 28.2 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.91 | 95.5 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_rlm | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+rlm_ratio | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 1-0 | 100.0 | 47.9 | 52.1 | +1.0 | 100.0 | 0.0 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+rlm_quiet | total | 34-28 | 54.8 | 49.9 | 4.9 | +3.21 | 5.2 | 0.45 | 45.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+money_moving | total | 52-39 | 57.1 | 50.0 | 7.1 | +8.42 | 9.3 | 0.07 | 41.8 | no edge shown yet |
| money_level+sharp_gap | total | 76-60 | 55.9 | 50.0 | 5.8 | +9.05 | 6.7 | 0.04 | 37.5 | no edge shown yet |
| money_moving+sharp_gap | total | 58-37 | 61.1 | 50.0 | 11.1 | +15.82 | 16.6 | 0.32 | 40.0 | PROMOTE: beats break-even and its own base rate |
| book_lag+pin_move | total | 0-1 | 0.0 | 50.1 | -50.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 16-9 | 64.0 | 50.0 | 14.0 | +5.35 | 21.4 | 0.32 | 32.0 | keep collecting (25/30) |
| money_moving+pin_value | total | 11-5 | 68.8 | 50.0 | 18.8 | +4.92 | 30.8 | 0.38 | 37.5 | keep collecting (16/30) |
| pin_value+sharp_gap | total | 14-10 | 58.3 | 50.0 | 8.3 | +2.57 | 10.7 | 0.08 | 29.2 | keep collecting (24/30) |
| follow_move+money_level | total | 53-38 | 58.2 | 50.0 | 8.2 | +10.12 | 11.1 | 0.25 | 45.1 | no edge shown yet |
| follow_move+pin_value | total | 17-16 | 51.5 | 50.0 | 1.5 | -0.74 | -2.2 | -0.33 | 24.2 | no edge shown yet |
| follow_move+rlm_ratio | total | 27-12 | 69.2 | 49.9 | 19.3 | +12.81 | 32.8 | 0.59 | 56.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 61-38 | 61.6 | 50.0 | 11.6 | +17.75 | 17.9 | 0.47 | 46.5 | PROMOTE: beats break-even and its own base rate |
| money_level+rlm_ratio | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.27 | 15.1 | 1.2 | 73.3 | keep collecting (15/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.6 | 51.9 | -0.2 | 40.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 27-12 | 69.2 | 49.9 | 19.3 | +12.81 | 32.8 | 0.59 | 56.4 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_moving | total | 37-29 | 56.1 | 50.0 | 6.1 | +4.87 | 7.4 | 0.61 | 51.5 | no edge shown yet |
| consensus_gap+money_level | total | 12-14 | 46.2 | 50.1 | -3.9 | -3.36 | -12.9 | -0.12 | 19.2 | keep collecting (26/30) |
| consensus_gap+money_moving | total | 10-8 | 55.6 | 50.0 | 5.5 | +0.98 | 5.5 | 0.61 | 44.4 | keep collecting (18/30) |
| consensus_gap+pin_value | total | 18-23 | 43.9 | 50.0 | -6.1 | -6.95 | -16.9 | 0.32 | 41.5 | no edge shown yet |
| consensus_gap+sharp_gap | total | 13-17 | 43.3 | 50.0 | -6.7 | -5.33 | -17.8 | 0.03 | 30.0 | no edge shown yet |
| money_moving+rlm_ratio | total | 10-6 | 62.5 | 49.9 | 12.6 | +3.22 | 20.1 | 0.62 | 56.2 | keep collecting (16/30) |
| consensus_gap+follow_move | total | 38-23 | 62.3 | 50.0 | 12.3 | +11.29 | 18.5 | 1.3 | 63.9 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+money_delta | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.31 | -28.9 | 1.25 | 62.5 | keep collecting (8/30) |
| money_delta+money_moving | total | 8-5 | 61.5 | 50.0 | 11.6 | +2.17 | 16.7 | 1.31 | 46.2 | keep collecting (13/30) |
| money_delta+pin_value | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.69 | 89.6 | 0.0 | 33.3 | keep collecting (3/30) |
| money_delta+sharp_gap | total | 7-4 | 63.6 | 50.0 | 13.7 | +2.26 | 20.6 | 1.55 | 54.5 | keep collecting (11/30) |
| money_moving+rlm_quiet | total | 11-8 | 57.9 | 49.9 | 8.0 | +2.09 | 11.0 | 0.32 | 36.8 | keep collecting (19/30) |
| pin_value+rlm_quiet | total | 1-4 | 20.0 | 50.0 | -30.0 | -3.09 | -61.8 | -0.4 | 20.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | total | 15-6 | 71.4 | 49.9 | 21.5 | +7.72 | 36.8 | 0.33 | 52.4 | keep collecting (21/30) |
| rlm_quiet+sharp_gap | total | 19-10 | 65.5 | 49.9 | 15.6 | +7.4 | 25.5 | 0.48 | 44.8 | keep collecting (29/30) |
| money_delta+money_level | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 1.0 | 66.7 | keep collecting (6/30) |
| follow_move+pin_move | total | 9-10 | 47.4 | 50.0 | -2.6 | -1.73 | -9.1 | 0.58 | 52.6 | keep collecting (19/30) |
| book_lag+consensus_gap | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | -1.0 | 50.0 | keep collecting (2/30) |
| book_lag+pin_value | total | 0-1 | 0.0 | 49.9 | -49.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | total | 2-2 | 50.0 | 49.9 | 0.1 | -0.14 | -3.5 | 1.0 | 75.0 | keep collecting (4/30) |
| consensus_gap+rlm_ratio | total | 5-1 | 83.3 | 49.9 | 33.4 | +3.55 | 59.2 | 0.33 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | total | 2-6 | 25.0 | 50.1 | -25.1 | -4.14 | -51.7 | -0.12 | 25.0 | keep collecting (8/30) |
| pin_move+pin_value | total | 7-11 | 38.9 | 50.0 | -11.1 | -4.59 | -25.5 | 0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 0-6 | 0.0 | 50.1 | -50.1 | -6.0 | -100.0 | 0.67 | 33.3 | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 0-2 | 0.0 | 49.9 | -49.9 | -2.0 | -100.0 | 0.0 | 0.0 | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 1-3 | 25.0 | 49.9 | -24.9 | -2.09 | -52.3 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.3 | 0.5 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 | -0.25 | 75.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | -0.33 | 33.3 | keep collecting (3/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 640-910 | 41.3 | 41.4 | -0.1 | -108.77 | -7.0 |  |  | DROP: below break-even |
| pin_move | both | 1387-1383 | 50.1 | 49.5 | 0.6 | -50.61 | -1.8 |  |  | DROP: below break-even |
| money_delta | both | 799-1031 | 43.7 | 43.7 | -0.0 | -101.03 | -5.5 |  |  | DROP: below break-even |
| pin_rlm | both | 364-463 | 44.0 | 41.2 | 2.9 | +14.95 | 1.8 |  |  | DROP: below break-even |
| follow_move | both | 2253-2136 | 51.3 | 50.4 | 0.9 | -207.59 | -4.7 |  |  | no edge shown yet |
| rlm_ratio | both | 521-650 | 44.5 | 42.6 | 1.9 | -22.96 | -2.0 |  |  | DROP: below break-even |
| money_level | both | 2916-2202 | 57.0 | 55.6 | 1.4 | -211.46 | -4.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 2312-2585 | 47.2 | 47.9 | -0.6 | -334.24 | -6.8 |  |  | DROP: below break-even |
| money_moving | both | 2317-2583 | 47.3 | 48.1 | -0.8 | -345.08 | -7.0 |  |  | DROP: below break-even |
| pin_value | both | 977-942 | 50.9 | 48.7 | 2.2 | +12.94 | 0.7 |  |  | no edge shown yet |
| book_lag | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | keep collecting (3/30) |
| consensus_gap | both | 864-882 | 49.5 | 51.1 | -1.6 | -127.11 | -7.3 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 304-249 | 55.0 | 53.4 | 1.5 | -14.19 | -2.6 |  |  | no edge shown yet |
| consensus_gap+money_moving | both | 371-452 | 45.1 | 48.5 | -3.4 | -52.98 | -6.4 |  |  | DROP: below break-even |
| consensus_gap+pin_move | both | 215-188 | 53.3 | 52.2 | 1.2 | +13.54 | 3.4 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 47-73 | 39.2 | 38.6 | 0.6 | +0.88 | 0.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 299-296 | 50.3 | 47.2 | 3.1 | +20.94 | 3.5 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | both | 55-71 | 43.7 | 39.9 | 3.8 | +0.28 | 0.2 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | both | 370-458 | 44.7 | 47.9 | -3.2 | -53.31 | -6.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 1169-1252 | 48.3 | 48.5 | -0.2 | -134.5 | -5.6 |  |  | DROP: below break-even |
| follow_move+pin_move | both | 1019-998 | 50.5 | 49.6 | 0.9 | -23.72 | -1.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 296-332 | 47.1 | 42.3 | 4.8 | +36.0 | 5.7 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 351-294 | 54.4 | 49.5 | 4.9 | +29.28 | 4.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | both | 521-650 | 44.5 | 42.6 | 1.9 | -22.96 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 1171-1256 | 48.2 | 48.3 | -0.0 | -129.07 | -5.3 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 768-833 | 48.0 | 48.0 | -0.0 | -41.35 | -2.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | both | 355-448 | 44.2 | 41.2 | 3.1 | +20.82 | 2.6 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 438-463 | 48.6 | 48.1 | 0.5 | -16.83 | -1.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 507-632 | 44.5 | 42.7 | 1.8 | -19.53 | -1.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | both | 2233-2503 | 47.1 | 47.9 | -0.7 | -317.01 | -6.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 344-374 | 47.9 | 43.0 | 4.9 | +54.18 | 7.5 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 444-417 | 51.6 | 49.6 | 2.0 | -9.58 | -1.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 306-316 | 49.2 | 43.9 | 5.3 | +51.73 | 8.3 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 768-842 | 47.7 | 47.9 | -0.2 | -47.27 | -2.9 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 98-95 | 50.8 | 46.1 | 4.7 | +12.67 | 6.6 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 296-332 | 47.1 | 42.3 | 4.8 | +36.0 | 5.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 364-463 | 44.0 | 41.2 | 2.9 | +14.95 | 1.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | both | 93-73 | 56.0 | 48.3 | 7.8 | +12.37 | 7.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 444-472 | 48.5 | 48.1 | 0.3 | -20.59 | -2.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 521-650 | 44.5 | 42.6 | 1.9 | -22.96 | -2.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_delta | both | 390-499 | 43.9 | 44.3 | -0.4 | -72.81 | -8.2 |  |  | DROP: below break-even |
| money_level+money_moving | both | 1526-1343 | 53.2 | 52.9 | 0.3 | -148.92 | -5.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 1513-1333 | 53.2 | 52.7 | 0.4 | -141.41 | -5.0 |  |  | no edge shown yet |
| follow_move+money_level | both | 1303-942 | 58.0 | 56.3 | 1.7 | -85.79 | -3.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+rlm_ratio | both | 179-174 | 50.7 | 47.4 | 3.3 | -3.42 | -1.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 578-378 | 60.5 | 60.0 | 0.4 | -28.7 | -3.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 734-658 | 52.7 | 53.3 | -0.6 | -64.39 | -4.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 486-448 | 52.0 | 50.1 | 1.9 | -24.97 | -2.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 49-98 | 33.3 | 38.2 | -4.9 | -30.48 | -20.7 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | both | 640-910 | 41.3 | 41.4 | -0.1 | -108.77 | -7.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 354-511 | 40.9 | 41.0 | -0.0 | -43.5 | -5.0 |  |  | DROP: below break-even |
| money_delta+money_moving | both | 588-829 | 41.5 | 42.4 | -0.9 | -95.48 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 95-160 | 37.3 | 38.4 | -1.1 | -5.93 | -2.3 |  |  | DROP: below break-even |
| money_delta+money_level | both | 225-243 | 48.1 | 46.9 | 1.2 | -15.89 | -3.4 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 172-158 | 52.1 | 47.0 | 5.1 | +22.62 | 6.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 583-818 | 41.6 | 42.3 | -0.7 | -89.3 | -6.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 289-430 | 40.2 | 39.7 | 0.5 | -23.75 | -3.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 346-504 | 40.7 | 40.9 | -0.2 | -43.02 | -5.1 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 192-302 | 38.9 | 40.9 | -2.1 | -62.47 | -12.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 325-383 | 45.9 | 43.0 | 2.9 | +22.74 | 3.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | both | 168-227 | 42.5 | 39.6 | 3.0 | +17.33 | 4.4 |  |  | DROP: below break-even |
| book_lag+money_delta | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 2-1 | 66.7 | 50.7 | 16.0 | +0.75 | 25.1 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_move | both | 280-333 | 45.7 | 45.2 | 0.4 | -20.06 | -3.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 114-95 | 54.5 | 46.3 | 8.2 | +15.03 | 7.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 192-262 | 42.3 | 40.9 | 1.4 | -16.37 | -3.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 265-349 | 43.2 | 42.5 | 0.7 | -38.72 | -6.3 |  |  | DROP: below break-even |
| pin_value+rlm_quiet | both | 90-99 | 47.6 | 48.1 | -0.4 | -5.99 | -3.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 189-443 | 29.9 | 28.5 | 1.4 | -58.48 | -9.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 148-150 | 49.7 | 50.9 | -1.3 | -12.53 | -4.2 |  |  | no edge shown yet |
| rlm_quiet | total | 303-317 | 48.9 | 49.9 | -1.1 | -37.76 | -6.1 |  |  | DROP: below break-even |
| pin_move | moneyline | 321-334 | 49.0 | 47.5 | 1.5 | +26.74 | 4.1 |  |  | DROP: below break-even |
| pin_move | spread | 520-527 | 49.7 | 50.2 | -0.6 | -52.69 | -5.0 |  |  | DROP: below break-even |
| pin_move | total | 546-522 | 51.1 | 50.0 | 1.1 | -24.67 | -2.3 |  |  | no edge shown yet |
| money_delta | moneyline | 163-417 | 28.1 | 29.5 | -1.4 | -68.01 | -11.7 |  |  | DROP: below break-even |
| money_delta | spread | 274-291 | 48.5 | 50.7 | -2.2 | -41.68 | -7.4 |  |  | DROP: below break-even |
| money_delta | total | 362-323 | 52.8 | 49.9 | 2.9 | +8.66 | 1.3 |  |  | no edge shown yet |
| pin_rlm | moneyline | 105-250 | 29.6 | 29.2 | 0.4 | -9.34 | -2.6 |  |  | DROP: below break-even |
| pin_rlm | spread | 67-55 | 54.9 | 50.7 | 4.2 | +5.88 | 4.8 |  |  | no edge shown yet |
| pin_rlm | total | 192-158 | 54.9 | 49.9 | 4.9 | +18.41 | 5.3 |  |  | no edge shown yet |
| follow_move | moneyline | 796-703 | 53.1 | 51.3 | 1.8 | -105.64 | -7.0 |  |  | no edge shown yet |
| follow_move | spread | 652-655 | 49.9 | 50.0 | -0.1 | -57.99 | -4.4 |  |  | DROP: below break-even |
| follow_move | total | 805-778 | 50.9 | 50.0 | 0.9 | -43.96 | -2.8 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 126-297 | 29.8 | 29.4 | 0.4 | -31.8 | -7.5 |  |  | DROP: below break-even |
| rlm_ratio | spread | 95-94 | 50.3 | 50.4 | -0.2 | -7.42 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | total | 300-259 | 53.7 | 49.9 | 3.7 | +16.26 | 2.9 |  |  | no edge shown yet |
| money_level | moneyline | 1153-481 | 70.6 | 68.1 | 2.5 | -79.9 | -4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 847-813 | 51.0 | 49.5 | 1.6 | -49.54 | -3.0 |  |  | no edge shown yet |
| money_level | total | 916-908 | 50.2 | 50.0 | 0.2 | -82.03 | -4.5 |  |  | DROP: below break-even |
| sharp_gap | moneyline | 618-887 | 41.1 | 43.3 | -2.2 | -173.81 | -11.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 821-814 | 50.2 | 49.8 | 0.4 | -72.61 | -4.4 |  |  | DROP: below break-even |
| sharp_gap | total | 873-884 | 49.7 | 50.0 | -0.3 | -87.82 | -5.0 |  |  | DROP: below break-even |
| money_moving | moneyline | 630-869 | 42.0 | 44.0 | -2.0 | -162.12 | -10.8 |  |  | DROP: below break-even |
| money_moving | spread | 822-813 | 50.3 | 49.8 | 0.5 | -70.81 | -4.3 |  |  | DROP: below break-even |
| money_moving | total | 865-901 | 49.0 | 50.0 | -1.0 | -112.15 | -6.4 |  |  | DROP: below break-even |
| pin_value | moneyline | 44-115 | 27.7 | 35.1 | -7.4 | +14.3 | 9.0 |  |  | DROP: below break-even |
| pin_value | spread | 435-396 | 52.3 | 49.9 | 2.5 | -17.42 | -2.1 |  |  | no edge shown yet |
| pin_value | total | 498-431 | 53.6 | 50.0 | 3.6 | +16.06 | 1.7 |  |  | no edge shown yet |
| book_lag | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | keep collecting (1/30) |
| book_lag | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| consensus_gap | moneyline | 429-513 | 45.5 | 52.2 | -6.6 | -139.53 | -14.8 |  |  | DROP: below break-even |
| consensus_gap | spread | 186-158 | 54.1 | 49.5 | 4.5 | +1.55 | 0.5 |  |  | no edge shown yet |
| consensus_gap | total | 249-211 | 54.1 | 50.0 | 4.1 | +10.87 | 2.4 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 427-253 | 62.8 | 63.0 | -0.2 | -51.29 | -7.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+sharp_gap | moneyline | 412-250 | 62.2 | 62.6 | -0.3 | -52.67 | -8.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+sharp_gap | moneyline | 581-838 | 40.9 | 43.2 | -2.3 | -151.26 | -10.7 |  |  | DROP: below break-even |
| consensus_gap+follow_move | moneyline | 144-139 | 50.9 | 57.0 | -6.1 | -44.47 | -15.7 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 13-72 | 15.3 | 29.4 | -14.1 | -36.61 | -43.1 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | moneyline | 189-443 | 29.9 | 28.5 | 1.4 | -58.48 | -9.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+money_level | moneyline | 336-168 | 66.7 | 69.3 | -2.7 | -29.9 | -5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_moving | moneyline | 161-274 | 37.0 | 47.3 | -10.3 | -59.24 | -13.6 |  |  | DROP: below break-even |
| follow_move+money_level | moneyline | 552-218 | 71.7 | 68.8 | 2.9 | -42.74 | -5.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 307-394 | 43.8 | 44.9 | -1.1 | -61.91 | -8.8 |  |  | DROP: below break-even |
| money_delta+money_moving | moneyline | 146-381 | 27.7 | 29.2 | -1.5 | -50.23 | -9.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | moneyline | 145-377 | 27.8 | 29.1 | -1.3 | -47.38 | -9.1 |  |  | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 156-279 | 35.9 | 46.2 | -10.3 | -62.08 | -14.3 |  |  | DROP: below break-even |
| follow_move+sharp_gap | moneyline | 298-392 | 43.2 | 44.2 | -1.0 | -60.78 | -8.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | moneyline | 99-260 | 27.6 | 28.3 | -0.8 | -26.16 | -7.3 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | moneyline | 102-260 | 28.2 | 28.2 | -0.0 | -24.22 | -6.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 83-72 | 53.5 | 55.9 | -2.3 | +13.79 | 8.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 17-51 | 25.0 | 29.8 | -4.8 | -3.65 | -5.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_ratio | moneyline | 10-52 | 16.1 | 29.3 | -13.1 | -20.53 | -33.1 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 260-250 | 51.0 | 48.1 | 2.9 | +30.86 | 6.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | moneyline | 83-154 | 35.0 | 29.5 | 5.5 | +18.33 | 7.7 |  |  | DROP: below break-even |
| follow_move+rlm_ratio | moneyline | 126-297 | 29.8 | 29.4 | 0.4 | -31.8 | -7.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_move | moneyline | 141-206 | 40.6 | 40.7 | -0.1 | +15.79 | 4.6 |  |  | DROP: below break-even |
| money_moving+pin_rlm | moneyline | 103-240 | 30.0 | 29.1 | 0.9 | -2.04 | -0.6 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | moneyline | 123-286 | 30.1 | 29.5 | 0.6 | -25.22 | -6.2 |  |  | DROP: below break-even |
| pin_move+pin_rlm | moneyline | 85-161 | 34.6 | 29.5 | 5.1 | +29.89 | 12.2 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 96-145 | 39.8 | 28.8 | 11.1 | +49.01 | 20.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 72-119 | 37.7 | 29.9 | 7.8 | +34.22 | 17.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | moneyline | 138-212 | 39.4 | 40.1 | -0.7 | +10.05 | 2.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_quiet | moneyline | 62-129 | 32.5 | 28.3 | 4.2 | +17.71 | 9.3 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | moneyline | 83-154 | 35.0 | 29.5 | 5.5 | +18.33 | 7.7 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | moneyline | 105-250 | 29.6 | 29.2 | 0.4 | -9.34 | -2.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm_quiet+rlm_ratio | moneyline | 94-246 | 27.6 | 28.1 | -0.5 | -19.24 | -5.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | moneyline | 126-297 | 29.8 | 29.4 | 0.4 | -31.8 | -7.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+money_delta | moneyline | 28-117 | 19.3 | 29.4 | -10.1 | -21.95 | -15.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | moneyline | 27-72 | 27.3 | 34.1 | -6.8 | +7.32 | 7.4 |  |  | DROP: below break-even |
| money_delta+pin_move | moneyline | 51-107 | 32.3 | 30.6 | 1.6 | -3.15 | -2.0 |  |  | DROP: below break-even |
| money_delta+pin_rlm | moneyline | 56-148 | 27.5 | 29.6 | -2.1 | -26.85 | -13.2 |  |  | DROP: below break-even |
| money_delta+pin_value | moneyline | 9-38 | 19.1 | 27.8 | -8.7 | -2.8 | -6.0 |  |  | DROP: below break-even |
| money_moving+pin_value | moneyline | 23-68 | 25.3 | 32.7 | -7.4 | +11.58 | 12.7 |  |  | DROP: below break-even |
| pin_move+pin_value | moneyline | 14-27 | 34.1 | 39.7 | -5.6 | -1.86 | -4.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 8-27 | 22.9 | 27.8 | -5.0 | -0.29 | -0.8 |  |  | DROP: below break-even |
| pin_value+sharp_gap | moneyline | 23-72 | 24.2 | 33.4 | -9.2 | +7.58 | 8.0 |  |  | DROP: below break-even |
| follow_move+money_delta | moneyline | 83-192 | 30.2 | 31.1 | -0.9 | -46.79 | -17.0 |  |  | DROP: below break-even |
| money_delta+money_level | moneyline | 35-53 | 39.8 | 33.4 | 6.4 | +1.89 | 2.2 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | moneyline | 68-165 | 29.2 | 30.1 | -0.9 | -34.79 | -14.9 |  |  | DROP: below break-even |
| money_level+pin_move | moneyline | 178-111 | 61.6 | 66.2 | -4.6 | -19.57 | -6.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 21-28 | 42.9 | 34.2 | 8.7 | -2.81 | -5.7 |  |  | no edge shown yet |
| money_level+rlm_ratio | moneyline | 26-39 | 40.0 | 36.0 | 4.0 | -7.59 | -11.7 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | moneyline | 63-155 | 28.9 | 29.1 | -0.2 | -34.36 | -15.8 |  |  | DROP: below break-even |
| money_level+pin_value | moneyline | 13-15 | 46.4 | 62.7 | -16.2 | -7.38 | -26.4 |  |  | keep collecting (28/30) |
| follow_move+pin_value | moneyline | 7-20 | 25.9 | 39.3 | -13.4 | -2.86 | -10.6 |  |  | keep collecting (27/30) |
| pin_value+rlm_quiet | moneyline | 4-14 | 22.2 | 27.8 | -5.6 | +1.12 | 6.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | moneyline | 3-10 | 23.1 | 27.8 | -4.8 | -5.48 | -42.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 61-41 | 59.8 | 49.2 | 10.6 | +11.29 | 11.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | spread | 93-84 | 52.5 | 49.4 | 3.1 | -4.25 | -2.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | spread | 58-58 | 50.0 | 49.8 | 0.2 | -8.05 | -6.9 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | spread | 9-9 | 50.0 | 50.2 | -0.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | spread | 132-105 | 55.7 | 49.6 | 6.1 | +8.06 | 3.4 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | spread | 9-5 | 64.3 | 50.6 | 13.7 | +2.65 | 18.9 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 93-84 | 52.5 | 49.5 | 3.1 | -4.31 | -2.4 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 354-339 | 51.1 | 49.8 | 1.3 | -16.99 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_move | spread | 343-343 | 50.0 | 50.2 | -0.2 | -28.97 | -4.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 51-43 | 54.3 | 50.6 | 3.6 | +3.54 | 3.8 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 138-105 | 56.8 | 49.8 | 7.0 | +15.81 | 6.5 |  |  | no edge shown yet |
| follow_move+rlm_ratio | spread | 95-94 | 50.3 | 50.4 | -0.2 | -7.42 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 353-342 | 50.8 | 49.8 | 1.0 | -20.68 | -3.0 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 286-284 | 50.2 | 50.0 | 0.1 | -25.23 | -4.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | spread | 65-55 | 54.2 | 50.7 | 3.5 | +4.05 | 3.4 |  |  | no edge shown yet |
| money_moving+pin_value | spread | 204-200 | 50.5 | 49.6 | 0.9 | -23.42 | -5.8 |  |  | no edge shown yet |
| money_moving+rlm_ratio | spread | 93-93 | 50.0 | 50.4 | -0.4 | -8.35 | -4.5 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 811-803 | 50.2 | 49.8 | 0.5 | -70.73 | -4.4 |  |  | DROP: below break-even |
| pin_move+pin_rlm | spread | 67-55 | 54.9 | 50.7 | 4.2 | +5.88 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | spread | 193-186 | 50.9 | 50.1 | 0.8 | -16.81 | -4.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | spread | 61-56 | 52.1 | 50.5 | 1.6 | -0.48 | -0.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | spread | 287-285 | 50.2 | 50.0 | 0.1 | -25.32 | -4.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | spread | 23-21 | 52.3 | 50.6 | 1.7 | -0.77 | -1.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | spread | 51-43 | 54.3 | 50.6 | 3.6 | +3.54 | 3.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | spread | 67-55 | 54.9 | 50.7 | 4.2 | +5.88 | 4.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | spread | 20-15 | 57.1 | 50.2 | 7.0 | +2.46 | 7.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | spread | 205-201 | 50.5 | 49.7 | 0.8 | -23.65 | -5.8 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | spread | 95-94 | 50.3 | 50.4 | -0.2 | -7.42 | -3.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 334-323 | 50.8 | 49.5 | 1.3 | -19.15 | -2.9 |  |  | no edge shown yet |
| money_level+rlm_ratio | spread | 52-57 | 47.7 | 50.1 | -2.4 | -9.82 | -9.0 |  |  | no edge shown yet |
| money_level+sharp_gap | spread | 636-614 | 50.9 | 49.5 | 1.4 | -40.64 | -3.3 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 104-84 | 55.3 | 49.1 | 6.2 | +5.21 | 2.8 |  |  | no edge shown yet |
| money_level+money_moving | spread | 634-610 | 51.0 | 49.5 | 1.5 | -38.39 | -3.1 |  |  | no edge shown yet |
| money_level+pin_move | spread | 265-269 | 49.6 | 49.8 | -0.2 | -29.65 | -5.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 215-201 | 51.7 | 49.4 | 2.3 | -15.33 | -3.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | spread | 25-22 | 53.2 | 50.6 | 2.6 | -0.53 | -1.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 102-117 | 46.6 | 50.6 | -4.1 | -23.71 | -10.8 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 87-93 | 48.3 | 50.1 | -1.8 | -14.61 | -8.1 |  |  | no edge shown yet |
| money_delta+money_moving | spread | 164-187 | 46.7 | 50.5 | -3.8 | -38.91 | -11.1 |  |  | DROP: below break-even |
| money_delta+pin_value | spread | 75-58 | 56.4 | 50.5 | 5.8 | +7.79 | 5.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 160-183 | 46.6 | 50.5 | -3.8 | -38.58 | -11.2 |  |  | DROP: below break-even |
| follow_move+rlm_quiet | spread | 148-150 | 49.7 | 50.9 | -1.3 | -12.53 | -4.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm_quiet+rlm_ratio | spread | 30-18 | 62.5 | 51.1 | 11.4 | +9.45 | 19.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | spread | 53-46 | 53.5 | 51.0 | 2.5 | +2.54 | 2.6 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 36-25 | 59.0 | 50.2 | 8.8 | +7.52 | 12.3 |  |  | no edge shown yet |
| money_delta+pin_move | spread | 85-97 | 46.7 | 50.8 | -4.1 | -19.69 | -10.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | spread | 36-54 | 40.0 | 50.5 | -10.5 | -21.55 | -23.9 |  |  | DROP: below break-even |
| book_lag+pin_move | spread | 1-0 | 100.0 | 52.1 | 47.9 | +0.88 | 87.7 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_rlm | spread | 33-33 | 50.0 | 50.8 | -0.8 | -3.14 | -4.8 |  |  | no edge shown yet |
| money_delta+rlm_quiet | spread | 42-50 | 45.7 | 51.0 | -5.4 | -11.12 | -12.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | spread | 54-45 | 54.5 | 51.0 | 3.5 | +4.41 | 4.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | spread | 82-83 | 49.7 | 51.1 | -1.4 | -6.77 | -4.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | spread | 18-11 | 62.1 | 51.4 | 10.7 | +5.58 | 19.2 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | spread | 9-8 | 52.9 | 51.1 | 1.9 | -0.24 | -1.4 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | spread | 20-21 | 48.8 | 51.0 | -2.2 | -3.41 | -8.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 205-190 | 51.9 | 49.9 | 2.0 | -2.31 | -0.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 465-480 | 49.2 | 50.0 | -0.8 | -59.24 | -6.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | total | 465-469 | 49.8 | 50.0 | -0.2 | -48.1 | -5.1 |  |  | DROP: below break-even |
| money_moving+sharp_gap | total | 841-862 | 49.4 | 50.0 | -0.6 | -95.03 | -5.6 |  |  | DROP: below break-even |
| consensus_gap+money_level | total | 138-126 | 52.3 | 50.1 | 2.2 | -4.01 | -1.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | total | 74-58 | 56.1 | 50.0 | 6.0 | +7.81 | 5.9 |  |  | no edge shown yet |
| consensus_gap+pin_value | total | 140-119 | 54.1 | 50.0 | 4.0 | +5.56 | 2.1 |  |  | no edge shown yet |
| follow_move+money_moving | total | 508-519 | 49.5 | 50.0 | -0.5 | -55.61 | -5.4 |  |  | DROP: below break-even |
| follow_move+sharp_gap | total | 520-522 | 49.9 | 50.0 | -0.1 | -47.62 | -4.6 |  |  | DROP: below break-even |
| money_level+pin_move | total | 291-278 | 51.1 | 50.0 | 1.1 | -15.17 | -2.7 |  |  | no edge shown yet |
| money_level+pin_value | total | 258-232 | 52.7 | 50.1 | 2.6 | -2.26 | -0.5 |  |  | no edge shown yet |
| pin_move+pin_value | total | 237-204 | 53.7 | 50.0 | 3.7 | +9.09 | 2.1 |  |  | no edge shown yet |
| follow_move+rlm_quiet | total | 303-317 | 48.9 | 49.9 | -1.1 | -37.76 | -6.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_moving+pin_move | total | 341-343 | 49.9 | 50.0 | -0.1 | -31.91 | -4.7 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | total | 199-205 | 49.3 | 49.9 | -0.7 | -21.83 | -5.4 |  |  | no edge shown yet |
| money_delta+money_moving | total | 278-261 | 51.6 | 49.9 | 1.6 | -6.34 | -1.2 |  |  | no edge shown yet |
| follow_move+money_level | total | 417-401 | 51.0 | 50.0 | 0.9 | -23.89 | -2.9 |  |  | no edge shown yet |
| follow_move+pin_value | total | 206-169 | 54.9 | 50.0 | 4.9 | +16.33 | 4.4 |  |  | no edge shown yet |
| money_moving+pin_value | total | 211-195 | 52.0 | 50.0 | 2.0 | -4.99 | -1.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | total | 216-199 | 52.0 | 50.0 | 2.0 | -4.52 | -1.1 |  |  | no edge shown yet |
| consensus_gap+money_moving | total | 117-94 | 55.5 | 50.0 | 5.4 | +10.51 | 5.0 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | total | 121-95 | 56.0 | 50.0 | 6.0 | +13.08 | 6.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | total | 99-69 | 58.9 | 50.0 | 8.9 | +19.0 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+money_delta | total | 42-21 | 66.7 | 50.0 | 16.7 | +16.56 | 26.3 |  |  | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm_quiet | total | 27-18 | 60.0 | 50.0 | 10.0 | +6.37 | 14.2 |  |  | no edge shown yet |
| money_delta+rlm_quiet | total | 87-97 | 47.3 | 49.9 | -2.6 | -16.99 | -9.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 278-258 | 51.9 | 49.9 | 1.9 | -3.34 | -0.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | total | 193-199 | 49.2 | 49.9 | -0.7 | -21.28 | -5.4 |  |  | no edge shown yet |
| book_lag+money_delta | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.12 | -6.2 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | total | 103-97 | 51.5 | 50.0 | 1.5 | -3.17 | -1.6 |  |  | no edge shown yet |
| money_delta+pin_move | total | 144-129 | 52.7 | 49.9 | 2.8 | +2.77 | 1.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 343-345 | 49.9 | 50.0 | -0.1 | -32.0 | -4.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 416-405 | 50.7 | 50.0 | 0.7 | -25.61 | -3.1 |  |  | no edge shown yet |
| pin_value+rlm_quiet | total | 66-64 | 50.8 | 49.9 | 0.8 | -3.7 | -2.8 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | total | 21-13 | 61.8 | 50.0 | 11.8 | +5.81 | 17.1 |  |  | no edge shown yet |
| consensus_gap+rlm_ratio | total | 36-14 | 72.0 | 50.0 | 22.0 | +18.16 | 36.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 162-135 | 54.5 | 49.9 | 4.6 | +14.14 | 4.8 |  |  | no edge shown yet |
| follow_move+rlm_ratio | total | 300-259 | 53.7 | 49.9 | 3.7 | +16.26 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_rlm | total | 57-42 | 57.6 | 49.9 | 7.6 | +10.32 | 10.4 |  |  | no edge shown yet |
| money_level+rlm_ratio | total | 101-78 | 56.4 | 50.0 | 6.5 | +13.99 | 7.8 |  |  | no edge shown yet |
| money_moving+pin_rlm | total | 187-153 | 55.0 | 49.9 | 5.1 | +18.81 | 5.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | total | 291-253 | 53.5 | 49.9 | 3.6 | +14.04 | 2.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | total | 192-158 | 54.9 | 49.9 | 4.9 | +18.41 | 5.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 173-141 | 55.1 | 49.9 | 5.2 | +17.99 | 5.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | total | 67-47 | 58.8 | 49.9 | 8.8 | +13.74 | 12.0 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | total | 162-135 | 54.5 | 49.9 | 4.6 | +14.14 | 4.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | total | 192-158 | 54.9 | 49.9 | 4.9 | +18.41 | 5.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 70-48 | 59.3 | 50.0 | 9.4 | +15.4 | 13.0 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio+sharp_gap | total | 300-259 | 53.7 | 49.9 | 3.7 | +16.26 | 2.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+pin_rlm | total | 103-81 | 56.0 | 49.9 | 6.0 | +13.62 | 7.4 |  |  | no edge shown yet |
| money_delta+rlm_ratio | total | 161-130 | 55.3 | 49.9 | 5.4 | +17.62 | 6.1 |  |  | no edge shown yet |
| money_delta+pin_value | total | 88-62 | 58.7 | 50.0 | 8.7 | +17.63 | 11.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+rlm_quiet | total | 147-155 | 48.7 | 49.9 | -1.3 | -19.49 | -6.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | total | 88-87 | 50.3 | 49.9 | 0.4 | -5.96 | -3.4 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | total | 165-166 | 49.8 | 49.9 | -0.1 | -13.96 | -4.2 |  |  | no edge shown yet |
| book_lag+pin_rlm | total | 1-0 | 100.0 | 49.9 | 50.1 | +0.88 | 87.7 |  |  | keep collecting (1/30) |

## By market depth (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 1-3k bets | 379-558 | 40.4 | -0.9 | -8.2 |  |
| rlm_quiet | close | 3k+ bets | 165-236 | 41.1 | -0.5 | -8.9 |  |
| rlm_quiet | close | <1k bets | 96-116 | 45.3 | 3.9 | 1.8 |  |
| rlm_quiet | close | pin $1-2k | 200-279 | 41.8 | -1.9 | -8.3 |  |
| rlm_quiet | close | pin $2k+ | 181-244 | 42.6 | 5.5 | 1.7 |  |
| rlm_quiet | close | pin limit <$1k | 110-96 | 53.4 | 3.7 | 6.1 |  |
| pin_move | close | 1-3k bets | 858-808 | 51.5 | 2.3 | 0.7 |  |
| pin_move | close | 3k+ bets | 359-407 | 46.9 | -3.0 | -8.6 |  |
| pin_move | close | <1k bets | 170-165 | 50.7 | 0.7 | 2.2 |  |
| pin_move | close | pin $1-2k | 646-632 | 50.5 | 0.6 | -1.1 |  |
| pin_move | close | pin $2k+ | 518-542 | 48.9 | -0.0 | -4.0 |  |
| pin_move | close | pin limit <$1k | 223-209 | 51.6 | 1.8 | 1.3 |  |
| money_delta | close | 1-3k bets | 483-611 | 44.1 | 0.1 | -7.3 |  |
| money_delta | close | 3k+ bets | 220-283 | 43.7 | 0.4 | -3.1 |  |
| money_delta | close | <1k bets | 96-137 | 41.2 | -1.5 | -2.3 |  |
| money_delta | close | pin $1-2k | 287-314 | 47.8 | 2.2 | 0.5 |  |
| money_delta | close | pin $2k+ | 215-310 | 41.0 | 0.5 | -7.7 |  |
| money_delta | close | pin limit <$1k | 119-106 | 52.9 | 3.2 | 3.4 |  |
| pin_rlm | close | 1-3k bets | 224-272 | 45.2 | 3.9 | 3.8 |  |
| pin_rlm | close | 3k+ bets | 92-139 | 39.8 | -1.2 | -10.6 |  |
| pin_rlm | close | <1k bets | 48-52 | 48.0 | 7.2 | 20.6 |  |
| pin_rlm | close | pin $1-2k | 163-194 | 45.7 | 2.2 | 2.9 |  |
| pin_rlm | close | pin $2k+ | 114-205 | 35.7 | 1.0 | -8.6 |  |
| pin_rlm | close | pin limit <$1k | 87-64 | 57.6 | 8.4 | 21.2 |  |
| follow_move | close | 1-3k bets | 1378-1282 | 51.8 | 1.7 | -3.7 |  |
| follow_move | close | 3k+ bets | 540-562 | 49.0 | -1.7 | -8.0 |  |
| follow_move | close | <1k bets | 335-289 | 53.7 | 2.5 | -2.8 |  |
| follow_move | close | pin $1-2k | 721-734 | 49.6 | -0.6 | -6.0 |  |
| follow_move | close | pin $2k+ | 642-570 | 53.0 | 2.3 | -0.8 |  |
| follow_move | close | pin limit <$1k | 274-248 | 52.5 | 2.4 | 1.4 |  |
| rlm_ratio | close | 1-3k bets | 325-405 | 44.5 | 1.7 | -2.4 |  |
| rlm_ratio | close | 3k+ bets | 123-171 | 41.8 | -0.5 | -8.7 |  |
| rlm_ratio | close | <1k bets | 73-74 | 49.7 | 7.5 | 13.9 |  |
| rlm_ratio | close | pin $1-2k | 194-212 | 47.8 | 3.1 | 2.8 |  |
| rlm_ratio | close | pin $2k+ | 112-170 | 39.7 | 3.3 | -5.1 |  |
| rlm_ratio | close | pin limit <$1k | 105-79 | 57.1 | 7.6 | 13.7 |  |
| money_level | close | 1-3k bets | 1804-1291 | 58.3 | 2.7 | -2.2 |  |
| money_level | close | 3k+ bets | 708-597 | 54.3 | -1.0 | -5.9 |  |
| money_level | close | <1k bets | 404-309 | 56.7 | 0.3 | -8.7 |  |
| money_level | close | pin $1-2k | 869-771 | 53.0 | -0.8 | -6.4 |  |
| money_level | close | pin $2k+ | 816-624 | 56.7 | -1.1 | -6.0 |  |
| money_level | close | pin limit <$1k | 301-304 | 49.8 | -0.5 | -5.8 |  |
| sharp_gap | close | 1-3k bets | 1409-1545 | 47.7 | -0.2 | -6.8 |  |
| sharp_gap | close | 3k+ bets | 574-692 | 45.3 | -2.1 | -7.6 |  |
| sharp_gap | close | <1k bets | 329-344 | 48.9 | 0.4 | -5.1 |  |
| sharp_gap | close | pin $1-2k | 737-834 | 46.9 | -1.3 | -6.3 |  |
| sharp_gap | close | pin $2k+ | 622-765 | 44.8 | -1.2 | -7.1 |  |
| sharp_gap | close | pin limit <$1k | 301-279 | 51.9 | 2.1 | 2.0 |  |
| money_moving | close | 1-3k bets | 1419-1542 | 47.9 | -0.2 | -6.8 |  |
| money_moving | close | 3k+ bets | 577-693 | 45.4 | -2.5 | -8.6 |  |
| money_moving | close | <1k bets | 321-344 | 48.3 | 0.1 | -4.8 |  |
| money_moving | close | pin $1-2k | 737-837 | 46.8 | -1.7 | -6.6 |  |
| money_moving | close | pin $2k+ | 633-755 | 45.6 | -0.6 | -6.1 |  |
| money_moving | close | pin limit <$1k | 293-291 | 50.2 | 0.4 | -1.2 |  |
| pin_value | close | 1-3k bets | 616-569 | 52.0 | 3.4 | 3.2 |  |
| pin_value | close | 3k+ bets | 226-257 | 46.8 | -2.5 | -10.0 |  |
| pin_value | close | <1k bets | 133-115 | 53.6 | 5.4 | 8.9 |  |
| pin_value | close | pin $1-2k | 460-465 | 49.7 | 0.9 | -2.3 |  |
| pin_value | close | pin $2k+ | 280-304 | 47.9 | 0.3 | -1.7 |  |
| pin_value | close | pin limit <$1k | 237-173 | 57.8 | 7.9 | 10.7 |  |
| book_lag | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| book_lag | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| consensus_gap | close | 1-3k bets | 514-518 | 49.8 | -1.0 | -8.4 |  |
| consensus_gap | close | 3k+ bets | 236-214 | 52.4 | -0.3 | 1.5 |  |
| consensus_gap | close | <1k bets | 113-147 | 43.5 | -6.2 | -17.3 |  |
| consensus_gap | close | pin $1-2k | 262-244 | 51.8 | 0.4 | 2.5 |  |
| consensus_gap | close | pin $2k+ | 268-234 | 53.4 | -1.3 | -1.2 |  |
| consensus_gap | close | pin limit <$1k | 92-77 | 54.4 | 4.5 | 5.0 |  |
| consensus_gap+follow_move | close | 1-3k bets | 176-153 | 53.5 | 1.9 | -2.5 |  |
| consensus_gap+money_level | close | 1-3k bets | 354-200 | 63.9 | 3.8 | 3.1 |  |
| consensus_gap+money_moving | close | 1-3k bets | 223-264 | 45.8 | -2.1 | -7.9 |  |
| consensus_gap+pin_move | close | 1-3k bets | 130-109 | 54.4 | 3.6 | 8.1 |  |
| consensus_gap+pin_value | close | 1-3k bets | 187-184 | 50.4 | 3.6 | 3.0 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 223-268 | 45.4 | -2.1 | -8.3 |  |
| follow_move+money_level | close | 1-3k bets | 819-562 | 59.3 | 3.4 | -1.3 |  |
| follow_move+money_moving | close | 1-3k bets | 736-758 | 49.3 | 0.9 | -3.8 |  |
| follow_move+pin_move | close | 1-3k bets | 625-593 | 51.3 | 2.1 | -0.4 |  |
| follow_move+pin_value | close | 1-3k bets | 224-177 | 55.9 | 6.5 | 8.1 |  |
| follow_move+sharp_gap | close | 1-3k bets | 739-762 | 49.2 | 1.0 | -3.5 |  |
| money_level+money_moving | close | 1-3k bets | 963-796 | 54.7 | 1.9 | -2.4 |  |
| money_level+pin_move | close | 1-3k bets | 469-387 | 54.8 | 2.0 | -0.4 |  |
| money_level+pin_value | close | 1-3k bets | 317-257 | 55.2 | 5.3 | 3.3 |  |
| money_level+sharp_gap | close | 1-3k bets | 948-791 | 54.5 | 1.8 | -2.4 |  |
| money_moving+pin_move | close | 1-3k bets | 495-490 | 50.3 | 2.4 | 1.1 |  |
| money_moving+pin_value | close | 1-3k bets | 280-277 | 50.3 | 2.3 | 0.9 |  |
| money_moving+sharp_gap | close | 1-3k bets | 1367-1495 | 47.8 | -0.2 | -6.4 |  |
| pin_move+pin_value | close | 1-3k bets | 283-243 | 53.8 | 4.3 | 3.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 498-495 | 50.2 | 2.4 | 1.0 |  |
| pin_value+sharp_gap | close | 1-3k bets | 285-286 | 49.9 | 1.9 | 0.0 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 379-558 | 40.4 | -0.9 | -8.2 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 208-315 | 39.8 | -1.0 | -7.0 |  |
| consensus_gap+money_delta | close | 1-3k bets | 50-97 | 34.0 | -4.4 | -17.0 |  |
| follow_move+money_delta | close | 1-3k bets | 249-297 | 45.6 | 0.8 | -7.5 |  |
| money_delta+money_level | close | 1-3k bets | 148-142 | 51.0 | 3.3 | 2.7 |  |
| money_delta+money_moving | close | 1-3k bets | 353-495 | 41.6 | -1.0 | -9.9 |  |
| money_delta+pin_value | close | 1-3k bets | 107-92 | 53.8 | 6.7 | 10.0 |  |
| money_delta+sharp_gap | close | 1-3k bets | 352-491 | 41.8 | -0.9 | -9.6 |  |
| book_lag+money_delta | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | 1-3k bets | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | 1-3k bets | 181-193 | 48.4 | 3.0 | -0.9 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 32-49 | 39.5 | 1.3 | 2.6 |  |
| money_level+pin_rlm | close | 1-3k bets | 76-55 | 58.0 | 10.7 | 12.2 |  |
| pin_move+pin_rlm | close | 1-3k bets | 213-221 | 49.1 | 6.1 | 8.2 |  |
| pin_rlm+pin_value | close | 1-3k bets | 63-58 | 52.1 | 6.2 | 11.6 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 224-272 | 45.2 | 3.9 | 3.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 117-154 | 43.2 | 2.0 | -5.5 |  |
| money_moving+pin_rlm | close | 1-3k bets | 219-264 | 45.3 | 4.0 | 4.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 37-50 | 42.5 | 2.9 | 0.6 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 325-405 | 44.5 | 1.7 | -2.4 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 164-218 | 42.9 | 0.0 | -10.6 |  |
| money_level+rlm_ratio | close | 1-3k bets | 122-110 | 52.6 | 4.5 | 1.8 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 317-394 | 44.6 | 1.7 | -2.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 189-187 | 50.3 | 6.3 | 8.2 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 61-46 | 57.0 | 8.8 | 9.1 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 325-405 | 44.5 | 1.7 | -2.4 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 28-66 | 29.8 | -7.2 | -24.0 |  |
| follow_move+pin_rlm | close | 1-3k bets | 177-198 | 47.2 | 4.7 | 3.5 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 202-311 | 39.4 | -1.3 | -7.6 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 192-232 | 45.3 | 2.2 | -0.5 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 96-140 | 40.7 | 1.2 | -2.1 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 177-198 | 47.2 | 4.7 | 3.5 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 169-269 | 38.6 | -1.0 | -6.4 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 115-184 | 38.5 | -2.9 | -17.7 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 53-58 | 47.7 | 0.3 | 0.7 |  |
| book_lag+pin_rlm | close | 1-3k bets | 1-0 | 100.0 | 50.1 | 87.7 |  |
| consensus_gap+follow_move | close | 3k+ bets | 94-68 | 58.0 | 2.0 | 2.0 |  |
| consensus_gap+money_moving | close | 3k+ bets | 102-118 | 46.4 | -3.4 | 3.6 |  |
| consensus_gap+pin_move | close | 3k+ bets | 69-58 | 54.3 | -0.1 | -0.1 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 11-17 | 39.3 | -2.3 | -11.8 |  |
| consensus_gap+pin_value | close | 3k+ bets | 80-76 | 51.3 | 2.8 | 2.4 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 14-13 | 51.9 | 9.8 | 15.1 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 102-118 | 46.4 | -2.6 | 5.3 |  |
| follow_move+money_moving | close | 3k+ bets | 274-346 | 44.2 | -4.3 | -13.5 |  |
| follow_move+pin_move | close | 3k+ bets | 278-290 | 48.9 | -1.1 | -4.4 |  |
| follow_move+pin_rlm | close | 3k+ bets | 81-99 | 45.0 | 2.8 | -0.0 |  |
| follow_move+pin_value | close | 3k+ bets | 82-91 | 47.4 | -2.5 | -10.6 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 123-171 | 41.8 | -0.5 | -8.7 |  |
| follow_move+sharp_gap | close | 3k+ bets | 272-346 | 44.0 | -3.9 | -12.5 |  |
| money_moving+pin_move | close | 3k+ bets | 187-248 | 43.0 | -5.3 | -13.9 |  |
| money_moving+pin_rlm | close | 3k+ bets | 88-132 | 40.0 | -0.8 | -9.8 |  |
| money_moving+pin_value | close | 3k+ bets | 105-139 | 43.0 | -5.5 | -14.7 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 117-165 | 41.5 | -0.9 | -9.4 |  |
| money_moving+sharp_gap | close | 3k+ bets | 553-667 | 45.3 | -2.2 | -8.0 |  |
| pin_move+pin_rlm | close | 3k+ bets | 87-114 | 43.3 | 0.3 | -3.5 |  |
| pin_move+pin_value | close | 3k+ bets | 103-124 | 45.4 | -4.3 | -14.4 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 81-96 | 45.8 | 2.0 | -0.2 |  |
| pin_move+sharp_gap | close | 3k+ bets | 184-252 | 42.2 | -5.8 | -14.4 |  |
| pin_rlm+pin_value | close | 3k+ bets | 23-30 | 43.4 | -3.9 | -17.6 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 81-99 | 45.0 | 2.8 | -0.0 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 92-139 | 39.8 | -1.2 | -10.6 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 22-24 | 47.8 | -0.8 | -9.1 |  |
| pin_value+sharp_gap | close | 3k+ bets | 107-140 | 43.3 | -5.4 | -14.2 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 123-171 | 41.8 | -0.5 | -8.7 |  |
| follow_move+money_delta | close | 3k+ bets | 94-142 | 39.8 | -3.7 | -13.7 |  |
| money_level+money_moving | close | 3k+ bets | 358-362 | 49.7 | -2.9 | -8.9 |  |
| money_level+sharp_gap | close | 3k+ bets | 349-356 | 49.5 | -2.6 | -8.4 |  |
| follow_move+money_level | close | 3k+ bets | 299-260 | 53.5 | -2.9 | -9.4 |  |
| money_level+rlm_ratio | close | 3k+ bets | 36-40 | 47.4 | 0.8 | -4.8 |  |
| consensus_gap+money_level | close | 3k+ bets | 150-116 | 56.4 | -3.4 | -7.4 |  |
| money_level+pin_move | close | 3k+ bets | 179-185 | 49.2 | -5.0 | -11.9 |  |
| money_level+pin_value | close | 3k+ bets | 114-132 | 46.3 | -4.2 | -13.6 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 19-24 | 44.2 | 2.8 | -4.0 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 165-236 | 41.1 | -0.5 | -8.9 |  |
| money_delta+money_moving | close | 3k+ bets | 166-226 | 42.3 | -0.1 | -2.6 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 73-117 | 38.4 | -1.5 | -11.4 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 91-144 | 38.7 | -2.5 | -13.6 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 87-142 | 38.0 | -3.3 | -15.2 |  |
| consensus_gap+money_delta | close | 3k+ bets | 34-36 | 48.6 | 9.0 | 32.4 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 48-82 | 36.9 | -3.3 | -13.5 |  |
| money_delta+sharp_gap | close | 3k+ bets | 162-219 | 42.5 | 0.3 | -1.9 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 94-116 | 44.8 | 2.1 | -0.1 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 46-69 | 40.0 | 0.1 | -5.5 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 23-33 | 41.1 | -8.0 | -22.0 |  |
| money_delta+money_level | close | 3k+ bets | 59-69 | 46.1 | 0.3 | -7.3 |  |
| money_level+pin_rlm | close | 3k+ bets | 25-25 | 50.0 | 5.5 | 3.3 |  |
| money_delta+pin_value | close | 3k+ bets | 47-53 | 47.0 | -0.1 | -7.5 |  |
| money_delta+pin_move | close | 3k+ bets | 76-101 | 42.9 | -2.3 | -6.9 |  |
| money_delta+pin_rlm | close | 3k+ bets | 54-73 | 42.5 | 1.7 | -1.3 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 65-86 | 43.0 | 1.2 | -2.6 |  |
| book_lag+pin_move | close | 3k+ bets | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_level+money_moving | close | <1k bets | 205-181 | 53.1 | -0.4 | -9.9 |  |
| money_level+sharp_gap | close | <1k bets | 216-182 | 54.3 | 0.4 | -9.3 |  |
| money_moving+sharp_gap | close | <1k bets | 313-337 | 48.2 | 0.0 | -4.9 |  |
| consensus_gap+money_level | close | <1k bets | 74-61 | 54.8 | -5.6 | -18.7 |  |
| consensus_gap+money_moving | close | <1k bets | 46-70 | 39.7 | -8.5 | -19.2 |  |
| consensus_gap+pin_move | close | <1k bets | 16-21 | 43.2 | -10.6 | -15.1 |  |
| consensus_gap+pin_value | close | <1k bets | 31-36 | 46.3 | 0.2 | 7.7 |  |
| consensus_gap+sharp_gap | close | <1k bets | 45-72 | 38.5 | -9.2 | -20.8 |  |
| money_level+pin_move | close | <1k bets | 86-83 | 50.9 | -2.8 | -8.9 |  |
| money_level+pin_value | close | <1k bets | 55-58 | 48.7 | -1.5 | -8.7 |  |
| money_moving+pin_move | close | <1k bets | 86-92 | 48.3 | 0.5 | 6.4 |  |
| money_moving+pin_value | close | <1k bets | 53-46 | 53.5 | 6.0 | 15.3 |  |
| pin_move+pin_value | close | <1k bets | 58-49 | 54.2 | 4.9 | 6.6 |  |
| pin_move+sharp_gap | close | <1k bets | 86-92 | 48.3 | 0.3 | 4.6 |  |
| pin_value+sharp_gap | close | <1k bets | 52-45 | 53.6 | 5.9 | 15.7 |  |
| follow_move+money_delta | close | <1k bets | 47-60 | 43.9 | 0.6 | 0.7 |  |
| follow_move+money_moving | close | <1k bets | 159-145 | 52.3 | 3.4 | 2.8 |  |
| follow_move+pin_move | close | <1k bets | 116-112 | 50.9 | 0.8 | 4.0 |  |
| follow_move+sharp_gap | close | <1k bets | 160-145 | 52.5 | 3.1 | 1.3 |  |
| money_delta+money_moving | close | <1k bets | 69-108 | 39.0 | -2.1 | -0.8 |  |
| money_delta+pin_move | close | <1k bets | 23-39 | 37.1 | -7.2 | -7.1 |  |
| money_delta+sharp_gap | close | <1k bets | 69-108 | 39.0 | -2.1 | -0.8 |  |
| follow_move+rlm_quiet | close | <1k bets | 96-116 | 45.3 | 3.9 | 1.8 |  |
| follow_move+rlm_ratio | close | <1k bets | 73-74 | 49.7 | 7.5 | 13.9 |  |
| money_delta+rlm_quiet | close | <1k bets | 29-36 | 44.6 | 4.4 | 12.5 |  |
| money_delta+rlm_ratio | close | <1k bets | 36-45 | 44.4 | 2.5 | 7.0 |  |
| money_moving+rlm_quiet | close | <1k bets | 57-51 | 52.8 | 11.6 | 28.2 |  |
| money_moving+rlm_ratio | close | <1k bets | 73-73 | 50.0 | 7.8 | 14.7 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 47-44 | 51.6 | 11.9 | 28.4 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 55-52 | 51.4 | 10.1 | 23.5 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 73-74 | 49.7 | 7.5 | 13.9 |  |
| follow_move+money_level | close | <1k bets | 185-117 | 61.3 | 3.2 | -4.1 |  |
| consensus_gap+money_delta | close | <1k bets | 11-27 | 28.9 | -6.9 | -9.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 4-7 | 36.4 | 2.7 | 18.7 |  |
| money_delta+pin_rlm | close | <1k bets | 21-35 | 37.5 | -2.5 | 0.6 |  |
| money_moving+pin_rlm | close | <1k bets | 48-52 | 48.0 | 7.2 | 20.6 |  |
| pin_rlm+sharp_gap | close | <1k bets | 48-52 | 48.0 | 7.2 | 20.6 |  |
| money_delta+pin_value | close | <1k bets | 18-13 | 58.1 | 11.4 | 33.2 |  |
| consensus_gap+follow_move | close | <1k bets | 34-28 | 54.8 | -1.6 | -15.1 |  |
| follow_move+pin_rlm | close | <1k bets | 38-35 | 52.1 | 10.0 | 31.7 |  |
| follow_move+pin_value | close | <1k bets | 45-25 | 64.3 | 15.1 | 23.2 |  |
| pin_move+pin_rlm | close | <1k bets | 44-39 | 53.0 | 9.6 | 30.9 |  |
| pin_move+rlm_quiet | close | <1k bets | 39-35 | 52.7 | 8.9 | 33.9 |  |
| pin_move+rlm_ratio | close | <1k bets | 36-33 | 52.2 | 8.1 | 30.7 |  |
| pin_rlm+pin_value | close | <1k bets | 12-7 | 63.2 | 19.3 | 41.8 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 26-18 | 59.1 | 19.7 | 64.9 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 38-35 | 52.1 | 10.0 | 31.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 14-8 | 63.6 | 14.8 | 25.3 |  |
| pin_value+rlm_ratio | close | <1k bets | 10-3 | 76.9 | 29.0 | 52.5 |  |
| money_delta+money_level | close | <1k bets | 18-32 | 36.0 | -9.0 | -28.7 |  |
| money_level+pin_rlm | close | <1k bets | 13-15 | 46.4 | 1.4 | -9.2 |  |
| money_level+rlm_ratio | close | <1k bets | 21-24 | 46.7 | 1.0 | -8.9 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 4-8 | 33.3 | -3.6 | -36.2 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-8 | 20.0 | -16.5 | -62.2 |  |
| consensus_gap+follow_move | close | pin $1-2k | 100-80 | 55.6 | 2.2 | 0.4 |  |
| consensus_gap+money_moving | close | pin $1-2k | 115-123 | 48.3 | -0.9 | 3.7 |  |
| consensus_gap+pin_move | close | pin $1-2k | 98-86 | 53.3 | 0.8 | 6.2 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 21-25 | 45.7 | 4.3 | 20.7 |  |
| consensus_gap+pin_value | close | pin $1-2k | 138-142 | 49.3 | 1.9 | 0.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 23-19 | 54.8 | 10.1 | 14.7 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 113-120 | 48.5 | 0.1 | 5.2 |  |
| follow_move+money_moving | close | pin $1-2k | 405-445 | 47.6 | -1.1 | -5.5 |  |
| follow_move+pin_move | close | pin $1-2k | 466-475 | 49.5 | -0.3 | -3.3 |  |
| follow_move+pin_rlm | close | pin $1-2k | 138-152 | 47.6 | 2.9 | 5.0 |  |
| follow_move+pin_value | close | pin $1-2k | 167-161 | 50.9 | 1.2 | -3.8 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 194-212 | 47.8 | 3.1 | 2.8 |  |
| follow_move+sharp_gap | close | pin $1-2k | 408-445 | 47.8 | -0.8 | -5.1 |  |
| money_moving+pin_move | close | pin $1-2k | 357-389 | 47.9 | -1.0 | -2.9 |  |
| money_moving+pin_rlm | close | pin $1-2k | 158-185 | 46.1 | 2.2 | 4.1 |  |
| money_moving+pin_value | close | pin $1-2k | 194-222 | 46.6 | -1.8 | -7.7 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 190-203 | 48.3 | 3.4 | 4.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 713-810 | 46.8 | -1.5 | -6.2 |  |
| pin_move+pin_rlm | close | pin $1-2k | 158-168 | 48.5 | 3.5 | 8.0 |  |
| pin_move+pin_value | close | pin $1-2k | 207-211 | 49.5 | -0.3 | -5.5 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 148-149 | 49.8 | 3.9 | 8.1 |  |
| pin_move+sharp_gap | close | pin $1-2k | 360-394 | 47.7 | -0.8 | -3.1 |  |
| pin_rlm+pin_value | close | pin $1-2k | 41-50 | 45.1 | -2.6 | -10.1 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 138-152 | 47.6 | 2.9 | 5.0 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 163-194 | 45.7 | 2.2 | 2.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 42-41 | 50.6 | 1.5 | -3.7 |  |
| pin_value+sharp_gap | close | pin $1-2k | 196-220 | 47.1 | -1.3 | -6.9 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 194-212 | 47.8 | 3.1 | 2.8 |  |
| follow_move+money_level | close | pin $1-2k | 419-360 | 53.8 | -0.2 | -5.6 |  |
| money_level+rlm_ratio | close | pin $1-2k | 72-63 | 53.3 | 5.9 | 3.7 |  |
| money_level+sharp_gap | close | pin $1-2k | 460-471 | 49.4 | -2.0 | -8.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 13-23 | 36.1 | -6.0 | -19.4 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 200-279 | 41.8 | -1.9 | -8.3 |  |
| money_level+money_moving | close | pin $1-2k | 463-475 | 49.4 | -2.3 | -8.9 |  |
| consensus_gap+money_level | close | pin $1-2k | 165-128 | 56.3 | -0.9 | -4.4 |  |
| money_level+pin_value | close | pin $1-2k | 231-216 | 51.7 | 1.7 | -3.4 |  |
| money_level+pin_move | close | pin $1-2k | 346-324 | 51.6 | -0.9 | -5.7 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 120-156 | 43.5 | -0.2 | -0.5 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 136-169 | 44.6 | -0.5 | -0.5 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 74-103 | 41.8 | -1.3 | 1.4 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 97-133 | 42.2 | -0.5 | -0.6 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 120-159 | 43.0 | -0.5 | -1.9 |  |
| money_level+pin_rlm | close | pin $1-2k | 51-47 | 52.0 | 5.8 | 2.0 |  |
| follow_move+money_delta | close | pin $1-2k | 150-170 | 46.9 | 1.3 | -3.3 |  |
| money_delta+money_moving | close | pin $1-2k | 206-254 | 44.8 | 0.6 | -2.5 |  |
| money_delta+pin_move | close | pin $1-2k | 139-144 | 49.1 | 2.6 | 2.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 92-110 | 45.5 | 2.4 | 1.0 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 102-120 | 45.9 | 1.8 | -2.1 |  |
| money_delta+sharp_gap | close | pin $1-2k | 205-250 | 45.1 | 0.9 | -1.9 |  |
| book_lag+pin_move | close | pin $1-2k | 1-0 | 100.0 | 47.9 | 87.7 |  |
| money_delta+money_level | close | pin $1-2k | 85-82 | 50.9 | 3.3 | -1.0 |  |
| consensus_gap+money_delta | close | pin $1-2k | 33-35 | 48.5 | 7.4 | 29.0 |  |
| money_delta+pin_value | close | pin $1-2k | 86-78 | 52.4 | 4.3 | 5.1 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 65-102 | 38.9 | -3.9 | -13.4 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 35-60 | 36.8 | -12.1 | -29.2 |  |
| consensus_gap+follow_move | close | pin $2k+ | 89-62 | 58.9 | 1.2 | -2.7 |  |
| consensus_gap+money_delta | close | pin $2k+ | 21-49 | 30.0 | -5.4 | -31.5 |  |
| consensus_gap+money_level | close | pin $2k+ | 182-117 | 60.9 | -3.7 | -6.5 |  |
| consensus_gap+money_moving | close | pin $2k+ | 96-137 | 41.2 | -7.3 | -10.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 82-76 | 51.9 | -1.1 | -4.6 |  |
| consensus_gap+pin_value | close | pin $2k+ | 92-96 | 48.9 | 3.6 | 7.0 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-20 | 28.6 | -5.9 | -37.6 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 96-141 | 40.5 | -7.8 | -10.4 |  |
| follow_move+money_delta | close | pin $2k+ | 89-131 | 40.5 | 0.1 | -9.8 |  |
| follow_move+money_level | close | pin $2k+ | 356-236 | 60.1 | 0.5 | -3.0 |  |
| follow_move+money_moving | close | pin $2k+ | 290-325 | 47.2 | 0.7 | -5.1 |  |
| follow_move+pin_move | close | pin $2k+ | 399-375 | 51.6 | 2.4 | 0.9 |  |
| follow_move+pin_value | close | pin $2k+ | 84-73 | 53.5 | 5.1 | 7.5 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 112-170 | 39.7 | 3.3 | -5.1 |  |
| follow_move+sharp_gap | close | pin $2k+ | 284-327 | 46.5 | 0.2 | -5.8 |  |
| money_delta+money_level | close | pin $2k+ | 58-58 | 50.0 | 5.1 | 1.2 |  |
| money_delta+money_moving | close | pin $2k+ | 155-247 | 38.6 | 0.4 | -8.4 |  |
| money_delta+pin_move | close | pin $2k+ | 85-134 | 38.8 | -2.6 | -13.2 |  |
| money_delta+pin_value | close | pin $2k+ | 47-62 | 43.1 | -0.9 | -6.7 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 53-91 | 36.8 | 0.2 | -10.9 |  |
| money_delta+sharp_gap | close | pin $2k+ | 153-244 | 38.5 | 0.3 | -8.3 |  |
| money_level+money_moving | close | pin $2k+ | 426-398 | 51.7 | -1.3 | -5.8 |  |
| money_level+pin_move | close | pin $2k+ | 267-218 | 55.1 | -0.8 | -4.0 |  |
| money_level+pin_value | close | pin $2k+ | 129-133 | 49.2 | -1.1 | -8.7 |  |
| money_level+rlm_ratio | close | pin $2k+ | 37-39 | 48.7 | 3.5 | -1.9 |  |
| money_level+sharp_gap | close | pin $2k+ | 420-403 | 51.0 | -1.8 | -6.4 |  |
| money_moving+pin_move | close | pin $2k+ | 266-309 | 46.3 | 0.2 | -5.0 |  |
| money_moving+pin_value | close | pin $2k+ | 136-163 | 45.5 | -1.0 | -2.7 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 112-168 | 40.0 | 3.6 | -4.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 614-747 | 45.1 | -0.9 | -6.5 |  |
| pin_move+pin_value | close | pin $2k+ | 124-128 | 49.2 | 0.4 | -5.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 90-115 | 43.9 | 6.1 | 4.8 |  |
| pin_move+sharp_gap | close | pin $2k+ | 262-313 | 45.6 | -0.5 | -5.8 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 15-17 | 46.9 | 3.6 | -7.3 |  |
| pin_value+sharp_gap | close | pin $2k+ | 136-167 | 44.9 | -1.8 | -4.0 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 112-170 | 39.7 | 3.3 | -5.1 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 14-43 | 24.6 | -9.2 | -33.2 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 12-24 | 33.3 | -0.9 | -28.6 |  |
| follow_move+pin_rlm | close | pin $2k+ | 91-130 | 41.2 | 5.7 | 1.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 181-244 | 42.6 | 5.5 | 1.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 114-202 | 36.1 | 1.5 | -7.8 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 87-138 | 38.7 | 4.5 | -3.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 100-142 | 41.3 | 4.8 | 0.6 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 130-161 | 44.7 | 6.3 | 5.3 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 57-98 | 36.8 | 5.0 | -0.3 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 91-130 | 41.2 | 5.7 | 1.2 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 114-205 | 35.7 | 1.0 | -8.6 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 67-117 | 36.4 | 4.5 | -3.9 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 86-139 | 38.2 | 3.9 | -4.8 |  |
| money_delta+pin_rlm | close | pin $2k+ | 56-116 | 32.6 | -1.9 | -15.9 |  |
| money_level+pin_rlm | close | pin $2k+ | 36-27 | 57.1 | 13.4 | 14.8 |  |
| pin_rlm+pin_value | close | pin $2k+ | 21-31 | 40.4 | 0.3 | -2.6 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 51-86 | 37.2 | 0.8 | -10.9 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 18-22 | 45.0 | 1.5 | 12.5 |  |
| follow_move+money_delta | close | pin limit <$1k | 65-66 | 49.6 | -0.0 | -4.7 |  |
| money_level+money_moving | close | pin limit <$1k | 153-160 | 48.9 | -1.1 | -6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 153-152 | 50.2 | 0.1 | -4.5 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 278-264 | 51.3 | 1.6 | 1.2 |  |
| consensus_gap+money_level | close | pin limit <$1k | 49-47 | 51.0 | 0.7 | -5.0 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 35-26 | 57.4 | 8.1 | 15.6 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 69-58 | 54.3 | 4.7 | 6.0 |  |
| follow_move+money_moving | close | pin limit <$1k | 169-161 | 51.2 | 1.5 | 0.4 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 178-161 | 52.5 | 2.7 | 2.5 |  |
| money_level+pin_move | close | pin limit <$1k | 121-116 | 51.1 | 1.0 | -2.9 |  |
| money_level+pin_value | close | pin limit <$1k | 126-99 | 56.0 | 5.9 | 5.8 |  |
| pin_move+pin_value | close | pin limit <$1k | 113-78 | 59.2 | 9.2 | 14.7 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 39-20 | 66.1 | 16.3 | 23.5 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 44-40 | 52.4 | 3.3 | 4.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 47-43 | 52.2 | 3.0 | 3.9 |  |
| follow_move+money_level | close | pin limit <$1k | 138-130 | 51.5 | 1.1 | -2.6 |  |
| follow_move+pin_move | close | pin limit <$1k | 154-148 | 51.0 | 1.2 | -0.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 100-60 | 62.5 | 12.4 | 18.6 |  |
| money_moving+pin_move | close | pin limit <$1k | 145-135 | 51.8 | 2.1 | 3.2 |  |
| money_moving+pin_value | close | pin limit <$1k | 108-78 | 58.1 | 8.2 | 12.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 146-135 | 52.0 | 2.2 | 3.5 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 112-85 | 56.9 | 7.0 | 10.2 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 110-96 | 53.4 | 3.7 | 6.1 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 75-58 | 56.4 | 6.9 | 13.7 |  |
| money_delta+money_moving | close | pin limit <$1k | 98-89 | 52.4 | 2.8 | 2.9 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 17-11 | 60.7 | 12.3 | 31.2 |  |
| money_delta+money_level | close | pin limit <$1k | 32-35 | 47.8 | -2.2 | -8.5 |  |
| money_delta+pin_value | close | pin limit <$1k | 39-18 | 68.4 | 18.8 | 37.9 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 96-87 | 52.5 | 2.9 | 3.0 |  |
| book_lag+money_delta | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_level | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+money_moving | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+pin_move | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| book_lag+sharp_gap | close | pin limit <$1k | 1-1 | 50.0 | 0.0 | -6.2 |  |
| money_delta+pin_move | close | pin limit <$1k | 56-55 | 50.5 | 1.0 | 0.7 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 12-5 | 70.6 | 23.2 | 60.5 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 44-36 | 55.0 | 5.9 | 11.2 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 83-61 | 57.6 | 8.5 | 21.8 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 86-64 | 57.3 | 8.0 | 17.8 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 36-14 | 72.0 | 22.5 | 46.3 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 87-64 | 57.6 | 8.4 | 21.2 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 12-4 | 75.0 | 26.3 | 43.3 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 37-17 | 68.5 | 18.5 | 31.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 33-29 | 53.2 | 3.9 | 2.4 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 59-53 | 52.7 | 3.3 | 7.7 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 67-50 | 57.3 | 7.9 | 16.2 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 105-79 | 57.1 | 7.6 | 13.7 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 53-46 | 53.5 | 4.0 | 3.0 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 68-56 | 54.8 | 5.4 | 11.2 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 98-75 | 56.6 | 7.2 | 13.3 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 68-52 | 56.7 | 7.3 | 14.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 37-26 | 58.7 | 9.8 | 24.3 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 67-50 | 57.3 | 7.9 | 16.2 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 64-46 | 58.2 | 8.8 | 18.3 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 105-79 | 57.1 | 7.6 | 13.7 |  |
| money_level+pin_rlm | close | pin limit <$1k | 27-21 | 56.2 | 6.3 | 7.8 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 34-28 | 54.8 | 5.2 | 6.0 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 36-15 | 70.6 | 20.6 | 34.9 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 12-6 | 66.7 | 17.9 | 27.4 |  |
| book_lag+pin_rlm | close | pin limit <$1k | 1-0 | 100.0 | 50.1 | 87.7 |  |
| rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.1 | -14.9 | 0.06 |
| rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.6 | -5.1 | -0.03 |
| rlm_quiet | early | <1k bets | 76-96 | 44.2 | 7.6 | 16.2 | 0.32 |
| rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.5 | -8.7 | -0.41 |
| rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| rlm_quiet | early | pin limit <$1k | 10-13 | 43.5 | -2.7 | -14.0 | 0.14 |
| pin_move | early | 1-3k bets | 1-6 | 14.3 | -36.0 | -73.6 | 0.19 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.9 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 27-38 | 41.5 | -9.3 | -21.4 | 0.16 |
| pin_move | early | pin $1-2k | 10-22 | 31.2 | -21.1 | -40.3 | 0.28 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.0 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 18-26 | 40.9 | -9.1 | -23.2 | 0.28 |
| money_delta | early | 1-3k bets | 2-3 | 40.0 | -5.6 | -25.9 | -0.34 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 15-13 | 53.6 | 14.5 | 36.7 | 0.95 |
| money_delta | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 7-1 | 87.5 | 37.3 | 66.3 | 0.0 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -38.9 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_rlm | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| follow_move | early | 1-3k bets | 40-26 | 60.6 | 10.1 | 10.1 | 0.12 |
| follow_move | early | 3k+ bets | 4-4 | 50.0 | -5.3 | -8.6 | -0.34 |
| follow_move | early | <1k bets | 1216-1073 | 53.1 | 2.6 | -2.2 | 0.11 |
| follow_move | early | pin $1-2k | 58-49 | 54.2 | 4.6 | 2.0 | -0.47 |
| follow_move | early | pin $2k+ | 3-3 | 50.0 | -3.3 | -15.7 | 1.12 |
| follow_move | early | pin limit <$1k | 101-79 | 56.1 | 6.8 | 6.4 | -0.07 |
| rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.8 | 53.4 | -0.09 |
| rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| rlm_ratio | early | <1k bets | 48-44 | 52.2 | 14.9 | 41.6 | 0.45 |
| rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.5 | -2.8 | -1.3 |
| rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 28.9 | 40.1 | 0.23 |
| money_level | early | 1-3k bets | 46-24 | 65.7 | 10.4 | 10.0 | 0.16 |
| money_level | early | 3k+ bets | 5-4 | 55.6 | 3.3 | -7.7 | -0.39 |
| money_level | early | <1k bets | 309-205 | 60.1 | 1.1 | -5.3 | -0.11 |
| money_level | early | pin $1-2k | 34-18 | 65.4 | 3.2 | 1.6 | -0.08 |
| money_level | early | pin $2k+ | 4-2 | 66.7 | 12.6 | 2.3 | -0.47 |
| money_level | early | pin limit <$1k | 52-43 | 54.7 | 3.7 | 1.4 | 0.23 |
| sharp_gap | early | 1-3k bets | 37-33 | 52.9 | 6.2 | 10.6 | -0.02 |
| sharp_gap | early | 3k+ bets | 3-6 | 33.3 | -14.4 | -44.9 | 0.21 |
| sharp_gap | early | <1k bets | 254-219 | 53.7 | 4.7 | 5.9 | 0.2 |
| sharp_gap | early | pin $1-2k | 25-25 | 50.0 | -4.2 | -12.1 | -0.29 |
| sharp_gap | early | pin $2k+ | 2-4 | 33.3 | -5.9 | -34.9 | -0.88 |
| sharp_gap | early | pin limit <$1k | 47-41 | 53.4 | 6.3 | 7.8 | 0.22 |
| money_moving | early | 1-3k bets | 33-18 | 64.7 | 13.8 | 21.5 | 0.13 |
| money_moving | early | 3k+ bets | 6-1 | 85.7 | 36.3 | 60.1 | -0.93 |
| money_moving | early | <1k bets | 178-152 | 53.9 | 3.9 | 5.8 | 0.26 |
| money_moving | early | pin $1-2k | 15-17 | 46.9 | -7.1 | -24.7 | 0.4 |
| money_moving | early | pin $2k+ | 3-3 | 50.0 | 11.4 | -4.3 | -0.88 |
| money_moving | early | pin limit <$1k | 47-21 | 69.1 | 19.4 | 36.6 | 0.34 |
| pin_value | early | 1-3k bets | 17-13 | 56.7 | 7.8 | 6.6 | -0.13 |
| pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| pin_value | early | <1k bets | 76-89 | 46.1 | -3.2 | -12.9 | 0.15 |
| pin_value | early | pin $1-2k | 23-41 | 35.9 | -12.1 | -32.6 | 0.21 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 71-63 | 53.0 | 3.2 | 0.3 | 0.07 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-4 | 20.0 | -31.2 | -61.8 | -1.4 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 16-20 | 44.4 | -3.7 | -13.0 | 0.11 |
| consensus_gap | early | 3k+ bets | 2-2 | 50.0 | 6.1 | -7.1 | 1.67 |
| consensus_gap | early | <1k bets | 592-635 | 48.2 | -2.9 | -10.7 | 0.43 |
| consensus_gap | early | pin $1-2k | 32-37 | 46.4 | -3.6 | -14.4 | 0.42 |
| consensus_gap | early | pin $2k+ | 2-2 | 50.0 | 6.1 | -7.1 | 0.12 |
| consensus_gap | early | pin limit <$1k | 43-53 | 44.8 | -7.1 | -16.3 | 0.32 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-3 | 40.0 | -5.6 | -25.9 | -0.34 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -20.0 | -53.2 | -0.43 |
| money_level+money_moving | early | 1-3k bets | 24-8 | 75.0 | 19.5 | 26.4 | 0.22 |
| money_level+pin_value | early | 1-3k bets | 10-6 | 62.5 | 12.7 | 18.0 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 27-16 | 62.8 | 11.8 | 15.9 | 0.13 |
| money_moving+pin_value | early | 1-3k bets | 8-5 | 61.5 | 11.9 | 15.2 | 0.0 |
| money_moving+sharp_gap | early | 1-3k bets | 19-11 | 63.3 | 16.1 | 30.2 | 0.2 |
| pin_value+sharp_gap | early | 1-3k bets | 10-6 | 62.5 | 12.5 | 17.7 | -0.12 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 10-6 | 62.5 | 13.5 | 6.5 | 0.52 |
| consensus_gap+pin_value | early | 1-3k bets | 9-5 | 64.3 | 17.0 | 19.5 | 0.21 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -1.2 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 10-8 | 55.6 | 7.5 | 4.3 | -0.28 |
| follow_move+rlm_quiet | early | 1-3k bets | 5-11 | 31.2 | -10.1 | -14.9 | 0.06 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-3 | 25.0 | -19.0 | -54.2 | -0.5 |
| consensus_gap+money_level | early | 1-3k bets | 11-7 | 61.1 | 4.4 | -2.3 | 0.23 |
| consensus_gap+sharp_gap | early | 1-3k bets | 7-9 | 43.8 | 4.0 | 10.3 | -0.09 |
| follow_move+money_level | early | 1-3k bets | 30-12 | 71.4 | 16.6 | 17.9 | 0.23 |
| follow_move+sharp_gap | early | 1-3k bets | 22-13 | 62.9 | 15.2 | 26.7 | 0.06 |
| follow_move+rlm_ratio | early | 1-3k bets | 9-5 | 64.3 | 21.8 | 53.4 | -0.09 |
| money_level+rlm_ratio | early | 1-3k bets | 6-1 | 85.7 | 38.0 | 66.9 | -0.31 |
| pin_value+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 16.6 | 26.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 9-5 | 64.3 | 21.8 | 53.4 | -0.09 |
| follow_move+money_moving | early | 1-3k bets | 19-6 | 76.0 | 24.6 | 29.9 | 0.19 |
| consensus_gap+money_delta | early | 1-3k bets | 2-1 | 66.7 | 24.7 | 23.4 | -0.9 |
| consensus_gap+money_moving | early | 1-3k bets | 10-6 | 62.5 | 17.2 | 38.1 | -0.13 |
| follow_move+money_delta | early | 1-3k bets | 2-1 | 66.7 | 17.4 | 23.4 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-1 | 50.0 | 1.1 | -8.4 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-3 | 40.0 | -0.7 | -21.7 | -0.24 |
| money_moving+rlm_ratio | early | 1-3k bets | 4-3 | 57.1 | 16.4 | 14.3 | -0.49 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 3-4 | 42.9 | 5.5 | 39.8 | 0.13 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 3-5 | 37.5 | -1.4 | 22.4 | 0.11 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-1 | 66.7 | 31.4 | 31.0 | -0.3 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 1.0 | -7.7 | 0.0 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.7 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.0 | -63.1 | 0.46 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -38.9 | -100.0 | -0.08 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.1 | 84.7 | 0.0 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -24.1 | -38.4 | 0.9 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -31.1 | -53.8 | 0.68 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -72.2 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.9 | -100.0 | 0.0 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-2 | 50.0 | -5.6 | -5.1 | -0.03 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| follow_move+sharp_gap | early | 3k+ bets | 1-3 | 25.0 | -25.0 | -50.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.8 | 46.0 | -1.1 |
| money_level+pin_value | early | 3k+ bets | 1-1 | 50.0 | 1.0 | -8.4 | 0.5 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.7 | -33.3 | 0.0 |
| money_level+sharp_gap | early | 3k+ bets | 3-4 | 42.9 | -7.2 | -29.2 | -0.13 |
| money_moving+sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 24.8 | 31.7 | -0.97 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.1 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.0 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 9.9 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.5 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 1.0 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.1 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -27.8 | -100.0 | 3.8 |
| consensus_gap+follow_move | early | <1k bets | 94-80 | 54.0 | -0.5 | -0.8 | 1.04 |
| consensus_gap+money_level | early | <1k bets | 77-55 | 58.3 | -6.2 | -13.7 | 0.05 |
| consensus_gap+sharp_gap | early | <1k bets | 53-65 | 44.9 | -6.8 | -12.4 | 0.47 |
| follow_move+money_level | early | <1k bets | 148-67 | 68.8 | 8.8 | 2.5 | 0.13 |
| follow_move+sharp_gap | early | <1k bets | 128-79 | 61.8 | 12.7 | 21.0 | 0.39 |
| money_level+sharp_gap | early | <1k bets | 174-110 | 61.3 | 5.0 | -0.4 | 0.06 |
| follow_move+money_moving | early | <1k bets | 87-62 | 58.4 | 8.3 | 19.9 | 0.54 |
| money_level+money_moving | early | <1k bets | 104-69 | 60.1 | 3.4 | -0.2 | 0.13 |
| money_moving+sharp_gap | early | <1k bets | 107-91 | 54.0 | 6.5 | 16.0 | 0.38 |
| consensus_gap+money_moving | early | <1k bets | 29-32 | 47.5 | -3.8 | -8.7 | 0.78 |
| follow_move+money_delta | early | <1k bets | 8-7 | 53.3 | 13.4 | 37.9 | 1.15 |
| money_delta+money_level | early | <1k bets | 5-5 | 50.0 | 8.9 | 45.7 | 1.46 |
| money_delta+money_moving | early | <1k bets | 14-13 | 51.9 | 13.2 | 34.7 | 0.99 |
| money_delta+sharp_gap | early | <1k bets | 11-11 | 50.0 | 13.1 | 39.0 | 1.21 |
| follow_move+pin_value | early | <1k bets | 23-19 | 54.8 | 4.9 | 3.2 | -0.2 |
| follow_move+rlm_quiet | early | <1k bets | 76-96 | 44.2 | 7.6 | 16.2 | 0.32 |
| money_moving+rlm_quiet | early | <1k bets | 27-30 | 47.4 | 9.4 | 46.5 | 0.67 |
| rlm_quiet+sharp_gap | early | <1k bets | 38-37 | 50.7 | 14.3 | 45.3 | 0.13 |
| follow_move+rlm_ratio | early | <1k bets | 48-44 | 52.2 | 14.9 | 41.6 | 0.45 |
| rlm_quiet+rlm_ratio | early | <1k bets | 33-28 | 54.1 | 18.7 | 62.7 | 0.03 |
| rlm_ratio+sharp_gap | early | <1k bets | 48-44 | 52.2 | 14.9 | 41.6 | 0.45 |
| pin_move+pin_value | early | <1k bets | 9-18 | 33.3 | -17.0 | -36.5 | 0.34 |
| follow_move+pin_move | early | <1k bets | 16-19 | 45.7 | -4.7 | -11.8 | 0.2 |
| consensus_gap+pin_value | early | <1k bets | 30-42 | 41.7 | -6.1 | -21.9 | 0.35 |
| pin_value+rlm_quiet | early | <1k bets | 1-4 | 20.0 | -26.0 | -61.8 | -0.76 |
| consensus_gap+pin_move | early | <1k bets | 6-9 | 40.0 | -12.6 | -26.5 | 0.35 |
| money_level+pin_move | early | <1k bets | 6-7 | 46.2 | -5.4 | -22.3 | -0.45 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 6-6 | 50.0 | 11.1 | 73.9 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 6-3 | 66.7 | 26.6 | 124.4 | 0.78 |
| follow_move+pin_rlm | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-4 | 20.0 | -16.7 | -61.5 | -1.42 |
| pin_rlm+sharp_gap | early | <1k bets | 1-6 | 14.3 | -19.9 | -72.5 | -0.29 |
| pin_value+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 24.1 | 27.3 | -0.93 |
| pin_value+sharp_gap | early | <1k bets | 6-10 | 37.5 | -12.3 | -28.4 | 0.37 |
| money_level+pin_value | early | <1k bets | 9-10 | 47.4 | -3.6 | -9.8 | 0.77 |
| book_lag+consensus_gap | early | <1k bets | 0-3 | 0.0 | -50.6 | -100.0 | -1.33 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 6-5 | 54.5 | 2.2 | 4.5 | 1.15 |
| money_level+rlm_ratio | early | <1k bets | 12-16 | 42.9 | 3.0 | -9.8 | 1.46 |
| money_moving+rlm_ratio | early | <1k bets | 23-19 | 54.8 | 18.0 | 77.1 | 1.19 |
| consensus_gap+money_delta | early | <1k bets | 2-0 | 100.0 | 50.0 | 90.9 | 0.5 |
| pin_move+sharp_gap | early | <1k bets | 3-7 | 30.0 | -15.6 | -57.0 | -0.09 |
| money_level+pin_rlm | early | <1k bets | 1-2 | 33.3 | -9.3 | -35.8 | 0.67 |
| pin_move+pin_rlm | early | <1k bets | 1-3 | 25.0 | -2.8 | -51.8 | 0.0 |
| pin_move+rlm_ratio | early | <1k bets | 1-2 | 33.3 | 5.5 | -35.8 | -1.27 |
| money_delta+rlm_quiet | early | <1k bets | 4-4 | 50.0 | 16.4 | 53.2 | 0.42 |
| money_delta+rlm_ratio | early | <1k bets | 5-4 | 55.6 | 20.4 | 65.5 | 1.93 |
| money_delta+pin_value | early | <1k bets | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.0 | -36.4 | -2.1 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 11-5 | 68.8 | 5.4 | 13.5 | 0.18 |
| consensus_gap+money_moving | early | pin $1-2k | 4-4 | 50.0 | -5.0 | -9.1 | 0.78 |
| consensus_gap+pin_value | early | pin $1-2k | 11-15 | 42.3 | -2.4 | -22.0 | 0.18 |
| follow_move+rlm_quiet | early | pin $1-2k | 5-11 | 31.2 | -3.5 | -8.7 | -0.41 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-6 | 25.0 | -17.5 | -2.8 | -1.3 |
| follow_move+sharp_gap | early | pin $1-2k | 12-10 | 54.5 | -1.5 | -0.0 | -0.79 |
| money_level+money_moving | early | pin $1-2k | 13-10 | 56.5 | -3.8 | -11.8 | 0.2 |
| money_level+pin_value | early | pin $1-2k | 3-6 | 33.3 | -18.5 | -37.9 | 0.63 |
| money_moving+pin_value | early | pin $1-2k | 2-5 | 28.6 | -24.9 | -47.4 | 0.81 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-4 | 20.0 | -12.7 | 16.0 | -2.38 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -18.9 | -3.3 | -1.98 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -17.5 | -2.8 | -1.3 |
| money_delta+money_level | early | pin $1-2k | 0-2 | 0.0 | -40.0 | -100.0 | 1.25 |
| money_delta+money_moving | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -52.1 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -35.9 | -100.0 | 2.17 |
| money_level+sharp_gap | early | pin $1-2k | 22-14 | 61.1 | 0.0 | -4.9 | -0.25 |
| money_moving+sharp_gap | early | pin $1-2k | 8-12 | 40.0 | -15.4 | -36.0 | 0.27 |
| pin_value+sharp_gap | early | pin $1-2k | 2-7 | 22.2 | -28.0 | -58.3 | -0.01 |
| consensus_gap+follow_move | early | pin $1-2k | 8-9 | 47.1 | -4.0 | -10.2 | 0.21 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-3 | 40.0 | 3.3 | -10.3 | -0.52 |
| follow_move+pin_value | early | pin $1-2k | 7-10 | 41.2 | -7.2 | -23.9 | -0.19 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -35.3 | -100.0 | -1.27 |
| follow_move+money_level | early | pin $1-2k | 16-8 | 66.7 | 3.2 | -1.2 | -0.32 |
| money_level+rlm_ratio | early | pin $1-2k | 1-2 | 33.3 | -25.4 | -34.0 | 0.5 |
| follow_move+money_moving | early | pin $1-2k | 5-4 | 55.6 | -3.8 | -20.1 | -0.1 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 7-5 | 58.3 | 3.0 | -3.4 | -0.71 |
| follow_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -27.8 | -100.0 | -4.55 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | -2.53 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-6 | 0.0 | -42.6 | -100.0 | -0.13 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 4-4 | 50.0 | -2.0 | -10.7 | 0.21 |
| money_moving+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | 1.5 |
| pin_move+pin_value | early | pin $1-2k | 2-8 | 20.0 | -29.2 | -63.2 | 0.3 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -72.2 | -100.0 | 1.6 |
| follow_move+pin_move | early | pin $1-2k | 4-10 | 28.6 | -22.6 | -39.2 | -0.32 |
| money_level+pin_move | early | pin $1-2k | 3-3 | 50.0 | -7.1 | -17.3 | -0.42 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.6 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.0 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -25.0 | -62.3 | -0.25 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -5.0 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -27.8 | -100.0 | 0.0 |
| consensus_gap+money_moving | early | pin $2k+ | 1-2 | 33.3 | -1.2 | -38.9 | -0.47 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 2-1 | 66.7 | 9.3 | 5.7 | 0.83 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| follow_move+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| money_level+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 0.0 | 0.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 5.0 | -2.3 | -0.97 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-2 | 33.3 | -9.3 | -33.3 | 0.43 |
| consensus_gap+follow_move | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | 1.6 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -27.8 | -100.0 | -0.7 |
| follow_move+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | 0.65 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-2 | 33.3 | -16.0 | -37.2 | 1.4 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | 0.65 |
| money_moving+sharp_gap | early | pin $2k+ | 2-3 | 40.0 | 3.3 | -21.8 | -1.06 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | 1.3 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 24.1 | 30.3 | -1.3 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -27.8 | -100.0 | -2.7 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 12.1 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.0 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.1 | 100.0 | 0.0 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 27.8 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | pin limit <$1k | 10-13 | 43.5 | -2.7 | -14.0 | 0.14 |
| money_level+money_moving | early | pin limit <$1k | 28-14 | 66.7 | 16.2 | 22.1 | 0.36 |
| money_level+sharp_gap | early | pin limit <$1k | 34-27 | 55.7 | 7.4 | 4.4 | 0.28 |
| money_moving+sharp_gap | early | pin limit <$1k | 27-12 | 69.2 | 22.6 | 45.6 | 0.32 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -50.1 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 18-11 | 62.1 | 12.1 | 17.7 | 0.31 |
| money_moving+pin_value | early | pin limit <$1k | 13-5 | 72.2 | 22.4 | 37.0 | 0.39 |
| pin_value+sharp_gap | early | pin limit <$1k | 15-10 | 60.0 | 10.2 | 13.6 | 0.12 |
| consensus_gap+follow_move | early | pin limit <$1k | 12-10 | 54.5 | 2.2 | -2.5 | 0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 12-10 | 54.5 | -0.1 | -8.5 | 0.24 |
| consensus_gap+pin_value | early | pin limit <$1k | 28-32 | 46.7 | -2.3 | -12.2 | 0.4 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 10.9 | 32.2 | 0.55 |
| follow_move+money_level | early | pin limit <$1k | 28-19 | 59.6 | 9.4 | 10.8 | 0.05 |
| follow_move+pin_value | early | pin limit <$1k | 26-18 | 59.1 | 9.4 | 11.8 | -0.23 |
| follow_move+sharp_gap | early | pin limit <$1k | 25-18 | 58.1 | 12.0 | 12.1 | 0.14 |
| follow_move+rlm_ratio | early | pin limit <$1k | 14-6 | 70.0 | 28.9 | 40.1 | 0.23 |
| money_level+rlm_ratio | early | pin limit <$1k | 11-3 | 78.6 | 38.1 | 53.8 | 0.41 |
| pin_value+rlm_ratio | early | pin limit <$1k | 4-1 | 80.0 | 30.0 | 51.9 | -0.2 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 14-6 | 70.0 | 28.9 | 40.1 | 0.23 |
| consensus_gap+money_delta | early | pin limit <$1k | 3-0 | 100.0 | 50.7 | 87.1 | 0.33 |
| consensus_gap+money_moving | early | pin limit <$1k | 15-4 | 78.9 | 28.0 | 62.0 | 0.51 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 1.1 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 5-1 | 83.3 | 33.0 | 58.0 | 0.17 |
| follow_move+money_moving | early | pin limit <$1k | 24-11 | 68.6 | 19.9 | 29.2 | 0.35 |
| money_delta+money_moving | early | pin limit <$1k | 6-1 | 85.7 | 35.4 | 62.7 | 0.0 |
| money_delta+pin_value | early | pin limit <$1k | 4-0 | 100.0 | 50.5 | 88.0 | 0.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 2-1 | 66.7 | 16.7 | 24.7 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 6-4 | 60.0 | 9.8 | 13.8 | 0.2 |
| pin_value+rlm_quiet | early | pin limit <$1k | 2-4 | 33.3 | -16.7 | -37.6 | -0.33 |
| money_moving+rlm_ratio | early | pin limit <$1k | 6-4 | 60.0 | 18.9 | 20.0 | -0.28 |
| money_delta+sharp_gap | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 42.2 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 7.4 | 8.3 | -0.18 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 4-5 | 44.4 | -0.8 | -6.6 | 0.1 |
| pin_move+pin_value | early | pin limit <$1k | 8-14 | 36.4 | -14.4 | -30.4 | 0.42 |
| follow_move+pin_move | early | pin limit <$1k | 13-12 | 52.0 | 2.2 | -3.1 | 0.5 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-5 | 37.5 | -15.0 | -28.4 | 0.45 |
| money_level+pin_move | early | pin limit <$1k | 4-7 | 36.4 | -13.7 | -36.4 | -0.05 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -49.9 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-6 | 25.0 | -19.5 | -60.9 | 0.42 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| money_level+pin_rlm | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.03 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 22.2 | -3.7 | 0.25 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-2 | 33.3 | 5.5 | -35.8 | 0.53 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-3 | 25.0 | -2.8 | -51.8 | 0.3 |
| money_delta+money_level | early | pin limit <$1k | 2-0 | 100.0 | 50.1 | 90.9 | 0.0 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.4 | 94.6 | -0.4 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.1 | -4.5 | 0.5 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.7 | -3.1 | -0.17 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -27.8 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.9 | 90.9 | 0.0 |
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
| rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.3 | 7.9 | -0.02 |
| rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| rlm_quiet | early | <1k bets | 28-29 | 49.1 | 13.8 | 20.7 | 0.2 |
| rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.1 | -3.3 | -0.95 |
| rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| pin_move | early | <1k bets | 5-8 | 38.5 | -9.6 | -31.5 | 0.32 |
| pin_move | early | pin $1-2k | 0-3 | 0.0 | -34.9 | -100.0 | 0.23 |
| pin_move | early | pin limit <$1k | 5-6 | 45.5 | -6.4 | -19.1 | 0.22 |
| money_delta | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta | early | <1k bets | 8-7 | 53.3 | 12.6 | 18.2 | -0.18 |
| money_delta | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_delta | early | pin limit <$1k | 4-0 | 100.0 | 50.3 | 88.0 | -0.25 |
| pin_rlm | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| follow_move | early | 1-3k bets | 22-20 | 52.4 | 2.2 | -1.0 | -0.0 |
| follow_move | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| follow_move | early | <1k bets | 399-335 | 54.4 | 2.1 | -5.8 | 0.19 |
| follow_move | early | pin $1-2k | 27-18 | 60.0 | 5.9 | 6.9 | -0.29 |
| follow_move | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| follow_move | early | pin limit <$1k | 47-40 | 54.0 | 3.8 | 0.7 | -0.11 |
| rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_ratio | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| money_level | early | 1-3k bets | 26-20 | 56.5 | 0.8 | -6.8 | 0.05 |
| money_level | early | 3k+ bets | 3-0 | 100.0 | 42.6 | 59.7 | 0.33 |
| money_level | early | <1k bets | 144-92 | 61.0 | 1.3 | -4.9 | -0.12 |
| money_level | early | pin $1-2k | 21-8 | 72.4 | 7.2 | 7.1 | 0.01 |
| money_level | early | pin $2k+ | 1-1 | 50.0 | -12.6 | -47.2 | -0.7 |
| money_level | early | pin limit <$1k | 24-26 | 48.0 | -5.3 | -11.4 | 0.22 |
| sharp_gap | early | 1-3k bets | 25-21 | 54.3 | 7.5 | 20.4 | 0.03 |
| sharp_gap | early | 3k+ bets | 2-1 | 66.7 | 8.1 | -1.4 | -0.33 |
| sharp_gap | early | <1k bets | 120-101 | 54.3 | 5.7 | 4.3 | 0.34 |
| sharp_gap | early | pin $1-2k | 16-11 | 59.3 | 6.5 | 9.8 | -0.37 |
| sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| sharp_gap | early | pin limit <$1k | 29-18 | 61.7 | 13.1 | 27.9 | 0.12 |
| money_moving | early | 1-3k bets | 22-11 | 66.7 | 17.4 | 32.6 | 0.16 |
| money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.6 | 89.2 | 0.5 |
| money_moving | early | <1k bets | 80-72 | 52.6 | 0.9 | -8.8 | 0.04 |
| money_moving | early | pin $1-2k | 8-9 | 47.1 | -11.1 | -35.5 | 0.2 |
| money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| money_moving | early | pin limit <$1k | 23-9 | 71.9 | 22.7 | 52.0 | 0.42 |
| pin_value | early | 1-3k bets | 13-10 | 56.5 | 7.9 | 6.3 | -0.04 |
| pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| pin_value | early | <1k bets | 37-39 | 48.7 | 0.4 | -7.9 | 0.12 |
| pin_value | early | pin $1-2k | 13-19 | 40.6 | -5.3 | -23.6 | 0.12 |
| pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| pin_value | early | pin limit <$1k | 37-30 | 55.2 | 5.6 | 4.5 | 0.09 |
| book_lag | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| book_lag | early | <1k bets | 1-3 | 25.0 | -26.4 | -52.3 | -1.0 |
| book_lag | early | pin limit <$1k | 0-2 | 0.0 | -50.0 | -100.0 | 0.0 |
| consensus_gap | early | 1-3k bets | 9-16 | 36.0 | -11.4 | -21.4 | 0.04 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 12.6 | -8.4 | 0.5 |
| consensus_gap | early | <1k bets | 180-238 | 43.1 | -4.4 | -14.3 | 0.36 |
| consensus_gap | early | pin $1-2k | 12-21 | 36.4 | -9.1 | -30.4 | 0.55 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap | early | pin limit <$1k | 18-34 | 34.6 | -15.6 | -28.2 | 0.28 |
| money_delta+money_level | early | 1-3k bets | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+pin_value | early | 1-3k bets | 2-1 | 66.7 | 16.8 | 23.4 | 0.33 |
| money_delta+sharp_gap | early | 1-3k bets | 1-1 | 50.0 | -0.6 | -6.5 | 0.5 |
| money_level+money_moving | early | 1-3k bets | 13-5 | 72.2 | 17.0 | 23.7 | 0.29 |
| money_level+pin_value | early | 1-3k bets | 6-5 | 54.5 | 4.5 | 3.1 | 0.0 |
| money_level+sharp_gap | early | 1-3k bets | 16-13 | 55.2 | 4.0 | 2.3 | 0.08 |
| money_moving+pin_value | early | 1-3k bets | 7-4 | 63.6 | 13.8 | 19.4 | -0.09 |
| money_moving+sharp_gap | early | 1-3k bets | 13-7 | 65.0 | 19.4 | 42.2 | 0.27 |
| pin_value+sharp_gap | early | 1-3k bets | 8-4 | 66.7 | 16.5 | 26.0 | -0.25 |
| book_lag+pin_move | early | 1-3k bets | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| consensus_gap+follow_move | early | 1-3k bets | 5-6 | 45.5 | -1.3 | -23.0 | 0.39 |
| consensus_gap+pin_value | early | 1-3k bets | 6-5 | 54.5 | 7.8 | 1.3 | 0.27 |
| consensus_gap+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -0.4 | -38.9 | 0.77 |
| follow_move+pin_value | early | 1-3k bets | 7-7 | 50.0 | 2.3 | -6.4 | -0.29 |
| follow_move+rlm_quiet | early | 1-3k bets | 3-6 | 33.3 | -3.3 | 7.9 | -0.02 |
| pin_value+rlm_quiet | early | 1-3k bets | 1-2 | 33.3 | -8.1 | -38.9 | -0.67 |
| consensus_gap+money_level | early | 1-3k bets | 4-7 | 36.4 | -21.5 | -46.2 | 0.15 |
| consensus_gap+sharp_gap | early | 1-3k bets | 4-7 | 36.4 | -2.5 | 7.9 | 0.23 |
| follow_move+money_level | early | 1-3k bets | 15-11 | 57.7 | 2.6 | -6.6 | 0.04 |
| follow_move+sharp_gap | early | 1-3k bets | 12-9 | 57.1 | 9.5 | 24.3 | -0.04 |
| follow_move+rlm_ratio | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| money_level+rlm_ratio | early | 1-3k bets | 4-1 | 80.0 | 28.8 | 55.0 | 0.0 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.5 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 6-3 | 66.7 | 23.9 | 73.7 | -0.13 |
| follow_move+money_moving | early | 1-3k bets | 12-5 | 70.6 | 21.0 | 25.3 | 0.18 |
| consensus_gap+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | 1-3k bets | 6-4 | 60.0 | 17.6 | 56.1 | 0.15 |
| follow_move+money_delta | early | 1-3k bets | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 2-2 | 50.0 | 12.3 | -2.2 | -0.3 |
| money_moving+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 19.0 | 18.8 | -0.24 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 2-2 | 50.0 | 17.7 | 97.0 | -0.3 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | 17.7 | 97.0 | -0.3 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| consensus_gap+money_moving | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| consensus_gap+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| follow_move+rlm_quiet | early | 3k+ bets | 0-2 | 0.0 | -50.6 | -100.0 | -0.5 |
| follow_move+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| follow_move+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| money_level+money_moving | early | 3k+ bets | 2-0 | 100.0 | 50.6 | 89.2 | 0.5 |
| money_level+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| money_moving+pin_value | early | 3k+ bets | 1-0 | 100.0 | 51.7 | 83.3 | 1.0 |
| rlm_quiet+rlm_ratio | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_quiet+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -51.7 | -100.0 | -1.0 |
| money_level+sharp_gap | early | 3k+ bets | 2-0 | 100.0 | 38.0 | 47.9 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 49.5 | 95.2 | 0.0 |
| consensus_gap+follow_move | early | <1k bets | 26-34 | 43.3 | -8.4 | -20.8 | 0.86 |
| consensus_gap+money_level | early | <1k bets | 28-21 | 57.1 | -8.4 | -10.9 | 0.38 |
| consensus_gap+sharp_gap | early | <1k bets | 22-39 | 36.1 | -10.4 | -19.9 | 0.95 |
| follow_move+money_level | early | <1k bets | 78-35 | 69.0 | 7.6 | 1.1 | 0.02 |
| follow_move+sharp_gap | early | <1k bets | 65-29 | 69.1 | 18.5 | 21.4 | 0.47 |
| money_level+sharp_gap | early | <1k bets | 81-48 | 62.8 | 6.1 | 1.9 | 0.18 |
| follow_move+money_moving | early | <1k bets | 42-25 | 62.7 | 8.6 | 6.8 | 0.34 |
| money_level+money_moving | early | <1k bets | 51-36 | 58.6 | -0.3 | -8.0 | -0.22 |
| money_moving+sharp_gap | early | <1k bets | 48-42 | 53.3 | 3.7 | -4.9 | 0.21 |
| consensus_gap+money_moving | early | <1k bets | 10-19 | 34.5 | -13.7 | -44.4 | 0.26 |
| follow_move+money_delta | early | <1k bets | 3-4 | 42.9 | 2.8 | 17.8 | 0.34 |
| money_delta+money_level | early | <1k bets | 3-2 | 60.0 | 14.7 | 29.2 | 1.36 |
| money_delta+money_moving | early | <1k bets | 7-7 | 50.0 | 9.9 | 13.0 | -0.19 |
| money_delta+sharp_gap | early | <1k bets | 6-5 | 54.5 | 15.1 | 26.5 | -0.25 |
| follow_move+pin_value | early | <1k bets | 13-11 | 54.2 | 4.5 | 1.3 | -0.01 |
| follow_move+rlm_quiet | early | <1k bets | 28-29 | 49.1 | 13.8 | 20.7 | 0.2 |
| money_moving+rlm_quiet | early | <1k bets | 9-9 | 50.0 | 14.3 | 22.0 | 0.38 |
| rlm_quiet+sharp_gap | early | <1k bets | 17-11 | 60.7 | 24.9 | 36.0 | -0.07 |
| follow_move+rlm_ratio | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| rlm_quiet+rlm_ratio | early | <1k bets | 15-8 | 65.2 | 29.4 | 49.0 | -0.05 |
| rlm_ratio+sharp_gap | early | <1k bets | 24-14 | 63.2 | 26.0 | 39.0 | 0.52 |
| pin_move+pin_value | early | <1k bets | 1-4 | 20.0 | -29.2 | -61.8 | 0.2 |
| follow_move+pin_move | early | <1k bets | 5-3 | 62.5 | 10.1 | 11.2 | 0.42 |
| consensus_gap+pin_value | early | <1k bets | 13-23 | 36.1 | -10.4 | -32.5 | 0.4 |
| pin_value+rlm_quiet | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.6 |
| consensus_gap+pin_move | early | <1k bets | 0-5 | 0.0 | -44.6 | -100.0 | 0.26 |
| money_level+pin_move | early | <1k bets | 2-2 | 50.0 | -5.7 | -21.8 | 0.1 |
| consensus_gap+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-5 | 37.5 | -1.0 | -22.7 | 1.01 |
| consensus_gap+rlm_ratio | early | <1k bets | 4-3 | 57.1 | 16.9 | 15.6 | 0.6 |
| follow_move+pin_rlm | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+pin_value | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 23.5 | -3.7 | -2.15 |
| pin_rlm+sharp_gap | early | <1k bets | 1-2 | 33.3 | 6.8 | -35.8 | -1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-1 | 50.0 | 11.5 | -4.5 | -1.9 |
| pin_value+sharp_gap | early | <1k bets | 5-4 | 55.6 | 8.4 | 6.1 | -0.09 |
| money_level+pin_value | early | <1k bets | 4-4 | 50.0 | 0.1 | -4.5 | 0.88 |
| book_lag+consensus_gap | early | <1k bets | 0-2 | 0.0 | -51.1 | -100.0 | -0.5 |
| book_lag+pin_value | early | <1k bets | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| money_moving+pin_value | early | <1k bets | 1-2 | 33.3 | -17.2 | -36.4 | 1.33 |
| money_level+rlm_ratio | early | <1k bets | 7-6 | 53.8 | 16.3 | 12.9 | 1.69 |
| money_moving+rlm_ratio | early | <1k bets | 9-6 | 60.0 | 19.3 | 38.2 | 0.3 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.5 | 90.9 | 0.0 |
| pin_move+sharp_gap | early | <1k bets | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| money_level+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -1.2 | 23.3 | -2.8 |
| money_delta+rlm_ratio | early | <1k bets | 2-1 | 66.7 | 32.2 | 111.3 | 0.87 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| money_moving+pin_rlm | early | <1k bets | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_level | early | pin $1-2k | 5-4 | 55.6 | -9.5 | -12.6 | 0.71 |
| consensus_gap+money_moving | early | pin $1-2k | 1-2 | 33.3 | -31.7 | -38.9 | 1.27 |
| consensus_gap+pin_value | early | pin $1-2k | 5-10 | 33.3 | -8.2 | -38.7 | 0.31 |
| follow_move+rlm_quiet | early | pin $1-2k | 1-5 | 16.7 | -14.1 | -3.3 | -0.95 |
| follow_move+rlm_ratio | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| follow_move+sharp_gap | early | pin $1-2k | 9-4 | 69.2 | 13.8 | 37.5 | -0.83 |
| money_level+money_moving | early | pin $1-2k | 8-5 | 61.5 | -4.5 | -15.6 | 0.07 |
| money_level+pin_value | early | pin $1-2k | 2-3 | 40.0 | -9.0 | -25.2 | 0.6 |
| money_moving+pin_value | early | pin $1-2k | 1-2 | 33.3 | -16.8 | -38.9 | 0.67 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 1-3 | 25.0 | -7.8 | 45.0 | -1.9 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 1-3 | 25.0 | -7.8 | 45.0 | -1.9 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 2-3 | 40.0 | 3.4 | 55.6 | -1.52 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+money_moving | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_delta+pin_value | early | pin $1-2k | 0-1 | 0.0 | -51.7 | -100.0 | 1.0 |
| money_delta+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.1 | -100.0 | 2.5 |
| money_level+sharp_gap | early | pin $1-2k | 13-4 | 76.5 | 12.7 | 17.1 | -0.25 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -16.9 | -45.4 | 0.08 |
| pin_value+sharp_gap | early | pin $1-2k | 1-2 | 33.3 | -8.8 | -36.4 | -1.27 |
| consensus_gap+follow_move | early | pin $1-2k | 4-7 | 36.4 | -13.5 | -37.6 | 0.49 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 0-3 | 0.0 | -26.5 | -100.0 | -0.97 |
| follow_move+pin_value | early | pin $1-2k | 6-6 | 50.0 | 2.2 | -7.6 | -0.27 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.9 |
| follow_move+money_level | early | pin $1-2k | 11-4 | 73.3 | 8.0 | 6.6 | -0.07 |
| money_level+rlm_ratio | early | pin $1-2k | 1-0 | 100.0 | 48.3 | 98.0 | 0.0 |
| follow_move+money_moving | early | pin $1-2k | 4-2 | 66.7 | 1.2 | -10.9 | -0.15 |
| consensus_gap+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+sharp_gap | early | pin $1-2k | 2-4 | 33.3 | -16.7 | -46.8 | -0.12 |
| follow_move+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+pin_value | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -1.75 |
| pin_value+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | -4.8 |
| consensus_gap+pin_move | early | pin $1-2k | 0-2 | 0.0 | -26.5 | -100.0 | -0.15 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+money_moving | early | pin $2k+ | 1-1 | 50.0 | 12.6 | -8.4 | 0.65 |
| consensus_gap+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| follow_move+money_level | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| follow_move+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| money_level+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -51.7 | -100.0 | 0.0 |
| money_moving+pin_value | early | pin $2k+ | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 0-2 | 0.0 | -39.1 | -100.0 | 0.65 |
| consensus_gap+follow_move | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+money_moving | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+rlm_quiet | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet+rlm_ratio | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| rlm_quiet+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -26.5 | -100.0 | 1.3 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-7 | 41.7 | -2.3 | -15.0 | 0.27 |
| money_level+money_moving | early | pin limit <$1k | 13-7 | 65.0 | 12.7 | 20.2 | 0.48 |
| money_level+sharp_gap | early | pin limit <$1k | 20-16 | 55.6 | 4.9 | 1.6 | 0.14 |
| money_moving+sharp_gap | early | pin limit <$1k | 18-5 | 78.3 | 30.2 | 70.1 | 0.35 |
| book_lag+pin_move | early | pin limit <$1k | 0-1 | 0.0 | -49.5 | -100.0 | -1.0 |
| money_level+pin_value | early | pin limit <$1k | 9-6 | 60.0 | 9.8 | 13.8 | 0.33 |
| money_moving+pin_value | early | pin limit <$1k | 7-4 | 63.6 | 13.7 | 20.1 | 0.18 |
| pin_value+sharp_gap | early | pin limit <$1k | 12-6 | 66.7 | 16.7 | 26.4 | 0.0 |
| consensus_gap+follow_move | early | pin limit <$1k | 6-9 | 40.0 | -12.2 | -25.7 | 0.53 |
| consensus_gap+money_level | early | pin limit <$1k | 3-7 | 30.0 | -26.7 | -51.9 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 14-18 | 43.8 | -5.2 | -17.9 | 0.43 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 6-4 | 60.0 | 15.0 | 53.2 | 0.9 |
| follow_move+money_level | early | pin limit <$1k | 11-11 | 50.0 | -4.0 | -7.4 | -0.04 |
| follow_move+pin_value | early | pin limit <$1k | 14-12 | 53.8 | 4.4 | 1.2 | -0.04 |
| follow_move+sharp_gap | early | pin limit <$1k | 13-7 | 65.0 | 16.4 | 24.2 | -0.07 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| money_level+rlm_ratio | early | pin limit <$1k | 6-0 | 100.0 | 53.7 | 92.6 | 0.42 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-1 | 66.7 | 16.5 | 27.3 | -0.67 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-1 | 87.5 | 43.2 | 77.5 | 0.29 |
| consensus_gap+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 7-3 | 70.0 | 22.7 | 72.3 | 0.54 |
| consensus_gap+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.6 | -8.4 | 1.5 |
| follow_move+money_delta | early | pin limit <$1k | 2-0 | 100.0 | 51.1 | 85.1 | 0.0 |
| follow_move+money_moving | early | pin limit <$1k | 9-3 | 75.0 | 25.4 | 43.3 | 0.33 |
| money_delta+money_moving | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | -0.33 |
| money_delta+pin_value | early | pin limit <$1k | 3-0 | 100.0 | 50.6 | 87.1 | -0.33 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-0 | 100.0 | 51.7 | 83.3 | 0.0 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-1 | 75.0 | 25.3 | 41.3 | 0.0 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-3 | 25.0 | -25.0 | -54.2 | 0.0 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-1 | 75.0 | 25.0 | 45.3 | -0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | -0.5 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 12.0 | 32.0 | -0.1 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 24.5 | 51.6 | -0.07 |
| pin_move+pin_value | early | pin limit <$1k | 1-4 | 20.0 | -29.2 | -61.8 | 0.2 |
| follow_move+pin_move | early | pin limit <$1k | 5-3 | 62.5 | 10.1 | 11.2 | 0.42 |
| consensus_gap+pin_move | early | pin limit <$1k | 0-3 | 0.0 | -56.7 | -100.0 | 0.53 |
| money_level+pin_move | early | pin limit <$1k | 2-2 | 50.0 | -5.7 | -21.8 | 0.1 |
| book_lag+consensus_gap | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| book_lag+pin_value | early | pin limit <$1k | 0-1 | 0.0 | -50.5 | -100.0 | 1.0 |
| pin_move+sharp_gap | early | pin limit <$1k | 2-1 | 66.7 | 16.8 | 4.3 | -0.07 |
| follow_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_level+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+pin_rlm | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_move+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 1-0 | 100.0 | 73.5 | 92.6 | 0.5 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 49.5 | 90.9 | -1.0 |
| rlm_quiet | close | 1-3k bets | 260-385 | 40.3 | -0.8 | -8.2 |  |
| rlm_quiet | close | 3k+ bets | 119-174 | 40.6 | -0.7 | -10.0 |  |
| rlm_quiet | close | <1k bets | 72-86 | 45.6 | 4.3 | 4.4 |  |
| rlm_quiet | close | pin $1-2k | 153-194 | 44.1 | 0.3 | -4.3 |  |
| rlm_quiet | close | pin $2k+ | 126-179 | 41.3 | 4.3 | 2.8 |  |
| rlm_quiet | close | pin limit <$1k | 73-59 | 55.3 | 6.0 | 11.9 |  |
| pin_move | close | 1-3k bets | 546-492 | 52.6 | 3.7 | 2.9 |  |
| pin_move | close | 3k+ bets | 237-278 | 46.0 | -4.0 | -9.9 |  |
| pin_move | close | <1k bets | 103-93 | 52.6 | 2.9 | 9.0 |  |
| pin_move | close | pin $1-2k | 411-394 | 51.1 | 1.3 | -0.2 |  |
| pin_move | close | pin $2k+ | 341-348 | 49.5 | 0.8 | -1.3 |  |
| pin_move | close | pin limit <$1k | 134-124 | 51.9 | 2.1 | 2.0 |  |
| money_delta | close | 1-3k bets | 281-351 | 44.5 | 0.8 | -7.2 |  |
| money_delta | close | 3k+ bets | 139-173 | 44.6 | 1.1 | -4.0 |  |
| money_delta | close | <1k bets | 57-75 | 43.2 | 0.3 | 12.6 |  |
| money_delta | close | pin $1-2k | 171-196 | 46.6 | 1.3 | -1.4 |  |
| money_delta | close | pin $2k+ | 132-193 | 40.6 | 0.6 | -5.4 |  |
| money_delta | close | pin limit <$1k | 69-52 | 57.0 | 7.5 | 9.4 |  |
| pin_rlm | close | 1-3k bets | 136-175 | 43.7 | 3.0 | -3.4 |  |
| pin_rlm | close | 3k+ bets | 60-91 | 39.7 | -0.6 | -9.5 |  |
| pin_rlm | close | <1k bets | 27-30 | 47.4 | 6.6 | 29.7 |  |
| pin_rlm | close | pin $1-2k | 102-126 | 44.7 | 1.6 | -0.6 |  |
| pin_rlm | close | pin $2k+ | 75-135 | 35.7 | 1.1 | -10.2 |  |
| pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.7 | 18.1 |  |
| follow_move | close | 1-3k bets | 823-797 | 50.8 | 1.6 | -3.3 |  |
| follow_move | close | 3k+ bets | 347-382 | 47.6 | -2.5 | -9.8 |  |
| follow_move | close | <1k bets | 211-178 | 54.2 | 4.2 | 2.3 |  |
| follow_move | close | pin $1-2k | 459-445 | 50.8 | 1.2 | -2.6 |  |
| follow_move | close | pin $2k+ | 418-384 | 52.1 | 2.2 | 0.6 |  |
| follow_move | close | pin limit <$1k | 166-143 | 53.7 | 3.7 | 4.5 |  |
| rlm_ratio | close | 1-3k bets | 197-249 | 44.2 | 2.6 | -2.1 |  |
| rlm_ratio | close | 3k+ bets | 74-125 | 37.2 | -4.2 | -18.9 |  |
| rlm_ratio | close | <1k bets | 47-48 | 49.5 | 7.8 | 21.1 |  |
| rlm_ratio | close | pin $1-2k | 124-137 | 47.5 | 3.9 | 3.7 |  |
| rlm_ratio | close | pin $2k+ | 72-116 | 38.3 | 2.7 | -4.9 |  |
| rlm_ratio | close | pin limit <$1k | 61-45 | 57.5 | 8.3 | 17.3 |  |
| money_level | close | 1-3k bets | 1099-788 | 58.2 | 2.5 | -2.2 |  |
| money_level | close | 3k+ bets | 461-401 | 53.5 | -1.9 | -7.3 |  |
| money_level | close | <1k bets | 255-185 | 58.0 | 1.3 | -6.3 |  |
| money_level | close | pin $1-2k | 544-488 | 52.7 | -1.0 | -7.3 |  |
| money_level | close | pin $2k+ | 531-402 | 56.9 | -1.0 | -5.2 |  |
| money_level | close | pin limit <$1k | 174-182 | 48.9 | -1.7 | -7.7 |  |
| sharp_gap | close | 1-3k bets | 877-915 | 48.9 | 0.7 | -5.8 |  |
| sharp_gap | close | 3k+ bets | 360-472 | 43.3 | -4.1 | -13.7 |  |
| sharp_gap | close | <1k bets | 212-201 | 51.3 | 2.6 | 1.7 |  |
| sharp_gap | close | pin $1-2k | 456-525 | 46.5 | -1.4 | -7.1 |  |
| sharp_gap | close | pin $2k+ | 395-502 | 44.0 | -2.0 | -9.1 |  |
| sharp_gap | close | pin limit <$1k | 182-157 | 53.7 | 3.9 | 4.5 |  |
| money_moving | close | 1-3k bets | 884-913 | 49.2 | 0.8 | -5.5 |  |
| money_moving | close | 3k+ bets | 364-471 | 43.6 | -4.4 | -14.5 |  |
| money_moving | close | <1k bets | 206-201 | 50.6 | 2.2 | 1.7 |  |
| money_moving | close | pin $1-2k | 460-523 | 46.8 | -1.4 | -6.7 |  |
| money_moving | close | pin $2k+ | 405-494 | 45.1 | -1.1 | -7.6 |  |
| money_moving | close | pin limit <$1k | 180-162 | 52.6 | 2.9 | 2.7 |  |
| pin_value | close | 1-3k bets | 394-334 | 54.1 | 5.0 | 5.4 |  |
| pin_value | close | 3k+ bets | 142-171 | 45.4 | -4.4 | -13.6 |  |
| pin_value | close | <1k bets | 77-70 | 52.4 | 3.6 | 7.4 |  |
| pin_value | close | pin $1-2k | 293-277 | 51.4 | 2.2 | -0.7 |  |
| pin_value | close | pin $2k+ | 179-190 | 48.5 | -0.1 | -1.8 |  |
| pin_value | close | pin limit <$1k | 143-109 | 56.7 | 6.6 | 7.7 |  |
| consensus_gap | close | 1-3k bets | 302-238 | 55.9 | 2.7 | -4.4 |  |
| consensus_gap | close | 3k+ bets | 154-117 | 56.8 | 0.9 | -0.4 |  |
| consensus_gap | close | <1k bets | 73-69 | 51.4 | -2.9 | -6.1 |  |
| consensus_gap | close | pin $1-2k | 151-123 | 55.1 | 1.8 | 5.3 |  |
| consensus_gap | close | pin $2k+ | 184-125 | 59.5 | 1.6 | 3.2 |  |
| consensus_gap | close | pin limit <$1k | 41-34 | 54.7 | 5.1 | 3.8 |  |
| follow_move+pin_move | close | 1-3k bets | 399-367 | 52.1 | 3.3 | 2.2 |  |
| money_delta+money_moving | close | 1-3k bets | 211-285 | 42.5 | 0.2 | -8.9 |  |
| money_delta+sharp_gap | close | 1-3k bets | 211-283 | 42.7 | 0.5 | -8.5 |  |
| money_moving+sharp_gap | close | 1-3k bets | 859-894 | 49.0 | 0.8 | -5.5 |  |
| consensus_gap+money_level | close | 1-3k bets | 212-103 | 67.3 | 6.2 | 4.1 |  |
| follow_move+rlm_quiet | close | 1-3k bets | 260-385 | 40.3 | -0.8 | -8.2 |  |
| pin_move+rlm_quiet | close | 1-3k bets | 138-162 | 46.0 | 3.3 | 1.9 |  |
| consensus_gap+follow_move | close | 1-3k bets | 87-73 | 54.4 | 3.0 | -4.3 |  |
| follow_move+money_level | close | 1-3k bets | 445-308 | 59.1 | 3.4 | 0.0 |  |
| money_level+money_moving | close | 1-3k bets | 580-459 | 55.8 | 2.6 | -1.7 |  |
| money_level+sharp_gap | close | 1-3k bets | 575-460 | 55.6 | 2.5 | -2.0 |  |
| consensus_gap+money_moving | close | 1-3k bets | 124-111 | 52.8 | 1.8 | -5.2 |  |
| consensus_gap+pin_move | close | 1-3k bets | 75-53 | 58.6 | 7.8 | 13.9 |  |
| consensus_gap+pin_value | close | 1-3k bets | 99-83 | 54.4 | 6.6 | 7.3 |  |
| consensus_gap+sharp_gap | close | 1-3k bets | 126-112 | 52.9 | 2.2 | -4.7 |  |
| follow_move+money_moving | close | 1-3k bets | 429-437 | 49.5 | 1.9 | -1.8 |  |
| follow_move+pin_value | close | 1-3k bets | 149-100 | 59.8 | 9.9 | 17.0 |  |
| follow_move+sharp_gap | close | 1-3k bets | 431-443 | 49.3 | 1.7 | -2.4 |  |
| money_level+pin_move | close | 1-3k bets | 275-210 | 56.7 | 3.7 | 2.9 |  |
| money_level+pin_value | close | 1-3k bets | 205-156 | 56.8 | 6.5 | 6.1 |  |
| money_moving+pin_move | close | 1-3k bets | 300-277 | 52.0 | 4.8 | 4.4 |  |
| money_moving+pin_value | close | 1-3k bets | 178-155 | 53.5 | 5.1 | 5.2 |  |
| pin_move+pin_value | close | 1-3k bets | 182-142 | 56.2 | 6.3 | 6.3 |  |
| pin_move+sharp_gap | close | 1-3k bets | 296-283 | 51.1 | 4.0 | 2.7 |  |
| pin_value+sharp_gap | close | 1-3k bets | 181-161 | 52.9 | 4.4 | 4.0 |  |
| follow_move+money_delta | close | 1-3k bets | 153-185 | 45.3 | 1.8 | -7.1 |  |
| money_delta+pin_move | close | 1-3k bets | 110-109 | 50.2 | 6.1 | -0.2 |  |
| money_delta+rlm_quiet | close | 1-3k bets | 84-129 | 39.4 | -1.2 | -15.5 |  |
| follow_move+rlm_ratio | close | 1-3k bets | 197-249 | 44.2 | 2.6 | -2.1 |  |
| money_moving+rlm_quiet | close | 1-3k bets | 145-205 | 41.4 | 1.2 | -3.9 |  |
| money_moving+rlm_ratio | close | 1-3k bets | 195-243 | 44.5 | 2.9 | -1.2 |  |
| rlm_quiet+rlm_ratio | close | 1-3k bets | 117-181 | 39.3 | -0.1 | -5.7 |  |
| rlm_quiet+sharp_gap | close | 1-3k bets | 144-209 | 40.8 | 0.4 | -5.5 |  |
| rlm_ratio+sharp_gap | close | 1-3k bets | 197-249 | 44.2 | 2.6 | -2.1 |  |
| money_delta+money_level | close | 1-3k bets | 73-67 | 52.1 | 4.5 | 1.9 |  |
| consensus_gap+rlm_quiet | close | 1-3k bets | 16-36 | 30.8 | -7.0 | -37.5 |  |
| consensus_gap+rlm_ratio | close | 1-3k bets | 18-20 | 47.4 | 9.2 | -3.8 |  |
| money_delta+rlm_ratio | close | 1-3k bets | 98-140 | 41.2 | 0.0 | -12.5 |  |
| consensus_gap+pin_rlm | close | 1-3k bets | 15-20 | 42.9 | 4.0 | -8.9 |  |
| money_level+pin_rlm | close | 1-3k bets | 37-25 | 59.7 | 13.1 | 15.9 |  |
| money_moving+pin_rlm | close | 1-3k bets | 136-170 | 44.4 | 3.6 | -1.9 |  |
| pin_rlm+sharp_gap | close | 1-3k bets | 136-175 | 43.7 | 3.0 | -3.4 |  |
| money_level+rlm_ratio | close | 1-3k bets | 63-53 | 54.3 | 7.6 | 5.5 |  |
| consensus_gap+money_delta | close | 1-3k bets | 24-29 | 45.3 | 5.3 | -2.3 |  |
| follow_move+pin_rlm | close | 1-3k bets | 114-126 | 47.5 | 6.1 | 6.8 |  |
| money_delta+pin_rlm | close | 1-3k bets | 68-97 | 41.2 | 1.2 | -16.1 |  |
| pin_move+pin_rlm | close | 1-3k bets | 133-141 | 48.5 | 6.3 | 6.0 |  |
| pin_move+rlm_ratio | close | 1-3k bets | 121-119 | 50.4 | 7.5 | 10.7 |  |
| pin_rlm+rlm_quiet | close | 1-3k bets | 71-98 | 42.0 | 2.6 | 2.3 |  |
| pin_rlm+rlm_ratio | close | 1-3k bets | 114-126 | 47.5 | 6.1 | 6.8 |  |
| money_delta+pin_value | close | 1-3k bets | 62-46 | 57.4 | 10.7 | 19.2 |  |
| pin_value+rlm_quiet | close | 1-3k bets | 39-37 | 51.3 | 3.2 | 11.2 |  |
| pin_value+rlm_ratio | close | 1-3k bets | 36-24 | 60.0 | 11.7 | 14.4 |  |
| pin_rlm+pin_value | close | 1-3k bets | 34-34 | 50.0 | 4.4 | -3.3 |  |
| money_level+money_moving | close | 3k+ bets | 215-241 | 47.1 | -5.7 | -14.3 |  |
| money_level+sharp_gap | close | 3k+ bets | 207-238 | 46.5 | -5.8 | -14.3 |  |
| money_moving+sharp_gap | close | 3k+ bets | 347-455 | 43.3 | -4.3 | -14.2 |  |
| follow_move+money_delta | close | 3k+ bets | 55-94 | 36.9 | -5.9 | -19.1 |  |
| follow_move+money_level | close | 3k+ bets | 179-169 | 51.4 | -5.0 | -13.1 |  |
| follow_move+money_moving | close | 3k+ bets | 170-238 | 41.7 | -6.5 | -19.2 |  |
| follow_move+pin_move | close | 3k+ bets | 185-197 | 48.4 | -1.6 | -5.2 |  |
| follow_move+pin_rlm | close | 3k+ bets | 51-66 | 43.6 | 2.6 | -2.8 |  |
| follow_move+rlm_ratio | close | 3k+ bets | 74-125 | 37.2 | -4.2 | -18.9 |  |
| follow_move+sharp_gap | close | 3k+ bets | 166-239 | 41.0 | -6.6 | -18.8 |  |
| money_delta+money_level | close | 3k+ bets | 28-47 | 37.3 | -8.4 | -25.6 |  |
| money_delta+money_moving | close | 3k+ bets | 104-142 | 42.3 | -0.3 | -6.3 |  |
| money_delta+pin_move | close | 3k+ bets | 41-58 | 41.4 | -3.7 | -6.0 |  |
| money_delta+pin_rlm | close | 3k+ bets | 33-45 | 42.3 | 2.2 | 3.1 |  |
| money_delta+rlm_ratio | close | 3k+ bets | 36-61 | 37.1 | -3.5 | -14.3 |  |
| money_delta+sharp_gap | close | 3k+ bets | 102-138 | 42.5 | 0.1 | -5.5 |  |
| money_level+pin_move | close | 3k+ bets | 112-123 | 47.7 | -7.0 | -15.9 |  |
| money_level+pin_rlm | close | 3k+ bets | 10-16 | 38.5 | -5.7 | -25.6 |  |
| money_level+rlm_ratio | close | 3k+ bets | 13-28 | 31.7 | -14.4 | -38.9 |  |
| money_moving+pin_move | close | 3k+ bets | 115-163 | 41.4 | -7.1 | -16.7 |  |
| money_moving+pin_rlm | close | 3k+ bets | 57-85 | 40.1 | -0.1 | -8.2 |  |
| money_moving+rlm_ratio | close | 3k+ bets | 70-121 | 36.6 | -4.8 | -20.2 |  |
| pin_move+pin_rlm | close | 3k+ bets | 56-72 | 43.8 | 1.3 | -1.6 |  |
| pin_move+rlm_ratio | close | 3k+ bets | 48-62 | 43.6 | 1.0 | -4.5 |  |
| pin_move+sharp_gap | close | 3k+ bets | 112-167 | 40.1 | -8.0 | -17.9 |  |
| pin_rlm+rlm_ratio | close | 3k+ bets | 51-66 | 43.6 | 2.6 | -2.8 |  |
| pin_rlm+sharp_gap | close | 3k+ bets | 60-91 | 39.7 | -0.6 | -9.5 |  |
| rlm_ratio+sharp_gap | close | 3k+ bets | 74-125 | 37.2 | -4.2 | -18.9 |  |
| consensus_gap+money_level | close | 3k+ bets | 105-70 | 60.0 | -1.4 | -3.9 |  |
| consensus_gap+money_moving | close | 3k+ bets | 68-66 | 50.7 | -2.3 | -3.9 |  |
| consensus_gap+sharp_gap | close | 3k+ bets | 67-66 | 50.4 | -1.6 | -3.3 |  |
| follow_move+rlm_quiet | close | 3k+ bets | 119-174 | 40.6 | -0.7 | -10.0 |  |
| pin_move+rlm_quiet | close | 3k+ bets | 68-84 | 44.7 | 2.6 | 0.9 |  |
| money_delta+rlm_quiet | close | 3k+ bets | 37-57 | 39.4 | -0.2 | -8.4 |  |
| money_level+pin_value | close | 3k+ bets | 66-89 | 42.6 | -8.2 | -20.3 |  |
| money_moving+pin_value | close | 3k+ bets | 64-90 | 41.6 | -7.7 | -19.3 |  |
| pin_value+sharp_gap | close | 3k+ bets | 66-92 | 41.8 | -7.6 | -19.0 |  |
| consensus_gap+follow_move | close | 3k+ bets | 63-41 | 60.6 | 1.4 | 0.5 |  |
| consensus_gap+pin_value | close | 3k+ bets | 44-43 | 50.6 | 0.7 | -1.1 |  |
| money_moving+rlm_quiet | close | 3k+ bets | 64-109 | 37.0 | -4.1 | -18.9 |  |
| rlm_quiet+sharp_gap | close | 3k+ bets | 66-110 | 37.5 | -3.4 | -17.4 |  |
| pin_rlm+rlm_quiet | close | 3k+ bets | 35-50 | 41.2 | 2.1 | -3.0 |  |
| rlm_quiet+rlm_ratio | close | 3k+ bets | 53-91 | 36.8 | -2.7 | -16.5 |  |
| pin_move+pin_value | close | 3k+ bets | 69-84 | 45.1 | -4.8 | -14.9 |  |
| follow_move+pin_value | close | 3k+ bets | 48-58 | 45.3 | -4.6 | -14.4 |  |
| consensus_gap+money_delta | close | 3k+ bets | 22-13 | 62.9 | 22.4 | 46.3 |  |
| consensus_gap+pin_move | close | 3k+ bets | 46-39 | 54.1 | -2.1 | -5.2 |  |
| consensus_gap+rlm_quiet | close | 3k+ bets | 12-12 | 50.0 | 6.1 | -2.9 |  |
| money_delta+pin_value | close | 3k+ bets | 29-34 | 46.0 | -1.8 | -7.0 |  |
| pin_value+rlm_quiet | close | 3k+ bets | 16-21 | 43.2 | -5.4 | -18.1 |  |
| consensus_gap+pin_rlm | close | 3k+ bets | 8-11 | 42.1 | -0.2 | -20.3 |  |
| consensus_gap+rlm_ratio | close | 3k+ bets | 10-7 | 58.8 | 16.2 | 15.3 |  |
| pin_rlm+pin_value | close | 3k+ bets | 17-15 | 53.1 | 5.2 | 0.7 |  |
| pin_value+rlm_ratio | close | 3k+ bets | 13-14 | 48.1 | 0.8 | -8.4 |  |
| consensus_gap+money_level | close | <1k bets | 55-34 | 61.8 | -0.8 | -9.5 |  |
| consensus_gap+money_moving | close | <1k bets | 29-30 | 49.2 | -4.8 | -4.0 |  |
| consensus_gap+pin_value | close | <1k bets | 17-22 | 43.6 | -5.2 | 2.1 |  |
| consensus_gap+sharp_gap | close | <1k bets | 28-31 | 47.5 | -5.8 | -5.9 |  |
| follow_move+pin_move | close | <1k bets | 74-67 | 52.5 | 3.0 | 12.9 |  |
| follow_move+rlm_quiet | close | <1k bets | 72-86 | 45.6 | 4.3 | 4.4 |  |
| money_level+money_moving | close | <1k bets | 127-99 | 56.2 | 2.1 | -5.1 |  |
| money_level+pin_value | close | <1k bets | 37-40 | 48.1 | -2.1 | -9.5 |  |
| money_level+sharp_gap | close | <1k bets | 135-100 | 57.4 | 3.0 | -4.5 |  |
| money_moving+pin_value | close | <1k bets | 36-30 | 54.5 | 6.1 | 15.5 |  |
| money_moving+sharp_gap | close | <1k bets | 200-196 | 50.5 | 2.2 | 2.3 |  |
| pin_move+rlm_quiet | close | <1k bets | 29-24 | 54.7 | 11.4 | 45.6 |  |
| pin_value+sharp_gap | close | <1k bets | 35-30 | 53.8 | 5.4 | 14.4 |  |
| follow_move+money_moving | close | <1k bets | 102-80 | 56.0 | 7.8 | 14.1 |  |
| follow_move+sharp_gap | close | <1k bets | 101-80 | 55.8 | 7.4 | 13.3 |  |
| money_level+pin_move | close | <1k bets | 52-45 | 53.6 | 0.0 | -2.8 |  |
| money_moving+rlm_quiet | close | <1k bets | 42-38 | 52.5 | 11.5 | 31.6 |  |
| rlm_quiet+sharp_gap | close | <1k bets | 41-38 | 51.9 | 11.0 | 30.9 |  |
| follow_move+money_delta | close | <1k bets | 29-39 | 42.6 | -1.0 | 4.4 |  |
| follow_move+pin_rlm | close | <1k bets | 22-23 | 48.9 | 7.6 | 43.2 |  |
| follow_move+pin_value | close | <1k bets | 27-13 | 67.5 | 18.1 | 30.3 |  |
| follow_move+rlm_ratio | close | <1k bets | 47-48 | 49.5 | 7.8 | 21.1 |  |
| money_delta+money_moving | close | <1k bets | 42-62 | 40.4 | -1.1 | 14.9 |  |
| money_delta+pin_move | close | <1k bets | 10-21 | 32.3 | -12.0 | 4.0 |  |
| money_delta+pin_rlm | close | <1k bets | 9-20 | 31.0 | -9.8 | 4.7 |  |
| money_delta+pin_value | close | <1k bets | 11-5 | 68.8 | 22.2 | 75.5 |  |
| money_delta+rlm_quiet | close | <1k bets | 21-26 | 44.7 | 4.2 | 19.0 |  |
| money_delta+rlm_ratio | close | <1k bets | 20-29 | 40.8 | -1.0 | 9.6 |  |
| money_delta+sharp_gap | close | <1k bets | 42-62 | 40.4 | -1.1 | 14.9 |  |
| money_moving+pin_move | close | <1k bets | 50-48 | 51.0 | 3.3 | 17.9 |  |
| money_moving+pin_rlm | close | <1k bets | 27-30 | 47.4 | 6.6 | 29.7 |  |
| money_moving+rlm_ratio | close | <1k bets | 47-47 | 50.0 | 8.2 | 22.4 |  |
| pin_move+pin_rlm | close | <1k bets | 25-22 | 53.2 | 9.9 | 45.6 |  |
| pin_move+pin_value | close | <1k bets | 33-29 | 53.2 | 3.2 | 2.0 |  |
| pin_move+rlm_ratio | close | <1k bets | 20-19 | 51.3 | 8.1 | 51.0 |  |
| pin_move+sharp_gap | close | <1k bets | 50-47 | 51.5 | 3.9 | 19.1 |  |
| pin_rlm+pin_value | close | <1k bets | 7-4 | 63.6 | 18.1 | 28.0 |  |
| pin_rlm+rlm_quiet | close | <1k bets | 19-13 | 59.4 | 20.8 | 83.3 |  |
| pin_rlm+rlm_ratio | close | <1k bets | 22-23 | 48.9 | 7.6 | 43.2 |  |
| pin_rlm+sharp_gap | close | <1k bets | 27-30 | 47.4 | 6.6 | 29.7 |  |
| pin_value+rlm_quiet | close | <1k bets | 11-4 | 73.3 | 25.0 | 45.4 |  |
| pin_value+rlm_ratio | close | <1k bets | 6-2 | 75.0 | 28.1 | 53.0 |  |
| rlm_quiet+rlm_ratio | close | <1k bets | 37-34 | 52.1 | 12.2 | 34.8 |  |
| rlm_ratio+sharp_gap | close | <1k bets | 47-48 | 49.5 | 7.8 | 21.1 |  |
| consensus_gap+follow_move | close | <1k bets | 25-8 | 75.8 | 14.1 | 16.8 |  |
| consensus_gap+pin_move | close | <1k bets | 10-8 | 55.6 | -2.1 | -3.2 |  |
| follow_move+money_level | close | <1k bets | 108-57 | 65.5 | 7.5 | 5.3 |  |
| money_delta+money_level | close | <1k bets | 6-14 | 30.0 | -16.7 | -39.5 |  |
| money_level+pin_rlm | close | <1k bets | 4-8 | 33.3 | -14.2 | -37.0 |  |
| money_level+rlm_ratio | close | <1k bets | 8-11 | 42.1 | -4.0 | -18.4 |  |
| consensus_gap+money_delta | close | <1k bets | 7-6 | 53.8 | 12.1 | 91.0 |  |
| consensus_gap+rlm_ratio | close | <1k bets | 2-1 | 66.7 | 24.1 | 26.7 |  |
| consensus_gap+rlm_quiet | close | <1k bets | 2-3 | 40.0 | 3.0 | -24.4 |  |
| consensus_gap+pin_rlm | close | <1k bets | 1-0 | 100.0 | 52.3 | 83.3 |  |
| money_delta+money_moving | close | pin $1-2k | 126-159 | 44.2 | 0.2 | -3.4 |  |
| money_delta+sharp_gap | close | pin $1-2k | 125-157 | 44.3 | 0.4 | -3.0 |  |
| money_moving+sharp_gap | close | pin $1-2k | 444-509 | 46.6 | -1.4 | -6.5 |  |
| consensus_gap+follow_move | close | pin $1-2k | 58-34 | 63.0 | 8.5 | 8.9 |  |
| consensus_gap+money_level | close | pin $1-2k | 100-71 | 58.5 | 0.9 | -3.5 |  |
| consensus_gap+money_moving | close | pin $1-2k | 60-58 | 50.8 | 0.7 | 10.1 |  |
| consensus_gap+pin_move | close | pin $1-2k | 54-42 | 56.2 | 3.7 | 6.9 |  |
| consensus_gap+pin_value | close | pin $1-2k | 71-71 | 50.0 | 1.5 | 2.9 |  |
| consensus_gap+sharp_gap | close | pin $1-2k | 60-57 | 51.3 | 1.7 | 12.0 |  |
| follow_move+money_level | close | pin $1-2k | 238-189 | 55.7 | 1.9 | -2.0 |  |
| follow_move+money_moving | close | pin $1-2k | 250-255 | 49.5 | 1.5 | -1.0 |  |
| follow_move+pin_move | close | pin $1-2k | 300-298 | 50.2 | 0.7 | -1.1 |  |
| follow_move+pin_value | close | pin $1-2k | 110-93 | 54.2 | 4.3 | 2.5 |  |
| follow_move+sharp_gap | close | pin $1-2k | 250-258 | 49.2 | 1.4 | -1.3 |  |
| money_level+money_moving | close | pin $1-2k | 264-277 | 48.8 | -2.7 | -10.3 |  |
| money_level+pin_move | close | pin $1-2k | 203-187 | 52.1 | -0.4 | -5.0 |  |
| money_level+pin_value | close | pin $1-2k | 155-138 | 52.9 | 2.7 | -1.2 |  |
| money_level+sharp_gap | close | pin $1-2k | 260-277 | 48.4 | -2.8 | -10.7 |  |
| money_moving+pin_move | close | pin $1-2k | 211-222 | 48.7 | 0.2 | -1.2 |  |
| money_moving+pin_value | close | pin $1-2k | 127-124 | 50.6 | 1.8 | 0.6 |  |
| pin_move+pin_value | close | pin $1-2k | 135-120 | 52.9 | 2.9 | 0.4 |  |
| pin_move+sharp_gap | close | pin $1-2k | 211-228 | 48.1 | -0.1 | -2.3 |  |
| pin_value+sharp_gap | close | pin $1-2k | 129-125 | 50.8 | 2.0 | 0.9 |  |
| follow_move+money_delta | close | pin $1-2k | 95-111 | 46.1 | 1.0 | -4.8 |  |
| follow_move+rlm_quiet | close | pin $1-2k | 153-194 | 44.1 | 0.3 | -4.3 |  |
| money_delta+pin_move | close | pin $1-2k | 80-79 | 50.3 | 4.5 | 4.4 |  |
| money_delta+rlm_quiet | close | pin $1-2k | 53-76 | 41.1 | -1.8 | -10.9 |  |
| pin_move+rlm_quiet | close | pin $1-2k | 102-120 | 45.9 | 1.1 | 1.9 |  |
| follow_move+pin_rlm | close | pin $1-2k | 89-100 | 47.1 | 3.2 | 6.3 |  |
| follow_move+rlm_ratio | close | pin $1-2k | 124-137 | 47.5 | 3.9 | 3.7 |  |
| pin_move+pin_rlm | close | pin $1-2k | 100-106 | 48.5 | 3.8 | 7.3 |  |
| pin_move+rlm_ratio | close | pin $1-2k | 91-93 | 49.5 | 4.3 | 10.3 |  |
| pin_rlm+rlm_quiet | close | pin $1-2k | 59-76 | 43.7 | 1.1 | 5.8 |  |
| pin_rlm+rlm_ratio | close | pin $1-2k | 89-100 | 47.1 | 3.2 | 6.3 |  |
| pin_rlm+sharp_gap | close | pin $1-2k | 102-126 | 44.7 | 1.6 | -0.6 |  |
| rlm_quiet+rlm_ratio | close | pin $1-2k | 77-100 | 43.5 | 1.1 | 1.3 |  |
| rlm_quiet+sharp_gap | close | pin $1-2k | 96-117 | 45.1 | 1.8 | 1.4 |  |
| rlm_ratio+sharp_gap | close | pin $1-2k | 124-137 | 47.5 | 3.9 | 3.7 |  |
| money_delta+money_level | close | pin $1-2k | 43-44 | 49.4 | 2.2 | -3.9 |  |
| money_delta+pin_rlm | close | pin $1-2k | 55-67 | 45.1 | 2.3 | -3.1 |  |
| money_delta+rlm_ratio | close | pin $1-2k | 60-78 | 43.5 | 0.5 | -6.7 |  |
| money_level+pin_rlm | close | pin $1-2k | 22-23 | 48.9 | 3.2 | -4.5 |  |
| money_level+rlm_ratio | close | pin $1-2k | 32-29 | 52.5 | 6.4 | 1.5 |  |
| money_moving+pin_rlm | close | pin $1-2k | 100-119 | 45.7 | 2.1 | 1.5 |  |
| money_moving+rlm_ratio | close | pin $1-2k | 122-131 | 48.2 | 4.3 | 5.3 |  |
| money_moving+rlm_quiet | close | pin $1-2k | 97-115 | 45.8 | 2.3 | 2.6 |  |
| consensus_gap+rlm_quiet | close | pin $1-2k | 10-12 | 45.5 | 3.2 | -11.7 |  |
| pin_value+rlm_quiet | close | pin $1-2k | 27-37 | 42.2 | -6.4 | -18.9 |  |
| money_delta+pin_value | close | pin $1-2k | 47-35 | 57.3 | 9.6 | 20.2 |  |
| consensus_gap+money_delta | close | pin $1-2k | 16-9 | 64.0 | 22.9 | 92.1 |  |
| consensus_gap+rlm_ratio | close | pin $1-2k | 9-5 | 64.3 | 21.9 | 26.3 |  |
| pin_rlm+pin_value | close | pin $1-2k | 26-25 | 51.0 | 3.9 | -0.9 |  |
| pin_value+rlm_ratio | close | pin $1-2k | 24-20 | 54.5 | 6.0 | 4.4 |  |
| consensus_gap+pin_rlm | close | pin $1-2k | 8-7 | 53.3 | 11.9 | 10.3 |  |
| follow_move+pin_move | close | pin $2k+ | 265-248 | 51.7 | 2.8 | 2.9 |  |
| consensus_gap+money_level | close | pin $2k+ | 127-69 | 64.8 | -0.7 | -1.2 |  |
| follow_move+rlm_quiet | close | pin $2k+ | 126-179 | 41.3 | 4.3 | 2.8 |  |
| pin_move+rlm_quiet | close | pin $2k+ | 94-118 | 44.3 | 6.3 | 7.4 |  |
| money_level+money_moving | close | pin $2k+ | 274-261 | 51.2 | -1.9 | -6.4 |  |
| money_level+sharp_gap | close | pin $2k+ | 268-265 | 50.3 | -2.6 | -7.4 |  |
| money_moving+sharp_gap | close | pin $2k+ | 392-490 | 44.4 | -1.5 | -8.2 |  |
| consensus_gap+pin_value | close | pin $2k+ | 58-50 | 53.7 | 5.8 | 7.7 |  |
| follow_move+money_level | close | pin $2k+ | 216-147 | 59.5 | -0.3 | -3.4 |  |
| follow_move+money_moving | close | pin $2k+ | 180-218 | 45.2 | -0.6 | -6.3 |  |
| follow_move+sharp_gap | close | pin $2k+ | 173-219 | 44.1 | -1.4 | -7.6 |  |
| money_level+pin_move | close | pin $2k+ | 166-126 | 56.8 | 0.4 | -1.7 |  |
| money_moving+pin_move | close | pin $2k+ | 169-196 | 46.3 | 0.5 | -3.7 |  |
| pin_move+sharp_gap | close | pin $2k+ | 165-199 | 45.3 | -0.4 | -4.9 |  |
| money_delta+money_level | close | pin $2k+ | 33-36 | 47.8 | 2.4 | -3.0 |  |
| money_delta+money_moving | close | pin $2k+ | 98-162 | 37.7 | -0.3 | -7.1 |  |
| money_delta+sharp_gap | close | pin $2k+ | 98-160 | 38.0 | -0.0 | -6.4 |  |
| consensus_gap+money_moving | close | pin $2k+ | 65-74 | 46.8 | -5.4 | -10.4 |  |
| consensus_gap+sharp_gap | close | pin $2k+ | 63-75 | 45.7 | -6.1 | -10.8 |  |
| money_level+pin_value | close | pin $2k+ | 74-82 | 47.4 | -3.2 | -11.9 |  |
| money_moving+pin_value | close | pin $2k+ | 80-99 | 44.7 | -2.8 | -8.9 |  |
| pin_value+sharp_gap | close | pin $2k+ | 80-102 | 44.0 | -3.8 | -10.4 |  |
| consensus_gap+pin_rlm | close | pin $2k+ | 10-21 | 32.3 | -5.4 | -33.0 |  |
| money_level+pin_rlm | close | pin $2k+ | 21-17 | 55.3 | 10.3 | 6.7 |  |
| money_moving+pin_rlm | close | pin $2k+ | 75-132 | 36.2 | 1.8 | -8.9 |  |
| pin_rlm+sharp_gap | close | pin $2k+ | 75-135 | 35.7 | 1.1 | -10.2 |  |
| follow_move+money_delta | close | pin $2k+ | 58-91 | 38.9 | -0.6 | -10.1 |  |
| follow_move+rlm_ratio | close | pin $2k+ | 72-116 | 38.3 | 2.7 | -4.9 |  |
| money_delta+rlm_ratio | close | pin $2k+ | 34-66 | 34.0 | -1.6 | -13.0 |  |
| money_moving+rlm_ratio | close | pin $2k+ | 72-115 | 38.5 | 3.0 | -4.3 |  |
| rlm_ratio+sharp_gap | close | pin $2k+ | 72-116 | 38.3 | 2.7 | -4.9 |  |
| money_level+rlm_ratio | close | pin $2k+ | 23-26 | 46.9 | 2.4 | -7.8 |  |
| consensus_gap+follow_move | close | pin $2k+ | 62-34 | 64.6 | 3.4 | 5.5 |  |
| consensus_gap+pin_move | close | pin $2k+ | 58-42 | 58.0 | 2.5 | 5.1 |  |
| follow_move+pin_value | close | pin $2k+ | 51-42 | 54.8 | 5.6 | 14.3 |  |
| pin_move+pin_value | close | pin $2k+ | 78-83 | 48.4 | -1.0 | -8.7 |  |
| follow_move+pin_rlm | close | pin $2k+ | 63-87 | 42.0 | 7.2 | 6.1 |  |
| pin_rlm+rlm_ratio | close | pin $2k+ | 63-87 | 42.0 | 7.2 | 6.1 |  |
| pin_value+rlm_quiet | close | pin $2k+ | 14-15 | 48.3 | 2.3 | 27.2 |  |
| money_moving+rlm_quiet | close | pin $2k+ | 59-100 | 37.1 | 3.4 | -3.5 |  |
| rlm_quiet+sharp_gap | close | pin $2k+ | 58-100 | 36.7 | 2.7 | -4.5 |  |
| money_delta+rlm_quiet | close | pin $2k+ | 35-64 | 35.4 | -0.3 | -10.4 |  |
| rlm_quiet+rlm_ratio | close | pin $2k+ | 45-83 | 35.2 | 3.6 | -2.2 |  |
| money_delta+pin_move | close | pin $2k+ | 54-84 | 39.1 | -1.8 | -8.6 |  |
| money_delta+pin_rlm | close | pin $2k+ | 35-76 | 31.5 | -2.6 | -16.7 |  |
| pin_move+pin_rlm | close | pin $2k+ | 68-94 | 42.0 | 5.8 | 3.8 |  |
| pin_move+rlm_ratio | close | pin $2k+ | 62-77 | 44.6 | 7.6 | 8.1 |  |
| pin_rlm+rlm_quiet | close | pin $2k+ | 43-69 | 38.4 | 6.5 | 6.8 |  |
| consensus_gap+money_delta | close | pin $2k+ | 14-21 | 40.0 | 1.9 | -2.4 |  |
| consensus_gap+rlm_quiet | close | pin $2k+ | 8-11 | 42.1 | 2.8 | -9.7 |  |
| money_delta+pin_value | close | pin $2k+ | 29-40 | 42.0 | -2.8 | -2.5 |  |
| consensus_gap+rlm_ratio | close | pin $2k+ | 8-7 | 53.3 | 15.9 | 16.5 |  |
| pin_value+rlm_ratio | close | pin $2k+ | 11-10 | 52.4 | 8.4 | 2.7 |  |
| pin_rlm+pin_value | close | pin $2k+ | 15-18 | 45.5 | 3.2 | -11.9 |  |
| consensus_gap+follow_move | close | pin limit <$1k | 20-10 | 66.7 | 17.2 | 26.5 |  |
| consensus_gap+money_level | close | pin limit <$1k | 20-22 | 47.6 | -2.7 | -10.4 |  |
| consensus_gap+money_moving | close | pin limit <$1k | 21-23 | 47.7 | -1.3 | -9.0 |  |
| consensus_gap+pin_value | close | pin limit <$1k | 32-27 | 54.2 | 4.5 | 2.7 |  |
| follow_move+money_level | close | pin limit <$1k | 83-76 | 52.2 | 1.6 | -1.7 |  |
| follow_move+money_moving | close | pin limit <$1k | 102-87 | 54.0 | 4.2 | 7.1 |  |
| follow_move+pin_value | close | pin limit <$1k | 63-37 | 63.0 | 12.7 | 19.7 |  |
| money_level+money_moving | close | pin limit <$1k | 83-83 | 50.0 | -0.3 | -4.9 |  |
| money_level+pin_value | close | pin limit <$1k | 79-66 | 54.5 | 4.0 | 2.9 |  |
| money_moving+pin_value | close | pin limit <$1k | 71-53 | 57.3 | 7.2 | 8.9 |  |
| follow_move+pin_move | close | pin limit <$1k | 93-88 | 51.4 | 1.5 | 2.2 |  |
| money_level+pin_move | close | pin limit <$1k | 70-68 | 50.7 | 0.3 | -3.7 |  |
| money_moving+sharp_gap | close | pin limit <$1k | 172-151 | 53.3 | 3.5 | 4.1 |  |
| pin_move+pin_value | close | pin limit <$1k | 71-53 | 57.3 | 7.0 | 8.7 |  |
| follow_move+rlm_quiet | close | pin limit <$1k | 73-59 | 55.3 | 6.0 | 11.9 |  |
| money_moving+pin_move | close | pin limit <$1k | 85-73 | 53.8 | 4.0 | 7.5 |  |
| consensus_gap+money_delta | close | pin limit <$1k | 10-5 | 66.7 | 18.1 | 27.7 |  |
| consensus_gap+pin_move | close | pin limit <$1k | 19-16 | 54.3 | 4.8 | 3.1 |  |
| consensus_gap+pin_rlm | close | pin limit <$1k | 6-3 | 66.7 | 19.3 | 28.3 |  |
| consensus_gap+rlm_quiet | close | pin limit <$1k | 8-3 | 72.7 | 24.8 | 39.7 |  |
| consensus_gap+rlm_ratio | close | pin limit <$1k | 7-3 | 70.0 | 22.4 | 34.6 |  |
| consensus_gap+sharp_gap | close | pin limit <$1k | 22-25 | 46.8 | -2.3 | -10.7 |  |
| follow_move+money_delta | close | pin limit <$1k | 34-29 | 54.0 | 4.6 | 3.8 |  |
| follow_move+pin_rlm | close | pin limit <$1k | 35-28 | 55.6 | 6.6 | 18.1 |  |
| follow_move+rlm_ratio | close | pin limit <$1k | 61-45 | 57.5 | 8.3 | 17.3 |  |
| follow_move+sharp_gap | close | pin limit <$1k | 106-88 | 54.6 | 4.7 | 7.9 |  |
| money_delta+money_moving | close | pin limit <$1k | 55-44 | 55.6 | 6.1 | 6.7 |  |
| money_delta+pin_move | close | pin limit <$1k | 27-25 | 51.9 | 2.6 | -0.3 |  |
| money_delta+pin_rlm | close | pin limit <$1k | 20-19 | 51.3 | 2.2 | -1.1 |  |
| money_delta+rlm_quiet | close | pin limit <$1k | 24-12 | 66.7 | 17.6 | 28.6 |  |
| money_delta+rlm_ratio | close | pin limit <$1k | 28-25 | 52.8 | 3.6 | 1.8 |  |
| money_delta+sharp_gap | close | pin limit <$1k | 54-44 | 55.1 | 5.7 | 5.8 |  |
| money_moving+pin_rlm | close | pin limit <$1k | 45-34 | 57.0 | 7.9 | 18.6 |  |
| money_moving+rlm_quiet | close | pin limit <$1k | 48-30 | 61.5 | 12.5 | 27.6 |  |
| money_moving+rlm_ratio | close | pin limit <$1k | 58-43 | 57.4 | 8.2 | 17.4 |  |
| pin_move+pin_rlm | close | pin limit <$1k | 46-35 | 56.8 | 7.7 | 18.1 |  |
| pin_move+rlm_quiet | close | pin limit <$1k | 39-32 | 54.9 | 5.9 | 15.9 |  |
| pin_move+rlm_ratio | close | pin limit <$1k | 36-30 | 54.5 | 5.6 | 15.7 |  |
| pin_move+sharp_gap | close | pin limit <$1k | 82-73 | 52.9 | 3.2 | 5.9 |  |
| pin_rlm+rlm_quiet | close | pin limit <$1k | 23-16 | 59.0 | 10.5 | 32.0 |  |
| pin_rlm+rlm_ratio | close | pin limit <$1k | 35-28 | 55.6 | 6.6 | 18.1 |  |
| pin_rlm+sharp_gap | close | pin limit <$1k | 46-35 | 56.8 | 7.7 | 18.1 |  |
| rlm_quiet+rlm_ratio | close | pin limit <$1k | 43-28 | 60.6 | 11.6 | 26.6 |  |
| rlm_quiet+sharp_gap | close | pin limit <$1k | 49-32 | 60.5 | 11.4 | 25.2 |  |
| rlm_ratio+sharp_gap | close | pin limit <$1k | 61-45 | 57.5 | 8.3 | 17.3 |  |
| money_delta+pin_value | close | pin limit <$1k | 26-10 | 72.2 | 22.4 | 37.6 |  |
| pin_value+rlm_quiet | close | pin limit <$1k | 25-10 | 71.4 | 21.7 | 36.6 |  |
| pin_value+rlm_ratio | close | pin limit <$1k | 20-10 | 66.7 | 17.0 | 27.2 |  |
| pin_value+sharp_gap | close | pin limit <$1k | 73-57 | 56.2 | 6.1 | 6.7 |  |
| money_level+sharp_gap | close | pin limit <$1k | 83-81 | 50.6 | 0.2 | -4.3 |  |
| pin_rlm+pin_value | close | pin limit <$1k | 17-10 | 63.0 | 13.4 | 20.4 |  |
| money_delta+money_level | close | pin limit <$1k | 7-16 | 30.4 | -19.3 | -41.5 |  |
| money_level+pin_rlm | close | pin limit <$1k | 8-9 | 47.1 | -2.7 | -10.1 |  |
| money_level+rlm_ratio | close | pin limit <$1k | 13-14 | 48.1 | -1.6 | -7.9 |  |
| rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.7 | -44.2 | 0.16 |
| rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| rlm_quiet | early | <1k bets | 48-67 | 41.7 | 4.5 | 14.0 | 0.38 |
| rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.0 | -11.9 | -0.08 |
| rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| pin_move | early | 1-3k bets | 1-5 | 16.7 | -33.8 | -69.2 | 0.38 |
| pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.1 | 29.5 | 0.63 |
| pin_move | early | <1k bets | 22-30 | 42.3 | -9.2 | -18.9 | 0.12 |
| pin_move | early | pin $1-2k | 10-19 | 34.5 | -19.4 | -34.1 | 0.29 |
| pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| pin_move | early | pin limit <$1k | 13-20 | 39.4 | -10.1 | -24.5 | 0.3 |
| money_delta | early | 1-3k bets | 0-2 | 0.0 | -39.1 | -100.0 | -1.35 |
| money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta | early | <1k bets | 7-6 | 53.8 | 16.8 | 58.0 | 2.26 |
| money_delta | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.5 |
| money_delta | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| pin_rlm | early | 1-3k bets | 0-4 | 0.0 | -39.3 | -100.0 | -0.08 |
| pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_rlm | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm | early | pin limit <$1k | 0-3 | 0.0 | -28.6 | -100.0 | 0.23 |
| follow_move | early | 1-3k bets | 18-6 | 75.0 | 23.7 | 29.5 | 0.33 |
| follow_move | early | 3k+ bets | 4-2 | 66.7 | 10.1 | 21.8 | -0.28 |
| follow_move | early | <1k bets | 817-738 | 52.5 | 2.8 | -0.5 | 0.08 |
| follow_move | early | pin $1-2k | 31-31 | 50.0 | 3.4 | -1.6 | -0.6 |
| follow_move | early | pin $2k+ | 3-1 | 75.0 | 15.4 | 26.4 | 1.35 |
| follow_move | early | pin limit <$1k | 54-39 | 58.1 | 9.5 | 11.7 | -0.02 |
| rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.7 | 16.8 | -0.02 |
| rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| rlm_ratio | early | <1k bets | 24-30 | 44.4 | 7.2 | 43.5 | 0.39 |
| rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.2 | 15.2 | 0.19 |
| money_level | early | 1-3k bets | 20-4 | 83.3 | 28.1 | 42.2 | 0.37 |
| money_level | early | 3k+ bets | 2-4 | 33.3 | -16.8 | -41.4 | -0.75 |
| money_level | early | <1k bets | 165-113 | 59.4 | 0.9 | -5.7 | -0.1 |
| money_level | early | pin $1-2k | 13-10 | 56.5 | -2.7 | -5.3 | -0.21 |
| money_level | early | pin $2k+ | 3-1 | 75.0 | 25.0 | 27.0 | -0.35 |
| money_level | early | pin limit <$1k | 28-17 | 62.2 | 13.2 | 15.5 | 0.24 |
| sharp_gap | early | 1-3k bets | 12-12 | 50.0 | 3.9 | -8.1 | -0.1 |
| sharp_gap | early | 3k+ bets | 1-5 | 16.7 | -26.3 | -66.7 | 0.48 |
| sharp_gap | early | <1k bets | 134-118 | 53.2 | 3.7 | 7.4 | 0.08 |
| sharp_gap | early | pin $1-2k | 9-14 | 39.1 | -16.6 | -37.7 | -0.18 |
| sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.7 | -2.3 | -1.65 |
| sharp_gap | early | pin limit <$1k | 18-23 | 43.9 | -1.6 | -15.1 | 0.33 |
| money_moving | early | 1-3k bets | 11-7 | 61.1 | 7.3 | 1.0 | 0.07 |
| money_moving | early | 3k+ bets | 4-1 | 80.0 | 30.6 | 48.4 | -1.5 |
| money_moving | early | <1k bets | 98-80 | 55.1 | 6.4 | 18.3 | 0.45 |
| money_moving | early | pin $1-2k | 7-8 | 46.7 | -3.1 | -12.5 | 0.62 |
| money_moving | early | pin $2k+ | 2-2 | 50.0 | 10.7 | -2.3 | -1.65 |
| money_moving | early | pin limit <$1k | 24-12 | 66.7 | 16.5 | 23.0 | 0.27 |
| pin_value | early | 1-3k bets | 4-3 | 57.1 | 6.7 | 7.7 | -0.43 |
| pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_value | early | <1k bets | 39-50 | 43.8 | -6.2 | -17.3 | 0.17 |
| pin_value | early | pin $1-2k | 10-22 | 31.2 | -18.8 | -41.6 | 0.3 |
| pin_value | early | pin limit <$1k | 34-33 | 50.7 | 0.7 | -4.0 | 0.06 |
| book_lag | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| consensus_gap | early | 1-3k bets | 7-4 | 63.6 | 13.8 | 6.0 | 0.26 |
| consensus_gap | early | 3k+ bets | 1-1 | 50.0 | 0.0 | -5.8 | 2.85 |
| consensus_gap | early | <1k bets | 412-397 | 50.9 | -1.9 | -8.9 | 0.47 |
| consensus_gap | early | pin $1-2k | 20-16 | 55.6 | 1.8 | 0.3 | 0.3 |
| consensus_gap | early | pin $2k+ | 1-1 | 50.0 | 0.0 | -5.8 | -0.4 |
| consensus_gap | early | pin limit <$1k | 25-19 | 56.8 | 3.1 | -2.2 | 0.36 |
| follow_move+rlm_quiet | early | 1-3k bets | 2-5 | 28.6 | -17.7 | -44.2 | 0.16 |
| money_level+money_moving | early | 1-3k bets | 11-3 | 78.6 | 22.3 | 29.8 | 0.14 |
| money_level+sharp_gap | early | 1-3k bets | 11-3 | 78.6 | 27.5 | 43.9 | 0.25 |
| money_moving+sharp_gap | early | 1-3k bets | 6-4 | 60.0 | 9.8 | 6.3 | 0.08 |
| follow_move+pin_move | early | 1-3k bets | 1-1 | 50.0 | 0.9 | -7.7 | 0.0 |
| follow_move+pin_value | early | 1-3k bets | 3-1 | 75.0 | 24.8 | 41.7 | -0.25 |
| follow_move+sharp_gap | early | 1-3k bets | 10-4 | 71.4 | 23.7 | 30.2 | 0.21 |
| pin_move+pin_value | early | 1-3k bets | 1-2 | 33.3 | -16.8 | -38.4 | 0.33 |
| pin_move+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_move+sharp_gap | early | 1-3k bets | 1-4 | 20.0 | -30.1 | -63.1 | 0.46 |
| pin_value+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 1-3k bets | 2-2 | 50.0 | -0.2 | -7.1 | 0.25 |
| rlm_quiet+sharp_gap | early | 1-3k bets | 1-3 | 25.0 | -19.5 | -52.3 | 0.53 |
| consensus_gap+money_delta | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | 1-3k bets | 4-2 | 66.7 | 17.1 | 8.0 | -0.6 |
| consensus_gap+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 19.0 | 15.5 | -0.78 |
| follow_move+money_level | early | 1-3k bets | 15-1 | 93.8 | 38.9 | 57.9 | 0.54 |
| money_delta+money_moving | early | 1-3k bets | 0-2 | 0.0 | -39.1 | -100.0 | -1.35 |
| money_delta+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| money_delta+sharp_gap | early | 1-3k bets | 0-2 | 0.0 | -39.1 | -100.0 | -1.35 |
| money_moving+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | -0.5 |
| pin_rlm+sharp_gap | early | 1-3k bets | 0-4 | 0.0 | -39.3 | -100.0 | -0.08 |
| consensus_gap+follow_move | early | 1-3k bets | 5-0 | 100.0 | 46.1 | 71.4 | 0.8 |
| consensus_gap+money_level | early | 1-3k bets | 7-0 | 100.0 | 44.1 | 66.6 | 0.37 |
| consensus_gap+pin_move | early | 1-3k bets | 1-0 | 100.0 | 52.3 | 84.7 | 0.0 |
| consensus_gap+pin_value | early | 1-3k bets | 3-0 | 100.0 | 50.5 | 86.2 | 0.0 |
| follow_move+money_moving | early | 1-3k bets | 7-1 | 87.5 | 32.4 | 39.8 | 0.2 |
| money_level+pin_move | early | 1-3k bets | 1-2 | 33.3 | -23.8 | -38.4 | 0.9 |
| money_level+pin_value | early | 1-3k bets | 4-1 | 80.0 | 29.4 | 50.8 | 0.0 |
| money_moving+pin_move | early | 1-3k bets | 1-3 | 25.0 | -30.9 | -53.8 | 0.68 |
| money_moving+pin_value | early | 1-3k bets | 1-1 | 50.0 | 0.0 | -7.7 | 0.5 |
| consensus_gap+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.5 | 96.5 | -1.1 |
| follow_move+rlm_ratio | early | 1-3k bets | 3-2 | 60.0 | 18.7 | 16.8 | -0.02 |
| money_level+rlm_ratio | early | 1-3k bets | 2-0 | 100.0 | 60.5 | 96.5 | -1.1 |
| pin_value+rlm_ratio | early | 1-3k bets | 1-0 | 100.0 | 49.6 | 87.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 1-3k bets | 3-2 | 60.0 | 18.7 | 16.8 | -0.02 |
| money_level+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -71.4 | -100.0 | 1.7 |
| pin_move+pin_rlm | early | 1-3k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.65 |
| follow_move+money_delta | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_delta+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -49.6 | -100.0 | 0.0 |
| money_moving+rlm_ratio | early | 1-3k bets | 1-1 | 50.0 | 10.9 | 3.0 | -1.1 |
| rlm_quiet+rlm_ratio | early | 1-3k bets | 1-2 | 33.3 | -9.2 | -36.4 | 0.7 |
| follow_move+pin_rlm | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.1 |
| pin_rlm+rlm_quiet | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.1 |
| pin_rlm+rlm_ratio | early | 1-3k bets | 0-1 | 0.0 | -28.6 | -100.0 | 1.1 |
| follow_move+money_delta | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+money_level | early | 3k+ bets | 2-2 | 50.0 | -5.0 | -12.1 | -0.65 |
| follow_move+money_moving | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 75.8 | -1.8 |
| follow_move+pin_move | early | 3k+ bets | 2-1 | 66.7 | 10.1 | 29.5 | 0.63 |
| follow_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+sharp_gap | early | 3k+ bets | 1-2 | 33.3 | -16.2 | -33.3 | 0.33 |
| money_delta+money_level | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+money_moving | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+money_moving | early | 3k+ bets | 2-1 | 66.7 | 17.4 | 17.2 | -2.17 |
| money_level+pin_move | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| money_level+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| money_level+sharp_gap | early | 3k+ bets | 1-4 | 20.0 | -25.9 | -60.0 | -0.18 |
| money_moving+pin_move | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 11.8 | 0.0 | -1.45 |
| pin_move+pin_rlm | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.0 |
| pin_rlm+rlm_ratio | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm+sharp_gap | early | 3k+ bets | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 3k+ bets | 1-1 | 50.0 | 0.9 | 0.0 | 0.5 |
| follow_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| money_level+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_move+pin_value | early | 3k+ bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| pin_value+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| consensus_gap+follow_move | early | 3k+ bets | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | 3k+ bets | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| follow_move+rlm_quiet | early | 3k+ bets | 2-0 | 100.0 | 40.4 | 89.7 | 0.45 |
| pin_move+rlm_quiet | early | 3k+ bets | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| consensus_gap+sharp_gap | early | 3k+ bets | 0-1 | 0.0 | -28.6 | -100.0 | 3.8 |
| follow_move+money_level | early | <1k bets | 70-32 | 68.6 | 9.7 | 4.0 | 0.24 |
| follow_move+sharp_gap | early | <1k bets | 63-50 | 55.8 | 7.8 | 20.7 | 0.31 |
| money_level+sharp_gap | early | <1k bets | 93-62 | 60.0 | 3.9 | -2.3 | -0.04 |
| follow_move+money_moving | early | <1k bets | 45-37 | 54.9 | 7.7 | 30.6 | 0.71 |
| money_level+money_moving | early | <1k bets | 53-33 | 61.6 | 6.8 | 7.6 | 0.47 |
| consensus_gap+money_level | early | <1k bets | 49-34 | 59.0 | -4.9 | -15.3 | -0.14 |
| follow_move+rlm_quiet | early | <1k bets | 48-67 | 41.7 | 4.5 | 14.0 | 0.38 |
| follow_move+rlm_ratio | early | <1k bets | 24-30 | 44.4 | 7.2 | 43.5 | 0.39 |
| rlm_quiet+rlm_ratio | early | <1k bets | 18-20 | 47.4 | 12.1 | 71.0 | 0.08 |
| rlm_quiet+sharp_gap | early | <1k bets | 21-26 | 44.7 | 8.0 | 50.8 | 0.24 |
| rlm_ratio+sharp_gap | early | <1k bets | 24-30 | 44.4 | 7.2 | 43.5 | 0.39 |
| consensus_gap+follow_move | early | <1k bets | 68-46 | 59.6 | 3.8 | 9.7 | 1.14 |
| money_moving+rlm_quiet | early | <1k bets | 18-21 | 46.2 | 7.1 | 57.8 | 0.81 |
| money_moving+rlm_ratio | early | <1k bets | 14-13 | 51.9 | 16.9 | 98.8 | 1.68 |
| money_moving+sharp_gap | early | <1k bets | 59-49 | 54.6 | 8.6 | 33.4 | 0.52 |
| consensus_gap+money_moving | early | <1k bets | 19-13 | 59.4 | 5.4 | 23.6 | 1.24 |
| consensus_gap+sharp_gap | early | <1k bets | 31-26 | 54.4 | -2.7 | -4.3 | -0.04 |
| money_level+rlm_ratio | early | <1k bets | 5-10 | 33.3 | -8.3 | -29.5 | 1.27 |
| follow_move+pin_move | early | <1k bets | 11-16 | 40.7 | -9.2 | -18.6 | 0.13 |
| follow_move+money_delta | early | <1k bets | 5-3 | 62.5 | 22.8 | 55.4 | 1.85 |
| money_delta+money_level | early | <1k bets | 2-3 | 40.0 | 3.0 | 62.2 | 1.56 |
| money_delta+money_moving | early | <1k bets | 7-6 | 53.8 | 16.8 | 58.0 | 2.26 |
| money_delta+rlm_ratio | early | <1k bets | 3-3 | 50.0 | 14.4 | 42.6 | 2.47 |
| money_delta+sharp_gap | early | <1k bets | 5-6 | 45.5 | 11.1 | 51.5 | 2.67 |
| follow_move+pin_value | early | <1k bets | 10-8 | 55.6 | 5.5 | 5.9 | -0.44 |
| consensus_gap+pin_move | early | <1k bets | 6-4 | 60.0 | 3.7 | 10.2 | 0.4 |
| consensus_gap+pin_value | early | <1k bets | 17-19 | 47.2 | -1.6 | -11.4 | 0.29 |
| money_level+pin_move | early | <1k bets | 4-5 | 44.4 | -5.6 | -22.5 | -0.69 |
| money_level+pin_value | early | <1k bets | 5-6 | 45.5 | -6.3 | -13.6 | 0.7 |
| pin_move+pin_value | early | <1k bets | 8-14 | 36.4 | -14.3 | -30.7 | 0.37 |
| money_moving+pin_value | early | <1k bets | 5-3 | 62.5 | 9.8 | 19.9 | 1.09 |
| pin_value+sharp_gap | early | <1k bets | 1-6 | 14.3 | -38.5 | -72.7 | 0.96 |
| consensus_gap+money_delta | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+rlm_ratio | early | <1k bets | 2-0 | 100.0 | 60.9 | 505.4 | 1.4 |
| money_delta+pin_value | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| pin_value+rlm_ratio | early | <1k bets | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| follow_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| money_level+pin_rlm | early | <1k bets | 0-2 | 0.0 | -50.0 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | <1k bets | 0-3 | 0.0 | -42.9 | -100.0 | -0.93 |
| pin_rlm+sharp_gap | early | <1k bets | 0-4 | 0.0 | -39.3 | -100.0 | 0.25 |
| pin_move+sharp_gap | early | <1k bets | 1-6 | 14.3 | -29.8 | -83.3 | -0.1 |
| money_delta+rlm_quiet | early | <1k bets | 3-2 | 60.0 | 26.7 | 71.2 | 2.36 |
| consensus_gap+rlm_quiet | early | <1k bets | 3-1 | 75.0 | 35.7 | 267.1 | 1.0 |
| money_moving+pin_move | early | <1k bets | 4-2 | 66.7 | 16.7 | 28.2 | -0.17 |
| pin_move+pin_rlm | early | <1k bets | 0-3 | 0.0 | -28.6 | -100.0 | -0.17 |
| pin_move+rlm_ratio | early | <1k bets | 0-2 | 0.0 | -28.6 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | <1k bets | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| pin_move+rlm_quiet | early | <1k bets | 1-2 | 33.3 | -10.4 | -36.4 | -2.1 |
| pin_rlm+rlm_quiet | early | <1k bets | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| book_lag+consensus_gap | early | <1k bets | 0-1 | 0.0 | -49.6 | -100.0 | -3.0 |
| money_delta+pin_move | early | <1k bets | 1-0 | 100.0 | 47.7 | 90.9 | 0.0 |
| pin_move+pin_value | early | pin $1-2k | 2-8 | 20.0 | -29.2 | -63.2 | 0.3 |
| follow_move+rlm_quiet | early | pin $1-2k | 4-6 | 40.0 | 3.0 | -11.9 | -0.08 |
| money_level+money_moving | early | pin $1-2k | 5-5 | 50.0 | -4.0 | -7.0 | 0.36 |
| money_level+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.5 | -53.8 | 0.68 |
| money_level+sharp_gap | early | pin $1-2k | 9-10 | 47.4 | -11.7 | -24.6 | -0.25 |
| money_moving+pin_value | early | pin $1-2k | 1-3 | 25.0 | -30.9 | -53.8 | 0.93 |
| money_moving+sharp_gap | early | pin $1-2k | 4-6 | 40.0 | -14.3 | -26.5 | 0.46 |
| pin_value+sharp_gap | early | pin $1-2k | 1-5 | 16.7 | -37.4 | -69.2 | 0.62 |
| consensus_gap+pin_value | early | pin $1-2k | 6-5 | 54.5 | 6.0 | 0.8 | 0.0 |
| follow_move+money_level | early | pin $1-2k | 5-4 | 55.6 | -6.1 | -14.3 | -0.74 |
| follow_move+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| follow_move+rlm_ratio | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| follow_move+sharp_gap | early | pin $1-2k | 3-6 | 33.3 | -23.9 | -54.3 | -0.73 |
| money_level+pin_rlm | early | pin $1-2k | 0-2 | 0.0 | -71.4 | -100.0 | 1.6 |
| money_level+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -61.8 | -100.0 | 0.75 |
| pin_rlm+rlm_ratio | early | pin $1-2k | 0-2 | 0.0 | -50.0 | -100.0 | -1.4 |
| pin_rlm+sharp_gap | early | pin $1-2k | 0-4 | 0.0 | -50.0 | -100.0 | 0.68 |
| rlm_ratio+sharp_gap | early | pin $1-2k | 0-3 | 0.0 | -50.8 | -100.0 | -0.93 |
| consensus_gap+follow_move | early | pin $1-2k | 4-2 | 66.7 | 13.5 | 39.9 | -0.3 |
| follow_move+pin_move | early | pin $1-2k | 4-10 | 28.6 | -22.5 | -39.2 | -0.32 |
| follow_move+pin_value | early | pin $1-2k | 1-4 | 20.0 | -29.7 | -63.1 | 0.0 |
| consensus_gap+money_level | early | pin $1-2k | 6-1 | 85.7 | 23.8 | 47.1 | -0.5 |
| consensus_gap+sharp_gap | early | pin $1-2k | 5-1 | 83.3 | 23.0 | 39.9 | -1.3 |
| consensus_gap+rlm_quiet | early | pin $1-2k | 2-0 | 100.0 | 50.0 | 124.3 | 0.15 |
| consensus_gap+money_moving | early | pin $1-2k | 3-2 | 60.0 | 10.5 | 8.8 | 0.48 |
| follow_move+money_moving | early | pin $1-2k | 1-2 | 33.3 | -15.9 | -38.4 | 0.0 |
| money_level+pin_move | early | pin $1-2k | 3-3 | 50.0 | -6.8 | -17.3 | -0.42 |
| money_delta+money_level | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.5 |
| money_delta+money_moving | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.5 |
| money_delta+sharp_gap | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 1.5 |
| consensus_gap+pin_move | early | pin $1-2k | 4-2 | 66.7 | 7.1 | 19.0 | 0.33 |
| pin_move+pin_rlm | early | pin $1-2k | 0-3 | 0.0 | -42.9 | -100.0 | 0.4 |
| pin_move+rlm_quiet | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_move+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| pin_move+sharp_gap | early | pin $1-2k | 2-6 | 25.0 | -25.1 | -62.3 | -0.25 |
| pin_rlm+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| rlm_quiet+rlm_ratio | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | -4.3 |
| rlm_quiet+sharp_gap | early | pin $1-2k | 0-2 | 0.0 | -39.5 | -100.0 | -2.15 |
| pin_value+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -50.4 | -100.0 | 0.0 |
| money_moving+pin_move | early | pin $1-2k | 2-2 | 50.0 | -4.8 | -6.9 | 0.68 |
| money_moving+rlm_quiet | early | pin $1-2k | 0-1 | 0.0 | -28.6 | -100.0 | 0.0 |
| money_moving+pin_rlm | early | pin $1-2k | 0-1 | 0.0 | -71.4 | -100.0 | 1.7 |
| follow_move+rlm_quiet | early | pin $2k+ | 1-1 | 50.0 | -9.6 | -5.8 | 1.45 |
| money_level+money_moving | early | pin $2k+ | 2-1 | 66.7 | 23.8 | 30.3 | -1.3 |
| money_level+sharp_gap | early | pin $2k+ | 2-1 | 66.7 | 23.8 | 30.3 | -1.3 |
| money_moving+sharp_gap | early | pin $2k+ | 2-2 | 50.0 | 10.7 | -2.3 | -1.65 |
| consensus_gap+money_delta | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| consensus_gap+money_moving | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| consensus_gap+pin_rlm | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| consensus_gap+sharp_gap | early | pin $2k+ | 0-1 | 0.0 | -28.6 | -100.0 | -2.7 |
| follow_move+money_level | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 58.6 | 1.25 |
| money_delta+money_moving | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_delta+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| money_moving+pin_rlm | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| pin_rlm+sharp_gap | early | pin $2k+ | 1-1 | 50.0 | 11.8 | 0.0 | -1.35 |
| follow_move+money_delta | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+money_moving | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+pin_move | early | pin $2k+ | 2-0 | 100.0 | 40.4 | 94.2 | 0.95 |
| follow_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+money_level | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_delta+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_level+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+pin_move | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| money_moving+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+pin_rlm | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_move+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $2k+ | 1-0 | 100.0 | 52.3 | 100.0 | 0.0 |
| consensus_gap+follow_move | early | pin $2k+ | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| consensus_gap+pin_move | early | pin $2k+ | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| consensus_gap+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| pin_move+rlm_quiet | early | pin $2k+ | 1-0 | 100.0 | 28.6 | 88.5 | 1.9 |
| follow_move+pin_move | early | pin limit <$1k | 8-9 | 47.1 | -1.8 | -9.9 | 0.53 |
| follow_move+pin_value | early | pin limit <$1k | 12-6 | 66.7 | 16.4 | 27.1 | -0.5 |
| consensus_gap+money_level | early | pin limit <$1k | 9-3 | 75.0 | 21.7 | 27.8 | 0.11 |
| consensus_gap+pin_move | early | pin limit <$1k | 3-2 | 60.0 | 9.4 | 14.6 | 0.4 |
| consensus_gap+pin_value | early | pin limit <$1k | 14-14 | 50.0 | 1.0 | -5.8 | 0.38 |
| follow_move+money_moving | early | pin limit <$1k | 15-8 | 65.2 | 16.9 | 21.9 | 0.35 |
| follow_move+rlm_quiet | early | pin limit <$1k | 5-6 | 45.5 | -2.8 | -12.8 | 0.01 |
| follow_move+sharp_gap | early | pin limit <$1k | 12-11 | 52.2 | 8.0 | 1.6 | 0.32 |
| money_level+pin_move | early | pin limit <$1k | 2-5 | 28.6 | -18.7 | -44.8 | -0.14 |
| money_level+pin_value | early | pin limit <$1k | 9-5 | 64.3 | 14.2 | 21.9 | 0.29 |
| money_moving+rlm_quiet | early | pin limit <$1k | 3-3 | 50.0 | -0.5 | -4.5 | 0.33 |
| money_moving+sharp_gap | early | pin limit <$1k | 9-7 | 56.2 | 11.6 | 10.3 | 0.26 |
| pin_move+pin_value | early | pin limit <$1k | 7-10 | 41.2 | -10.1 | -21.1 | 0.48 |
| rlm_quiet+sharp_gap | early | pin limit <$1k | 2-4 | 33.3 | -13.2 | -35.7 | 0.18 |
| consensus_gap+follow_move | early | pin limit <$1k | 6-1 | 85.7 | 32.5 | 47.0 | 0.53 |
| consensus_gap+money_delta | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| consensus_gap+money_moving | early | pin limit <$1k | 8-1 | 88.9 | 34.3 | 50.5 | 0.48 |
| consensus_gap+rlm_ratio | early | pin limit <$1k | 3-0 | 100.0 | 57.1 | 94.6 | -0.4 |
| consensus_gap+sharp_gap | early | pin limit <$1k | 3-3 | 50.0 | 4.4 | -2.7 | -0.03 |
| follow_move+money_delta | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| follow_move+money_level | early | pin limit <$1k | 17-8 | 68.0 | 20.6 | 26.9 | 0.12 |
| follow_move+rlm_ratio | early | pin limit <$1k | 7-5 | 58.3 | 19.2 | 15.2 | 0.19 |
| money_delta+money_level | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+money_moving | early | pin limit <$1k | 3-1 | 75.0 | 24.1 | 44.5 | 0.25 |
| money_delta+pin_value | early | pin limit <$1k | 1-0 | 100.0 | 50.4 | 90.9 | 1.0 |
| money_delta+rlm_ratio | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_delta+sharp_gap | early | pin limit <$1k | 1-1 | 50.0 | 0.4 | -4.5 | 0.5 |
| money_level+money_moving | early | pin limit <$1k | 15-7 | 68.2 | 19.1 | 23.9 | 0.26 |
| money_level+rlm_ratio | early | pin limit <$1k | 5-3 | 62.5 | 25.9 | 24.6 | 0.4 |
| money_level+sharp_gap | early | pin limit <$1k | 14-11 | 56.0 | 10.6 | 8.4 | 0.49 |
| money_moving+pin_value | early | pin limit <$1k | 6-1 | 85.7 | 35.9 | 63.7 | 0.71 |
| money_moving+rlm_ratio | early | pin limit <$1k | 3-3 | 50.0 | 14.4 | 3.2 | -0.13 |
| pin_value+rlm_ratio | early | pin limit <$1k | 2-0 | 100.0 | 50.0 | 88.9 | 0.5 |
| pin_value+sharp_gap | early | pin limit <$1k | 3-4 | 42.9 | -6.7 | -19.3 | 0.43 |
| rlm_ratio+sharp_gap | early | pin limit <$1k | 7-5 | 58.3 | 19.2 | 15.2 | 0.19 |
| pin_move+sharp_gap | early | pin limit <$1k | 0-5 | 0.0 | -41.7 | -100.0 | 0.72 |
| money_moving+pin_move | early | pin limit <$1k | 3-3 | 50.0 | -0.8 | -3.1 | -0.17 |
| follow_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.6 | -100.0 | 0.55 |
| money_level+pin_rlm | early | pin limit <$1k | 0-1 | 0.0 | -28.6 | -100.0 | 0.0 |
| pin_move+pin_rlm | early | pin limit <$1k | 0-2 | 0.0 | -28.6 | -100.0 | -0.2 |
| pin_move+rlm_ratio | early | pin limit <$1k | 0-1 | 0.0 | -28.6 | -100.0 | 0.0 |
| pin_rlm+rlm_ratio | early | pin limit <$1k | 0-2 | 0.0 | -28.6 | -100.0 | 0.55 |
| pin_rlm+sharp_gap | early | pin limit <$1k | 0-3 | 0.0 | -28.6 | -100.0 | 0.23 |
| pin_move+rlm_quiet | early | pin limit <$1k | 1-2 | 33.3 | -17.4 | -36.4 | -0.33 |
| pin_value+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | 0.0 | -4.5 | -1.0 |
| money_delta+rlm_quiet | early | pin limit <$1k | 1-1 | 50.0 | -0.9 | -4.5 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin limit <$1k | 2-2 | 50.0 | 5.7 | -3.5 | -0.22 |
| pin_rlm+rlm_quiet | early | pin limit <$1k | 0-1 | 0.0 | -28.6 | -100.0 | 1.1 |
| money_delta+pin_move | early | pin limit <$1k | 1-0 | 100.0 | 47.7 | 90.9 | 0.0 |
