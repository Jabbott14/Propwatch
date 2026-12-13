# NFL scorecard

Generated 2026-12-13 21:18 UTC. 92 graded games (4 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 49 on or after it (forward).**

Every signal here, every threshold, and every PROMOTE/DROP label this scorecard
has printed was chosen while looking at the games before 2026-11-21.
Scoring those choices on those same games is grading the exam you studied from.
`pin_value` was 108-68 in CBB first halves and 10-1 on NFL spreads; both numbers
were fitted and scored on one sample, and neither has ever been tested on a game
it did not help choose. So every record below appears twice:

- **FIT** — in-sample. A label here is a **hypothesis**. It is what we guessed.
- **FORWARD** — out-of-sample. A label here is **evidence**. It is what happened.

Base rates are measured separately in each period. Scoring the forward test
against the fit window's chalk rate would re-import the bias the split exists to
remove — the fit window ran
65.1% favourites, and a signal that is
structurally long favourites would look like a discovery the week dogs cover.

The board follows the same rule: a signal is weighted by its FIT edge until it
has 30 decided forward outcomes, and by its FORWARD edge from then on. It
migrates onto out-of-sample evidence on its own, with no hand-tuning.

**Changing any threshold moves the holdout date to the day of the change and
restarts the forward test.** That is the real cost of fiddling with the engine,
and it is deliberately expensive.

Each signal is graded on **every** game it had an opinion on, at the FanDuel price
available at that moment. EARLY = one hour after the line was first seen. CLOSE =
last number before kickoff. Break-even at -110 is 52.4%. CLV = points of
closing-line value; positive means the number you would have taken beat the close.

`expected %` is the base rate of the sides that signal actually picked, measured on
this sample. `edge` is hit% minus that. A signal that is structurally long dogs or
unders will beat 50% in any week dogs or unders run, which is not an edge --
this sample ran **57.1% favourites** (n=91)
**53.3% overs** (n=92) and **70.7% moneyline favourites** (n=92) and **50.5% team-total overs** (n=184).

Moneyline has no handicap, so its `follow_move` reads price, its CLV is
percentage points of implied probability, and `pin_value` is a pure price
comparison against Pinnacle's no-vig fair -- no half-points involved.

Proposals appear once a signal has 30 decided games. Nothing changes
automatically.

**Gate B is these signals. Gate A is the Pinnacle columns on the board — a price
floor, never a veto.** EV against Pinnacle can essentially never be positive,
because Pinnacle is the fair-value definition. Using it as a veto rejects every
signal this system exists to find. See fault 4 in propwatch-news-vs-coherence.md.

# FORWARD (out-of-sample — this is the evidence)

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=49 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 4-6 | 40.0 | 50.0 | -10.0 | -2.17 | -21.6 | 0.05 | 30.0 | keep collecting (10/30) |
| pin_move | both | 29-22 | 56.9 | 50.3 | 6.5 | +8.41 | 16.5 | 0.37 | 43.1 | no edge shown yet |
| pin_rlm | both | 5-6 | 45.5 | 37.7 | 7.8 | +4.67 | 42.5 | 0.46 | 54.5 | keep collecting (11/30) |
| pre_move | both | 15-26 | 36.6 | 40.4 | -3.8 | -3.13 | -7.6 | 0.0 | 46.3 | DROP: below break-even |
| follow_move | both | 19-17-1 | 52.8 | 50.0 | 2.8 | +0.55 | 1.5 | -0.45 | 24.3 | no edge shown yet |
| rlm | both | 5-5 | 50.0 | 50.0 | 0.0 | -0.24 | -2.4 | 0.05 | 30.0 | keep collecting (10/30) |
| rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_level | both | 84-61-1 | 57.9 | 54.9 | 3.0 | -2.25 | -1.5 | -0.29 | 38.4 | no edge shown yet |
| sharp_gap | both | 67-64 | 51.1 | 48.3 | 2.8 | +1.84 | 1.4 | 0.19 | 46.6 | no edge shown yet |
| money_moving | both | 11-10 | 52.4 | 50.7 | 1.7 | -0.04 | -0.2 | -0.62 | 28.6 | keep collecting (21/30) |
| pin_value | both | 37-42 | 46.8 | 48.0 | -1.2 | -2.37 | -3.0 | 0.49 | 46.8 | no edge shown yet |
| book_lag | both | 11-5 | 68.8 | 46.7 | 22.1 | +8.35 | 52.2 | -2.14 | 31.2 | keep collecting (16/30) |
| consensus_gap | both | 25-36-1 | 41.0 | 39.8 | 1.2 | +3.29 | 5.3 | 1.09 | 54.8 | DROP: below break-even |
| consensus_gap+money_level | both | 9-3-1 | 75.0 | 48.9 | 26.1 | +5.14 | 39.5 | 2.15 | 61.5 | keep collecting (12/30) |
| consensus_gap+pin_value | both | 7-10 | 41.2 | 41.4 | -0.2 | +3.7 | 21.8 | 1.48 | 47.1 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 16-21 | 43.2 | 39.6 | 3.6 | +2.15 | 5.8 | 1.15 | 56.8 | no edge shown yet |
| follow_move+rlm | both | 5-5 | 50.0 | 50.0 | 0.0 | -0.24 | -2.4 | 0.05 | 30.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 4-6 | 40.0 | 50.0 | -10.0 | -2.17 | -21.6 | 0.05 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 10-9 | 52.6 | 50.3 | 2.3 | -0.38 | -2.0 | -0.03 | 36.8 | keep collecting (19/30) |
| money_level+sharp_gap | both | 42-30 | 58.3 | 52.9 | 5.4 | +4.34 | 6.0 | -0.01 | 47.2 | no edge shown yet |
| pin_value+sharp_gap | both | 12-15 | 44.4 | 46.0 | -1.5 | -1.16 | -4.3 | 0.44 | 48.1 | keep collecting (27/30) |
| rlm+rlm_quiet | both | 4-5 | 44.4 | 50.0 | -5.6 | -1.16 | -12.9 | 0.0 | 22.2 | keep collecting (9/30) |
| money_level+pin_move | both | 17-14 | 54.8 | 55.0 | -0.2 | -2.41 | -7.8 | -0.11 | 38.7 | no edge shown yet |
| pre_move+sharp_gap | both | 15-26 | 36.6 | 40.4 | -3.8 | -3.13 | -7.6 | 0.0 | 46.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 8-18 | 30.8 | 36.7 | -6.0 | -1.72 | -6.6 | 0.3 | 50.0 | keep collecting (26/30) |
| pin_value+pre_move | both | 3-8 | 27.3 | 40.7 | -13.5 | -2.0 | -18.2 | 0.89 | 54.5 | keep collecting (11/30) |
| follow_move+money_level | both | 11-9-1 | 55.0 | 50.0 | 5.0 | +1.08 | 5.1 | -0.62 | 23.8 | keep collecting (20/30) |
| follow_move+pin_move | both | 5-6 | 45.5 | 50.0 | -4.5 | -1.49 | -13.5 | -1.0 | 9.1 | keep collecting (11/30) |
| follow_move+sharp_gap | both | 7-6 | 53.8 | 50.0 | 3.8 | +0.47 | 3.6 | -0.5 | 30.8 | keep collecting (13/30) |
| pin_move+sharp_gap | both | 15-11 | 57.7 | 49.9 | 7.8 | +7.33 | 28.2 | 0.14 | 50.0 | keep collecting (26/30) |
| book_lag+money_level | both | 6-2 | 75.0 | 51.7 | 23.3 | +3.1 | 38.7 | -0.49 | 37.5 | keep collecting (8/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.0 | 50.0 | +3.32 | 82.9 | -0.97 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 3-1 | 75.0 | 50.0 | 25.0 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-2 | 71.4 | 38.2 | 33.2 | +8.67 | 123.9 | 1.11 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | both | 5-2 | 71.4 | 38.2 | 33.2 | +8.67 | 123.9 | 1.11 | 71.4 | keep collecting (7/30) |
| pin_rlm+pre_move | both | 5-6 | 45.5 | 37.7 | 7.8 | +4.67 | 42.5 | 0.46 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-6 | 45.5 | 37.7 | 7.8 | +4.67 | 42.5 | 0.46 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 4-6 | 40.0 | 36.7 | 3.3 | +3.72 | 37.2 | 0.41 | 50.0 | keep collecting (10/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 36.7 | -11.7 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 38.6 | 32.8 | +6.24 | 89.2 | -0.33 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 39.4 | 60.6 | +5.85 | 117.0 | -3.62 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-1 | 88.9 | 44.1 | 44.8 | +7.5 | 83.3 | -2.18 | 22.2 | keep collecting (9/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.7 | 53.3 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 7-5 | 58.3 | 46.4 | 11.9 | +6.08 | 50.7 | 1.07 | 50.0 | keep collecting (12/30) |
| consensus_gap+pin_move | both | 7-5 | 58.3 | 41.2 | 17.2 | +9.26 | 77.2 | 2.82 | 75.0 | keep collecting (12/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 7-7 | 50.0 | 51.5 | -1.5 | -0.77 | -5.5 | -0.86 | 35.7 | keep collecting (14/30) |
| money_moving+sharp_gap | both | 8-5 | 61.5 | 51.2 | 10.4 | +2.15 | 16.5 | -0.65 | 30.8 | keep collecting (13/30) |
| follow_move+money_moving | both | 3-2 | 60.0 | 50.0 | 10.0 | +0.81 | 16.3 | -0.5 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 2-3 | 40.0 | 50.0 | -10.0 | -1.27 | -25.4 | -0.8 | 20.0 | keep collecting (5/30) |
| money_moving+pin_value | both | 3-3 | 50.0 | 50.5 | -0.5 | -0.36 | -6.0 | -0.83 | 33.3 | keep collecting (6/30) |
| consensus_gap+money_moving | both | 1-1 | 50.0 | 43.4 | 6.6 | -0.14 | -6.9 | 0.35 | 50.0 | keep collecting (2/30) |
| money_moving+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | both | 1-0 | 100.0 | 50.0 | 50.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pre_move | both | 2-0 | 100.0 | 43.4 | 56.6 | +2.11 | 105.5 | 0.2 | 50.0 | keep collecting (2/30) |
| money_moving+pre_move | both | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 36.7 | 63.3 | +1.2 | 120.0 | -3.4 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 4-6 | 40.0 | 50.0 | -10.0 | -2.17 | -21.6 | 0.05 | 30.0 | keep collecting (10/30) |
| pin_move | moneyline | 13-7 | 65.0 | 51.3 | 13.7 | +9.02 | 45.1 | 1.26 | 60.0 | keep collecting (20/30) |
| pin_move | spread | 9-7 | 56.2 | 50.0 | 6.2 | +1.03 | 6.4 | -0.28 | 31.2 | keep collecting (16/30) |
| pin_move | total | 7-8 | 46.7 | 49.4 | -2.7 | -1.63 | -10.9 | -0.13 | 33.3 | keep collecting (15/30) |
| pin_rlm | moneyline | 4-6 | 40.0 | 36.7 | 3.3 | +3.72 | 37.2 | 0.41 | 50.0 | keep collecting (10/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 9-18 | 33.3 | 36.7 | -3.4 | -0.52 | -1.9 | -0.18 | 48.1 | keep collecting (27/30) |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 5-7 | 41.7 | 46.9 | -5.3 | -2.48 | -20.7 | 0.5 | 50.0 | keep collecting (12/30) |
| follow_move | spread | 19-17-1 | 52.8 | 50.0 | 2.8 | +0.55 | 1.5 | -0.45 | 24.3 | no edge shown yet |
| rlm | spread | 5-5 | 50.0 | 50.0 | 0.0 | -0.24 | -2.4 | 0.05 | 30.0 | keep collecting (10/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| money_level | moneyline | 34-15 | 69.4 | 62.2 | 7.2 | -1.36 | -2.8 | -0.24 | 44.9 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 26-21-1 | 55.3 | 50.0 | 5.3 | +2.09 | 4.3 | -0.14 | 35.4 | no edge shown yet |
| money_level | total | 24-25 | 49.0 | 52.3 | -3.3 | -2.98 | -6.1 | -0.49 | 34.7 | no edge shown yet |
| sharp_gap | moneyline | 18-26 | 40.9 | 45.2 | -4.3 | -4.09 | -9.3 | 0.27 | 50.0 | DROP: below break-even |
| sharp_gap | spread | 23-18 | 56.1 | 50.0 | 6.1 | +2.35 | 5.7 | -0.12 | 39.0 | no edge shown yet |
| sharp_gap | total | 26-20 | 56.5 | 49.9 | 6.7 | +3.58 | 7.8 | 0.39 | 50.0 | no edge shown yet |
| money_moving | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -0.8 | 0.0 | keep collecting (2/30) |
| money_moving | spread | 7-3 | 70.0 | 50.0 | 20.0 | +3.41 | 34.1 | -0.15 | 40.0 | keep collecting (10/30) |
| money_moving | total | 4-5 | 44.4 | 51.7 | -7.3 | -1.44 | -16.0 | -1.11 | 22.2 | keep collecting (9/30) |
| pin_value | moneyline | 3-8 | 27.3 | 36.7 | -9.5 | +2.3 | 20.9 | 2.06 | 54.5 | keep collecting (11/30) |
| pin_value | spread | 11-5 | 68.8 | 50.0 | 18.8 | +4.57 | 28.6 | 0.31 | 37.5 | keep collecting (16/30) |
| pin_value | total | 7-11 | 38.9 | 48.6 | -9.8 | -4.87 | -27.0 | -0.06 | 38.9 | keep collecting (18/30) |
| pin_value | tt_away | 6-6 | 50.0 | 50.3 | -0.3 | -1.16 | -9.7 | 0.42 | 50.0 | keep collecting (12/30) |
| pin_value | tt_home | 10-12 | 45.5 | 50.4 | -4.9 | -3.21 | -14.6 | 0.32 | 54.5 | keep collecting (22/30) |
| book_lag | moneyline | 6-4 | 60.0 | 44.7 | 15.3 | +4.97 | 49.7 | -3.48 | 30.0 | keep collecting (10/30) |
| book_lag | spread | 5-1 | 83.3 | 50.0 | 33.3 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 16-33 | 32.7 | 37.3 | -4.6 | -1.31 | -2.7 | 1.27 | 55.1 | DROP: below break-even |
| consensus_gap | spread | 9-3-1 | 75.0 | 50.0 | 25.0 | +4.6 | 35.4 | 0.42 | 53.8 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-8 | 27.3 | 36.7 | -9.5 | +2.3 | 20.9 | 2.06 | 54.5 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 8-18 | 30.8 | 36.7 | -6.0 | -1.72 | -6.6 | 0.3 | 50.0 | keep collecting (26/30) |
| consensus_gap+sharp_gap | moneyline | 9-20 | 31.0 | 36.7 | -5.7 | -2.76 | -9.5 | 1.17 | 51.7 | keep collecting (29/30) |
| pin_value+pre_move | moneyline | 1-6 | 14.3 | 36.7 | -22.4 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pin_value+sharp_gap | moneyline | 1-6 | 14.3 | 36.7 | -22.4 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 9-18 | 33.3 | 36.7 | -3.4 | -0.52 | -1.9 | -0.18 | 48.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.4 | 12.2 | +0.62 | 20.8 | -1.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.95 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 7-4 | 63.6 | 63.3 | 0.4 | -1.38 | -12.6 | 0.65 | 54.5 | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 4-6 | 40.0 | 36.7 | 3.3 | +3.72 | 37.2 | 0.41 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 36.7 | -11.7 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 4-6 | 40.0 | 36.7 | 3.3 | +3.72 | 37.2 | 0.41 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 4-6 | 40.0 | 36.7 | 3.3 | +3.72 | 37.2 | 0.41 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 36.7 | 29.9 | +5.38 | 89.7 | -0.72 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 36.7 | 63.3 | +4.98 | 124.5 | -4.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 36.7 | 63.3 | +4.98 | 124.5 | -4.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 10-6 | 62.5 | 59.9 | 2.6 | -0.33 | -2.1 | 0.23 | 56.2 | keep collecting (16/30) |
| pin_move+sharp_gap | moneyline | 7-5 | 58.3 | 50.0 | 8.3 | +6.19 | 51.6 | 0.52 | 58.3 | keep collecting (12/30) |
| consensus_gap+pin_move | moneyline | 6-4 | 60.0 | 39.4 | 20.6 | +9.4 | 94.0 | 3.08 | 70.0 | keep collecting (10/30) |
| pin_move+pin_rlm | moneyline | 4-2 | 66.7 | 36.7 | 29.9 | +7.72 | 128.7 | 1.13 | 66.7 | keep collecting (6/30) |
| pin_move+pre_move | moneyline | 4-2 | 66.7 | 36.7 | 29.9 | +7.72 | 128.7 | 1.13 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 36.7 | 63.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 2-1 | 66.7 | 45.6 | 21.1 | +1.2 | 40.1 | 8.67 | 100.0 | keep collecting (3/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 36.7 | 29.9 | +5.7 | 190.0 | 2.97 | 66.7 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 | -1.3 | 0.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 36.7 | 63.3 | +1.2 | 120.0 | -3.4 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-0 | 100.0 | 36.7 | 63.3 | +1.24 | 124.0 | 0.4 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-2-1 | 77.8 | 50.0 | 27.8 | +3.93 | 39.3 | 0.2 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 7-1 | 87.5 | 50.0 | 37.5 | +4.91 | 61.3 | 1.06 | 75.0 | keep collecting (8/30) |
| follow_move+rlm | spread | 5-5 | 50.0 | 50.0 | 0.0 | -0.24 | -2.4 | 0.05 | 30.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-6 | 40.0 | 50.0 | -10.0 | -2.17 | -21.6 | 0.05 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-4 | 69.2 | 50.0 | 19.2 | +3.79 | 29.1 | 0.42 | 38.5 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 17-12 | 58.6 | 50.0 | 8.6 | +3.06 | 10.5 | -0.09 | 41.4 | keep collecting (29/30) |
| pin_value+sharp_gap | spread | 7-4 | 63.6 | 50.0 | 13.6 | +2.09 | 19.0 | 0.18 | 36.4 | keep collecting (11/30) |
| rlm+rlm_quiet | spread | 4-5 | 44.4 | 50.0 | -5.6 | -1.16 | -12.9 | 0.0 | 22.2 | keep collecting (9/30) |
| follow_move+money_level | spread | 11-9-1 | 55.0 | 50.0 | 5.0 | +1.08 | 5.1 | -0.62 | 23.8 | keep collecting (20/30) |
| follow_move+pin_move | spread | 5-6 | 45.5 | 50.0 | -4.5 | -1.49 | -13.5 | -1.0 | 9.1 | keep collecting (11/30) |
| follow_move+sharp_gap | spread | 7-6 | 53.8 | 50.0 | 3.8 | +0.47 | 3.6 | -0.5 | 30.8 | keep collecting (13/30) |
| money_level+pin_move | spread | 6-7 | 46.2 | 50.0 | -3.8 | -1.67 | -12.8 | -0.5 | 23.1 | keep collecting (13/30) |
| pin_move+sharp_gap | spread | 5-4 | 55.6 | 50.0 | 5.6 | +0.47 | 5.2 | -0.72 | 22.2 | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | 0.25 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 50.0 | 30.0 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.54 | 7.8 | -0.29 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.59 | 26.5 | -0.42 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | spread | 3-2 | 60.0 | 50.0 | 10.0 | +0.81 | 16.3 | -0.5 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.73 | 24.4 | -0.33 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 1-0 | 100.0 | 50.0 | 50.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 50.0 | 50.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 4-3 | 57.1 | 51.3 | 5.8 | +0.64 | 9.1 | -0.57 | 42.9 | keep collecting (7/30) |
| pre_move+sharp_gap | total | 5-7 | 41.7 | 46.9 | -5.3 | -2.48 | -20.7 | 0.5 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 15-12 | 55.6 | 51.9 | 3.6 | +1.61 | 6.0 | -0.07 | 48.1 | keep collecting (27/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 46.9 | 19.7 | +0.7 | 23.4 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+sharp_gap | total | 4-5 | 44.4 | 48.3 | -3.9 | -1.55 | -17.3 | 0.11 | 55.6 | keep collecting (9/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 49.4 | 10.6 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 2-3 | 40.0 | 49.4 | -9.4 | -1.22 | -24.4 | -0.2 | 20.0 | keep collecting (5/30) |
| money_level+pin_value | total | 1-5 | 16.7 | 51.0 | -34.4 | -4.17 | -69.5 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+money_moving | total | 3-4 | 42.9 | 53.1 | -10.2 | -1.31 | -18.7 | -1.43 | 28.6 | keep collecting (7/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-2 | 33.3 | 51.0 | -17.7 | -1.13 | -37.7 | -2.33 | 0.0 | keep collecting (3/30) |
| money_moving+sharp_gap | total | 4-3 | 57.1 | 52.2 | 5.0 | +0.56 | 8.0 | -0.86 | 28.6 | keep collecting (7/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 27-32-1 | 45.8 | 44.7 | 1.1 | +0.58 | 1.0 |  |  | no edge shown yet |
| pin_move | both | 60-58 | 50.8 | 49.0 | 1.8 | -0.9 | -0.8 |  |  | no edge shown yet |
| money_delta | both | 21-29 | 42.0 | 46.8 | -4.8 | -5.28 | -10.6 |  |  | no edge shown yet |
| pin_rlm | both | 8-19 | 29.6 | 43.4 | -13.8 | -10.58 | -39.2 |  |  | keep collecting (27/30) |
| pre_move | both | 1-3 | 25.0 | 40.1 | -15.1 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 99-90-1 | 52.4 | 49.7 | 2.7 | -0.01 | -0.0 |  |  | no edge shown yet |
| rlm | both | 28-36-1 | 43.8 | 45.0 | -1.2 | -2.55 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | both | 7-15 | 31.8 | 43.7 | -11.9 | -7.58 | -34.4 |  |  | keep collecting (22/30) |
| money_level | both | 82-63-1 | 56.6 | 54.1 | 2.4 | -3.18 | -2.2 |  |  | no edge shown yet |
| sharp_gap | both | 60-73-1 | 45.1 | 48.5 | -3.4 | -14.39 | -10.7 |  |  | DROP: below break-even |
| money_moving | both | 60-75-1 | 44.4 | 51.0 | -6.5 | -19.91 | -14.6 |  |  | DROP: below break-even |
| pin_value | both | 60-71 | 45.8 | 48.7 | -2.9 | -11.02 | -8.4 |  |  | DROP: below break-even |
| book_lag | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 23-38-1 | 37.7 | 39.3 | -1.6 | +0.81 | 1.3 |  |  | DROP: below break-even |
| follow_move+money_level | both | 33-20 | 62.3 | 54.8 | 7.5 | +2.62 | 4.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 24-31-1 | 43.6 | 50.7 | -7.1 | -10.71 | -19.1 |  |  | no edge shown yet |
| money_level+money_moving | both | 36-36 | 50.0 | 54.7 | -4.7 | -8.39 | -11.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 10-17 | 37.0 | 46.0 | -8.9 | -8.08 | -29.9 |  |  | keep collecting (27/30) |
| money_moving+pin_move | both | 26-31 | 45.6 | 49.8 | -4.2 | -7.8 | -13.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 35-49 | 41.7 | 49.6 | -7.9 | -14.73 | -17.5 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 30-35 | 46.2 | 48.1 | -2.0 | -7.69 | -11.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 10-15 | 40.0 | 37.8 | 2.2 | +1.72 | 6.9 |  |  | keep collecting (25/30) |
| consensus_gap+rlm | both | 8-14 | 36.4 | 36.7 | -0.4 | +0.92 | 4.2 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | both | 8-13 | 38.1 | 36.7 | 1.4 | +1.92 | 9.1 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | both | 2-8 | 20.0 | 36.7 | -16.7 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 9-25-1 | 26.5 | 38.3 | -11.8 | -10.11 | -28.9 |  |  | DROP: below break-even |
| follow_move+rlm | both | 28-36-1 | 43.8 | 45.0 | -1.2 | -2.55 | -3.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 27-32-1 | 45.8 | 44.7 | 1.1 | +0.58 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 7-15 | 31.8 | 43.7 | -11.9 | -7.58 | -34.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 30-33 | 47.6 | 48.7 | -1.0 | -6.51 | -10.3 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 27-32-1 | 45.8 | 44.7 | 1.1 | +0.58 | 1.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 7-15 | 31.8 | 43.7 | -11.9 | -7.58 | -34.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 13-22 | 37.1 | 45.9 | -8.8 | -9.0 | -25.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 6-12 | 33.3 | 42.7 | -9.4 | -5.45 | -30.3 |  |  | keep collecting (18/30) |
| rlm_quiet+sharp_gap | both | 12-18 | 40.0 | 45.4 | -5.4 | -5.87 | -19.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 7-15 | 31.8 | 43.7 | -11.9 | -7.58 | -34.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 52-46 | 53.1 | 49.2 | 3.9 | +3.89 | 4.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 7-14 | 33.3 | 44.1 | -10.7 | -6.58 | -31.3 |  |  | keep collecting (21/30) |
| money_moving+pin_rlm | both | 7-13 | 35.0 | 45.3 | -10.3 | -5.74 | -28.7 |  |  | keep collecting (20/30) |
| money_moving+rlm | both | 11-18-1 | 37.9 | 47.2 | -9.3 | -7.1 | -23.7 |  |  | keep collecting (29/30) |
| money_moving+rlm_quiet | both | 10-14-1 | 41.7 | 46.9 | -5.2 | -3.97 | -15.9 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | both | 6-10 | 37.5 | 45.7 | -8.2 | -3.74 | -23.3 |  |  | keep collecting (16/30) |
| pin_move+pin_rlm | both | 8-18 | 30.8 | 43.7 | -12.9 | -9.58 | -36.8 |  |  | keep collecting (26/30) |
| pin_move+rlm | both | 25-30 | 45.5 | 45.3 | 0.2 | -0.25 | -0.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 24-26 | 48.0 | 44.9 | 3.1 | +2.88 | 5.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 7-14 | 33.3 | 44.1 | -10.7 | -6.58 | -31.3 |  |  | keep collecting (21/30) |
| pin_rlm+rlm | both | 7-14 | 33.3 | 44.1 | -10.7 | -6.58 | -31.3 |  |  | keep collecting (21/30) |
| pin_rlm+rlm_quiet | both | 6-11 | 35.3 | 43.0 | -7.7 | -4.45 | -26.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 7-14 | 33.3 | 44.1 | -10.7 | -6.58 | -31.3 |  |  | keep collecting (21/30) |
| pin_rlm+sharp_gap | both | 8-19 | 29.6 | 43.4 | -13.8 | -10.58 | -39.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 28-17 | 62.2 | 53.6 | 8.6 | +3.94 | 8.8 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 31-31-1 | 50.0 | 52.7 | -2.7 | -4.09 | -6.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 8-19 | 29.6 | 38.7 | -9.1 | -4.95 | -18.3 |  |  | keep collecting (27/30) |
| pin_move+pin_value | both | 17-20 | 45.9 | 46.1 | -0.1 | -1.95 | -5.3 |  |  | no edge shown yet |
| follow_move+money_delta | both | 8-12 | 40.0 | 48.1 | -8.1 | -3.88 | -19.4 |  |  | keep collecting (20/30) |
| money_delta+pin_move | both | 10-14 | 41.7 | 47.2 | -5.5 | -4.02 | -16.7 |  |  | keep collecting (24/30) |
| money_delta+rlm | both | 8-12 | 40.0 | 48.1 | -8.1 | -3.88 | -19.4 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | both | 7-9 | 43.8 | 47.8 | -4.1 | -1.75 | -10.9 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | both | 16-19 | 45.7 | 45.9 | -0.2 | +0.17 | 0.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 4-6 | 40.0 | 36.7 | 3.3 | +1.93 | 19.3 |  |  | keep collecting (10/30) |
| consensus_gap+money_moving | both | 5-18 | 21.7 | 39.6 | -17.9 | -6.27 | -27.3 |  |  | keep collecting (23/30) |
| consensus_gap+pin_rlm | both | 2-11 | 15.4 | 36.7 | -21.4 | -8.12 | -62.5 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | both | 8-16 | 33.3 | 40.6 | -7.3 | -1.21 | -5.1 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 36.7 | -36.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 18-23 | 43.9 | 46.8 | -2.9 | -1.97 | -4.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 6-8 | 42.9 | 44.6 | -1.7 | -1.61 | -11.5 |  |  | keep collecting (14/30) |
| money_delta+pin_value | both | 2-5 | 28.6 | 44.9 | -16.3 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 10-18 | 35.7 | 47.6 | -11.9 | -6.25 | -22.3 |  |  | keep collecting (28/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-7 | 12.5 | 40.9 | -28.4 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 40.1 | -15.1 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 18-18 | 50.0 | 50.6 | -0.6 | -1.96 | -5.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 8-9-1 | 47.1 | 45.3 | 1.7 | +0.37 | 2.1 |  |  | keep collecting (17/30) |
| follow_move+pin_value | both | 12-12 | 50.0 | 45.4 | 4.6 | +1.55 | 6.5 |  |  | keep collecting (24/30) |
| pin_value+rlm | both | 5-8 | 38.5 | 41.4 | -3.0 | -0.52 | -4.0 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | both | 5-8 | 38.5 | 41.4 | -3.0 | -0.52 | -4.0 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | both | 5-5 | 50.0 | 46.4 | 3.6 | +0.39 | 3.9 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | both | 4-1 | 80.0 | 41.4 | 38.6 | +4.58 | 91.6 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 41.8 | 8.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 41.8 | 8.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 41.8 | 8.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+consensus_gap | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 8-14 | 36.4 | 37.9 | -1.6 | +0.92 | 4.2 |  |  | keep collecting (22/30) |
| rlm_quiet | spread | 7-12-1 | 36.8 | 50.0 | -13.2 | -5.33 | -26.7 |  |  | keep collecting (19/30) |
| rlm_quiet | total | 12-6 | 66.7 | 47.3 | 19.4 | +5.0 | 27.8 |  |  | keep collecting (18/30) |
| pin_move | moneyline | 15-24 | 38.5 | 47.6 | -9.2 | -7.96 | -20.4 |  |  | DROP: below break-even |
| pin_move | spread | 14-24 | 36.8 | 50.0 | -13.2 | -10.98 | -28.9 |  |  | DROP: below break-even |
| pin_move | total | 31-9 | 77.5 | 49.5 | 28.0 | +19.04 | 47.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 48.0 | -48.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 4-8 | 33.3 | 41.2 | -7.8 | -0.07 | -0.6 |  |  | keep collecting (12/30) |
| money_delta | spread | 8-8 | 50.0 | 50.0 | 0.0 | -0.47 | -2.9 |  |  | keep collecting (16/30) |
| money_delta | total | 9-13 | 40.9 | 47.5 | -6.6 | -4.75 | -21.6 |  |  | keep collecting (22/30) |
| pin_rlm | moneyline | 2-12 | 14.3 | 38.6 | -24.3 | -9.12 | -65.1 |  |  | keep collecting (14/30) |
| pin_rlm | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| pin_rlm | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| pre_move | moneyline | 0-3 | 0.0 | 36.7 | -36.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 21-25 | 45.7 | 50.0 | -4.3 | -5.57 | -12.1 |  |  | no edge shown yet |
| follow_move | spread | 19-23-1 | 45.2 | 50.0 | -4.8 | -5.37 | -12.5 |  |  | no edge shown yet |
| follow_move | total | 25-11 | 69.4 | 49.3 | 20.1 | +11.75 | 32.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 18-12 | 60.0 | 49.6 | 10.4 | +4.08 | 13.6 |  |  | no edge shown yet |
| follow_move | tt_home | 16-19 | 45.7 | 49.6 | -3.9 | -4.9 | -14.0 |  |  | no edge shown yet |
| rlm | moneyline | 8-16 | 33.3 | 38.9 | -5.6 | -1.08 | -4.5 |  |  | keep collecting (24/30) |
| rlm | spread | 7-13-1 | 35.0 | 50.0 | -15.0 | -6.33 | -30.2 |  |  | keep collecting (20/30) |
| rlm | total | 13-7 | 65.0 | 47.2 | 17.8 | +4.87 | 24.3 |  |  | keep collecting (20/30) |
| rlm_ratio | moneyline | 2-9 | 18.2 | 39.1 | -21.0 | -6.12 | -55.6 |  |  | keep collecting (11/30) |
| rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| rlm_ratio | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| money_level | moneyline | 33-16 | 67.3 | 60.0 | 7.3 | -0.44 | -0.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 22-25-1 | 46.8 | 50.0 | -3.2 | -5.23 | -10.9 |  |  | no edge shown yet |
| money_level | total | 27-22 | 55.1 | 52.2 | 2.9 | +2.49 | 5.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 14-31 | 31.1 | 45.6 | -14.5 | -14.94 | -33.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 22-21-1 | 51.2 | 50.0 | 1.2 | -0.51 | -1.2 |  |  | no edge shown yet |
| sharp_gap | total | 24-21 | 53.3 | 49.9 | 3.4 | +1.06 | 2.3 |  |  | no edge shown yet |
| money_moving | moneyline | 19-26 | 42.2 | 52.7 | -10.4 | -8.49 | -18.9 |  |  | no edge shown yet |
| money_moving | spread | 17-26-1 | 39.5 | 50.0 | -10.5 | -10.18 | -23.1 |  |  | DROP: below break-even |
| money_moving | total | 24-23 | 51.1 | 50.2 | 0.9 | -1.24 | -2.6 |  |  | no edge shown yet |
| pin_value | moneyline | 5-13 | 27.8 | 38.2 | -10.4 | -0.81 | -4.5 |  |  | keep collecting (18/30) |
| pin_value | spread | 10-13 | 43.5 | 50.0 | -6.5 | -4.2 | -18.3 |  |  | keep collecting (23/30) |
| pin_value | total | 15-11 | 57.7 | 50.2 | 7.5 | +2.2 | 8.4 |  |  | keep collecting (26/30) |
| pin_value | tt_away | 12-19 | 38.7 | 50.3 | -11.6 | -8.44 | -27.2 |  |  | DROP: below break-even |
| pin_value | tt_home | 18-15 | 54.5 | 50.7 | 3.9 | +0.23 | 0.7 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 18-31 | 36.7 | 36.7 | -0.0 | +3.43 | 7.0 |  |  | DROP: below break-even |
| consensus_gap | spread | 5-7-1 | 41.7 | 50.0 | -8.3 | -2.62 | -20.1 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | moneyline | 8-15 | 34.8 | 36.7 | -2.0 | -0.08 | -0.3 |  |  | keep collecting (23/30) |
| consensus_gap+rlm | moneyline | 8-14 | 36.4 | 36.7 | -0.4 | +0.92 | 4.2 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | moneyline | 8-13 | 38.1 | 36.7 | 1.4 | +1.92 | 9.1 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | moneyline | 2-8 | 20.0 | 36.7 | -16.7 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | moneyline | 8-22 | 26.7 | 36.7 | -10.1 | -8.0 | -26.7 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 8-16 | 33.3 | 38.9 | -5.6 | -1.08 | -4.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 8-14 | 36.4 | 37.9 | -1.6 | +0.92 | 4.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 2-9 | 18.2 | 39.1 | -21.0 | -6.12 | -55.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 5-12 | 29.4 | 46.1 | -16.7 | -8.34 | -49.1 |  |  | keep collecting (17/30) |
| money_level+money_moving | moneyline | 16-13 | 55.2 | 59.6 | -4.4 | -3.46 | -11.9 |  |  | keep collecting (29/30) |
| rlm+rlm_quiet | moneyline | 8-14 | 36.4 | 37.9 | -1.6 | +0.92 | 4.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 2-9 | 18.2 | 39.1 | -21.0 | -6.12 | -55.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 2-10 | 16.7 | 41.2 | -24.5 | -7.12 | -59.3 |  |  | keep collecting (12/30) |
| rlm_quiet+rlm_ratio | moneyline | 2-7 | 22.2 | 36.7 | -14.5 | -4.12 | -45.8 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | moneyline | 2-8 | 20.0 | 39.4 | -19.4 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| rlm_ratio+sharp_gap | moneyline | 2-9 | 18.2 | 39.1 | -21.0 | -6.12 | -55.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-16 | 30.4 | 36.7 | -6.3 | -2.84 | -12.3 |  |  | keep collecting (23/30) |
| follow_move+pin_move | moneyline | 15-19 | 44.1 | 48.4 | -4.3 | -2.96 | -8.7 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 8-9 | 47.1 | 57.0 | -10.0 | -3.19 | -18.7 |  |  | keep collecting (17/30) |
| money_moving+sharp_gap | moneyline | 8-21 | 27.6 | 48.6 | -21.0 | -11.52 | -39.7 |  |  | keep collecting (29/30) |
| pin_move+rlm | moneyline | 7-13 | 35.0 | 39.4 | -4.4 | +0.16 | 0.8 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | moneyline | 7-11 | 38.9 | 38.2 | 0.7 | +2.16 | 12.0 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 4-6 | 40.0 | 36.7 | 3.3 | +1.93 | 19.3 |  |  | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 5-13 | 27.8 | 36.7 | -9.0 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 2-11 | 15.4 | 36.7 | -21.4 | -8.12 | -62.5 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | moneyline | 5-12 | 29.4 | 36.7 | -7.3 | +0.19 | 1.1 |  |  | keep collecting (17/30) |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 36.7 | -36.7 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 4-7 | 36.4 | 41.6 | -5.2 | +0.93 | 8.5 |  |  | keep collecting (11/30) |
| money_delta+pin_move | moneyline | 1-6 | 14.3 | 44.3 | -30.0 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| money_delta+pin_rlm | moneyline | 1-6 | 14.3 | 40.5 | -26.2 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 4-8 | 33.3 | 41.2 | -7.8 | -0.07 | -0.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 4-12 | 25.0 | 50.0 | -25.0 | -8.91 | -55.7 |  |  | keep collecting (16/30) |
| money_moving+pin_rlm | moneyline | 1-7 | 12.5 | 40.1 | -27.6 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| money_moving+pin_value | moneyline | 1-7 | 12.5 | 40.1 | -27.6 | -3.2 | -40.0 |  |  | keep collecting (8/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 2-11 | 15.4 | 38.8 | -23.4 | -8.12 | -62.5 |  |  | keep collecting (13/30) |
| pin_move+pin_value | moneyline | 2-9 | 18.2 | 36.7 | -18.6 | -4.18 | -38.0 |  |  | keep collecting (11/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 4-14 | 22.2 | 44.1 | -21.9 | -10.52 | -58.4 |  |  | keep collecting (18/30) |
| pin_rlm+pin_value | moneyline | 0-5 | 0.0 | 36.7 | -36.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 36.7 | -36.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 2-12 | 14.3 | 38.6 | -24.3 | -9.12 | -65.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-8 | 0.0 | 36.7 | -36.7 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 36.7 | -36.7 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 13-8 | 61.9 | 60.7 | 1.2 | -3.5 | -16.6 |  |  | keep collecting (21/30) |
| follow_move+money_moving | moneyline | 6-12 | 33.3 | 52.9 | -19.6 | -8.19 | -45.5 |  |  | keep collecting (18/30) |
| money_level+pin_move | moneyline | 8-6 | 57.1 | 59.5 | -2.3 | -3.12 | -22.3 |  |  | keep collecting (14/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 36.7 | 29.9 | +3.9 | 65.0 |  |  | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 2-6 | 25.0 | 36.7 | -11.7 | -1.18 | -14.8 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-2 | 33.3 | 45.6 | -12.2 | -0.88 | -29.3 |  |  | keep collecting (3/30) |
| pin_value+rlm | moneyline | 2-5 | 28.6 | 36.7 | -8.2 | -0.18 | -2.6 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 2-5 | 28.6 | 36.7 | -8.2 | -0.18 | -2.6 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 2-8 | 20.0 | 39.4 | -19.4 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| pin_move+rlm_ratio | moneyline | 2-8 | 20.0 | 39.4 | -19.4 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| pin_rlm+rlm | moneyline | 2-8 | 20.0 | 39.4 | -19.4 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | moneyline | 2-6 | 25.0 | 36.7 | -11.7 | -3.12 | -39.0 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | moneyline | 2-8 | 20.0 | 39.4 | -19.4 | -5.12 | -51.2 |  |  | keep collecting (10/30) |
| money_moving+rlm | moneyline | 1-7 | 12.5 | 43.4 | -30.9 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | moneyline | 1-5 | 16.7 | 41.2 | -24.5 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_moving+rlm_ratio | moneyline | 1-5 | 16.7 | 41.2 | -24.5 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | moneyline | 0-3 | 0.0 | 36.7 | -36.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 1-4 | 20.0 | 47.3 | -27.3 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_delta+rlm | moneyline | 1-4 | 20.0 | 47.3 | -27.3 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 1-3 | 25.0 | 43.4 | -18.4 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 36.7 | 29.9 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-2 | 33.3 | 45.6 | -12.2 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 36.7 | -36.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 7-8 | 46.7 | 50.0 | -3.3 | -1.64 | -10.9 |  |  | keep collecting (15/30) |
| follow_move+money_moving | spread | 8-14-1 | 36.4 | 50.0 | -13.6 | -6.57 | -28.6 |  |  | keep collecting (22/30) |
| money_level+money_moving | spread | 7-13 | 35.0 | 50.0 | -15.0 | -6.66 | -33.3 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.45 | -5.6 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 13-18 | 41.9 | 50.0 | -8.1 | -5.98 | -19.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| follow_move+rlm | spread | 7-13-1 | 35.0 | 50.0 | -15.0 | -6.33 | -30.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-12-1 | 36.8 | 50.0 | -13.2 | -5.33 | -26.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 11-13 | 45.8 | 50.0 | -4.2 | -2.87 | -12.0 |  |  | keep collecting (24/30) |
| money_moving+pin_move | spread | 7-15 | 31.8 | 50.0 | -18.2 | -8.4 | -38.2 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 3-9-1 | 25.0 | 50.0 | -25.0 | -6.14 | -47.3 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | spread | 3-8-1 | 27.3 | 50.0 | -22.7 | -5.14 | -42.9 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 12-16 | 42.9 | 50.0 | -7.1 | -4.9 | -17.5 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 5-12 | 29.4 | 50.0 | -20.6 | -7.28 | -42.8 |  |  | keep collecting (17/30) |
| pin_move+rlm_quiet | spread | 5-11 | 31.2 | 50.0 | -18.8 | -6.28 | -39.3 |  |  | keep collecting (16/30) |
| pin_move+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 10-14 | 41.7 | 50.0 | -8.3 | -4.69 | -19.5 |  |  | keep collecting (24/30) |
| pin_rlm+rlm | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 7-12-1 | 36.8 | 50.0 | -13.2 | -5.33 | -26.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.24 | -29.4 |  |  | keep collecting (11/30) |
| rlm_quiet+rlm_ratio | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 4-6 | 40.0 | 50.0 | -10.0 | -2.24 | -22.4 |  |  | keep collecting (10/30) |
| rlm_ratio+sharp_gap | spread | 1-4 | 20.0 | 50.0 | -30.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 9-12-1 | 42.9 | 50.0 | -7.1 | -3.76 | -17.1 |  |  | keep collecting (21/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.27 | -53.4 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 9-11 | 45.0 | 50.0 | -5.0 | -3.15 | -15.8 |  |  | keep collecting (20/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 5-8 | 38.5 | 50.0 | -11.5 | -3.47 | -26.7 |  |  | keep collecting (13/30) |
| consensus_gap+money_level | spread | 4-7-1 | 36.4 | 50.0 | -13.6 | -3.53 | -29.4 |  |  | keep collecting (11/30) |
| consensus_gap+money_moving | spread | 0-5 | 0.0 | 50.0 | -50.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.4 | -20.1 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.0 | -25.0 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 6-7 | 46.2 | 50.0 | -3.8 | -1.24 | -9.6 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | spread | 5-4 | 55.6 | 50.0 | 5.6 | +0.76 | 8.4 |  |  | keep collecting (9/30) |
| follow_move+money_delta | spread | 1-6 | 14.3 | 50.0 | -35.7 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.05 | -50.6 |  |  | keep collecting (8/30) |
| money_delta+rlm | spread | 1-6 | 14.3 | 50.0 | -35.7 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | spread | 1-5 | 16.7 | 50.0 | -33.3 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+pin_rlm | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.05 | -1.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.05 | -34.9 |  |  | keep collecting (3/30) |
| follow_move+pin_value | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.73 | 24.2 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.8 | 90.1 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+consensus_gap | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_level | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+money_level | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 15-4 | 78.9 | 49.5 | 29.4 | +9.51 | 50.1 |  |  | keep collecting (19/30) |
| money_moving+sharp_gap | total | 15-12 | 55.6 | 50.1 | 5.4 | +1.69 | 6.2 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | total | 16-7 | 69.6 | 49.3 | 20.2 | +7.52 | 32.7 |  |  | keep collecting (23/30) |
| follow_move+money_level | total | 13-4 | 76.5 | 51.6 | 24.8 | +7.75 | 45.6 |  |  | keep collecting (17/30) |
| follow_move+pin_move | total | 24-8 | 75.0 | 49.2 | 25.8 | +13.84 | 43.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 14-8 | 63.6 | 49.2 | 14.5 | +4.7 | 21.4 |  |  | keep collecting (22/30) |
| money_level+pin_move | total | 15-3 | 83.3 | 51.7 | 31.6 | +10.53 | 58.5 |  |  | keep collecting (18/30) |
| money_level+sharp_gap | total | 14-10 | 58.3 | 52.0 | 6.3 | +2.86 | 11.9 |  |  | keep collecting (24/30) |
| follow_move+money_delta | total | 6-2 | 75.0 | 46.9 | 28.1 | +3.45 | 43.1 |  |  | keep collecting (8/30) |
| follow_move+rlm | total | 13-7 | 65.0 | 47.2 | 17.8 | +4.87 | 24.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 12-6 | 66.7 | 47.3 | 19.4 | +5.0 | 27.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 7-2 | 77.8 | 46.9 | 30.8 | +4.31 | 47.9 |  |  | keep collecting (9/30) |
| money_delta+rlm | total | 6-2 | 75.0 | 46.9 | 28.1 | +3.45 | 43.1 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 46.9 | 24.5 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 7-7 | 50.0 | 47.4 | 2.6 | -0.52 | -3.7 |  |  | keep collecting (14/30) |
| money_level+money_moving | total | 13-10 | 56.5 | 52.5 | 4.0 | +1.73 | 7.5 |  |  | keep collecting (23/30) |
| pin_move+rlm | total | 13-5 | 72.2 | 47.3 | 24.9 | +6.87 | 38.2 |  |  | keep collecting (18/30) |
| pin_move+rlm_quiet | total | 12-4 | 75.0 | 47.3 | 27.7 | +7.0 | 43.7 |  |  | keep collecting (16/30) |
| rlm+rlm_quiet | total | 12-6 | 66.7 | 47.3 | 19.4 | +5.0 | 27.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 7-5 | 58.3 | 46.9 | 11.4 | +1.35 | 11.3 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 6-4 | 60.0 | 46.9 | 13.1 | +1.48 | 14.8 |  |  | keep collecting (10/30) |
| money_level+pin_value | total | 8-5 | 61.5 | 52.6 | 8.9 | +2.07 | 16.0 |  |  | keep collecting (13/30) |
| money_moving+pin_value | total | 7-5 | 58.3 | 51.0 | 7.3 | +1.24 | 10.3 |  |  | keep collecting (12/30) |
| pin_move+pin_value | total | 13-5 | 72.2 | 50.0 | 22.2 | +6.5 | 36.1 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | total | 6-5 | 54.5 | 49.7 | 4.8 | +0.37 | 3.4 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 10-5 | 66.7 | 49.0 | 17.7 | +4.05 | 27.0 |  |  | keep collecting (15/30) |
| money_delta+money_moving | total | 8-9 | 47.1 | 47.7 | -0.6 | -1.66 | -9.7 |  |  | keep collecting (17/30) |
| money_moving+rlm | total | 7-2 | 77.8 | 46.9 | 30.8 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 6-1 | 85.7 | 46.9 | 38.8 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+pin_value | total | 7-5 | 58.3 | 49.5 | 8.8 | +1.21 | 10.0 |  |  | keep collecting (12/30) |
| pin_value+rlm | total | 3-3 | 50.0 | 46.9 | 3.1 | -0.34 | -5.7 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | total | 3-3 | 50.0 | 46.9 | 3.1 | -0.34 | -5.7 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 2-3 | 40.0 | 48.2 | -8.2 | -1.23 | -24.6 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 46.9 | 33.1 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 46.9 | 33.1 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| pin_move+pin_rlm | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-1 | 50.0 | 46.9 | 3.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 46.9 | 28.1 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-1 | 50.0 | 46.9 | 3.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm+rlm_ratio | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-1 | 75.0 | 46.9 | 28.1 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 4-2 | 66.7 | 46.9 | 19.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 3-0 | 100.0 | 46.9 | 53.1 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_delta+rlm_ratio | total | 3-0 | 100.0 | 46.9 | 53.1 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 46.9 | 53.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 48.0 | -48.0 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 52.0 | 48.0 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

# FIT (in-sample — this is the hypothesis)

Games before 2026-11-21. The signals and thresholds were chosen by looking at these, so a strong record here is expected and proves nothing. n=43 games.

## EARLY  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-6 | 25.0 | 48.3 | -23.3 | -4.33 | -54.2 | 0.06 | 25.0 | keep collecting (8/30) |
| pin_move | both | 14-15 | 48.3 | 61.5 | -13.2 | -5.57 | -19.2 | 1.04 | 55.2 | keep collecting (29/30) |
| pin_rlm | both | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | keep collecting (5/30) |
| pre_move | both | 8-16 | 33.3 | 31.7 | 1.6 | -6.6 | -27.5 | -0.28 | 45.8 | keep collecting (24/30) |
| follow_move | both | 13-13 | 50.0 | 55.4 | -5.4 | -1.55 | -6.0 | -0.06 | 23.1 | keep collecting (26/30) |
| rlm | both | 1-6 | 14.3 | 45.8 | -31.6 | -5.17 | -73.8 | 0.07 | 28.6 | keep collecting (7/30) |
| rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level | both | 70-33 | 68.0 | 60.6 | 7.4 | +17.51 | 17.0 | -0.33 | 26.2 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| sharp_gap | both | 60-41 | 59.4 | 49.9 | 9.5 | +10.98 | 10.9 | 0.04 | 34.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 15-9 | 62.5 | 52.3 | 10.2 | +3.38 | 14.1 | -0.03 | 33.3 | keep collecting (24/30) |
| pin_value | both | 34-25 | 57.6 | 48.4 | 9.3 | +4.52 | 7.7 | 0.18 | 30.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 41.4 | -1.4 | -1.05 | -21.0 | 0.76 | 80.0 | keep collecting (5/30) |
| consensus_gap | both | 17-31 | 35.4 | 30.9 | 4.5 | -12.59 | -26.2 | 0.12 | 52.1 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm | both | 1-6 | 14.3 | 45.8 | -31.6 | -5.17 | -73.8 | 0.07 | 28.6 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 2-6 | 25.0 | 48.3 | -23.3 | -4.33 | -54.2 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 11-6 | 64.7 | 56.2 | 8.5 | +4.05 | 23.8 | 0.24 | 23.5 | keep collecting (17/30) |
| rlm+rlm_quiet | both | 1-6 | 14.3 | 45.8 | -31.6 | -5.17 | -73.8 | 0.07 | 28.6 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 11-3 | 78.6 | 56.1 | 22.4 | +6.82 | 48.7 | -0.04 | 21.4 | keep collecting (14/30) |
| money_level+sharp_gap | both | 46-20 | 69.7 | 58.1 | 11.6 | +16.39 | 24.8 | -0.22 | 25.8 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 14-5 | 73.7 | 48.0 | 25.7 | +7.43 | 39.1 | 0.56 | 36.8 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 4-7 | 36.4 | 36.8 | -0.4 | -3.66 | -33.3 | 1.02 | 63.6 | keep collecting (11/30) |
| money_level+pre_move | both | 2-4 | 33.3 | 39.5 | -6.2 | -2.22 | -37.0 | -1.6 | 16.7 | keep collecting (6/30) |
| pre_move+sharp_gap | both | 8-16 | 33.3 | 31.7 | 1.6 | -6.6 | -27.5 | -0.28 | 45.8 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 5-1 | 83.3 | 60.1 | 23.3 | +3.38 | 56.2 | 0.17 | 16.7 | keep collecting (6/30) |
| consensus_gap+follow_move | both | 1-1 | 50.0 | 43.0 | 7.0 | -0.18 | -9.0 | 0.25 | 50.0 | keep collecting (2/30) |
| consensus_gap+money_level | both | 7-1 | 87.5 | 53.8 | 33.7 | +4.33 | 54.1 | -1.05 | 50.0 | keep collecting (8/30) |
| consensus_gap+sharp_gap | both | 12-15 | 44.4 | 32.3 | 12.1 | -2.07 | -7.7 | 0.34 | 63.0 | keep collecting (27/30) |
| follow_move+money_level | both | 10-6 | 62.5 | 61.5 | 1.0 | +2.95 | 18.4 | -0.13 | 25.0 | keep collecting (16/30) |
| consensus_gap+pre_move | both | 4-10 | 28.6 | 20.9 | 7.6 | -4.24 | -30.3 | -0.3 | 64.3 | keep collecting (14/30) |
| follow_move+money_moving | both | 3-2 | 60.0 | 61.9 | -1.9 | +0.38 | 7.5 | -0.62 | 0.0 | keep collecting (5/30) |
| money_level+money_moving | both | 10-3 | 76.9 | 60.6 | 16.3 | +4.57 | 35.1 | -0.47 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 47.5 | 23.9 | +2.56 | 36.6 | 1.0 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | both | 7-3 | 70.0 | 49.8 | 20.2 | +3.15 | 31.5 | 0.03 | 30.0 | keep collecting (10/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 3-3 | 50.0 | 58.1 | -8.1 | -0.35 | -5.8 | 0.83 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_move | both | 1-2 | 33.3 | 35.7 | -2.3 | -1.13 | -37.7 | -0.13 | 66.7 | keep collecting (3/30) |
| pin_move+sharp_gap | both | 9-3 | 75.0 | 58.9 | 16.1 | +4.21 | 35.0 | 0.83 | 58.3 | keep collecting (12/30) |
| book_lag+consensus_gap | both | 2-2 | 50.0 | 35.5 | 14.5 | -0.05 | -1.2 | 1.45 | 100.0 | keep collecting (4/30) |
| money_level+pin_move | both | 13-3 | 81.2 | 69.6 | 11.6 | +5.56 | 34.8 | 1.4 | 56.2 | keep collecting (16/30) |
| money_moving+pin_move | both | 1-0 | 100.0 | 34.9 | 65.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | both | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 1-1 | 50.0 | 65.1 | -15.1 | -0.13 | -6.5 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 43.0 | 7.0 | +0.08 | 4.0 | -0.05 | 50.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 2-1 | 66.7 | 50.4 | 16.3 | +0.95 | 31.7 | 0.3 | 66.7 | keep collecting (3/30) |
| money_moving+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 65.1 | 34.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 1-3 | 25.0 | 27.3 | -2.3 | -2.09 | -52.3 | 2.27 | 75.0 | keep collecting (4/30) |
| consensus_gap+money_moving | both | 2-1 | 66.7 | 25.6 | 41.1 | +0.95 | 31.7 | 2.63 | 100.0 | keep collecting (3/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 29.5 | 37.2 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.8 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 2-3 | 40.0 | 65.1 | -25.1 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| money_moving+rlm | both | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 65.1 | -65.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 65.1 | -65.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+pre_move | both | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_move | both | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | both | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 2-5 | 28.6 | 52.2 | -23.6 | -3.33 | -47.6 | 0.0 | 14.3 | keep collecting (7/30) |
| pin_move | moneyline | 7-6 | 53.8 | 70.1 | -16.3 | -2.94 | -22.6 | 1.72 | 61.5 | keep collecting (13/30) |
| pin_move | spread | 4-3 | 57.1 | 60.8 | -3.7 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| pin_move | total | 3-6 | 33.3 | 49.6 | -16.3 | -3.31 | -36.8 | 1.0 | 66.7 | keep collecting (9/30) |
| pin_rlm | moneyline | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | keep collecting (5/30) |
| pre_move | moneyline | 4-10 | 28.6 | 20.9 | 7.6 | -4.24 | -30.3 | -0.3 | 64.3 | keep collecting (14/30) |
| pre_move | spread | 1-2 | 33.3 | 45.0 | -11.6 | -1.09 | -36.4 | -0.5 | 33.3 | keep collecting (3/30) |
| pre_move | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.27 | -18.1 | -0.14 | 14.3 | keep collecting (7/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 12-11 | 52.2 | 55.9 | -3.7 | -0.11 | -0.5 | 0.17 | 21.7 | keep collecting (23/30) |
| follow_move | total | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 1-5 | 16.7 | 50.0 | -33.3 | -4.17 | -69.5 | 0.0 | 16.7 | keep collecting (6/30) |
| rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| money_level | moneyline | 27-7 | 79.4 | 75.6 | 3.8 | +4.19 | 12.3 | -0.68 | 35.3 | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 24-10 | 70.6 | 54.4 | 16.1 | +12.14 | 35.7 | -0.1 | 17.6 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level | total | 19-16 | 54.3 | 51.9 | 2.4 | +1.17 | 3.4 | -0.23 | 25.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 17-16 | 51.5 | 43.8 | 7.7 | -3.06 | -9.3 | 0.27 | 51.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 22-13 | 62.9 | 54.8 | 8.1 | +7.05 | 20.1 | 0.07 | 25.7 | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | total | 21-12 | 63.6 | 51.0 | 12.7 | +6.99 | 21.2 | -0.21 | 27.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 5-2 | 71.4 | 54.2 | 17.3 | +1.1 | 15.6 | 0.33 | 57.1 | keep collecting (7/30) |
| money_moving | spread | 5-5 | 50.0 | 53.0 | -3.0 | -0.41 | -4.1 | 0.0 | 30.0 | keep collecting (10/30) |
| money_moving | total | 5-2 | 71.4 | 49.5 | 21.9 | +2.7 | 38.6 | -0.43 | 14.3 | keep collecting (7/30) |
| pin_value | moneyline | 0-6 | 0.0 | 20.9 | -20.9 | -6.0 | -100.0 | 1.68 | 83.3 | keep collecting (6/30) |
| pin_value | spread | 13-4 | 76.5 | 54.4 | 22.0 | +7.42 | 43.6 | 0.09 | 29.4 | keep collecting (17/30) |
| pin_value | total | 6-6 | 50.0 | 50.0 | 0.0 | -0.61 | -5.1 | 0.0 | 16.7 | keep collecting (12/30) |
| pin_value | tt_away | 8-4 | 66.7 | 50.0 | 16.7 | +2.88 | 24.0 | 0.0 | 25.0 | keep collecting (12/30) |
| pin_value | tt_home | 7-5 | 58.3 | 50.2 | 8.1 | +0.83 | 6.9 | -0.08 | 25.0 | keep collecting (12/30) |
| book_lag | moneyline | 1-1 | 50.0 | 20.9 | 29.1 | +0.08 | 4.0 | 2.15 | 100.0 | keep collecting (2/30) |
| book_lag | spread | 1-2 | 33.3 | 55.0 | -21.7 | -1.13 | -37.7 | -0.17 | 66.7 | keep collecting (3/30) |
| consensus_gap | moneyline | 10-25 | 28.6 | 24.3 | 4.3 | -12.6 | -36.0 | 0.05 | 57.1 | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 7-6 | 53.8 | 48.8 | 5.0 | +0.01 | 0.1 | 0.31 | 38.5 | keep collecting (13/30) |
| money_level+sharp_gap | moneyline | 12-3 | 80.0 | 71.3 | 8.7 | +2.34 | 15.6 | -0.53 | 33.3 | keep collecting (15/30) |
| consensus_gap+pre_move | moneyline | 4-10 | 28.6 | 20.9 | 7.6 | -4.24 | -30.3 | -0.3 | 64.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 8-14 | 36.4 | 26.2 | 10.1 | -4.5 | -20.5 | 0.3 | 63.6 | keep collecting (22/30) |
| pre_move+sharp_gap | moneyline | 4-10 | 28.6 | 20.9 | 7.6 | -4.24 | -30.3 | -0.3 | 64.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 20.9 | -20.9 | -2.0 | -100.0 | -0.7 | 50.0 | keep collecting (2/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 79.1 | 20.9 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 3-3 | 50.0 | 59.7 | -9.7 | -1.21 | -20.2 | 0.83 | 50.0 | keep collecting (6/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 79.1 | 20.9 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 79.1 | 20.9 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 3-1 | 75.0 | 50.0 | 25.0 | +0.9 | 22.4 | -2.6 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_value | moneyline | 0-5 | 0.0 | 20.9 | -20.9 | -5.0 | -100.0 | 1.64 | 80.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 1-4 | 20.0 | 20.9 | -0.9 | -2.92 | -58.4 | -0.8 | 80.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 40.3 | 26.4 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 0-3 | 0.0 | 20.9 | -20.9 | -3.0 | -100.0 | 3.03 | 100.0 | keep collecting (3/30) |
| pin_value+sharp_gap | moneyline | 0-3 | 0.0 | 20.9 | -20.9 | -3.0 | -100.0 | 3.03 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 1-1 | 50.0 | 20.9 | 29.1 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 20.9 | 29.1 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.8 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 7-2 | 77.8 | 79.1 | -1.3 | +1.06 | 11.8 | 2.38 | 66.7 | keep collecting (9/30) |
| book_lag+consensus_gap | moneyline | 1-1 | 50.0 | 20.9 | 29.1 | +0.08 | 4.0 | 2.15 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+sharp_gap | moneyline | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 20.9 | 79.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+pre_move | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 1-5 | 16.7 | 50.0 | -33.3 | -4.17 | -69.5 | 0.0 | 16.7 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 2-5 | 28.6 | 52.2 | -23.6 | -3.33 | -47.6 | 0.0 | 14.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 11-6 | 64.7 | 56.2 | 8.5 | +4.05 | 23.8 | 0.24 | 23.5 | keep collecting (17/30) |
| rlm+rlm_quiet | spread | 1-5 | 16.7 | 50.0 | -33.3 | -4.17 | -69.5 | 0.0 | 16.7 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.34 | 22.4 | 0.5 | 50.0 | keep collecting (6/30) |
| money_level+sharp_gap | spread | 19-8 | 70.4 | 56.2 | 14.2 | +9.43 | 34.9 | -0.02 | 22.2 | keep collecting (27/30) |
| follow_move+pin_value | spread | 5-1 | 83.3 | 60.1 | 23.3 | +3.38 | 56.2 | 0.17 | 16.7 | keep collecting (6/30) |
| pin_value+sharp_gap | spread | 9-0 | 100.0 | 55.0 | 45.0 | +7.94 | 88.3 | 0.17 | 33.3 | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.82 | 82.0 | 0.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 4-0 | 100.0 | 57.6 | 42.4 | +3.43 | 85.8 | 0.5 | 50.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | spread | 4-1 | 80.0 | 59.1 | 20.9 | +2.43 | 48.6 | 0.5 | 60.0 | keep collecting (5/30) |
| follow_move+money_level | spread | 9-5 | 64.3 | 60.8 | 3.5 | +3.39 | 24.2 | 0.29 | 28.6 | keep collecting (14/30) |
| money_level+pin_value | spread | 8-1 | 88.9 | 58.4 | 30.5 | +6.11 | 67.9 | 0.17 | 33.3 | keep collecting (9/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 57.6 | -7.6 | -0.19 | -4.7 | 0.0 | 0.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-2 | 60.0 | 53.0 | 7.0 | +0.8 | 16.0 | -0.6 | 20.0 | keep collecting (5/30) |
| money_moving+pin_value | spread | 4-1 | 80.0 | 53.0 | 27.0 | +2.63 | 52.7 | 0.4 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 2-2 | 50.0 | 57.6 | -7.6 | -0.15 | -3.8 | -0.25 | 25.0 | keep collecting (4/30) |
| book_lag+consensus_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 34.9 | 15.1 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 45.0 | -11.6 | -1.09 | -36.4 | -0.5 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 4-1 | 80.0 | 59.1 | 20.9 | +2.68 | 53.7 | 0.0 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 34.9 | 65.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 65.1 | -15.1 | -0.13 | -6.5 | -0.5 | 50.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 65.1 | -65.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 1-1 | 50.0 | 65.1 | -15.1 | -0.13 | -6.5 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 2-3 | 40.0 | 65.1 | -25.1 | -1.14 | -22.8 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 2-1 | 66.7 | 65.1 | 1.6 | +0.78 | 26.0 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+sharp_gap | spread | 3-0 | 100.0 | 65.1 | 34.9 | +2.73 | 91.0 | 0.67 | 66.7 | keep collecting (3/30) |
| money_moving+rlm | spread | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 65.1 | -65.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 65.1 | -65.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 34.9 | 65.1 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-2 | 60.0 | 52.1 | 7.9 | +0.71 | 14.1 | -0.4 | 0.0 | keep collecting (5/30) |
| money_level+sharp_gap | total | 15-9 | 62.5 | 52.0 | 10.5 | +4.61 | 19.2 | -0.25 | 25.0 | keep collecting (24/30) |
| pin_value+sharp_gap | total | 5-2 | 71.4 | 50.5 | 20.9 | +2.48 | 35.5 | 0.0 | 14.3 | keep collecting (7/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.8 | -15.5 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.27 | -18.1 | -0.14 | 14.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 1-2 | 33.3 | 51.2 | -17.8 | -1.13 | -37.7 | 1.0 | 66.7 | keep collecting (3/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 3-1 | 75.0 | 51.7 | 23.3 | +1.75 | 43.7 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+sharp_gap | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.83 | 94.3 | -0.67 | 0.0 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.93 | 92.6 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 2-0 | 100.0 | 53.5 | 46.5 | +1.82 | 90.9 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 3-0 | 100.0 | 51.2 | 48.8 | +2.69 | 89.6 | 1.0 | 66.7 | keep collecting (3/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.91 | 90.9 | 0.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (fit)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 6-28 | 17.6 | 35.0 | -17.3 | -21.58 | -63.5 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| pin_move | both | 39-34 | 53.4 | 51.5 | 1.9 | -3.41 | -4.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_delta | both | 11-26 | 29.7 | 36.1 | -6.4 | -14.02 | -37.9 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_rlm | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | keep collecting (15/30) |
| pre_move | both | 3-8 | 27.3 | 38.3 | -11.0 | -3.38 | -30.8 |  |  | keep collecting (11/30) |
| follow_move | both | 61-65 | 48.4 | 50.5 | -2.1 | -14.38 | -11.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| rlm | both | 9-32 | 22.0 | 34.5 | -12.5 | -21.77 | -53.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| rlm_ratio | both | 6-14 | 30.0 | 33.3 | -3.3 | -7.17 | -35.9 |  |  | keep collecting (20/30) |
| money_level | both | 83-43 | 65.9 | 61.5 | 4.4 | +17.15 | 13.6 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 59-66 | 47.2 | 48.5 | -1.3 | -15.68 | -12.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | both | 39-58 | 40.2 | 44.2 | -4.0 | -24.61 | -25.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| pin_value | both | 61-45 | 57.5 | 49.1 | 8.4 | +7.48 | 7.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 64.7 | 18.6 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 18-33 | 35.3 | 30.1 | 5.2 | -12.67 | -24.8 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+rlm | both | 9-32 | 22.0 | 34.5 | -12.5 | -21.77 | -53.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 6-28 | 17.6 | 35.0 | -17.3 | -21.58 | -63.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 6-14 | 30.0 | 33.3 | -3.3 | -7.17 | -35.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 25-29 | 46.3 | 48.5 | -2.2 | -7.35 | -13.6 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_value | both | 16-6 | 72.7 | 57.7 | 15.0 | +7.86 | 35.7 |  |  | keep collecting (22/30) |
| rlm+rlm_quiet | both | 6-27 | 18.2 | 34.0 | -15.9 | -20.58 | -62.4 |  |  | HYPOTHESIS (in-sample) -- INVERT candidate: wrong well beyond its base rate |
| rlm+rlm_ratio | both | 6-14 | 30.0 | 33.3 | -3.3 | -7.17 | -35.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 7-19 | 26.9 | 35.0 | -8.1 | -11.3 | -43.5 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | both | 3-10 | 23.1 | 32.4 | -9.3 | -6.98 | -53.7 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | both | 4-14 | 22.2 | 34.4 | -12.1 | -10.11 | -56.2 |  |  | keep collecting (18/30) |
| rlm_ratio+sharp_gap | both | 6-14 | 30.0 | 33.3 | -3.3 | -7.17 | -35.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 42-26 | 61.8 | 59.1 | 2.7 | +5.68 | 8.4 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_level | both | 7-1 | 87.5 | 55.5 | 32.0 | +4.86 | 60.7 |  |  | keep collecting (8/30) |
| pre_move+sharp_gap | both | 3-8 | 27.3 | 38.3 | -11.0 | -3.38 | -30.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 31-15 | 67.4 | 64.2 | 3.2 | +6.66 | 14.5 |  |  | HYPOTHESIS (in-sample) -- beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-1 | 66.7 | 74.4 | -7.8 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-2 | 33.3 | 20.9 | 12.4 | +0.9 | 30.0 |  |  | keep collecting (3/30) |
| consensus_gap+sharp_gap | both | 9-15 | 37.5 | 29.4 | 8.1 | -3.85 | -16.0 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 12-7 | 63.2 | 51.7 | 11.5 | +3.27 | 17.2 |  |  | keep collecting (19/30) |
| pin_value+rlm | both | 2-6 | 25.0 | 40.1 | -15.1 | -4.26 | -53.2 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | both | 2-6 | 25.0 | 40.1 | -15.1 | -4.26 | -53.2 |  |  | keep collecting (8/30) |
| pin_value+pre_move | both | 1-1 | 50.0 | 33.7 | 16.3 | -0.15 | -7.7 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | both | 17-12 | 58.6 | 47.0 | 11.6 | +2.36 | 8.1 |  |  | keep collecting (29/30) |
| consensus_gap+follow_move | both | 6-15 | 28.6 | 28.6 | -0.0 | -7.66 | -36.5 |  |  | keep collecting (21/30) |
| consensus_gap+rlm | both | 4-15 | 21.1 | 23.3 | -2.2 | -9.2 | -48.4 |  |  | keep collecting (19/30) |
| consensus_gap+rlm_quiet | both | 2-14 | 12.5 | 23.7 | -11.2 | -11.1 | -69.4 |  |  | keep collecting (16/30) |
| consensus_gap+pin_value | both | 3-7 | 30.0 | 23.7 | 6.3 | -4.42 | -44.2 |  |  | keep collecting (10/30) |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 55.0 | 45.0 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 34.9 | 65.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 7-15 | 31.8 | 24.2 | 7.6 | -6.73 | -30.6 |  |  | keep collecting (22/30) |
| money_moving+pin_value | both | 11-10 | 52.4 | 45.5 | 6.9 | -0.75 | -3.6 |  |  | keep collecting (21/30) |
| money_moving+pre_move | both | 1-3 | 25.0 | 37.8 | -12.8 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_moving+sharp_gap | both | 27-39 | 40.9 | 43.8 | -2.9 | -14.57 | -22.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| follow_move+money_moving | both | 17-29 | 37.0 | 45.2 | -8.2 | -13.97 | -30.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving+rlm | both | 6-22 | 21.4 | 33.2 | -11.8 | -15.17 | -54.2 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | both | 3-17 | 15.0 | 32.0 | -17.0 | -13.98 | -69.9 |  |  | keep collecting (20/30) |
| money_level+money_moving | both | 26-15 | 63.4 | 58.1 | 5.3 | +5.25 | 12.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level+pin_move | both | 26-10 | 72.2 | 64.4 | 7.8 | +7.74 | 21.5 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 20-23 | 46.5 | 46.8 | -0.3 | -6.36 | -14.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+pin_value | both | 12-10 | 54.5 | 47.8 | 6.8 | +0.27 | 1.2 |  |  | keep collecting (22/30) |
| pin_move+sharp_gap | both | 21-21 | 50.0 | 48.2 | 1.8 | -3.25 | -7.7 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+pin_move | both | 5-8 | 38.5 | 28.8 | 9.7 | -2.53 | -19.4 |  |  | keep collecting (13/30) |
| consensus_gap+money_delta | both | 4-5 | 44.4 | 20.9 | 23.5 | +0.6 | 6.7 |  |  | keep collecting (9/30) |
| consensus_gap+pin_rlm | both | 2-6 | 25.0 | 20.9 | 4.1 | -3.76 | -47.0 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_ratio | both | 3-6 | 33.3 | 20.9 | 12.4 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| follow_move+money_delta | both | 6-13 | 31.6 | 33.7 | -2.1 | -6.04 | -31.8 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+money_level | both | 3-5 | 37.5 | 37.5 | 0.0 | -1.76 | -22.0 |  |  | keep collecting (8/30) |
| money_delta+money_moving | both | 11-23 | 32.4 | 35.9 | -3.6 | -11.02 | -32.4 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_delta+pin_rlm | both | 4-8 | 33.3 | 32.2 | 1.2 | -3.94 | -32.9 |  |  | keep collecting (12/30) |
| money_delta+rlm | both | 5-11 | 31.2 | 32.7 | -1.5 | -5.04 | -31.5 |  |  | keep collecting (16/30) |
| money_delta+rlm_ratio | both | 5-9 | 35.7 | 31.6 | 4.2 | -3.04 | -21.7 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | both | 10-22 | 31.2 | 35.2 | -4.0 | -10.97 | -34.3 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_level+pin_rlm | both | 0-3 | 0.0 | 40.3 | -40.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | both | 0-3 | 0.0 | 40.3 | -40.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | both | 0-3 | 0.0 | 40.3 | -40.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | both | 6-12 | 33.3 | 31.4 | 1.9 | -5.17 | -28.7 |  |  | keep collecting (18/30) |
| pin_rlm+rlm | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-10 | 33.3 | 31.6 | 1.7 | -5.07 | -33.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 32-28 | 53.3 | 52.1 | 1.2 | -3.65 | -6.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_move+rlm_quiet | both | 5-18 | 21.7 | 36.6 | -14.9 | -12.45 | -54.1 |  |  | keep collecting (23/30) |
| money_delta+pin_move | both | 6-11 | 35.3 | 37.8 | -2.5 | -5.11 | -30.1 |  |  | keep collecting (17/30) |
| money_delta+pin_value | both | 1-5 | 16.7 | 37.2 | -20.5 | -4.17 | -69.5 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | both | 2-6 | 25.0 | 29.1 | -4.1 | -3.85 | -48.1 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | both | 5-8 | 38.5 | 33.3 | 5.2 | -3.07 | -23.6 |  |  | keep collecting (13/30) |
| pin_move+rlm | both | 7-20 | 25.9 | 36.7 | -10.8 | -12.54 | -46.5 |  |  | keep collecting (27/30) |
| pin_move+rlm_ratio | both | 5-8 | 38.5 | 33.3 | 5.2 | -3.07 | -23.6 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 33.7 | -8.7 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_quiet | both | 3-7 | 30.0 | 28.6 | 1.4 | -3.98 | -39.8 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | both | 1-3 | 25.0 | 33.7 | -8.7 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_delta+pre_move | both | 1-2 | 33.3 | 34.9 | -1.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 34.9 | 15.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 2-15 | 11.8 | 20.9 | -9.2 | -12.1 | -71.2 |  |  | keep collecting (17/30) |
| rlm_quiet | spread | 1-9 | 10.0 | 50.0 | -40.0 | -8.13 | -81.3 |  |  | keep collecting (10/30) |
| rlm_quiet | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.35 | -19.3 |  |  | keep collecting (7/30) |
| pin_move | moneyline | 15-11 | 57.7 | 50.0 | 7.7 | -2.08 | -8.0 |  |  | keep collecting (26/30) |
| pin_move | spread | 8-10 | 44.4 | 55.0 | -10.6 | -2.75 | -15.3 |  |  | keep collecting (18/30) |
| pin_move | total | 14-13 | 51.9 | 50.6 | 1.2 | -0.31 | -1.1 |  |  | keep collecting (27/30) |
| pin_move | tt_away | 1-0 | 100.0 | 51.2 | 48.8 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-0 | 100.0 | 51.2 | 48.8 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 4-5 | 44.4 | 20.9 | 23.5 | +0.6 | 6.7 |  |  | keep collecting (9/30) |
| money_delta | spread | 3-14 | 17.6 | 36.7 | -19.0 | -11.3 | -66.5 |  |  | keep collecting (17/30) |
| money_delta | total | 4-7 | 36.4 | 47.8 | -11.4 | -3.32 | -30.2 |  |  | keep collecting (11/30) |
| pin_rlm | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | keep collecting (9/30) |
| pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | keep collecting (4/30) |
| pre_move | moneyline | 1-3 | 25.0 | 35.5 | -10.5 | -0.1 | -2.5 |  |  | keep collecting (4/30) |
| pre_move | spread | 1-3 | 25.0 | 34.9 | -9.9 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| pre_move | total | 1-2 | 33.3 | 46.5 | -13.2 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 17-18 | 48.6 | 45.8 | 2.7 | -7.12 | -20.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | spread | 16-21 | 43.2 | 55.3 | -12.1 | -6.32 | -17.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| follow_move | total | 10-9 | 52.6 | 50.2 | 2.4 | +0.15 | 0.8 |  |  | keep collecting (19/30) |
| follow_move | tt_away | 9-7 | 56.2 | 50.3 | 6.0 | +0.96 | 6.0 |  |  | keep collecting (16/30) |
| follow_move | tt_home | 9-10 | 47.4 | 50.3 | -2.9 | -2.04 | -10.7 |  |  | keep collecting (19/30) |
| rlm | moneyline | 4-16 | 20.0 | 20.9 | -0.9 | -10.2 | -51.0 |  |  | keep collecting (20/30) |
| rlm | spread | 1-11 | 8.3 | 47.5 | -39.1 | -10.13 | -84.4 |  |  | keep collecting (12/30) |
| rlm | total | 4-5 | 44.4 | 47.3 | -2.8 | -1.44 | -16.0 |  |  | keep collecting (9/30) |
| rlm_ratio | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | keep collecting (10/30) |
| rlm_ratio | spread | 0-6 | 0.0 | 45.0 | -45.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | keep collecting (4/30) |
| money_level | moneyline | 35-7 | 83.3 | 74.9 | 8.4 | +9.37 | 22.3 |  |  | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_level | spread | 25-17 | 59.5 | 56.5 | 3.0 | +5.63 | 13.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_level | total | 23-19 | 54.8 | 53.0 | 1.8 | +2.16 | 5.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | moneyline | 21-19 | 52.5 | 50.0 | 2.5 | -2.79 | -7.0 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| sharp_gap | spread | 17-25 | 40.5 | 45.0 | -4.5 | -9.91 | -23.6 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| sharp_gap | total | 21-22 | 48.8 | 50.6 | -1.7 | -2.97 | -6.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | moneyline | 14-19 | 42.4 | 38.5 | 3.9 | -8.21 | -24.9 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| money_moving | spread | 10-21 | 32.3 | 43.7 | -11.4 | -12.09 | -39.0 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| money_moving | total | 15-18 | 45.5 | 50.3 | -4.9 | -4.32 | -13.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| pin_value | moneyline | 2-7 | 22.2 | 27.4 | -5.2 | -5.59 | -62.2 |  |  | keep collecting (9/30) |
| pin_value | spread | 16-3 | 84.2 | 55.6 | 28.6 | +10.95 | 57.6 |  |  | keep collecting (19/30) |
| pin_value | total | 12-11 | 52.2 | 50.2 | 2.0 | -0.51 | -2.2 |  |  | keep collecting (23/30) |
| pin_value | tt_away | 14-12 | 53.8 | 49.9 | 3.9 | +0.14 | 0.6 |  |  | keep collecting (26/30) |
| pin_value | tt_home | 17-12 | 58.6 | 50.2 | 8.4 | +2.5 | 8.6 |  |  | keep collecting (29/30) |
| book_lag | moneyline | 1-1 | 50.0 | 79.1 | -29.1 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 57.6 | 42.4 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 13-30 | 30.2 | 26.3 | 3.9 | -13.79 | -32.1 |  |  | HYPOTHESIS (in-sample) -- DROP: below break-even |
| consensus_gap | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.13 | 14.1 |  |  | keep collecting (8/30) |
| consensus_gap+money_level | moneyline | 6-1 | 85.7 | 54.2 | 31.6 | +4.02 | 57.5 |  |  | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 1-3 | 25.0 | 35.5 | -10.5 | -0.1 | -2.5 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 79.1 | -29.1 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-2 | 33.3 | 20.9 | 12.4 | +0.9 | 30.0 |  |  | keep collecting (3/30) |
| consensus_gap+sharp_gap | moneyline | 8-14 | 36.4 | 28.9 | 7.5 | -3.68 | -16.7 |  |  | keep collecting (22/30) |
| money_level+sharp_gap | moneyline | 17-4 | 81.0 | 73.5 | 7.4 | +5.17 | 24.6 |  |  | keep collecting (21/30) |
| consensus_gap+follow_move | moneyline | 6-14 | 30.0 | 26.7 | 3.3 | -6.66 | -33.3 |  |  | keep collecting (20/30) |
| consensus_gap+rlm | moneyline | 4-14 | 22.2 | 20.9 | 1.3 | -8.2 | -45.6 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | moneyline | 2-13 | 13.3 | 20.9 | -7.6 | -10.1 | -67.3 |  |  | keep collecting (15/30) |
| follow_move+rlm | moneyline | 4-16 | 20.0 | 20.9 | -0.9 | -10.2 | -51.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 2-15 | 11.8 | 20.9 | -9.2 | -12.1 | -71.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 2-15 | 11.8 | 20.9 | -9.2 | -12.1 | -71.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 1-7 | 12.5 | 20.9 | -8.4 | -6.04 | -75.5 |  |  | keep collecting (8/30) |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 1-5 | 16.7 | 30.6 | -14.0 | -4.56 | -75.9 |  |  | keep collecting (6/30) |
| follow_move+money_level | moneyline | 13-2 | 86.7 | 75.2 | 11.5 | +3.08 | 20.5 |  |  | keep collecting (15/30) |
| follow_move+sharp_gap | moneyline | 9-8 | 52.9 | 44.9 | 8.1 | -0.89 | -5.3 |  |  | keep collecting (17/30) |
| follow_move+money_moving | moneyline | 8-12 | 40.0 | 38.4 | 1.6 | -5.33 | -26.7 |  |  | keep collecting (20/30) |
| money_moving+rlm | moneyline | 3-11 | 21.4 | 20.9 | 0.5 | -6.86 | -49.0 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | moneyline | 1-10 | 9.1 | 20.9 | -11.8 | -8.76 | -79.6 |  |  | keep collecting (11/30) |
| consensus_gap+money_moving | moneyline | 6-15 | 28.6 | 23.7 | 4.9 | -7.51 | -35.8 |  |  | keep collecting (21/30) |
| consensus_gap+pin_move | moneyline | 5-7 | 41.7 | 25.8 | 15.9 | -1.53 | -12.7 |  |  | keep collecting (12/30) |
| money_moving+pin_move | moneyline | 7-6 | 53.8 | 38.8 | 15.0 | -1.2 | -9.2 |  |  | keep collecting (13/30) |
| money_moving+pin_value | moneyline | 2-4 | 33.3 | 30.6 | 2.7 | -2.59 | -43.2 |  |  | keep collecting (6/30) |
| pin_move+pin_value | moneyline | 2-3 | 40.0 | 32.6 | 7.4 | -1.59 | -31.9 |  |  | keep collecting (5/30) |
| consensus_gap+money_delta | moneyline | 4-5 | 44.4 | 20.9 | 23.5 | +0.6 | 6.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+pin_rlm | moneyline | 2-6 | 25.0 | 20.9 | 4.1 | -3.76 | -47.0 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_ratio | moneyline | 3-6 | 33.3 | 20.9 | 12.4 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| follow_move+money_delta | moneyline | 3-5 | 37.5 | 20.9 | 16.6 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| follow_move+pin_rlm | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-1 | 50.0 | 20.9 | 29.1 | +0.46 | 23.0 |  |  | keep collecting (2/30) |
| money_delta+money_moving | moneyline | 4-5 | 44.4 | 20.9 | 23.5 | +0.6 | 6.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_rlm | moneyline | 2-5 | 28.6 | 20.9 | 7.6 | -2.76 | -39.4 |  |  | keep collecting (7/30) |
| money_delta+rlm | moneyline | 3-5 | 37.5 | 20.9 | 16.6 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 3-5 | 37.5 | 20.9 | 16.6 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | moneyline | 4-5 | 44.4 | 20.9 | 23.5 | +0.6 | 6.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 10-2 | 83.3 | 69.4 | 14.0 | +3.69 | 30.8 |  |  | keep collecting (12/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 20.9 | -20.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 10-12 | 45.5 | 39.4 | 6.0 | -2.97 | -13.5 |  |  | keep collecting (22/30) |
| pin_rlm+rlm | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 2-7 | 22.2 | 20.9 | 1.3 | -4.76 | -52.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | keep collecting (10/30) |
| rlm_ratio+sharp_gap | moneyline | 3-7 | 30.0 | 20.9 | 9.1 | -2.86 | -28.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 14-9 | 60.9 | 51.3 | 9.6 | -1.04 | -4.5 |  |  | keep collecting (23/30) |
| follow_move+pin_value | moneyline | 1-3 | 25.0 | 35.5 | -10.5 | -2.56 | -63.9 |  |  | keep collecting (4/30) |
| money_delta+pin_move | moneyline | 2-3 | 40.0 | 20.9 | 19.1 | -0.76 | -15.2 |  |  | keep collecting (5/30) |
| money_delta+pin_value | moneyline | 0-2 | 0.0 | 20.9 | -20.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_quiet | moneyline | 1-4 | 20.0 | 20.9 | -0.9 | -2.76 | -55.2 |  |  | keep collecting (5/30) |
| pin_move+pin_rlm | moneyline | 2-5 | 28.6 | 20.9 | 7.6 | -2.76 | -39.4 |  |  | keep collecting (7/30) |
| pin_move+rlm | moneyline | 3-8 | 27.3 | 20.9 | 6.3 | -4.1 | -37.3 |  |  | keep collecting (11/30) |
| pin_move+rlm_quiet | moneyline | 2-8 | 20.0 | 20.9 | -0.9 | -5.1 | -51.0 |  |  | keep collecting (10/30) |
| pin_move+rlm_ratio | moneyline | 2-5 | 28.6 | 20.9 | 7.6 | -2.76 | -39.4 |  |  | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 6-5 | 54.5 | 42.1 | 12.5 | -0.81 | -7.4 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | moneyline | 0-2 | 0.0 | 20.9 | -20.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 1-6 | 14.3 | 20.9 | -6.6 | -4.76 | -68.0 |  |  | keep collecting (7/30) |
| pin_value+rlm | moneyline | 0-3 | 0.0 | 20.9 | -20.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | moneyline | 0-3 | 0.0 | 20.9 | -20.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_value+rlm_ratio | moneyline | 0-2 | 0.0 | 20.9 | -20.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-6 | 14.3 | 20.9 | -6.6 | -4.76 | -68.0 |  |  | keep collecting (7/30) |
| rlm_quiet+sharp_gap | moneyline | 1-6 | 14.3 | 20.9 | -6.6 | -4.76 | -68.0 |  |  | keep collecting (7/30) |
| money_level+pin_move | moneyline | 11-1 | 91.7 | 79.1 | 12.6 | +3.06 | 25.5 |  |  | keep collecting (12/30) |
| money_level+pin_value | moneyline | 1-0 | 100.0 | 79.1 | 20.9 | +0.44 | 44.4 |  |  | keep collecting (1/30) |
| follow_move+rlm | spread | 1-11 | 8.3 | 47.5 | -39.1 | -10.13 | -84.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 1-9 | 10.0 | 50.0 | -40.0 | -8.13 | -81.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-6 | 0.0 | 45.0 | -45.0 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 9-14 | 39.1 | 50.7 | -11.5 | -5.83 | -25.3 |  |  | keep collecting (23/30) |
| money_level+pin_value | spread | 9-2 | 81.8 | 59.6 | 22.2 | +6.09 | 55.4 |  |  | keep collecting (11/30) |
| rlm+rlm_quiet | spread | 1-8 | 11.1 | 48.3 | -37.2 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| rlm+rlm_ratio | spread | 0-6 | 0.0 | 45.0 | -45.0 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-9 | 0.0 | 41.6 | -41.6 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 0-3 | 0.0 | 45.0 | -45.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+sharp_gap | spread | 0-6 | 0.0 | 39.9 | -39.9 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_ratio+sharp_gap | spread | 0-6 | 0.0 | 45.0 | -45.0 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 12-10 | 54.5 | 61.0 | -6.4 | +1.0 | 4.5 |  |  | keep collecting (22/30) |
| follow_move+pin_value | spread | 7-1 | 87.5 | 61.3 | 26.2 | +5.19 | 64.9 |  |  | keep collecting (8/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 11-10 | 52.4 | 52.2 | 0.2 | -0.23 | -1.1 |  |  | keep collecting (21/30) |
| consensus_gap+sharp_gap | spread | 1-1 | 50.0 | 34.9 | 15.1 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 55.0 | 45.0 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 8-1 | 88.9 | 51.7 | 37.2 | +5.91 | 65.7 |  |  | keep collecting (9/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 34.9 | 65.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 34.9 | 65.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| consensus_gap+pin_value | spread | 2-0 | 100.0 | 34.9 | 65.1 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| money_moving+pin_value | spread | 5-0 | 100.0 | 53.0 | 47.0 | +4.34 | 86.8 |  |  | keep collecting (5/30) |
| follow_move+pin_move | spread | 6-10 | 37.5 | 55.7 | -18.2 | -4.49 | -28.1 |  |  | keep collecting (16/30) |
| money_level+money_moving | spread | 7-6 | 53.8 | 53.5 | 0.4 | +0.3 | 2.3 |  |  | keep collecting (13/30) |
| money_moving+sharp_gap | spread | 7-15 | 31.8 | 41.8 | -9.9 | -8.65 | -39.3 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | spread | 0-6 | 0.0 | 50.0 | -50.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_delta+money_moving | spread | 3-12 | 20.0 | 36.9 | -16.9 | -9.3 | -62.0 |  |  | keep collecting (15/30) |
| money_delta+sharp_gap | spread | 3-12 | 20.0 | 36.9 | -16.9 | -9.3 | -62.0 |  |  | keep collecting (15/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 34.9 | -1.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 34.9 | 15.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 34.9 | -1.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 1-3 | 25.0 | 34.9 | -9.9 | -2.13 | -53.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 3-10 | 23.1 | 51.2 | -28.1 | -7.18 | -55.2 |  |  | keep collecting (13/30) |
| money_moving+pin_move | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.26 | -42.6 |  |  | keep collecting (10/30) |
| money_moving+rlm | spread | 0-7 | 0.0 | 43.5 | -43.5 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 0-4 | 0.0 | 42.4 | -42.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_move+rlm | spread | 0-7 | 0.0 | 47.8 | -47.8 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 5-7 | 41.7 | 50.0 | -8.3 | -2.48 | -20.7 |  |  | keep collecting (12/30) |
| follow_move+money_delta | spread | 1-5 | 16.7 | 39.9 | -23.3 | -4.0 | -66.7 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-3 | 40.0 | 40.9 | -0.9 | -1.17 | -23.3 |  |  | keep collecting (5/30) |
| money_delta+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm | spread | 0-4 | 0.0 | 42.4 | -42.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | spread | 0-3 | 0.0 | 45.0 | -45.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+pin_move | spread | 6-4 | 60.0 | 62.1 | -2.1 | +1.42 | 14.2 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 0-4 | 0.0 | 42.4 | -42.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_move+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+follow_move | spread | 0-1 | 0.0 | 65.1 | -65.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 65.1 | -65.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 65.1 | -65.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 65.1 | -65.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 34.9 | 65.1 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 4-0 | 100.0 | 57.6 | 42.4 | +3.52 | 88.0 |  |  | keep collecting (4/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 1-0 | 100.0 | 65.1 | 34.9 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 14-12 | 53.8 | 53.0 | 0.9 | +0.75 | 2.9 |  |  | keep collecting (26/30) |
| pin_value+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 8-6 | 57.1 | 51.0 | 6.1 | +1.0 | 7.2 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 46.5 | -13.2 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 6-4 | 60.0 | 53.5 | 6.5 | +1.33 | 13.3 |  |  | keep collecting (10/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 46.5 | -46.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 10-12 | 45.5 | 50.3 | -4.9 | -2.96 | -13.5 |  |  | keep collecting (22/30) |
| money_level+money_moving | total | 9-7 | 56.2 | 53.5 | 2.8 | +1.26 | 7.9 |  |  | keep collecting (16/30) |
| money_level+pin_move | total | 9-5 | 64.3 | 53.5 | 10.8 | +3.26 | 23.3 |  |  | keep collecting (14/30) |
| money_moving+pin_move | total | 10-10 | 50.0 | 50.3 | -0.3 | -0.91 | -4.5 |  |  | keep collecting (20/30) |
| money_moving+pin_value | total | 4-6 | 40.0 | 50.7 | -10.7 | -2.5 | -25.0 |  |  | keep collecting (10/30) |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.6 | -8.9 | -2.54 | -21.2 |  |  | keep collecting (12/30) |
| pin_move+sharp_gap | total | 10-9 | 52.6 | 50.6 | 2.1 | +0.04 | 0.2 |  |  | keep collecting (19/30) |
| money_delta+money_level | total | 1-0 | 100.0 | 53.5 | 46.5 | +0.91 | 90.9 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 4-6 | 40.0 | 47.9 | -7.9 | -2.32 | -23.2 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | total | 3-5 | 37.5 | 48.3 | -10.8 | -2.27 | -28.4 |  |  | keep collecting (8/30) |
| follow_move+money_delta | total | 2-3 | 40.0 | 46.5 | -6.5 | -1.18 | -23.6 |  |  | keep collecting (5/30) |
| follow_move+money_moving | total | 6-7 | 46.2 | 49.7 | -3.6 | -1.45 | -11.2 |  |  | keep collecting (13/30) |
| follow_move+pin_move | total | 10-9 | 52.6 | 50.2 | 2.4 | +0.15 | 0.8 |  |  | redundant -- identical record to follow_move alone, not independent confirmation |
| follow_move+pin_rlm | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 2-3 | 40.0 | 49.3 | -9.3 | -1.18 | -23.6 |  |  | keep collecting (5/30) |
| follow_move+rlm | total | 4-5 | 44.4 | 47.3 | -2.8 | -1.44 | -16.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.35 | -19.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 7-7 | 50.0 | 49.5 | 0.5 | -0.63 | -4.5 |  |  | keep collecting (14/30) |
| money_delta+pin_move | total | 2-5 | 28.6 | 47.5 | -18.9 | -3.18 | -45.5 |  |  | keep collecting (7/30) |
| money_delta+pin_rlm | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+pin_value | total | 0-3 | 0.0 | 48.8 | -48.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm | total | 2-2 | 50.0 | 46.5 | 3.5 | -0.18 | -4.5 |  |  | keep collecting (4/30) |
| money_delta+rlm_quiet | total | 1-1 | 50.0 | 46.5 | 3.5 | -0.09 | -4.5 |  |  | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.31 | -18.7 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 2-3 | 40.0 | 47.9 | -7.9 | -1.22 | -24.4 |  |  | keep collecting (5/30) |
| money_moving+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 4-5 | 44.4 | 47.3 | -2.8 | -1.44 | -16.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| pin_move+rlm_quiet | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.35 | -19.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| pin_move+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-1 | 50.0 | 46.5 | 3.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.78 | 26.0 |  |  | keep collecting (3/30) |
| pin_rlm+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 1-3 | 25.0 | 48.3 | -23.3 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 1-3 | 25.0 | 48.3 | -23.3 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| pin_value+rlm_ratio | total | 1-1 | 50.0 | 46.5 | 3.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm+rlm_quiet | total | 3-4 | 42.9 | 47.5 | -4.7 | -1.35 | -19.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 4-3 | 57.1 | 46.5 | 10.6 | +0.56 | 8.0 |  |  | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.78 | 26.0 |  |  | keep collecting (3/30) |
| rlm_quiet+sharp_gap | total | 3-2 | 60.0 | 46.5 | 13.5 | +0.65 | 13.0 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 6-3 | 66.7 | 53.5 | 13.2 | +2.59 | 28.8 |  |  | keep collecting (9/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 51.2 | 48.8 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-0 | 100.0 | 51.2 | 48.8 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 2-0 | 100.0 | 51.2 | 48.8 | +1.81 | 90.5 |  |  | keep collecting (2/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 51.2 | 48.8 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |

# Pooled (fit + forward together)

Kept for continuity with earlier runs. **This table is contaminated** — it
mixes the games the engine was built on with the games testing it. Use the
forward table for any decision.

## EARLY  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 6-12 | 33.3 | 46.9 | -13.5 | -6.5 | -36.1 | 0.06 | 27.8 | keep collecting (18/30) |
| pin_move | both | 43-37 | 53.8 | 53.7 | 0.1 | +2.85 | 3.6 | 0.61 | 47.5 | no edge shown yet |
| pin_rlm | both | 6-10 | 37.5 | 30.4 | 7.1 | +1.75 | 10.9 | 0.07 | 62.5 | keep collecting (16/30) |
| pre_move | both | 23-42 | 35.4 | 36.0 | -0.6 | -9.73 | -15.0 | -0.1 | 46.2 | DROP: below break-even |
| follow_move | both | 32-30-1 | 51.6 | 51.3 | 0.3 | -1.0 | -1.6 | -0.29 | 23.8 | no edge shown yet |
| rlm | both | 6-11 | 35.3 | 45.4 | -10.1 | -5.41 | -31.8 | 0.06 | 29.4 | keep collecting (17/30) |
| rlm_ratio | both | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | keep collecting (4/30) |
| money_level | both | 154-94-1 | 62.1 | 58.0 | 4.1 | +15.26 | 6.1 | -0.31 | 33.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 127-105 | 54.7 | 48.7 | 6.0 | +12.82 | 5.5 | 0.13 | 41.4 | no edge shown yet |
| money_moving | both | 26-19 | 57.8 | 52.0 | 5.8 | +3.35 | 7.4 | -0.31 | 31.1 | no edge shown yet |
| pin_value | both | 71-67 | 51.4 | 48.1 | 3.4 | +2.15 | 1.6 | 0.36 | 39.9 | no edge shown yet |
| book_lag | both | 13-8 | 61.9 | 46.5 | 15.4 | +7.3 | 34.7 | -1.45 | 42.9 | keep collecting (21/30) |
| consensus_gap | both | 42-67-1 | 38.5 | 35.4 | 3.1 | -9.3 | -8.5 | 0.67 | 53.6 | DROP: below break-even |
| follow_move+rlm | both | 6-11 | 35.3 | 45.4 | -10.1 | -5.41 | -31.8 | 0.06 | 29.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 6-12 | 33.3 | 46.9 | -13.5 | -6.5 | -36.1 | 0.06 | 27.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 18-12 | 60.0 | 53.3 | 6.7 | +4.52 | 15.1 | -0.08 | 26.7 | no edge shown yet |
| rlm+rlm_quiet | both | 5-11 | 31.2 | 45.6 | -14.3 | -6.33 | -39.6 | 0.03 | 25.0 | keep collecting (16/30) |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 47.6 | -14.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 47.6 | -14.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 21-12 | 63.6 | 54.0 | 9.7 | +6.44 | 19.5 | -0.03 | 30.3 | no edge shown yet |
| money_level+sharp_gap | both | 88-50 | 63.8 | 55.6 | 8.1 | +20.73 | 15.0 | -0.11 | 37.0 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 26-20 | 56.5 | 46.8 | 9.7 | +6.27 | 13.6 | 0.49 | 43.5 | no edge shown yet |
| consensus_gap+pin_value | both | 11-17 | 39.3 | 39.2 | 0.1 | +0.04 | 0.1 | 1.3 | 53.6 | keep collecting (28/30) |
| money_level+pre_move | both | 4-4 | 50.0 | 43.5 | 6.5 | -0.11 | -1.4 | -1.15 | 25.0 | keep collecting (8/30) |
| pre_move+sharp_gap | both | 23-42 | 35.4 | 36.0 | -0.6 | -9.73 | -15.0 | -0.1 | 46.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-2 | 80.0 | 54.3 | 25.7 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 50.2 | -0.2 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 16-4-1 | 80.0 | 51.5 | 28.5 | +9.46 | 45.1 | 0.93 | 57.1 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 28-36 | 43.8 | 35.2 | 8.6 | +0.07 | 0.1 | 0.81 | 59.4 | no edge shown yet |
| follow_move+money_level | both | 21-15-1 | 58.3 | 54.6 | 3.7 | +4.03 | 10.9 | -0.41 | 24.3 | no edge shown yet |
| consensus_gap+pre_move | both | 12-28 | 30.0 | 29.3 | 0.7 | -5.96 | -14.9 | 0.09 | 55.0 | DROP: below break-even |
| follow_move+money_moving | both | 6-4 | 60.0 | 55.6 | 4.4 | +1.19 | 11.9 | -0.56 | 20.0 | keep collecting (10/30) |
| money_level+money_moving | both | 17-10 | 63.0 | 56.3 | 6.7 | +3.8 | 14.1 | -0.67 | 33.3 | keep collecting (27/30) |
| money_moving+pin_value | both | 8-5 | 61.5 | 50.6 | 10.9 | +2.2 | 16.9 | 0.15 | 38.5 | keep collecting (13/30) |
| money_moving+sharp_gap | both | 15-8 | 65.2 | 52.2 | 13.1 | +5.3 | 23.1 | -0.36 | 30.4 | keep collecting (23/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 10-8 | 55.6 | 49.3 | 6.2 | +5.73 | 31.8 | 0.99 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_move | both | 8-7 | 53.3 | 37.7 | 15.7 | +8.13 | 54.2 | 2.23 | 73.3 | keep collecting (15/30) |
| pin_move+sharp_gap | both | 24-14 | 63.2 | 53.0 | 10.2 | +11.54 | 30.4 | 0.36 | 52.6 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.6 | 28.0 | +6.19 | 56.3 | 0.32 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 30-17 | 63.8 | 61.0 | 2.9 | +3.15 | 6.7 | 0.41 | 44.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 3-3 | 50.0 | 52.4 | -2.4 | -0.32 | -5.3 | -1.0 | 16.7 | keep collecting (6/30) |
| consensus_gap+pin_rlm | both | 5-10 | 33.3 | 29.3 | 4.0 | +0.8 | 5.3 | 0.01 | 60.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 6-10 | 37.5 | 30.4 | 7.1 | +1.75 | 10.9 | 0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-10 | 37.5 | 30.4 | 7.1 | +1.75 | 10.9 | 0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-3 | 70.0 | 57.1 | 12.9 | +2.97 | 29.7 | -0.49 | 40.0 | keep collecting (10/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.6 | 28.4 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-2 | 83.3 | 45.6 | 37.8 | +8.45 | 70.4 | -1.56 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_quiet | both | 2-1 | 66.7 | 47.6 | 19.0 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 57.1 | 42.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-11 | 26.7 | 34.9 | -8.2 | -4.09 | -27.3 | 1.26 | 60.0 | keep collecting (15/30) |
| consensus_gap+money_moving | both | 3-2 | 60.0 | 37.6 | 22.4 | +0.81 | 16.2 | 1.72 | 80.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 3-1 | 75.0 | 38.0 | 37.0 | +1.9 | 47.6 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.3 | -9.3 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.3 | 70.7 | +2.28 | 114.0 | -0.75 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 34.0 | 66.0 | +6.93 | 115.5 | -2.7 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.3 | 70.7 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 7-9 | 43.8 | 55.4 | -11.6 | -2.63 | -16.4 | -0.69 | 12.5 | keep collecting (16/30) |
| money_moving+rlm | both | 1-1 | 50.0 | 42.9 | 7.1 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 1-2 | 33.3 | 52.4 | -19.0 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-2 | 33.3 | 52.4 | -19.0 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 31.5 | 31.0 | +7.67 | 95.9 | 1.1 | 75.0 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 31.5 | 31.0 | +7.67 | 95.9 | 1.1 | 75.0 | keep collecting (8/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.3 | 45.7 | +4.19 | 83.7 | -0.58 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.6 | 48.4 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 42.9 | 57.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 42.9 | 57.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 6-11 | 35.3 | 47.9 | -12.6 | -5.5 | -32.3 | 0.03 | 23.5 | keep collecting (17/30) |
| pin_move | moneyline | 20-13 | 60.6 | 56.9 | 3.7 | +6.08 | 18.4 | 1.44 | 60.6 | no edge shown yet |
| pin_move | spread | 13-10 | 56.5 | 53.4 | 3.1 | +1.71 | 7.4 | -0.24 | 30.4 | keep collecting (23/30) |
| pin_move | total | 10-14 | 41.7 | 49.5 | -7.8 | -4.94 | -20.6 | 0.29 | 45.8 | keep collecting (24/30) |
| pin_rlm | moneyline | 5-10 | 33.3 | 29.3 | 4.0 | +0.8 | 5.3 | 0.01 | 60.0 | keep collecting (15/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 13-28 | 31.7 | 29.3 | 2.4 | -4.76 | -11.6 | -0.22 | 53.7 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.6 | -8.6 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 8-11 | 42.1 | 47.1 | -5.0 | -3.75 | -19.8 | 0.26 | 36.8 | keep collecting (19/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 31-28-1 | 52.5 | 51.3 | 1.2 | +0.44 | 0.7 | -0.21 | 23.3 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 6-10 | 37.5 | 46.4 | -8.9 | -4.41 | -27.5 | 0.03 | 25.0 | keep collecting (16/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | keep collecting (4/30) |
| money_level | moneyline | 61-22 | 73.5 | 68.7 | 4.8 | +2.84 | 3.4 | -0.42 | 41.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 50-31-1 | 61.7 | 53.1 | 8.6 | +14.23 | 17.4 | -0.12 | 28.0 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 43-41 | 51.2 | 52.2 | -1.0 | -1.81 | -2.1 | -0.38 | 31.0 | no edge shown yet |
| sharp_gap | moneyline | 35-42 | 45.5 | 43.8 | 1.6 | -7.14 | -9.3 | 0.27 | 50.6 | no edge shown yet |
| sharp_gap | spread | 45-31 | 59.2 | 52.1 | 7.1 | +9.39 | 12.4 | -0.03 | 32.9 | no edge shown yet |
| sharp_gap | total | 47-32 | 59.5 | 50.3 | 9.2 | +10.58 | 13.4 | 0.14 | 40.5 | no edge shown yet |
| money_moving | moneyline | 5-4 | 55.6 | 52.3 | 3.3 | -0.9 | -10.1 | 0.08 | 44.4 | keep collecting (9/30) |
| money_moving | spread | 12-8 | 60.0 | 52.9 | 7.1 | +2.99 | 15.0 | -0.07 | 35.0 | keep collecting (20/30) |
| money_moving | total | 9-7 | 56.2 | 50.8 | 5.4 | +1.26 | 7.9 | -0.81 | 18.8 | keep collecting (16/30) |
| pin_value | moneyline | 3-14 | 17.6 | 29.3 | -11.7 | -3.7 | -21.8 | 1.93 | 64.7 | keep collecting (17/30) |
| pin_value | spread | 24-9 | 72.7 | 53.2 | 19.5 | +11.99 | 36.3 | 0.2 | 33.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 13-17 | 43.3 | 49.1 | -5.8 | -5.47 | -18.2 | -0.03 | 30.0 | no edge shown yet |
| pin_value | tt_away | 14-10 | 58.3 | 50.0 | 8.3 | +1.72 | 7.2 | 0.21 | 37.5 | keep collecting (24/30) |
| pin_value | tt_home | 17-17 | 50.0 | 50.0 | -0.0 | -2.38 | -7.0 | 0.18 | 44.1 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 39.7 | 18.7 | +5.05 | 42.0 | -2.54 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 6-3 | 66.7 | 55.6 | 11.1 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 26-58 | 31.0 | 30.8 | 0.1 | -13.91 | -16.6 | 0.76 | 56.0 | DROP: below break-even |
| consensus_gap | spread | 16-9-1 | 64.0 | 50.9 | 13.1 | +4.61 | 17.7 | 0.37 | 46.2 | keep collecting (25/30) |
| money_level+sharp_gap | moneyline | 22-9 | 71.0 | 65.3 | 5.6 | +2.02 | 6.5 | -0.14 | 45.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 12-28 | 30.0 | 29.3 | 0.7 | -5.96 | -14.9 | 0.09 | 55.0 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 17-34 | 33.3 | 31.0 | 2.4 | -7.26 | -14.2 | 0.8 | 56.9 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 13-28 | 31.7 | 29.3 | 2.4 | -4.76 | -11.6 | -0.22 | 53.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 6-6 | 50.0 | 32.8 | 17.2 | +7.4 | 61.7 | 2.45 | 66.7 | keep collecting (12/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 70.7 | 29.3 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 10-8 | 55.6 | 52.3 | 3.3 | +4.97 | 27.6 | 0.62 | 55.6 | keep collecting (18/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.7 | 29.3 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.7 | 29.3 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 47.0 | 24.4 | +2.1 | 30.0 | 2.23 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 3-13 | 18.8 | 29.3 | -10.6 | -2.7 | -16.9 | 1.93 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 5-10 | 33.3 | 29.3 | 4.0 | +0.8 | 5.3 | 0.01 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | +0.24 | 12.0 | -5.1 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 5-10 | 33.3 | 29.3 | 4.0 | +0.8 | 5.3 | 0.01 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-10 | 33.3 | 29.3 | 4.0 | +0.8 | 5.3 | 0.01 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 43.1 | 23.6 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 1-9 | 10.0 | 29.3 | -19.3 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 1-9 | 10.0 | 29.3 | -19.3 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 1-2 | 33.3 | 29.3 | 4.0 | -0.92 | -30.7 | 1.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.3 | -29.3 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 29.3 | 20.7 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.3 | -9.3 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 14-6 | 70.0 | 70.7 | -0.7 | -0.32 | -1.6 | 1.43 | 60.0 | keep collecting (20/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.3 | 33.2 | +5.46 | 68.3 | 0.0 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.3 | 70.7 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.3 | 70.7 | +2.28 | 114.0 | -0.75 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.3 | 70.7 | +6.06 | 121.2 | -3.24 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.3 | 70.7 | +6.06 | 121.2 | -3.24 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.3 | 70.7 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 29.3 | 27.8 | +6.72 | 96.0 | 1.11 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 29.3 | 27.8 | +6.72 | 96.0 | 1.11 | 71.4 | keep collecting (7/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.9 | 9.8 | +0.62 | 20.8 | -1.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.95 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.3 | 70.7 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 29.3 | 37.3 | +5.7 | 190.0 | 2.97 | 66.7 | keep collecting (3/30) |
| follow_move+rlm | spread | 6-10 | 37.5 | 46.4 | -8.9 | -4.41 | -27.5 | 0.03 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-11 | 35.3 | 47.9 | -12.6 | -5.5 | -32.3 | 0.03 | 23.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 18-12 | 60.0 | 53.3 | 6.7 | +4.52 | 15.1 | -0.08 | 26.7 | no edge shown yet |
| rlm+rlm_quiet | spread | 5-10 | 33.3 | 46.7 | -13.3 | -5.33 | -35.5 | 0.0 | 20.0 | keep collecting (15/30) |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 47.6 | -14.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 47.6 | -14.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 46.4 | 3.6 | -0.24 | -6.0 | 0.12 | 25.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 52.4 | 14.3 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 36-20 | 64.3 | 53.6 | 10.7 | +12.49 | 22.3 | -0.05 | 32.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-2 | 80.0 | 54.3 | 25.7 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| pin_value+sharp_gap | spread | 16-4 | 80.0 | 53.6 | 26.4 | +10.04 | 50.2 | 0.17 | 35.0 | keep collecting (20/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 57.1 | 9.5 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 11-2-1 | 84.6 | 53.8 | 30.8 | +7.36 | 52.6 | 0.29 | 50.0 | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 11-2 | 84.6 | 51.6 | 33.0 | +7.34 | 56.4 | 0.85 | 69.2 | keep collecting (13/30) |
| follow_move+money_level | spread | 20-14-1 | 58.8 | 54.2 | 4.6 | +4.46 | 12.8 | -0.26 | 25.7 | no edge shown yet |
| money_level+pin_value | spread | 17-5 | 77.3 | 55.2 | 22.1 | +9.9 | 45.0 | 0.32 | 36.4 | keep collecting (22/30) |
| follow_move+money_moving | spread | 5-4 | 55.6 | 54.0 | 1.6 | +0.63 | 7.0 | -0.28 | 22.2 | keep collecting (9/30) |
| money_level+money_moving | spread | 7-5 | 58.3 | 54.8 | 3.6 | +1.35 | 11.2 | -0.42 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.6 | 21.4 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 6-4 | 60.0 | 55.7 | 4.3 | +1.44 | 14.4 | -0.35 | 30.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.4 | 14.3 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.6 | 19.0 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.6 | -8.6 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 10-8 | 55.6 | 54.8 | 0.8 | +1.02 | 5.6 | -0.36 | 27.8 | keep collecting (18/30) |
| money_moving+pin_move | spread | 3-1 | 75.0 | 53.6 | 21.4 | +1.68 | 42.1 | -0.75 | 25.0 | keep collecting (4/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 57.1 | 14.3 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 57.1 | 17.9 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 57.1 | 14.3 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 47.6 | 19.0 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.1 | 42.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 7-9 | 43.8 | 55.4 | -11.6 | -2.63 | -16.4 | -0.69 | 12.5 | keep collecting (16/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 57.1 | 14.3 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 8-4 | 66.7 | 56.0 | 10.7 | +3.2 | 26.7 | -0.38 | 33.3 | keep collecting (12/30) |
| money_moving+rlm | spread | 1-1 | 50.0 | 42.9 | 7.1 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 1-2 | 33.3 | 52.4 | -19.0 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | spread | 1-2 | 33.3 | 52.4 | -19.0 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 57.1 | 42.9 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 57.1 | 42.9 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 57.1 | 9.5 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 1.5 | 100.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 42.9 | -42.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 57.1 | 42.9 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 42.9 | 57.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 42.9 | 57.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 4-7 | 36.4 | 51.5 | -15.1 | -3.46 | -31.5 | -0.73 | 18.2 | keep collecting (11/30) |
| money_level+sharp_gap | total | 30-21 | 58.8 | 52.0 | 6.8 | +6.22 | 12.2 | -0.16 | 37.3 | no edge shown yet |
| pin_value+sharp_gap | total | 9-7 | 56.2 | 49.2 | 7.1 | +0.93 | 5.8 | 0.06 | 37.5 | keep collecting (16/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.9 | -15.6 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 8-11 | 42.1 | 47.1 | -5.0 | -3.75 | -19.8 | 0.26 | 36.8 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.35 | -29.4 | 0.25 | 37.5 | keep collecting (8/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.3 | -53.3 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 6-5 | 54.5 | 52.7 | 1.9 | +0.44 | 4.0 | -0.91 | 27.3 | keep collecting (11/30) |
| money_moving+sharp_gap | total | 7-3 | 70.0 | 51.3 | 18.7 | +3.39 | 33.9 | -0.8 | 20.0 | keep collecting (10/30) |
| money_moving+pin_value | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.2 | -5.1 | -1.75 | 0.0 | keep collecting (4/30) |
| money_level+pin_move | total | 6-3 | 66.7 | 51.8 | 14.9 | +2.46 | 27.3 | -0.33 | 44.4 | keep collecting (9/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 2-0 | 100.0 | 46.7 | 53.3 | +1.82 | 91.1 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | total | 3-1 | 75.0 | 46.7 | 28.3 | +1.61 | 40.3 | 0.5 | 50.0 | keep collecting (4/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -1.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 33-60-1 | 35.5 | 40.2 | -4.7 | -21.0 | -22.3 |  |  | DROP: below break-even |
| pin_move | both | 99-92 | 51.8 | 49.4 | 2.5 | -4.31 | -2.3 |  |  | no edge shown yet |
| money_delta | both | 32-55 | 36.8 | 42.8 | -6.0 | -19.3 | -22.2 |  |  | DROP: below break-even |
| pin_rlm | both | 13-29 | 31.0 | 37.7 | -6.8 | -15.65 | -37.3 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 40.1 | -13.4 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 160-155-1 | 50.8 | 49.9 | 0.9 | -14.39 | -4.6 |  |  | no edge shown yet |
| rlm | both | 37-68-1 | 35.2 | 40.5 | -5.3 | -24.32 | -22.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 13-29 | 31.0 | 38.7 | -7.7 | -14.75 | -35.1 |  |  | DROP: below break-even |
| money_level | both | 165-106-1 | 60.9 | 57.6 | 3.3 | +13.97 | 5.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 119-139-1 | 46.1 | 48.6 | -2.5 | -30.07 | -11.6 |  |  | DROP: below break-even |
| money_moving | both | 99-133-1 | 42.7 | 49.1 | -6.4 | -44.52 | -19.1 |  |  | DROP: below break-even |
| pin_value | both | 121-116 | 51.1 | 48.5 | 2.6 | -3.54 | -1.5 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 59.0 | 12.5 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 41-71-1 | 36.6 | 34.9 | 1.7 | -11.86 | -10.5 |  |  | DROP: below break-even |
| follow_move+rlm | both | 37-68-1 | 35.2 | 40.5 | -5.3 | -24.32 | -22.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 33-60-1 | 35.5 | 40.2 | -4.7 | -21.0 | -22.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-29 | 31.0 | 38.7 | -7.7 | -14.75 | -35.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 55-62 | 47.0 | 48.7 | -1.7 | -13.86 | -11.9 |  |  | no edge shown yet |
| money_level+pin_value | both | 34-24 | 58.6 | 53.0 | 5.6 | +5.91 | 10.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 33-59-1 | 35.9 | 40.0 | -4.1 | -20.0 | -21.5 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 13-29 | 31.0 | 38.7 | -7.7 | -14.75 | -35.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 20-41 | 32.8 | 42.0 | -9.2 | -20.3 | -33.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 9-22 | 29.0 | 37.2 | -8.2 | -12.43 | -40.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 16-32 | 33.3 | 41.3 | -8.0 | -15.98 | -33.3 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 13-29 | 31.0 | 38.7 | -7.7 | -14.75 | -35.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 73-57-1 | 56.2 | 56.0 | 0.2 | +1.59 | 1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 15-10-1 | 60.0 | 48.2 | 11.8 | +5.23 | 20.1 |  |  | keep collecting (25/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 40.1 | -13.4 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 64-35 | 64.6 | 58.8 | 5.8 | +9.28 | 9.4 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-2 | 50.0 | 63.9 | -13.9 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.3 | -12.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 18-40-1 | 31.0 | 33.6 | -2.6 | -13.95 | -23.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 24-19 | 55.8 | 46.5 | 9.4 | +4.82 | 11.2 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-14 | 33.3 | 39.3 | -5.9 | -4.78 | -22.8 |  |  | keep collecting (21/30) |
| pin_value+rlm_quiet | both | 7-14 | 33.3 | 39.3 | -5.9 | -4.78 | -22.8 |  |  | keep collecting (21/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 35.1 | -1.8 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 27-29 | 48.2 | 46.4 | 1.8 | -5.72 | -10.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-30 | 34.8 | 32.6 | 2.1 | -5.94 | -12.9 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 12-29 | 29.3 | 30.0 | -0.8 | -8.28 | -20.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 10-27 | 27.0 | 30.1 | -3.1 | -9.18 | -24.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 11-23 | 32.4 | 35.4 | -3.1 | -5.64 | -16.6 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-1 | 75.0 | 53.6 | 21.4 | +1.46 | 36.5 |  |  | keep collecting (4/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.22 | -10.9 |  |  | keep collecting (2/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.4 | 14.3 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 12-33 | 26.7 | 33.0 | -6.4 | -13.0 | -28.9 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-28 | 42.9 | 46.6 | -3.8 | -7.0 | -14.3 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 39.0 | -22.3 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 62-88 | 41.3 | 48.0 | -6.6 | -29.31 | -19.5 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 41-60-1 | 40.6 | 48.9 | -8.3 | -24.68 | -24.2 |  |  | DROP: below break-even |
| money_moving+rlm | both | 17-40-1 | 29.8 | 41.5 | -11.7 | -22.28 | -38.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 13-31-1 | 29.5 | 40.8 | -11.2 | -17.96 | -39.9 |  |  | DROP: below break-even |
| money_level+money_moving | both | 62-51 | 54.9 | 57.0 | -2.1 | -3.14 | -2.8 |  |  | no edge shown yet |
| money_level+pin_move | both | 54-27 | 66.7 | 57.9 | 8.8 | +11.68 | 14.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 46-54 | 46.0 | 48.5 | -2.5 | -14.16 | -14.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 29-30 | 49.2 | 45.4 | 3.7 | -1.69 | -2.9 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 51-56 | 47.7 | 47.8 | -0.2 | -10.94 | -10.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 13-27 | 32.5 | 33.5 | -1.0 | -7.47 | -18.7 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 29.3 | 12.8 | +2.53 | 13.3 |  |  | keep collecting (19/30) |
| consensus_gap+pin_rlm | both | 4-17 | 19.0 | 29.3 | -10.3 | -11.88 | -56.6 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | both | 5-14 | 26.3 | 29.3 | -3.0 | -6.98 | -36.7 |  |  | keep collecting (19/30) |
| follow_move+money_delta | both | 14-25 | 35.9 | 42.9 | -7.0 | -9.92 | -25.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 12-24 | 33.3 | 38.3 | -5.0 | -11.65 | -32.4 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-6 | 53.8 | 39.9 | 14.0 | +2.82 | 21.7 |  |  | keep collecting (13/30) |
| money_delta+money_moving | both | 29-46 | 38.7 | 42.7 | -4.0 | -12.99 | -17.3 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 10-16 | 38.5 | 38.6 | -0.2 | -5.55 | -21.3 |  |  | keep collecting (26/30) |
| money_delta+rlm | both | 13-23 | 36.1 | 42.8 | -6.6 | -8.92 | -24.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 10-14 | 41.7 | 39.4 | 2.3 | -2.65 | -11.0 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | both | 26-41 | 38.8 | 42.1 | -3.3 | -10.8 | -16.1 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 41.1 | -21.1 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 12-23 | 34.3 | 38.9 | -4.6 | -10.81 | -30.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 12-22 | 35.3 | 39.2 | -3.9 | -8.91 | -26.2 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 12-24 | 33.3 | 38.3 | -5.0 | -11.65 | -32.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 12-24 | 33.3 | 38.3 | -5.0 | -11.65 | -32.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 13-29 | 31.0 | 37.7 | -6.8 | -15.65 | -37.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 84-74 | 53.2 | 49.8 | 3.4 | +0.24 | 0.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 29-44 | 39.7 | 41.0 | -1.3 | -9.58 | -13.1 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 16-25 | 39.0 | 43.6 | -4.6 | -9.13 | -22.3 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-10 | 23.1 | 42.1 | -19.0 | -7.4 | -56.9 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | both | 9-15 | 37.5 | 42.1 | -4.6 | -5.6 | -23.3 |  |  | keep collecting (24/30) |
| pin_move+pin_rlm | both | 13-26 | 33.3 | 38.4 | -5.0 | -12.65 | -32.4 |  |  | DROP: below break-even |
| pin_move+rlm | both | 32-50 | 39.0 | 41.6 | -2.6 | -12.8 | -15.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 12-22 | 35.3 | 38.9 | -3.6 | -9.65 | -28.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-10 | 16.7 | 36.3 | -19.6 | -8.26 | -68.8 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | both | 9-18 | 33.3 | 36.4 | -3.0 | -8.43 | -31.2 |  |  | keep collecting (27/30) |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 37.1 | -14.9 | -5.26 | -58.4 |  |  | keep collecting (9/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 37.5 | -17.5 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 42.9 | 7.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 57.1 | -57.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-29 | 25.6 | 30.4 | -4.8 | -11.18 | -28.7 |  |  | DROP: below break-even |
| rlm_quiet | spread | 8-21-1 | 27.6 | 47.3 | -19.7 | -13.46 | -44.9 |  |  | keep collecting (29/30) |
| rlm_quiet | total | 15-10 | 60.0 | 47.3 | 12.7 | +3.65 | 14.6 |  |  | keep collecting (25/30) |
| pin_move | moneyline | 30-35 | 46.2 | 47.8 | -1.6 | -10.04 | -15.4 |  |  | no edge shown yet |
| pin_move | spread | 22-34 | 39.3 | 50.5 | -11.2 | -13.74 | -24.5 |  |  | DROP: below break-even |
| pin_move | total | 45-22 | 67.2 | 50.0 | 17.2 | +18.74 | 28.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 49.5 | 50.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 49.5 | 0.5 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-13 | 38.1 | 33.3 | 4.8 | +0.53 | 2.5 |  |  | keep collecting (21/30) |
| money_delta | spread | 11-22 | 33.3 | 44.2 | -10.8 | -11.76 | -35.6 |  |  | DROP: below break-even |
| money_delta | total | 13-20 | 39.4 | 47.5 | -8.1 | -8.07 | -24.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 4-19 | 17.4 | 31.1 | -13.8 | -13.88 | -60.3 |  |  | keep collecting (23/30) |
| pin_rlm | spread | 2-7 | 22.2 | 44.4 | -22.2 | -5.05 | -56.1 |  |  | keep collecting (9/30) |
| pin_rlm | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.2 | -21.0 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 42.9 | -2.9 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 38-43 | 46.9 | 48.7 | -1.8 | -12.7 | -15.7 |  |  | no edge shown yet |
| follow_move | spread | 35-44-1 | 44.3 | 51.4 | -7.1 | -11.69 | -14.6 |  |  | no edge shown yet |
| follow_move | total | 35-20 | 63.6 | 49.6 | 14.1 | +11.9 | 21.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 27-19 | 58.7 | 49.9 | 8.8 | +5.04 | 11.0 |  |  | no edge shown yet |
| follow_move | tt_home | 25-29 | 46.3 | 49.9 | -3.6 | -6.95 | -12.9 |  |  | no edge shown yet |
| rlm | moneyline | 12-32 | 27.3 | 31.2 | -4.0 | -11.28 | -25.6 |  |  | DROP: below break-even |
| rlm | spread | 8-24-1 | 25.0 | 47.3 | -22.3 | -16.46 | -49.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 17-12 | 58.6 | 47.2 | 11.4 | +3.43 | 11.8 |  |  | keep collecting (29/30) |
| rlm_ratio | moneyline | 5-16 | 23.8 | 31.3 | -7.5 | -8.98 | -42.8 |  |  | keep collecting (21/30) |
| rlm_ratio | spread | 1-10 | 9.1 | 45.5 | -36.4 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| money_level | moneyline | 68-23 | 74.7 | 66.6 | 8.2 | +8.93 | 9.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 47-42-1 | 52.8 | 53.5 | -0.6 | +0.4 | 0.4 |  |  | no edge shown yet |
| money_level | total | 50-41 | 54.9 | 52.5 | 2.4 | +4.65 | 5.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 35-50 | 41.2 | 46.4 | -5.2 | -17.74 | -20.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 39-46-1 | 45.9 | 49.2 | -3.4 | -10.41 | -12.1 |  |  | no edge shown yet |
| sharp_gap | total | 45-43 | 51.1 | 50.2 | 0.9 | -1.92 | -2.2 |  |  | no edge shown yet |
| money_moving | moneyline | 33-45 | 42.3 | 48.9 | -6.6 | -16.7 | -21.4 |  |  | DROP: below break-even |
| money_moving | spread | 27-47-1 | 36.5 | 48.1 | -11.6 | -22.26 | -29.7 |  |  | DROP: below break-even |
| money_moving | total | 39-41 | 48.8 | 50.2 | -1.5 | -5.56 | -6.9 |  |  | no edge shown yet |
| pin_value | moneyline | 7-20 | 25.9 | 32.4 | -6.5 | -6.4 | -23.7 |  |  | keep collecting (27/30) |
| pin_value | spread | 26-16 | 61.9 | 52.4 | 9.5 | +6.74 | 16.1 |  |  | no edge shown yet |
| pin_value | total | 27-22 | 55.1 | 50.2 | 4.9 | +1.68 | 3.4 |  |  | no edge shown yet |
| pin_value | tt_away | 26-31 | 45.6 | 50.1 | -4.5 | -8.3 | -14.6 |  |  | no edge shown yet |
| pin_value | tt_home | 35-27 | 56.5 | 50.1 | 6.4 | +2.73 | 4.4 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.7 | -20.7 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 54.3 | 25.7 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 31-61 | 33.7 | 31.1 | 2.6 | -10.37 | -11.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 10-10-1 | 50.0 | 52.1 | -2.1 | -1.49 | -7.1 |  |  | keep collecting (20/30) |
| consensus_gap+money_level | moneyline | 10-3 | 76.9 | 42.1 | 34.9 | +7.92 | 60.9 |  |  | keep collecting (13/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.2 | -21.0 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.7 | -20.7 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.3 | -12.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 16-36 | 30.8 | 31.7 | -1.0 | -11.68 | -22.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 25-13 | 65.8 | 64.1 | 1.7 | +1.98 | 5.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 14-29 | 32.6 | 31.3 | 1.3 | -6.74 | -15.7 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 12-28 | 30.0 | 29.3 | 0.7 | -7.28 | -18.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 10-26 | 27.8 | 29.3 | -1.6 | -8.18 | -22.7 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 12-32 | 27.3 | 31.2 | -4.0 | -11.28 | -25.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-29 | 25.6 | 30.4 | -4.8 | -11.18 | -28.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 10-29 | 25.6 | 30.4 | -4.8 | -11.18 | -28.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-19 | 24.0 | 29.3 | -5.3 | -5.85 | -23.4 |  |  | keep collecting (25/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-13 | 7.1 | 32.3 | -25.2 | -12.56 | -89.7 |  |  | keep collecting (14/30) |
| follow_move+money_level | moneyline | 26-10 | 72.2 | 67.2 | 5.0 | -0.42 | -1.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 14-20 | 41.2 | 45.1 | -4.0 | -9.23 | -27.2 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-24 | 36.8 | 47.8 | -11.0 | -13.52 | -35.6 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 4-18 | 18.2 | 33.1 | -14.9 | -12.14 | -55.2 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | moneyline | 2-15 | 11.8 | 31.8 | -20.0 | -12.04 | -70.8 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | moneyline | 11-28 | 28.2 | 30.4 | -2.2 | -8.78 | -22.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 12-23 | 34.3 | 30.5 | 3.8 | -4.37 | -12.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 11-18 | 37.9 | 46.4 | -8.5 | -10.11 | -34.8 |  |  | keep collecting (29/30) |
| money_moving+pin_value | moneyline | 3-11 | 21.4 | 35.2 | -13.8 | -5.79 | -41.4 |  |  | keep collecting (14/30) |
| pin_move+pin_value | moneyline | 4-12 | 25.0 | 31.9 | -6.9 | -5.77 | -36.1 |  |  | keep collecting (16/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 29.3 | 12.8 | +2.53 | 13.3 |  |  | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 4-17 | 19.0 | 29.3 | -10.3 | -11.88 | -56.6 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | moneyline | 5-14 | 26.3 | 29.3 | -3.0 | -6.98 | -36.7 |  |  | keep collecting (19/30) |
| follow_move+money_delta | moneyline | 4-9 | 30.8 | 35.7 | -4.9 | -3.14 | -24.2 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | moneyline | 4-15 | 21.1 | 31.5 | -10.5 | -9.88 | -52.0 |  |  | keep collecting (19/30) |
| follow_move+rlm_ratio | moneyline | 5-16 | 23.8 | 31.3 | -7.5 | -8.98 | -42.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 29.3 | 30.7 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 8-12 | 40.0 | 33.5 | 6.5 | +1.53 | 7.7 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | moneyline | 3-11 | 21.4 | 32.3 | -10.9 | -7.04 | -50.3 |  |  | keep collecting (14/30) |
| money_delta+rlm | moneyline | 4-9 | 30.8 | 35.7 | -4.9 | -3.14 | -24.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | moneyline | 4-8 | 33.3 | 32.8 | 0.5 | -2.14 | -17.8 |  |  | keep collecting (12/30) |
| money_delta+sharp_gap | moneyline | 8-13 | 38.1 | 33.3 | 4.8 | +0.53 | 2.5 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 26-15 | 63.4 | 64.6 | -1.2 | +0.23 | 0.6 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 3-14 | 17.6 | 31.8 | -14.1 | -10.04 | -59.1 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 4-12 | 25.0 | 31.9 | -6.9 | -6.14 | -38.4 |  |  | keep collecting (16/30) |
| money_moving+sharp_gap | moneyline | 18-33 | 35.3 | 45.5 | -10.3 | -14.48 | -28.4 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 4-15 | 21.1 | 31.5 | -10.5 | -9.88 | -52.0 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_ratio | moneyline | 4-15 | 21.1 | 31.5 | -10.5 | -9.88 | -52.0 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 4-19 | 17.4 | 31.1 | -13.8 | -13.88 | -60.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 5-16 | 23.8 | 31.3 | -7.5 | -8.98 | -42.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 5-17 | 22.7 | 33.1 | -10.4 | -9.98 | -45.4 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 5-16 | 23.8 | 31.3 | -7.5 | -8.98 | -42.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 29-28 | 50.9 | 48.9 | 2.0 | -4.0 | -7.0 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 3-9 | 25.0 | 32.8 | -7.8 | -3.74 | -31.1 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 3-9 | 25.0 | 36.2 | -11.2 | -5.04 | -42.0 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 29.3 | -29.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-6 | 25.0 | 34.5 | -9.5 | -3.04 | -38.0 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | moneyline | 4-16 | 20.0 | 31.4 | -11.4 | -10.88 | -54.4 |  |  | keep collecting (20/30) |
| pin_move+rlm | moneyline | 10-21 | 32.3 | 32.0 | 0.2 | -3.94 | -12.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 9-19 | 32.1 | 30.8 | 1.3 | -2.94 | -10.5 |  |  | keep collecting (28/30) |
| pin_move+rlm_ratio | moneyline | 4-13 | 23.5 | 31.8 | -8.2 | -7.88 | -46.4 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 10-19 | 34.5 | 42.2 | -7.7 | -11.33 | -39.1 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | moneyline | 0-7 | 0.0 | 29.3 | -29.3 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_quiet | moneyline | 3-12 | 20.0 | 29.3 | -9.3 | -7.88 | -52.5 |  |  | keep collecting (15/30) |
| pin_value+rlm | moneyline | 2-8 | 20.0 | 29.3 | -9.3 | -3.18 | -31.8 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 2-8 | 20.0 | 29.3 | -9.3 | -3.18 | -31.8 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-5 | 0.0 | 29.3 | -29.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | moneyline | 3-13 | 18.8 | 29.3 | -10.6 | -8.88 | -55.5 |  |  | keep collecting (16/30) |
| rlm_quiet+sharp_gap | moneyline | 3-14 | 17.6 | 31.8 | -14.1 | -9.88 | -58.1 |  |  | keep collecting (17/30) |
| money_level+pin_move | moneyline | 19-7 | 73.1 | 67.5 | 5.6 | -0.06 | -0.2 |  |  | keep collecting (26/30) |
| money_level+pin_value | moneyline | 2-2 | 50.0 | 50.0 | 0.0 | -0.44 | -10.9 |  |  | keep collecting (4/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.3 | -29.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 8-24-1 | 25.0 | 47.3 | -22.3 | -16.46 | -49.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 8-21-1 | 27.6 | 47.3 | -19.7 | -13.46 | -44.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-10 | 9.1 | 45.5 | -36.4 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-27 | 42.6 | 50.8 | -8.2 | -8.7 | -18.5 |  |  | no edge shown yet |
| money_level+pin_value | spread | 18-13 | 58.1 | 53.5 | 4.6 | +2.94 | 9.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 8-20-1 | 28.6 | 46.9 | -18.4 | -12.46 | -43.0 |  |  | keep collecting (28/30) |
| rlm+rlm_ratio | spread | 1-10 | 9.1 | 45.5 | -36.4 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 4-16 | 20.0 | 47.1 | -27.1 | -12.23 | -61.2 |  |  | keep collecting (20/30) |
| rlm_quiet+rlm_ratio | spread | 1-7 | 12.5 | 44.6 | -32.1 | -6.05 | -75.6 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | spread | 4-12 | 25.0 | 46.4 | -21.4 | -8.23 | -51.5 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 1-10 | 9.1 | 45.5 | -36.4 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 19-18 | 51.4 | 55.2 | -3.9 | -0.64 | -1.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-2 | 81.8 | 55.8 | 26.0 | +5.92 | 53.8 |  |  | keep collecting (11/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 57.1 | 42.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.1 | 42.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 20-22-1 | 47.6 | 52.7 | -5.1 | -4.0 | -9.3 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-1 | 75.0 | 53.6 | 21.4 | +1.46 | 36.5 |  |  | keep collecting (4/30) |
| pin_value+sharp_gap | spread | 12-5 | 70.6 | 52.1 | 18.5 | +5.46 | 32.1 |  |  | keep collecting (17/30) |
| book_lag+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.22 | -10.9 |  |  | keep collecting (2/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.4 | 14.3 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-5 | 16.7 | 50.0 | -33.3 | -4.22 | -70.3 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 5-4 | 55.6 | 52.4 | 3.2 | +0.21 | 2.3 |  |  | keep collecting (9/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.6 | 2.2 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 19-28 | 40.4 | 51.1 | -10.6 | -10.48 | -22.3 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 14-19 | 42.4 | 52.4 | -10.0 | -6.36 | -19.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 19-31 | 38.0 | 48.3 | -10.3 | -13.55 | -27.1 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 5-17 | 22.7 | 47.4 | -24.7 | -12.28 | -55.8 |  |  | keep collecting (22/30) |
| money_delta+money_moving | spread | 9-19 | 32.1 | 44.4 | -12.2 | -10.54 | -37.6 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | spread | 8-16 | 33.3 | 44.6 | -11.3 | -8.54 | -35.6 |  |  | keep collecting (24/30) |
| money_delta+money_level | spread | 2-4 | 33.3 | 45.2 | -11.9 | -2.18 | -36.3 |  |  | keep collecting (6/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 42.9 | -9.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 42.9 | 7.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 42.9 | -9.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 42.9 | -2.9 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 11-24-1 | 31.4 | 49.8 | -18.4 | -13.75 | -38.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 10-22 | 31.2 | 48.7 | -17.4 | -12.66 | -39.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 3-16-1 | 15.8 | 46.6 | -30.8 | -13.14 | -65.7 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | spread | 3-12-1 | 20.0 | 45.7 | -25.7 | -9.14 | -57.1 |  |  | keep collecting (15/30) |
| pin_move+rlm | spread | 5-19 | 20.8 | 47.6 | -26.8 | -14.28 | -59.5 |  |  | keep collecting (24/30) |
| pin_move+sharp_gap | spread | 15-21 | 41.7 | 50.0 | -8.3 | -7.17 | -19.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 2-11 | 15.4 | 46.2 | -30.8 | -9.05 | -69.6 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 1-6 | 14.3 | 44.9 | -30.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 4-9 | 30.8 | 46.2 | -15.4 | -5.21 | -40.1 |  |  | keep collecting (13/30) |
| money_delta+pin_rlm | spread | 2-4 | 33.3 | 45.2 | -11.9 | -2.05 | -34.1 |  |  | keep collecting (6/30) |
| money_delta+rlm | spread | 1-10 | 9.1 | 46.8 | -37.7 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | spread | 1-5 | 16.7 | 45.2 | -28.6 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_level+pin_move | spread | 11-12 | 47.8 | 54.7 | -6.8 | -2.06 | -8.9 |  |  | keep collecting (23/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 2-7 | 22.2 | 44.4 | -22.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-8 | 11.1 | 44.4 | -33.3 | -7.05 | -78.3 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | spread | 2-7 | 22.2 | 44.4 | -22.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-6 | 14.3 | 44.9 | -30.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm | spread | 1-6 | 14.3 | 44.9 | -30.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 1-6 | 14.3 | 44.9 | -30.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | spread | 2-7 | 22.2 | 44.4 | -22.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-6 | 14.3 | 44.9 | -30.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.4 | 14.3 | +0.8 | 26.7 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-4 | 20.0 | 54.3 | -34.3 | -3.11 | -62.1 |  |  | keep collecting (5/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 57.1 | -57.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 57.1 | -57.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 42.9 | 57.1 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 6-6 | 50.0 | 51.2 | -1.2 | -0.75 | -6.3 |  |  | keep collecting (12/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 57.1 | -7.1 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 5-7-1 | 41.7 | 54.8 | -13.1 | -2.69 | -20.7 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 42.9 | -22.9 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 42.9 | -42.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 57.1 | -57.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 28-22 | 56.0 | 52.5 | 3.5 | +3.61 | 7.2 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 14-11 | 56.0 | 50.4 | 5.6 | +1.38 | 5.5 |  |  | keep collecting (25/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 46.7 | -13.4 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 14-9 | 60.9 | 53.0 | 7.9 | +3.4 | 14.8 |  |  | keep collecting (23/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 46.7 | -46.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 25-24 | 51.0 | 50.2 | 0.8 | -1.28 | -2.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 22-17 | 56.4 | 52.9 | 3.5 | +2.99 | 7.7 |  |  | no edge shown yet |
| money_level+pin_move | total | 24-8 | 75.0 | 52.4 | 22.6 | +13.8 | 43.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 25-14 | 64.1 | 49.9 | 14.2 | +8.6 | 22.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 11-11 | 50.0 | 50.9 | -0.9 | -1.25 | -5.7 |  |  | keep collecting (22/30) |
| pin_move+pin_value | total | 18-12 | 60.0 | 50.2 | 9.8 | +3.96 | 13.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 26-16 | 61.9 | 49.8 | 12.1 | +7.56 | 18.0 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 12-15 | 44.4 | 47.7 | -3.3 | -3.98 | -14.7 |  |  | keep collecting (27/30) |
| money_delta+sharp_gap | total | 10-12 | 45.5 | 47.6 | -2.2 | -2.79 | -12.7 |  |  | keep collecting (22/30) |
| follow_move+money_delta | total | 8-5 | 61.5 | 46.7 | 14.8 | +2.27 | 17.4 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 16-12 | 57.1 | 49.3 | 7.8 | +2.6 | 9.3 |  |  | keep collecting (28/30) |
| follow_move+pin_move | total | 34-17 | 66.7 | 49.6 | 17.1 | +13.99 | 27.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 9-8 | 52.9 | 49.4 | 3.5 | +0.03 | 0.2 |  |  | keep collecting (17/30) |
| follow_move+rlm | total | 17-12 | 58.6 | 47.2 | 11.4 | +3.43 | 11.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 15-10 | 60.0 | 47.3 | 12.7 | +3.65 | 14.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 21-15 | 58.3 | 49.3 | 9.1 | +4.07 | 11.3 |  |  | no edge shown yet |
| money_delta+pin_move | total | 9-7 | 56.2 | 47.1 | 9.1 | +1.13 | 7.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | total | 5-1 | 83.3 | 46.7 | 36.6 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 2-6 | 25.0 | 48.4 | -23.4 | -4.23 | -52.9 |  |  | keep collecting (8/30) |
| money_delta+rlm | total | 8-4 | 66.7 | 46.7 | 19.9 | +3.27 | 27.2 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 46.7 | 19.9 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 5-1 | 83.3 | 46.7 | 36.6 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_moving+pin_rlm | total | 7-2 | 77.8 | 46.7 | 31.0 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| money_moving+rlm | total | 10-6 | 62.5 | 47.1 | 15.4 | +3.01 | 18.8 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | total | 8-4 | 66.7 | 47.3 | 19.4 | +3.23 | 26.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 7-2 | 77.8 | 46.7 | 31.0 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 17-10 | 63.0 | 47.2 | 15.7 | +5.43 | 20.1 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | total | 15-8 | 65.2 | 47.3 | 17.9 | +5.65 | 24.6 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-2 | 50.0 | 46.7 | 3.3 | -0.26 | -6.5 |  |  | keep collecting (4/30) |
| pin_rlm+rlm | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 46.7 | 24.7 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-6 | 40.0 | 47.4 | -7.4 | -2.47 | -24.7 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | total | 4-6 | 40.0 | 47.4 | -7.4 | -2.47 | -24.7 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 2-2 | 50.0 | 46.7 | 3.3 | -0.26 | -6.5 |  |  | keep collecting (4/30) |
| rlm+rlm_quiet | total | 15-10 | 60.0 | 47.3 | 12.7 | +3.65 | 14.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 11-8 | 57.9 | 46.7 | 11.2 | +1.91 | 10.1 |  |  | keep collecting (19/30) |
| rlm_quiet+rlm_ratio | total | 5-2 | 71.4 | 46.7 | 24.7 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| rlm_quiet+sharp_gap | total | 9-6 | 60.0 | 46.7 | 13.3 | +2.13 | 14.2 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | total | 7-3 | 70.0 | 46.7 | 23.3 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 19-7 | 73.1 | 52.3 | 20.8 | +10.34 | 39.8 |  |  | keep collecting (26/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 46.7 | 53.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 49.5 | 50.5 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 49.5 | 0.5 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.8 | 50.2 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 49.5 | 50.5 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 33-60-1 | 35.5 | -4.7 | -22.3 |  |
| rlm_quiet | close | pin $10-50k | 12-13 | 48.0 | 3.1 | -8.5 |  |
| rlm_quiet | close | pin $50k+ | 21-47-1 | 30.9 | -7.6 | -27.3 |  |
| pin_move | close | 40k+ bets | 99-92 | 51.8 | 2.5 | -2.3 |  |
| pin_move | close | pin $10-50k | 41-22 | 65.1 | 14.5 | 21.1 |  |
| pin_move | close | pin $50k+ | 56-69 | 44.8 | -3.9 | -14.7 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.2 | 24.4 |  |
| money_delta | close | 40k+ bets | 32-55 | 36.8 | -6.0 | -22.2 |  |
| money_delta | close | pin $10-50k | 10-19 | 34.5 | -12.6 | -33.9 |  |
| money_delta | close | pin $50k+ | 22-36 | 37.9 | -2.8 | -16.3 |  |
| pin_rlm | close | 40k+ bets | 13-29 | 31.0 | -6.8 | -37.3 |  |
| pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_rlm | close | pin $50k+ | 7-25 | 21.9 | -13.6 | -53.2 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -13.4 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -17.4 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -12.0 | -29.7 |  |
| follow_move | close | 40k+ bets | 160-155-1 | 50.8 | 0.9 | -4.6 |  |
| follow_move | close | pin $10-50k | 34-22 | 60.7 | 10.8 | 11.3 |  |
| follow_move | close | pin $50k+ | 74-85-1 | 46.5 | -3.4 | -11.8 |  |
| follow_move | close | pin limit <$10k | 52-48 | 52.0 | 2.1 | -1.9 |  |
| rlm | close | 40k+ bets | 37-68-1 | 35.2 | -5.3 | -22.9 |  |
| rlm | close | pin $10-50k | 14-15 | 48.3 | 3.1 | -8.1 |  |
| rlm | close | pin $50k+ | 23-53-1 | 30.3 | -8.5 | -28.5 |  |
| rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.7 | -35.1 |  |
| rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.8 | -50.4 |  |
| money_level | close | 40k+ bets | 165-106-1 | 60.9 | 3.3 | 5.1 |  |
| money_level | close | pin $10-50k | 54-36 | 60.0 | 5.8 | 8.7 |  |
| money_level | close | pin $50k+ | 111-70-1 | 61.3 | 2.1 | 3.4 |  |
| sharp_gap | close | 40k+ bets | 119-139-1 | 46.1 | -2.5 | -11.6 |  |
| sharp_gap | close | pin $10-50k | 42-43 | 49.4 | -0.9 | -7.7 |  |
| sharp_gap | close | pin $50k+ | 77-96-1 | 44.5 | -3.3 | -13.5 |  |
| money_moving | close | 40k+ bets | 99-133-1 | 42.7 | -6.4 | -19.1 |  |
| money_moving | close | pin $10-50k | 35-44 | 44.3 | -5.7 | -17.8 |  |
| money_moving | close | pin $50k+ | 64-89-1 | 41.8 | -6.8 | -19.8 |  |
| pin_value | close | 40k+ bets | 121-116 | 51.1 | 2.6 | -1.5 |  |
| pin_value | close | pin $10-50k | 26-23 | 53.1 | 4.2 | -0.4 |  |
| pin_value | close | pin $50k+ | 34-35 | 49.3 | 3.8 | 3.2 |  |
| pin_value | close | pin limit <$10k | 61-58 | 51.3 | 1.2 | -4.7 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 12.5 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 12.5 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 41-71-1 | 36.6 | 1.7 | -10.5 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.0 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 40-64-1 | 38.5 | 3.5 | -4.9 |  |
| follow_move+rlm | close | 40k+ bets | 37-68-1 | 35.2 | -5.3 | -22.9 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 33-60-1 | 35.5 | -4.7 | -22.3 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.7 | -35.1 |  |
| follow_move+sharp_gap | close | 40k+ bets | 55-62 | 47.0 | -1.7 | -11.9 |  |
| money_level+pin_value | close | 40k+ bets | 34-24 | 58.6 | 5.6 | 10.2 |  |
| rlm+rlm_quiet | close | 40k+ bets | 33-59-1 | 35.9 | -4.1 | -21.5 |  |
| rlm+rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.7 | -35.1 |  |
| rlm+sharp_gap | close | 40k+ bets | 20-41 | 32.8 | -9.2 | -33.3 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 9-22 | 29.0 | -8.2 | -40.1 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 16-32 | 33.3 | -8.0 | -33.3 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 13-29 | 31.0 | -7.7 | -35.1 |  |
| money_level+sharp_gap | close | 40k+ bets | 73-57-1 | 56.2 | 0.2 | 1.2 |  |
| consensus_gap+money_level | close | 40k+ bets | 15-10-1 | 60.0 | 11.8 | 20.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -13.4 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 64-35 | 64.6 | 5.8 | 9.4 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -13.9 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.7 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 18-40-1 | 31.0 | -2.6 | -23.6 |  |
| follow_move+pin_value | close | 40k+ bets | 24-19 | 55.8 | 9.4 | 11.2 |  |
| pin_value+rlm | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -22.8 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -22.8 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.8 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 27-29 | 48.2 | 1.8 | -10.2 |  |
| consensus_gap+follow_move | close | 40k+ bets | 16-30 | 34.8 | 2.1 | -12.9 |  |
| consensus_gap+rlm | close | 40k+ bets | 12-29 | 29.3 | -0.8 | -20.2 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 10-27 | 27.0 | -3.1 | -24.8 |  |
| consensus_gap+pin_value | close | 40k+ bets | 11-23 | 32.4 | -3.1 | -16.6 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-1 | 75.0 | 21.4 | 36.5 |  |
| book_lag+money_moving | close | 40k+ bets | 1-1 | 50.0 | 0.0 | -10.9 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.3 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 12-33 | 26.7 | -6.4 | -28.9 |  |
| money_moving+pin_value | close | 40k+ bets | 21-28 | 42.9 | -3.8 | -14.3 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -22.3 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 62-88 | 41.3 | -6.6 | -19.5 |  |
| follow_move+money_moving | close | 40k+ bets | 41-60-1 | 40.6 | -8.3 | -24.2 |  |
| money_moving+rlm | close | 40k+ bets | 17-40-1 | 29.8 | -11.7 | -38.4 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 13-31-1 | 29.5 | -11.2 | -39.9 |  |
| money_level+money_moving | close | 40k+ bets | 62-51 | 54.9 | -2.1 | -2.8 |  |
| money_level+pin_move | close | 40k+ bets | 54-27 | 66.7 | 8.8 | 14.4 |  |
| money_moving+pin_move | close | 40k+ bets | 46-54 | 46.0 | -2.5 | -14.2 |  |
| pin_move+pin_value | close | 40k+ bets | 29-30 | 49.2 | 3.7 | -2.9 |  |
| pin_move+sharp_gap | close | 40k+ bets | 51-56 | 47.7 | -0.2 | -10.2 |  |
| consensus_gap+pin_move | close | 40k+ bets | 13-27 | 32.5 | -1.0 | -18.7 |  |
| consensus_gap+money_delta | close | 40k+ bets | 8-11 | 42.1 | 12.8 | 13.3 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 4-17 | 19.0 | -10.3 | -56.6 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 5-14 | 26.3 | -3.0 | -36.7 |  |
| follow_move+money_delta | close | 40k+ bets | 14-25 | 35.9 | -7.0 | -25.4 |  |
| follow_move+pin_rlm | close | 40k+ bets | 12-24 | 33.3 | -5.0 | -32.4 |  |
| money_delta+money_level | close | 40k+ bets | 7-6 | 53.8 | 14.0 | 21.7 |  |
| money_delta+money_moving | close | 40k+ bets | 29-46 | 38.7 | -4.0 | -17.3 |  |
| money_delta+pin_rlm | close | 40k+ bets | 10-16 | 38.5 | -0.2 | -21.3 |  |
| money_delta+rlm | close | 40k+ bets | 13-23 | 36.1 | -6.6 | -24.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 10-14 | 41.7 | 2.3 | -11.0 |  |
| money_delta+sharp_gap | close | 40k+ bets | 26-41 | 38.8 | -3.3 | -16.1 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -21.1 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -21.1 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -21.1 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 12-23 | 34.3 | -4.6 | -30.9 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 12-22 | 35.3 | -3.9 | -26.2 |  |
| pin_rlm+rlm | close | 40k+ bets | 12-24 | 33.3 | -5.0 | -32.4 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -5.0 | -32.4 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 13-29 | 31.0 | -6.8 | -37.3 |  |
| follow_move+pin_move | close | 40k+ bets | 84-74 | 53.2 | 3.4 | 0.2 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 29-44 | 39.7 | -1.3 | -13.1 |  |
| money_delta+pin_move | close | 40k+ bets | 16-25 | 39.0 | -4.6 | -22.3 |  |
| money_delta+pin_value | close | 40k+ bets | 3-10 | 23.1 | -19.0 | -56.9 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 9-15 | 37.5 | -4.6 | -23.3 |  |
| pin_move+pin_rlm | close | 40k+ bets | 13-26 | 33.3 | -5.0 | -32.4 |  |
| pin_move+rlm | close | 40k+ bets | 32-50 | 39.0 | -2.6 | -15.6 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 12-22 | 35.3 | -3.6 | -28.4 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-10 | 16.7 | -19.6 | -68.8 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 9-18 | 33.3 | -3.0 | -31.2 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-7 | 22.2 | -14.9 | -58.4 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -17.5 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 7.1 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.3 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.3 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -57.1 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 28-20 | 58.3 | 4.5 | 8.0 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 53.3 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 14-13 | 51.9 | 3.0 | -2.3 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -17.4 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 14-7 | 66.7 | 13.7 | 25.7 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.3 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 21-6 | 77.8 | 22.7 | 39.1 |  |
| follow_move+sharp_gap | close | pin $10-50k | 19-16 | 54.3 | 4.3 | 0.3 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -38.0 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 21-26 | 44.7 | -5.2 | -15.6 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.3 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.7 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 15-14 | 51.7 | 2.3 | -4.9 |  |
| follow_move+rlm | close | pin $10-50k | 14-15 | 48.3 | 3.1 | -8.1 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 12-13 | 48.0 | 3.1 | -8.5 |  |
| money_moving+rlm | close | pin $10-50k | 9-8 | 52.9 | 7.9 | 0.6 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-6 | 53.8 | 9.3 | 2.5 |  |
| rlm+rlm_quiet | close | pin $10-50k | 12-13 | 48.0 | 3.1 | -8.5 |  |
| money_level+money_moving | close | pin $10-50k | 21-16 | 56.8 | 2.3 | 3.5 |  |
| money_level+pin_move | close | pin $10-50k | 24-7 | 77.4 | 23.1 | 42.0 |  |
| money_moving+pin_move | close | pin $10-50k | 22-15 | 59.5 | 8.9 | 10.3 |  |
| money_moving+pin_value | close | pin $10-50k | 10-11 | 47.6 | -2.3 | -10.1 |  |
| pin_move+pin_value | close | pin $10-50k | 17-12 | 58.6 | 9.1 | 10.7 |  |
| pin_move+sharp_gap | close | pin $10-50k | 22-17 | 56.4 | 6.5 | 6.6 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 9-16 | 36.0 | -11.1 | -31.0 |  |
| money_delta+sharp_gap | close | pin $10-50k | 8-12 | 40.0 | -6.8 | -23.5 |  |
| follow_move+money_delta | close | pin $10-50k | 7-6 | 53.8 | 8.4 | 2.8 |  |
| follow_move+pin_move | close | pin $10-50k | 32-17 | 65.3 | 14.9 | 21.1 |  |
| follow_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| follow_move+pin_value | close | pin $10-50k | 9-8 | 52.9 | 4.9 | 0.2 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| money_delta+pin_move | close | pin $10-50k | 7-8 | 46.7 | 0.7 | -10.9 |  |
| money_delta+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.8 | 27.2 |  |
| money_delta+pin_value | close | pin $10-50k | 1-7 | 12.5 | -33.7 | -76.1 |  |
| money_delta+rlm | close | pin $10-50k | 7-5 | 58.3 | 13.0 | 11.3 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 10.7 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.8 | 27.2 |  |
| money_moving+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 21.9 | 26.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.9 | 26.3 |  |
| pin_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_move+rlm | close | pin $10-50k | 14-11 | 56.0 | 9.7 | 6.6 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-9 | 57.1 | 10.9 | 8.9 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-3 | 40.0 | -3.3 | -25.2 |  |
| pin_rlm+rlm | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 12.9 | 8.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| pin_value+rlm | close | pin $10-50k | 4-7 | 36.4 | -9.4 | -31.6 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-7 | 36.4 | -9.4 | -31.6 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-3 | 40.0 | -3.3 | -25.2 |  |
| rlm+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| rlm+sharp_gap | close | pin $10-50k | 9-9 | 50.0 | 4.2 | -5.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-3 | 57.1 | 12.9 | 8.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 7-7 | 50.0 | 4.5 | -5.1 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 6-4 | 60.0 | 15.0 | 13.7 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 53.3 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 53.3 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 53.3 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 23-53-1 | 30.3 | -8.5 | -28.5 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 21-47-1 | 30.9 | -7.6 | -27.3 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.8 | -50.4 |  |
| follow_move+sharp_gap | close | pin $50k+ | 36-46 | 43.9 | -4.2 | -17.0 |  |
| money_level+pin_value | close | pin $50k+ | 20-17 | 54.1 | 1.0 | 1.4 |  |
| rlm+rlm_quiet | close | pin $50k+ | 21-46-1 | 31.3 | -6.8 | -26.3 |  |
| rlm+rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.8 | -50.4 |  |
| rlm+sharp_gap | close | pin $50k+ | 11-32 | 25.6 | -14.8 | -45.0 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 5-19 | 20.8 | -14.3 | -54.2 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 9-25 | 26.5 | -13.2 | -44.9 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 7-25 | 21.9 | -14.8 | -50.4 |  |
| consensus_gap+money_level | close | pin $50k+ | 14-10-1 | 58.3 | 11.1 | 19.8 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -12.0 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 43-29 | 59.7 | -0.5 | -1.8 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -13.9 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.3 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 17-37-1 | 31.5 | -1.7 | -20.4 |  |
| follow_move+pin_value | close | pin $50k+ | 12-11 | 52.2 | 7.3 | 9.5 |  |
| pin_value+rlm | close | pin $50k+ | 3-7 | 30.0 | -2.1 | -13.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 3-7 | 30.0 | -2.1 | -13.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 45-37-1 | 54.9 | -2.3 | -2.7 |  |
| consensus_gap+follow_move | close | pin $50k+ | 16-28 | 36.4 | 3.6 | -9.0 |  |
| consensus_gap+rlm | close | pin $50k+ | 12-27 | 30.8 | 0.7 | -16.1 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 10-25 | 28.6 | -1.6 | -20.5 |  |
| consensus_gap+pin_value | close | pin $50k+ | 11-20 | 35.5 | -0.6 | -8.5 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.3 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 13-16 | 44.8 | 0.7 | -17.6 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-1 | 75.0 | 21.4 | 36.5 |  |
| book_lag+money_moving | close | pin $50k+ | 1-1 | 50.0 | 0.0 | -10.9 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.3 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 12-30 | 28.6 | -4.7 | -23.8 |  |
| money_moving+pin_value | close | pin $50k+ | 11-17 | 39.3 | -4.8 | -17.5 |  |
| consensus_gap+pin_move | close | pin $50k+ | 13-26 | 33.3 | -0.3 | -16.6 |  |
| money_moving+pin_move | close | pin $50k+ | 24-39 | 38.1 | -9.2 | -28.5 |  |
| pin_move+pin_value | close | pin $50k+ | 11-18 | 37.9 | -3.3 | -19.5 |  |
| consensus_gap+money_delta | close | pin $50k+ | 8-10 | 44.4 | 15.1 | 19.6 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 4-16 | 20.0 | -9.3 | -54.4 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 5-13 | 27.8 | -1.6 | -33.2 |  |
| follow_move+money_delta | close | pin $50k+ | 7-19 | 26.9 | -14.7 | -39.5 |  |
| follow_move+money_moving | close | pin $50k+ | 26-46-1 | 36.1 | -12.6 | -31.9 |  |
| follow_move+pin_rlm | close | pin $50k+ | 6-20 | 23.1 | -12.7 | -50.1 |  |
| money_delta+money_level | close | pin $50k+ | 5-6 | 45.5 | 7.4 | 9.5 |  |
| money_delta+money_moving | close | pin $50k+ | 20-30 | 40.0 | -0.5 | -10.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 6-14 | 30.0 | -7.0 | -35.9 |  |
| money_delta+rlm | close | pin $50k+ | 6-18 | 25.0 | -16.5 | -42.8 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 6-12 | 33.3 | -4.6 | -23.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 18-29 | 38.3 | -1.7 | -13.0 |  |
| money_level+money_moving | close | pin $50k+ | 41-35 | 53.9 | -4.3 | -5.8 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 6-20 | 23.1 | -13.8 | -50.7 |  |
| money_moving+rlm | close | pin $50k+ | 8-32-1 | 20.0 | -20.1 | -54.6 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 6-19 | 24.0 | -13.1 | -45.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 41-62 | 39.8 | -7.3 | -21.4 |  |
| pin_rlm+rlm | close | pin $50k+ | 6-20 | 23.1 | -12.7 | -50.1 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 6-20 | 23.1 | -12.7 | -50.1 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 7-25 | 21.9 | -13.6 | -53.2 |  |
| follow_move+pin_move | close | pin $50k+ | 50-56 | 47.2 | -2.3 | -10.2 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 17-35 | 32.7 | -6.2 | -22.0 |  |
| money_delta+pin_move | close | pin $50k+ | 9-17 | 34.6 | -7.7 | -28.8 |  |
| money_delta+pin_value | close | pin $50k+ | 2-3 | 40.0 | 4.5 | -26.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 4-11 | 26.7 | -13.9 | -41.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 6-25-1 | 19.4 | -19.8 | -57.1 |  |
| pin_move+pin_rlm | close | pin $50k+ | 7-22 | 24.1 | -11.9 | -48.3 |  |
| pin_move+rlm | close | pin $50k+ | 18-39 | 31.6 | -7.9 | -25.3 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 6-18 | 25.0 | -11.3 | -45.9 |  |
| pin_move+sharp_gap | close | pin $50k+ | 29-39 | 42.6 | -4.0 | -19.9 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-7 | 0.0 | -31.3 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 5-15 | 25.0 | -8.6 | -45.1 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -29.3 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -17.5 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 7.1 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.5 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 30-20 | 60.0 | -0.1 | -2.7 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.3 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.3 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -57.1 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.2 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.2 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 50.5 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 6-11 | 35.3 | -11.8 | -32.3 | 0.06 |
| rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.8 | -14.8 | 0.28 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.4 | -45.2 | -0.21 |
| pin_move | early | <10k bets | 43-37 | 53.8 | 0.1 | 3.6 | 0.61 |
| pin_move | early | pin $10-50k | 10-8 | 55.6 | 2.4 | 4.3 | 0.01 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.7 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 33-28 | 54.1 | 0.6 | 5.0 | 0.71 |
| pin_rlm | early | <10k bets | 6-10 | 37.5 | 7.1 | 10.9 | 0.07 |
| pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.3 | -48.0 | 0.37 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 10.9 | 30.6 | -0.03 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.7 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.7 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 22-40 | 35.5 | -0.6 | -14.8 | -0.12 |
| pre_move | early | pin $10-50k | 5-8 | 38.5 | 1.4 | -16.5 | -1.05 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.3 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 16-27 | 37.2 | 1.7 | -6.7 | 0.2 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 7.1 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 30-29-1 | 50.8 | -0.7 | -2.8 | -0.3 |
| follow_move | early | pin $10-50k | 16-15 | 51.6 | -0.5 | -1.6 | -0.11 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 19.0 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 9-10-1 | 47.4 | -3.6 | -9.3 | -0.63 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm | early | <10k bets | 6-10 | 37.5 | -8.1 | -27.5 | 0.06 |
| rlm | early | pin $10-50k | 3-4 | 42.9 | -4.1 | -16.7 | 0.29 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-5 | 37.5 | -7.2 | -28.0 | -0.12 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 2-1 | 66.7 | 19.0 | 25.3 | 0.17 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.9 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.9 | -19.9 | -0.06 |
| money_level | early | <10k bets | 147-87-1 | 62.8 | 4.9 | 7.5 | -0.32 |
| money_level | early | pin $10-50k | 35-31 | 53.0 | -2.7 | -3.2 | -0.09 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.4 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 93-52-1 | 64.1 | 5.4 | 6.8 | -0.55 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.4 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.0 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 120-97 | 55.3 | 6.8 | 7.0 | 0.13 |
| sharp_gap | early | pin $10-50k | 32-31 | 50.8 | 0.8 | -3.3 | -0.47 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.0 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 75-57 | 56.8 | 9.1 | 11.3 | 0.29 |
| money_moving | early | <10k bets | 26-19 | 57.8 | 5.8 | 7.4 | -0.31 |
| money_moving | early | pin $10-50k | 10-6 | 62.5 | 9.8 | 21.2 | -0.15 |
| money_moving | early | pin limit <$10k | 12-11 | 52.2 | -0.5 | -7.3 | -0.42 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -19.0 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 18.4 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 66-63 | 51.2 | 3.2 | 1.5 | 0.38 |
| pin_value | early | pin $10-50k | 17-8 | 68.0 | 15.5 | 39.4 | 0.18 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.4 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 51-59 | 46.4 | -0.7 | -9.2 | 0.41 |
| book_lag | early | <10k bets | 13-8 | 61.9 | 15.4 | 34.7 | -1.45 |
| book_lag | early | pin $10-50k | 8-3 | 72.7 | 27.0 | 69.4 | -1.03 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.3 | -22.1 | -0.47 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.8 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.3 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 38-63-1 | 37.6 | 2.4 | -9.1 | 0.7 |
| consensus_gap | early | pin $10-50k | 14-14 | 50.0 | 8.3 | 10.2 | 1.21 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 17.9 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 19-43-1 | 30.6 | -2.0 | -18.7 | 0.24 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.8 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.2 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.7 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.7 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 7.1 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -53.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.5 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 1.9 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.1 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.7 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -46.7 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.1 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 20-15-1 | 57.1 | 2.6 | 8.9 | -0.42 |
| follow_move+money_moving | early | <10k bets | 6-4 | 60.0 | 4.4 | 11.9 | -0.56 |
| follow_move+pin_value | early | <10k bets | 6-2 | 75.0 | 19.6 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | <10k bets | 16-11 | 59.3 | 5.3 | 14.3 | -0.09 |
| money_level+money_moving | early | <10k bets | 17-10 | 63.0 | 6.7 | 14.1 | -0.67 |
| money_level+pin_value | early | <10k bets | 20-11 | 64.5 | 10.6 | 21.3 | -0.03 |
| money_level+sharp_gap | early | <10k bets | 84-45 | 65.1 | 9.7 | 18.1 | -0.11 |
| money_moving+pin_value | early | <10k bets | 8-5 | 61.5 | 10.9 | 16.9 | 0.15 |
| money_moving+sharp_gap | early | <10k bets | 15-8 | 65.2 | 13.1 | 23.1 | -0.36 |
| pin_value+sharp_gap | early | <10k bets | 24-19 | 55.8 | 9.3 | 13.1 | 0.52 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -14.5 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.3 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.3 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 6-10 | 37.5 | -8.1 | -27.5 | 0.06 |
| follow_move+rlm_quiet | early | <10k bets | 6-11 | 35.3 | -11.8 | -32.3 | 0.06 |
| rlm+rlm_quiet | early | <10k bets | 5-10 | 33.3 | -12.4 | -35.5 | 0.03 |
| pin_move+pin_value | early | <10k bets | 10-8 | 55.6 | 6.2 | 31.8 | 0.99 |
| consensus_gap+pin_move | early | <10k bets | 8-7 | 53.3 | 15.7 | 54.2 | 2.23 |
| consensus_gap+sharp_gap | early | <10k bets | 26-34 | 43.3 | 8.7 | -0.3 | 0.83 |
| pin_move+sharp_gap | early | <10k bets | 24-14 | 63.2 | 10.2 | 30.4 | 0.36 |
| consensus_gap+money_level | early | <10k bets | 15-4-1 | 78.9 | 27.8 | 43.2 | 0.98 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.0 | 56.3 | 0.32 |
| money_level+pre_move | early | <10k bets | 4-3 | 57.1 | 14.1 | 12.7 | -1.31 |
| pre_move+sharp_gap | early | <10k bets | 22-40 | 35.5 | -0.6 | -14.8 | -0.12 |
| consensus_gap+pin_value | early | <10k bets | 9-17 | 34.6 | -3.8 | -6.0 | 1.4 |
| money_level+pin_move | early | <10k bets | 30-17 | 63.8 | 2.9 | 6.7 | 0.41 |
| money_moving+pin_move | early | <10k bets | 3-3 | 50.0 | -2.4 | -5.3 | -1.0 |
| consensus_gap+pin_rlm | early | <10k bets | 5-10 | 33.3 | 4.0 | 5.3 | 0.01 |
| consensus_gap+pre_move | early | <10k bets | 11-27 | 28.9 | -0.4 | -16.9 | 0.07 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.3 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 6-10 | 37.5 | 7.1 | 10.9 | 0.07 |
| pin_rlm+sharp_gap | early | <10k bets | 6-10 | 37.5 | 7.1 | 10.9 | 0.07 |
| book_lag+money_level | early | <10k bets | 7-3 | 70.0 | 12.9 | 29.7 | -0.49 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.4 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-2 | 83.3 | 37.8 | 70.4 | -1.56 |
| money_moving+rlm_quiet | early | <10k bets | 2-1 | 66.7 | 19.0 | 27.8 | 0.33 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 42.9 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-11 | 26.7 | -8.2 | -27.3 | 1.26 |
| consensus_gap+money_moving | early | <10k bets | 3-2 | 60.0 | 22.4 | 16.2 | 1.72 |
| money_moving+pre_move | early | <10k bets | 3-1 | 75.0 | 37.0 | 47.6 | 1.23 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.3 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.7 | 114.0 | -0.75 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.0 | 115.5 | -2.7 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.7 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 19.0 | 25.3 | 0.17 |
| rlm+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 19.0 | 25.3 | 0.17 |
| rlm+sharp_gap | early | <10k bets | 2-1 | 66.7 | 19.0 | 25.3 | 0.17 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 2-1 | 66.7 | 19.0 | 25.3 | 0.17 |
| follow_move+pin_move | early | <10k bets | 7-9 | 43.8 | -11.6 | -16.4 | -0.69 |
| money_moving+rlm | early | <10k bets | 1-1 | 50.0 | 7.1 | 0.0 | 0.5 |
| pin_move+rlm | early | <10k bets | 1-2 | 33.3 | -19.0 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | <10k bets | 1-2 | 33.3 | -19.0 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | <10k bets | 5-3 | 62.5 | 31.0 | 95.9 | 1.1 |
| pin_move+pre_move | early | <10k bets | 5-3 | 62.5 | 31.0 | 95.9 | 1.1 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 45.7 | 83.7 | -0.58 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.4 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-4 | 73.3 | 17.4 | 38.4 | 0.17 |
| money_level+sharp_gap | early | pin $10-50k | 23-20 | 53.5 | -0.7 | -0.2 | -0.41 |
| pin_value+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 11.4 | 21.9 | 0.24 |
| money_level+pre_move | early | pin $10-50k | 2-2 | 50.0 | 6.0 | 2.8 | 0.1 |
| pre_move+sharp_gap | early | pin $10-50k | 5-8 | 38.5 | 1.4 | -16.5 | -1.05 |
| consensus_gap+pre_move | early | pin $10-50k | 3-4 | 42.9 | 13.5 | -3.1 | -0.07 |
| consensus_gap+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 26.1 | 27.8 | 0.27 |
| follow_move+money_level | early | pin $10-50k | 9-9 | 50.0 | -4.8 | -4.7 | -0.22 |
| follow_move+money_moving | early | pin $10-50k | 4-2 | 66.7 | 11.9 | 28.0 | -0.5 |
| follow_move+pin_value | early | pin $10-50k | 6-0 | 100.0 | 45.2 | 88.4 | 0.33 |
| follow_move+sharp_gap | early | pin $10-50k | 9-7 | 56.2 | 1.8 | 7.2 | -0.12 |
| money_level+money_moving | early | pin $10-50k | 4-4 | 50.0 | -5.4 | -4.2 | -0.69 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.3 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 4-3 | 57.1 | 4.0 | 12.0 | -0.3 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.4 | 115.6 | 0.78 |
| money_level+pin_move | early | pin $10-50k | 8-7 | 53.3 | -2.8 | -0.1 | -0.19 |
| money_moving+pin_move | early | pin $10-50k | 3-1 | 75.0 | 21.4 | 42.1 | -0.75 |
| follow_move+rlm | early | pin $10-50k | 3-4 | 42.9 | -4.1 | -16.7 | 0.29 |
| follow_move+rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.8 | -14.8 | 0.28 |
| rlm+rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -4.1 | -16.7 | 0.29 |
| book_lag+money_level | early | pin $10-50k | 4-2 | 66.7 | 14.2 | 30.7 | 0.07 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 24.8 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-2 | 75.0 | 28.3 | 52.1 | -1.61 |
| money_moving+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 91.6 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 42.9 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-2 | 80.0 | 27.1 | 52.1 | 1.77 |
| consensus_gap+pin_value | early | pin $10-50k | 5-3 | 62.5 | 14.1 | 50.0 | 0.61 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.7 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.7 | 109.8 | -2.6 |
| consensus_gap+money_moving | early | pin $10-50k | 2-0 | 100.0 | 56.8 | 97.1 | 1.95 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.3 | -48.0 | 0.37 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.7 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 70.7 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-3 | 25.0 | -4.3 | -48.0 | 0.37 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-3 | 25.0 | -4.3 | -48.0 | 0.37 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 4-5 | 44.4 | -11.1 | -16.0 | -0.78 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 42.9 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 5.7 | 11.7 | -1.36 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 42.9 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 42.9 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 49.8 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-2 | 33.3 | -19.0 | -37.9 | 4.93 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 | 0.0 |
| pin_value+pre_move | early | pin $10-50k | 0-2 | 0.0 | -36.1 | -100.0 | 1.65 |
| money_moving+rlm | early | pin $10-50k | 1-0 | 100.0 | 57.1 | 100.0 | 1.0 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.3 | -100.0 | 4.3 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 19.0 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.2 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.5 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 42.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.3 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.3 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.7 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.7 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 9-8 | 52.9 | 0.9 | -0.9 | -0.21 |
| money_level+sharp_gap | early | pin limit <$10k | 51-24 | 68.0 | 12.2 | 22.0 | -0.17 |
| pin_value+sharp_gap | early | pin limit <$10k | 15-15 | 50.0 | 6.3 | 5.1 | 0.64 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.2 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.3 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.3 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-5 | 37.5 | -7.2 | -28.0 | -0.12 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.4 | -45.2 | -0.21 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.4 | -45.2 | -0.21 |
| pin_move+pin_value | early | pin limit <$10k | 6-8 | 42.9 | -4.2 | 15.9 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 7-5 | 58.3 | 24.4 | 77.2 | 1.55 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 13-26 | 33.3 | 0.1 | -14.0 | 0.51 |
| money_level+money_moving | early | pin limit <$10k | 10-6 | 62.5 | 5.7 | 9.1 | -0.88 |
| pin_move+sharp_gap | early | pin limit <$10k | 18-9 | 66.7 | 14.8 | 42.1 | 0.81 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.2 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.9 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.4 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.9 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 16-27 | 37.2 | 1.7 | -6.7 | 0.2 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.7 | -30.9 | 1.75 |
| money_moving+sharp_gap | early | pin limit <$10k | 7-5 | 58.3 | 7.2 | 6.9 | -0.47 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.0 | 24.7 | -0.13 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-20 | 28.6 | -0.8 | -11.0 | 0.06 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.3 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 10.9 | 30.6 | -0.03 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 10.9 | 30.6 | -0.03 |
| money_moving+pin_value | early | pin limit <$10k | 3-3 | 50.0 | 4.6 | -5.6 | -0.17 |
| pin_value+pre_move | early | pin limit <$10k | 4-9 | 30.8 | -3.9 | -16.1 | 1.2 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 13.9 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 1-1 | 50.0 | 12.0 | -6.5 | 2.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-3 | 62.5 | 8.9 | 22.3 | 0.19 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.3 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 22-9 | 71.0 | 8.0 | 13.4 | 0.53 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.1 | -18.6 | 0.4 |
| follow_move+pin_move | early | pin limit <$10k | 3-4 | 42.9 | -12.2 | -17.0 | -0.57 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -57.1 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-2 | 33.3 | -19.0 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-2 | 33.3 | -19.0 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 39.6 | 123.9 | 1.26 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 39.6 | 123.9 | 1.26 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.5 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.6 | 81.8 | -2.3 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 42.9 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 56.8 | 103.5 | -1.2 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -1.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.7 | 120.0 | -3.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.7 | 120.0 | -3.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| rlm+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 57.1 | 92.6 | 0.5 |
