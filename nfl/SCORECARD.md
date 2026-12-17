# NFL scorecard

Generated 2026-12-17 14:42 UTC. 100 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 57 on or after it (forward).**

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
this sample ran **57.6% favourites** (n=99)
**55.0% overs** (n=100) and **71.0% moneyline favourites** (n=100) and **52.5% team-total overs** (n=200).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=57 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 6-7 | 46.2 | 48.8 | -2.6 | -1.42 | -10.9 | 0.15 | 38.5 | keep collecting (13/30) |
| pin_move | both | 33-26 | 55.9 | 50.2 | 5.8 | +8.17 | 13.9 | 0.21 | 40.7 | no edge shown yet |
| pin_rlm | both | 5-7 | 41.7 | 35.8 | 5.8 | +3.67 | 30.6 | 0.17 | 50.0 | keep collecting (12/30) |
| pre_move | both | 17-32 | 34.7 | 38.4 | -3.7 | -7.08 | -14.5 | -0.04 | 46.9 | DROP: below break-even |
| follow_move | both | 22-20-1 | 52.4 | 50.0 | 2.4 | +0.3 | 0.7 | -0.37 | 25.6 | no edge shown yet |
| rlm | both | 7-7 | 50.0 | 48.5 | 1.5 | -0.5 | -3.5 | 0.07 | 35.7 | keep collecting (14/30) |
| rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 102-67-1 | 60.4 | 56.6 | 3.7 | +5.65 | 3.3 | -0.18 | 38.8 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 80-75 | 51.6 | 48.1 | 3.5 | +2.62 | 1.7 | 0.14 | 45.8 | no edge shown yet |
| money_moving | both | 13-16 | 44.8 | 50.9 | -6.1 | -4.25 | -14.7 | -0.61 | 37.9 | keep collecting (29/30) |
| pin_value | both | 38-49 | 43.7 | 48.0 | -4.3 | -8.45 | -9.7 | 0.49 | 46.0 | DROP: below break-even |
| book_lag | both | 11-5 | 68.8 | 46.9 | 21.8 | +8.35 | 52.2 | -1.89 | 31.2 | keep collecting (16/30) |
| consensus_gap | both | 27-45-1 | 37.5 | 38.7 | -1.2 | -3.13 | -4.3 | 0.82 | 52.1 | DROP: below break-even |
| consensus_gap+money_level | both | 9-4-1 | 69.2 | 49.7 | 19.6 | +4.14 | 29.5 | 2.21 | 57.1 | keep collecting (13/30) |
| consensus_gap+pin_value | both | 7-10 | 41.2 | 40.8 | 0.4 | +3.7 | 21.8 | 1.53 | 47.1 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 18-27 | 40.0 | 38.4 | 1.6 | -1.27 | -2.8 | 0.79 | 53.3 | DROP: below break-even |
| follow_move+rlm | both | 7-7 | 50.0 | 48.5 | 1.5 | -0.5 | -3.5 | 0.07 | 35.7 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 6-7 | 46.2 | 48.8 | -2.6 | -1.42 | -10.9 | 0.15 | 38.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 10-10 | 50.0 | 51.9 | -1.9 | -1.38 | -6.9 | 0.03 | 35.0 | keep collecting (20/30) |
| money_level+sharp_gap | both | 51-32 | 61.4 | 54.5 | 6.9 | +9.75 | 11.7 | 0.05 | 44.6 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 12-18 | 40.0 | 45.7 | -5.7 | -4.16 | -13.9 | 0.46 | 50.0 | no edge shown yet |
| rlm+rlm_quiet | both | 6-6 | 50.0 | 48.5 | 1.5 | -0.42 | -3.5 | 0.12 | 33.3 | keep collecting (12/30) |
| money_level+pin_move | both | 19-15 | 55.9 | 56.8 | -0.9 | -2.04 | -6.0 | -0.19 | 38.2 | no edge shown yet |
| pre_move+sharp_gap | both | 17-32 | 34.7 | 38.4 | -3.7 | -7.08 | -14.5 | -0.04 | 46.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 9-22 | 29.0 | 35.1 | -6.1 | -4.62 | -14.9 | 0.03 | 45.2 | DROP: below break-even |
| pin_value+pre_move | both | 3-10 | 23.1 | 39.5 | -16.4 | -4.0 | -30.7 | 0.83 | 61.5 | keep collecting (13/30) |
| follow_move+money_level | both | 12-9-1 | 57.1 | 50.9 | 6.2 | +2.08 | 9.4 | -0.59 | 22.7 | keep collecting (21/30) |
| follow_move+pin_move | both | 7-7 | 50.0 | 51.0 | -1.0 | -0.58 | -4.1 | -0.79 | 7.1 | keep collecting (14/30) |
| follow_move+sharp_gap | both | 8-7 | 53.3 | 50.6 | 2.7 | +0.3 | 2.0 | -0.47 | 33.3 | keep collecting (15/30) |
| pin_move+sharp_gap | both | 17-12 | 58.6 | 49.7 | 8.9 | +8.18 | 28.2 | 0.01 | 48.3 | keep collecting (29/30) |
| book_lag+money_level | both | 6-2 | 75.0 | 53.0 | 22.0 | +3.1 | 38.7 | -0.11 | 37.5 | keep collecting (8/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.9 | 49.1 | +3.32 | 82.9 | -0.72 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 51.8 | -1.8 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 3-1 | 75.0 | 50.9 | 24.1 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 36.2 | 26.3 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 36.2 | 26.3 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_rlm+pre_move | both | 5-7 | 41.7 | 35.8 | 5.8 | +3.67 | 30.6 | 0.17 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-7 | 41.7 | 35.8 | 5.8 | +3.67 | 30.6 | 0.17 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 4-7 | 36.4 | 35.1 | 1.3 | +2.72 | 24.7 | 0.1 | 45.5 | keep collecting (11/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 35.1 | -10.1 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 37.5 | 34.0 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 38.4 | 61.6 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-1 | 88.9 | 44.4 | 44.5 | +7.5 | 83.3 | -1.73 | 22.2 | keep collecting (9/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.6 | 52.4 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 7-5 | 58.3 | 46.4 | 12.0 | +6.08 | 50.7 | 1.23 | 50.0 | keep collecting (12/30) |
| consensus_gap+pin_move | both | 8-7 | 53.3 | 39.3 | 14.0 | +8.74 | 58.3 | 2.13 | 66.7 | keep collecting (15/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 7-9 | 43.8 | 54.8 | -11.0 | -2.77 | -17.3 | -0.79 | 37.5 | keep collecting (16/30) |
| money_moving+sharp_gap | both | 9-8 | 52.9 | 50.7 | 2.2 | -0.02 | -0.1 | -0.21 | 47.1 | keep collecting (17/30) |
| follow_move+money_moving | both | 4-2 | 66.7 | 50.6 | 16.1 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| money_moving+pin_move | both | 2-4 | 33.3 | 53.4 | -20.0 | -2.27 | -37.8 | -0.77 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.9 | -12.4 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 1-3 | 25.0 | 42.5 | -17.5 | -2.14 | -53.4 | 0.15 | 50.0 | keep collecting (4/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 2-0 | 100.0 | 43.4 | 56.6 | +2.11 | 105.5 | 1.7 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_moving+pre_move | both | 1-3 | 25.0 | 41.7 | -16.7 | -2.13 | -53.2 | 0.85 | 75.0 | keep collecting (4/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 35.1 | 64.9 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 6-7 | 46.2 | 48.8 | -2.6 | -1.42 | -10.9 | 0.15 | 38.5 | keep collecting (13/30) |
| pin_move | moneyline | 15-10 | 60.0 | 50.6 | 9.4 | +7.87 | 31.5 | 0.84 | 56.0 | keep collecting (25/30) |
| pin_move | spread | 11-8 | 57.9 | 50.7 | 7.2 | +1.94 | 10.2 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move | total | 7-8 | 46.7 | 48.8 | -2.1 | -1.63 | -10.9 | -0.27 | 33.3 | keep collecting (15/30) |
| pin_rlm | moneyline | 4-7 | 36.4 | 35.1 | 1.3 | +2.72 | 24.7 | 0.1 | 45.5 | keep collecting (11/30) |
| pin_rlm | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 10-22 | 31.2 | 35.1 | -3.8 | -3.42 | -10.7 | -0.37 | 43.8 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 6-9 | 40.0 | 43.9 | -3.9 | -3.53 | -23.5 | 0.73 | 60.0 | keep collecting (15/30) |
| follow_move | spread | 22-20-1 | 52.4 | 50.0 | 2.4 | +0.3 | 0.7 | -0.37 | 25.6 | no edge shown yet |
| rlm | spread | 7-7 | 50.0 | 48.5 | 1.5 | -0.5 | -3.5 | 0.07 | 35.7 | keep collecting (14/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 40-17 | 70.2 | 63.9 | 6.3 | -0.62 | -1.1 | -0.01 | 47.4 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 32-23-1 | 58.2 | 51.0 | 7.2 | +5.63 | 10.0 | -0.08 | 33.9 | no edge shown yet |
| money_level | total | 30-27 | 52.6 | 54.8 | -2.2 | +0.64 | 1.1 | -0.44 | 35.1 | no edge shown yet |
| sharp_gap | moneyline | 22-30 | 42.3 | 44.3 | -2.0 | -4.53 | -8.7 | 0.06 | 48.1 | no edge shown yet |
| sharp_gap | spread | 28-21 | 57.1 | 50.4 | 6.7 | +3.81 | 7.8 | -0.08 | 38.8 | no edge shown yet |
| sharp_gap | total | 30-24 | 55.6 | 49.8 | 5.8 | +3.34 | 6.2 | 0.43 | 50.0 | no edge shown yet |
| money_moving | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 | -0.53 | 50.0 | keep collecting (4/30) |
| money_moving | spread | 8-4 | 66.7 | 50.6 | 16.1 | +3.24 | 27.0 | -0.21 | 41.7 | keep collecting (12/30) |
| money_moving | total | 5-8 | 38.5 | 51.4 | -13.0 | -3.49 | -26.8 | -1.0 | 30.8 | keep collecting (13/30) |
| pin_value | moneyline | 3-8 | 27.3 | 35.1 | -7.8 | +2.3 | 20.9 | 2.14 | 54.5 | keep collecting (11/30) |
| pin_value | spread | 11-5 | 68.8 | 51.1 | 17.6 | +4.57 | 28.6 | 0.31 | 37.5 | keep collecting (16/30) |
| pin_value | total | 7-15 | 31.8 | 47.2 | -15.4 | -8.87 | -40.3 | 0.14 | 45.5 | keep collecting (22/30) |
| pin_value | tt_away | 7-8 | 46.7 | 51.1 | -4.4 | -2.24 | -14.9 | 0.33 | 40.0 | keep collecting (15/30) |
| pin_value | tt_home | 10-13 | 43.5 | 50.7 | -7.2 | -4.21 | -18.3 | 0.26 | 52.2 | keep collecting (23/30) |
| book_lag | moneyline | 6-4 | 60.0 | 44.0 | 16.0 | +4.97 | 49.7 | -3.08 | 30.0 | keep collecting (10/30) |
| book_lag | spread | 5-1 | 83.3 | 51.8 | 31.5 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 18-39 | 31.6 | 35.6 | -4.0 | -4.73 | -8.3 | 1.0 | 52.6 | DROP: below break-even |
| consensus_gap | spread | 9-6-1 | 60.0 | 50.4 | 9.6 | +1.6 | 10.0 | 0.19 | 50.0 | keep collecting (15/30) |
| consensus_gap+pin_value | moneyline | 3-8 | 27.3 | 35.1 | -7.8 | +2.3 | 20.9 | 2.14 | 54.5 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 9-22 | 29.0 | 35.1 | -6.1 | -4.62 | -14.9 | 0.03 | 45.2 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 11-24 | 31.4 | 35.1 | -3.7 | -4.18 | -11.9 | 0.77 | 48.6 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-6 | 14.3 | 35.1 | -20.8 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pin_value+sharp_gap | moneyline | 1-6 | 14.3 | 35.1 | -20.8 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 10-22 | 31.2 | 35.1 | -3.8 | -3.42 | -10.7 | -0.37 | 43.8 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.0 | 11.7 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 8-5 | 61.5 | 64.9 | -3.4 | -2.01 | -15.5 | 0.38 | 53.8 | keep collecting (13/30) |
| consensus_gap+pin_rlm | moneyline | 4-7 | 36.4 | 35.1 | 1.3 | +2.72 | 24.7 | 0.1 | 45.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 35.1 | -10.1 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 4-7 | 36.4 | 35.1 | 1.3 | +2.72 | 24.7 | 0.1 | 45.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 4-7 | 36.4 | 35.1 | 1.3 | +2.72 | 24.7 | 0.1 | 45.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 35.1 | 31.6 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 35.1 | 64.9 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 35.1 | 64.9 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 12-6 | 66.7 | 61.6 | 5.1 | +0.65 | 3.6 | 0.28 | 55.6 | keep collecting (18/30) |
| pin_move+sharp_gap | moneyline | 9-6 | 60.0 | 49.0 | 11.0 | +7.04 | 46.9 | 0.19 | 53.3 | keep collecting (15/30) |
| consensus_gap+pin_move | moneyline | 7-6 | 53.8 | 37.4 | 16.5 | +8.88 | 68.3 | 2.22 | 61.5 | keep collecting (13/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 35.1 | 22.1 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 35.1 | 22.1 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 35.1 | 64.9 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 2-1 | 66.7 | 45.0 | 21.6 | +1.2 | 40.1 | 9.67 | 100.0 | keep collecting (3/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 35.1 | 31.6 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 | 0.55 | 50.0 | keep collecting (2/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 35.1 | 64.9 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 64.9 | -64.9 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 64.9 | -64.9 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-0 | 100.0 | 35.1 | 64.9 | +1.24 | 124.0 | 3.4 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 | 2.4 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 | 2.4 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-3-1 | 70.0 | 51.1 | 18.9 | +2.93 | 26.7 | 0.18 | 45.5 | keep collecting (10/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 51.2 | 15.5 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.91 | 29.1 | 0.85 | 70.0 | keep collecting (10/30) |
| follow_move+rlm | spread | 7-7 | 50.0 | 48.5 | 1.5 | -0.5 | -3.5 | 0.07 | 35.7 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-7 | 46.2 | 48.8 | -2.6 | -1.42 | -10.9 | 0.15 | 38.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-4 | 69.2 | 51.5 | 17.7 | +3.79 | 29.1 | 0.42 | 38.5 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 21-13 | 61.8 | 51.1 | 10.7 | +5.69 | 16.7 | -0.03 | 38.2 | no edge shown yet |
| pin_value+sharp_gap | spread | 7-4 | 63.6 | 51.1 | 12.5 | +2.09 | 19.0 | 0.18 | 36.4 | keep collecting (11/30) |
| rlm+rlm_quiet | spread | 6-6 | 50.0 | 48.5 | 1.5 | -0.42 | -3.5 | 0.12 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | spread | 12-9-1 | 57.1 | 50.9 | 6.2 | +2.08 | 9.4 | -0.59 | 22.7 | keep collecting (21/30) |
| follow_move+pin_move | spread | 7-7 | 50.0 | 51.0 | -1.0 | -0.58 | -4.1 | -0.79 | 7.1 | keep collecting (14/30) |
| follow_move+sharp_gap | spread | 8-7 | 53.3 | 50.6 | 2.7 | +0.3 | 2.0 | -0.47 | 33.3 | keep collecting (15/30) |
| money_level+pin_move | spread | 7-7 | 50.0 | 51.3 | -1.3 | -0.67 | -4.8 | -0.46 | 21.4 | keep collecting (14/30) |
| pin_move+sharp_gap | spread | 5-4 | 55.6 | 51.4 | 4.2 | +0.47 | 5.2 | -0.72 | 22.2 | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 51.8 | -1.8 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 50.9 | 24.1 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 51.8 | 28.2 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 51.8 | 28.2 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 51.8 | 23.2 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 51.8 | -1.8 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 4-3 | 57.1 | 51.8 | 5.4 | +0.54 | 7.8 | -0.14 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 5-2 | 71.4 | 51.3 | 20.2 | +2.42 | 34.6 | -0.29 | 42.9 | keep collecting (7/30) |
| follow_move+money_moving | spread | 4-2 | 66.7 | 50.6 | 16.1 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 51.8 | 14.9 | +0.73 | 24.4 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 51.8 | 14.9 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 4-3 | 57.1 | 52.6 | 4.5 | +0.64 | 9.1 | -0.71 | 42.9 | keep collecting (7/30) |
| pre_move+sharp_gap | total | 6-9 | 40.0 | 43.9 | -3.9 | -3.53 | -23.5 | 0.73 | 60.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 18-13 | 58.1 | 54.2 | 3.9 | +3.41 | 11.0 | 0.0 | 45.2 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 43.9 | -3.9 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 4-8 | 33.3 | 46.9 | -13.6 | -4.55 | -38.0 | 0.25 | 58.3 | keep collecting (12/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 48.8 | 11.2 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 2-3 | 40.0 | 48.8 | -8.8 | -1.22 | -24.4 | 0.0 | 20.0 | keep collecting (5/30) |
| money_level+pin_value | total | 1-6 | 14.3 | 52.6 | -38.3 | -5.17 | -73.8 | -0.71 | 28.6 | keep collecting (7/30) |
| money_level+money_moving | total | 3-5 | 37.5 | 56.1 | -18.6 | -2.31 | -28.9 | -1.5 | 25.0 | keep collecting (8/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.8 | -28.8 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 4-5 | 44.4 | 52.0 | -7.6 | -1.44 | -16.0 | -0.44 | 44.4 | keep collecting (9/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 43.9 | -10.5 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-38-1 | 44.9 | 43.0 | 1.9 | -1.11 | -1.6 |  |  | no edge shown yet |
| pin_move | both | 73-63 | 53.7 | 48.9 | 4.8 | +4.88 | 3.6 |  |  | no edge shown yet |
| money_delta | both | 24-35 | 40.7 | 44.6 | -3.9 | -8.18 | -13.9 |  |  | DROP: below break-even |
| pin_rlm | both | 12-20 | 37.5 | 41.6 | -4.1 | -7.3 | -22.8 |  |  | DROP: below break-even |
| pre_move | both | 1-3 | 25.0 | 38.4 | -13.4 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 117-101-1 | 53.7 | 49.5 | 4.1 | +4.42 | 2.0 |  |  | no edge shown yet |
| rlm | both | 33-41-1 | 44.6 | 43.3 | 1.3 | -2.37 | -3.2 |  |  | no edge shown yet |
| rlm_ratio | both | 11-18 | 37.9 | 41.7 | -3.8 | -6.3 | -21.7 |  |  | keep collecting (29/30) |
| money_level | both | 100-69-1 | 59.2 | 55.7 | 3.5 | +4.44 | 2.6 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 74-80-1 | 48.1 | 48.4 | -0.4 | -8.66 | -5.6 |  |  | no edge shown yet |
| money_moving | both | 72-86-1 | 45.6 | 50.8 | -5.2 | -20.34 | -12.8 |  |  | DROP: below break-even |
| pin_value | both | 65-79 | 45.1 | 49.1 | -4.0 | -15.2 | -10.6 |  |  | DROP: below break-even |
| consensus_gap | both | 25-45-1 | 35.7 | 38.0 | -2.3 | -3.77 | -5.3 |  |  | DROP: below break-even |
| follow_move+money_level | both | 42-20 | 67.7 | 56.6 | 11.1 | +9.09 | 14.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 33-36-1 | 47.8 | 50.4 | -2.6 | -7.75 | -11.1 |  |  | no edge shown yet |
| money_level+money_moving | both | 44-37 | 54.3 | 56.2 | -1.9 | -2.96 | -3.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 10-19 | 34.5 | 45.2 | -10.7 | -10.11 | -34.9 |  |  | keep collecting (29/30) |
| money_moving+pin_move | both | 34-35 | 49.3 | 49.2 | 0.1 | -4.53 | -6.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 47-55 | 46.1 | 49.5 | -3.4 | -10.25 | -10.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 38-36 | 51.4 | 47.8 | 3.5 | -1.31 | -1.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 11-17 | 39.3 | 36.2 | 3.1 | +1.07 | 3.8 |  |  | keep collecting (28/30) |
| consensus_gap+rlm | both | 9-16 | 36.0 | 35.1 | 0.9 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_quiet | both | 9-15 | 37.5 | 35.1 | 2.4 | +1.32 | 5.5 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_ratio | both | 3-10 | 23.1 | 35.1 | -12.0 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | both | 11-28-1 | 28.2 | 36.7 | -8.5 | -10.51 | -26.3 |  |  | DROP: below break-even |
| follow_move+rlm | both | 33-41-1 | 44.6 | 43.3 | 1.3 | -2.37 | -3.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 31-38-1 | 44.9 | 43.0 | 1.9 | -1.11 | -1.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 11-18 | 37.9 | 41.7 | -3.8 | -6.3 | -21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 40-34 | 54.1 | 48.3 | 5.7 | +1.57 | 2.1 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 31-37-1 | 45.6 | 42.9 | 2.7 | -0.11 | -0.2 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 11-18 | 37.9 | 41.7 | -3.8 | -6.3 | -21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 18-24 | 42.9 | 43.8 | -1.0 | -5.73 | -13.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 9-15 | 37.5 | 40.7 | -3.2 | -5.05 | -21.0 |  |  | keep collecting (24/30) |
| rlm_quiet+sharp_gap | both | 16-20 | 44.4 | 43.3 | 1.2 | -3.47 | -9.6 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 11-18 | 37.9 | 41.7 | -3.8 | -6.3 | -21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 64-51 | 55.7 | 49.1 | 6.5 | +9.2 | 8.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 11-15 | 42.3 | 42.1 | 0.2 | -3.3 | -12.7 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | both | 11-14 | 44.0 | 43.1 | 0.9 | -2.62 | -10.5 |  |  | keep collecting (25/30) |
| money_moving+rlm | both | 15-21-1 | 41.7 | 45.0 | -3.4 | -5.95 | -16.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 13-18-1 | 41.9 | 44.7 | -2.8 | -4.69 | -14.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 10-13 | 43.5 | 43.0 | 0.4 | -2.62 | -11.4 |  |  | keep collecting (23/30) |
| pin_move+pin_rlm | both | 12-19 | 38.7 | 41.8 | -3.1 | -6.31 | -20.3 |  |  | DROP: below break-even |
| pin_move+rlm | both | 29-33 | 46.8 | 43.7 | 3.1 | +0.92 | 1.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 27-30 | 47.4 | 43.4 | 4.0 | +2.18 | 3.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 11-15 | 42.3 | 42.1 | 0.2 | -3.3 | -12.7 |  |  | keep collecting (26/30) |
| pin_rlm+rlm | both | 11-15 | 42.3 | 42.1 | 0.2 | -3.3 | -12.7 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_quiet | both | 9-12 | 42.9 | 41.1 | 1.7 | -2.04 | -9.7 |  |  | keep collecting (21/30) |
| pin_rlm+rlm_ratio | both | 11-15 | 42.3 | 42.1 | 0.2 | -3.3 | -12.7 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | both | 12-20 | 37.5 | 41.6 | -4.1 | -7.3 | -22.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 35-17 | 67.3 | 55.5 | 11.9 | +8.69 | 16.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 41-33-1 | 55.4 | 54.2 | 1.2 | +2.31 | 3.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 9-20 | 31.0 | 36.7 | -5.7 | -4.55 | -15.7 |  |  | keep collecting (29/30) |
| pin_move+pin_value | both | 16-18 | 47.1 | 45.8 | 1.2 | -1.14 | -3.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 11-15 | 42.3 | 45.2 | -2.9 | -3.68 | -14.1 |  |  | keep collecting (26/30) |
| money_delta+pin_move | both | 13-16 | 44.8 | 44.9 | -0.1 | -2.82 | -9.7 |  |  | keep collecting (29/30) |
| money_delta+rlm | both | 11-14 | 44.0 | 45.1 | -1.1 | -2.68 | -10.7 |  |  | keep collecting (25/30) |
| money_delta+rlm_quiet | both | 9-12 | 42.9 | 44.6 | -1.7 | -2.42 | -11.5 |  |  | keep collecting (21/30) |
| money_delta+sharp_gap | both | 19-22 | 46.3 | 43.6 | 2.7 | +0.27 | 0.7 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 5-8 | 38.5 | 35.1 | 3.4 | +1.31 | 10.1 |  |  | keep collecting (13/30) |
| consensus_gap+money_moving | both | 6-21 | 22.2 | 37.3 | -15.1 | -7.89 | -29.2 |  |  | keep collecting (27/30) |
| consensus_gap+pin_rlm | both | 3-12 | 20.0 | 35.1 | -15.1 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | both | 7-17 | 29.2 | 39.1 | -9.9 | -3.43 | -14.3 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 21-28 | 42.9 | 44.6 | -1.8 | -3.87 | -7.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-9 | 50.0 | 42.3 | 7.7 | +0.6 | 3.3 |  |  | keep collecting (18/30) |
| money_delta+pin_value | both | 2-8 | 20.0 | 42.5 | -22.5 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 10-21 | 32.3 | 46.6 | -14.3 | -9.3 | -30.0 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-7 | 12.5 | 37.8 | -25.3 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 38.4 | -13.4 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 19-18 | 51.4 | 51.6 | -0.3 | -1.12 | -3.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 9-10-1 | 47.4 | 45.3 | 2.1 | +0.49 | 2.5 |  |  | keep collecting (19/30) |
| follow_move+pin_value | both | 13-11 | 54.2 | 46.5 | 7.7 | +3.15 | 13.1 |  |  | keep collecting (24/30) |
| pin_value+rlm | both | 4-6 | 40.0 | 38.6 | 1.4 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | both | 4-6 | 40.0 | 38.6 | 1.4 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 8-8 | 50.0 | 43.0 | 7.0 | +0.6 | 3.7 |  |  | keep collecting (16/30) |
| pin_value+rlm_ratio | both | 1-3 | 25.0 | 37.3 | -12.3 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_delta+money_level | both | 4-1 | 80.0 | 39.5 | 40.5 | +4.5 | 90.0 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.5 | 10.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.5 | 10.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.5 | 10.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 9-16 | 36.0 | 36.3 | -0.3 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 9-14-1 | 39.1 | 49.0 | -9.9 | -5.33 | -22.2 |  |  | keep collecting (23/30) |
| rlm_quiet | total | 13-8 | 61.9 | 44.4 | 17.5 | +3.91 | 18.6 |  |  | keep collecting (21/30) |
| pin_move | moneyline | 19-26 | 42.2 | 47.7 | -5.5 | -7.61 | -16.9 |  |  | no edge shown yet |
| pin_move | spread | 19-26 | 42.2 | 50.0 | -7.7 | -8.31 | -18.5 |  |  | no edge shown yet |
| pin_move | total | 35-10 | 77.8 | 49.0 | 28.7 | +21.81 | 48.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 44.7 | -44.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 5-10 | 33.3 | 39.1 | -5.7 | -0.69 | -4.6 |  |  | keep collecting (15/30) |
| money_delta | spread | 9-10 | 47.4 | 48.6 | -1.2 | -1.58 | -8.3 |  |  | keep collecting (19/30) |
| money_delta | total | 10-15 | 40.0 | 44.8 | -4.8 | -5.91 | -23.6 |  |  | keep collecting (25/30) |
| pin_rlm | moneyline | 3-13 | 18.8 | 37.0 | -18.2 | -8.58 | -53.6 |  |  | keep collecting (16/30) |
| pin_rlm | spread | 4-5 | 44.4 | 48.2 | -3.8 | -1.19 | -13.2 |  |  | keep collecting (9/30) |
| pin_rlm | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pre_move | moneyline | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 26-28 | 48.1 | 50.6 | -2.4 | -5.38 | -10.0 |  |  | no edge shown yet |
| follow_move | spread | 23-26-1 | 46.9 | 50.1 | -3.2 | -4.59 | -9.2 |  |  | no edge shown yet |
| follow_move | total | 31-12 | 72.1 | 48.7 | 23.4 | +16.3 | 37.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 19-14 | 57.6 | 48.6 | 9.0 | +3.05 | 9.2 |  |  | no edge shown yet |
| follow_move | tt_home | 18-21 | 46.2 | 49.1 | -2.9 | -4.94 | -12.7 |  |  | no edge shown yet |
| rlm | moneyline | 9-18 | 33.3 | 37.3 | -4.0 | -1.68 | -6.2 |  |  | keep collecting (27/30) |
| rlm | spread | 9-14-1 | 39.1 | 49.1 | -10.0 | -5.33 | -22.2 |  |  | keep collecting (23/30) |
| rlm | total | 15-9 | 62.5 | 44.4 | 18.1 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| rlm_ratio | moneyline | 3-11 | 21.4 | 37.2 | -15.8 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| rlm_ratio | total | 5-3 | 62.5 | 43.9 | 18.6 | +1.46 | 18.3 |  |  | keep collecting (8/30) |
| money_level | moneyline | 40-17 | 70.2 | 61.2 | 8.9 | +2.29 | 4.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 27-28-1 | 49.1 | 50.9 | -1.9 | -3.88 | -6.9 |  |  | no edge shown yet |
| money_level | total | 33-24 | 57.9 | 54.6 | 3.3 | +6.03 | 10.6 |  |  | no edge shown yet |
| sharp_gap | moneyline | 18-34 | 34.6 | 44.8 | -10.2 | -14.3 | -27.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 26-23-1 | 53.1 | 50.1 | 3.0 | +1.2 | 2.4 |  |  | no edge shown yet |
| sharp_gap | total | 30-23 | 56.6 | 50.3 | 6.3 | +4.44 | 8.4 |  |  | no edge shown yet |
| money_moving | moneyline | 22-31 | 41.5 | 52.0 | -10.5 | -11.08 | -20.9 |  |  | DROP: below break-even |
| money_moving | spread | 20-31-1 | 39.2 | 49.6 | -10.4 | -12.39 | -23.8 |  |  | DROP: below break-even |
| money_moving | total | 30-24 | 55.6 | 50.7 | 4.9 | +3.14 | 5.8 |  |  | no edge shown yet |
| pin_value | moneyline | 4-14 | 22.2 | 35.1 | -12.9 | -3.03 | -16.8 |  |  | keep collecting (18/30) |
| pin_value | spread | 12-14 | 46.2 | 50.5 | -4.4 | -3.42 | -13.1 |  |  | keep collecting (26/30) |
| pin_value | total | 14-12 | 53.8 | 50.9 | 2.9 | +0.33 | 1.3 |  |  | keep collecting (26/30) |
| pin_value | tt_away | 15-22 | 40.5 | 51.3 | -10.7 | -9.02 | -24.4 |  |  | no edge shown yet |
| pin_value | tt_home | 20-17 | 54.1 | 51.6 | 2.5 | -0.06 | -0.2 |  |  | no edge shown yet |
| consensus_gap | moneyline | 20-37 | 35.1 | 35.1 | 0.0 | -0.11 | -0.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 5-8-1 | 38.5 | 51.0 | -12.5 | -3.67 | -26.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | moneyline | 9-17 | 34.6 | 35.1 | -0.5 | -0.68 | -2.6 |  |  | keep collecting (26/30) |
| consensus_gap+rlm | moneyline | 9-16 | 36.0 | 35.1 | 0.9 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_quiet | moneyline | 9-15 | 37.5 | 35.1 | 2.4 | +1.32 | 5.5 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_ratio | moneyline | 3-10 | 23.1 | 35.1 | -12.0 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| consensus_gap+sharp_gap | moneyline | 10-25 | 28.6 | 35.1 | -6.5 | -8.4 | -24.0 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 9-18 | 33.3 | 37.3 | -4.0 | -1.68 | -6.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 9-16 | 36.0 | 36.3 | -0.3 | +0.32 | 1.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 3-11 | 21.4 | 37.2 | -15.8 | -6.58 | -47.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 8-14 | 36.4 | 45.9 | -9.6 | -7.76 | -35.3 |  |  | keep collecting (22/30) |
| money_level+money_moving | moneyline | 18-13 | 58.1 | 61.1 | -3.0 | -2.43 | -7.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 9-16 | 36.0 | 36.3 | -0.3 | +0.32 | 1.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-11 | 21.4 | 37.2 | -15.8 | -6.58 | -47.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-12 | 20.0 | 39.1 | -19.1 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| rlm_quiet+rlm_ratio | moneyline | 3-9 | 25.0 | 35.1 | -10.1 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | moneyline | 3-10 | 23.1 | 37.4 | -14.3 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| rlm_ratio+sharp_gap | moneyline | 3-11 | 21.4 | 37.2 | -15.8 | -6.58 | -47.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 8-18 | 30.8 | 35.1 | -4.3 | -3.44 | -13.2 |  |  | keep collecting (26/30) |
| follow_move+pin_move | moneyline | 18-20 | 47.4 | 48.4 | -1.1 | -2.02 | -5.3 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 11-9 | 55.0 | 57.5 | -2.5 | -1.02 | -5.1 |  |  | keep collecting (20/30) |
| money_moving+sharp_gap | moneyline | 11-24 | 31.4 | 47.9 | -16.4 | -12.11 | -34.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+rlm | moneyline | 8-14 | 36.4 | 37.8 | -1.4 | +0.56 | 2.5 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | moneyline | 8-12 | 40.0 | 36.6 | 3.4 | +2.56 | 12.8 |  |  | keep collecting (20/30) |
| consensus_gap+money_delta | moneyline | 5-8 | 38.5 | 35.1 | 3.4 | +1.31 | 10.1 |  |  | keep collecting (13/30) |
| consensus_gap+money_moving | moneyline | 6-17 | 26.1 | 35.1 | -9.0 | -3.89 | -16.9 |  |  | keep collecting (23/30) |
| consensus_gap+pin_rlm | moneyline | 3-12 | 20.0 | 35.1 | -15.1 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| consensus_gap+pin_value | moneyline | 4-14 | 22.2 | 35.1 | -12.9 | -3.03 | -16.8 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 5-9 | 35.7 | 39.3 | -3.6 | +0.31 | 2.2 |  |  | keep collecting (14/30) |
| money_delta+pin_move | moneyline | 2-7 | 22.2 | 41.7 | -19.5 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+pin_rlm | moneyline | 2-7 | 22.2 | 38.4 | -16.2 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 5-10 | 33.3 | 39.1 | -5.7 | -0.69 | -4.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 6-14 | 30.0 | 48.5 | -18.5 | -9.18 | -45.9 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | moneyline | 2-8 | 20.0 | 38.1 | -18.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_moving+pin_value | moneyline | 1-8 | 11.1 | 35.1 | -24.0 | -4.2 | -46.7 |  |  | keep collecting (9/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-12 | 20.0 | 37.1 | -17.1 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| pin_move+pin_value | moneyline | 1-9 | 10.0 | 35.1 | -25.1 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 6-15 | 28.6 | 43.6 | -15.0 | -9.63 | -45.9 |  |  | keep collecting (21/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 35.1 | -35.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 35.1 | -35.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 3-13 | 18.8 | 37.0 | -18.2 | -8.58 | -53.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-10 | 0.0 | 35.1 | -35.1 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 17-8 | 68.0 | 62.5 | 5.5 | -1.7 | -6.8 |  |  | keep collecting (25/30) |
| follow_move+money_moving | moneyline | 9-15 | 37.5 | 52.5 | -15.0 | -8.78 | -36.6 |  |  | keep collecting (24/30) |
| money_level+pin_move | moneyline | 11-6 | 64.7 | 61.4 | 3.3 | -2.17 | -12.8 |  |  | keep collecting (17/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 35.1 | 36.3 | +5.02 | 71.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 1-6 | 14.3 | 35.1 | -20.8 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 35.1 | 14.9 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-5 | 16.7 | 35.1 | -18.4 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | moneyline | 1-5 | 16.7 | 35.1 | -18.4 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | moneyline | 3-9 | 25.0 | 37.6 | -12.6 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | moneyline | 3-9 | 25.0 | 37.6 | -12.6 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm | moneyline | 3-9 | 25.0 | 37.6 | -12.6 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | moneyline | 3-7 | 30.0 | 35.1 | -5.1 | -2.58 | -25.8 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_ratio | moneyline | 3-9 | 25.0 | 37.6 | -12.6 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| money_moving+rlm | moneyline | 2-9 | 18.2 | 40.5 | -22.3 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_moving+rlm_quiet | moneyline | 2-7 | 22.2 | 38.4 | -16.2 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | moneyline | 2-7 | 22.2 | 38.4 | -16.2 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 0-3 | 0.0 | 35.1 | -35.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-6 | 25.0 | 42.5 | -17.5 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+rlm | moneyline | 2-6 | 25.0 | 42.5 | -17.5 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 2-5 | 28.6 | 39.3 | -10.8 | -1.9 | -27.1 |  |  | keep collecting (7/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 35.1 | 31.6 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-4 | 33.3 | 40.1 | -6.7 | -0.9 | -15.0 |  |  | keep collecting (6/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 35.1 | -35.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 8-9 | 47.1 | 51.4 | -4.3 | -1.73 | -10.2 |  |  | keep collecting (17/30) |
| follow_move+money_moving | spread | 10-17-1 | 37.0 | 49.8 | -12.8 | -7.66 | -27.4 |  |  | keep collecting (27/30) |
| money_level+money_moving | spread | 8-14 | 36.4 | 50.6 | -14.3 | -6.8 | -30.9 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 5-4 | 55.6 | 51.0 | 4.6 | +0.43 | 4.7 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 17-21 | 44.7 | 50.1 | -5.4 | -5.26 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| follow_move+rlm | spread | 9-14-1 | 39.1 | 49.1 | -10.0 | -5.33 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-14-1 | 39.1 | 49.0 | -9.9 | -5.33 | -22.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-13 | 50.0 | 50.1 | -0.1 | -0.92 | -3.5 |  |  | keep collecting (26/30) |
| money_moving+pin_move | spread | 10-17 | 37.0 | 49.5 | -12.5 | -7.55 | -28.0 |  |  | keep collecting (27/30) |
| money_moving+pin_rlm | spread | 4-5 | 44.4 | 48.2 | -3.8 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-10-1 | 33.3 | 49.2 | -15.8 | -5.24 | -32.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | spread | 5-10-1 | 33.3 | 48.9 | -15.6 | -5.24 | -32.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 15-18 | 45.5 | 49.8 | -4.4 | -4.16 | -12.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-5 | 44.4 | 48.2 | -3.8 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 7-13 | 35.0 | 49.3 | -14.3 | -6.37 | -31.9 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | spread | 7-13 | 35.0 | 49.1 | -14.1 | -6.37 | -31.9 |  |  | keep collecting (20/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 13-14 | 48.1 | 49.9 | -1.8 | -1.89 | -7.0 |  |  | keep collecting (27/30) |
| pin_rlm+rlm | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_quiet | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 4-5 | 44.4 | 48.2 | -3.8 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 9-13-1 | 40.9 | 49.0 | -8.1 | -4.33 | -18.8 |  |  | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-7 | 46.2 | 49.3 | -3.2 | -1.28 | -9.9 |  |  | keep collecting (13/30) |
| rlm_quiet+rlm_ratio | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 6-6 | 50.0 | 49.1 | 0.9 | -0.28 | -2.4 |  |  | keep collecting (12/30) |
| rlm_ratio+sharp_gap | spread | 3-4 | 42.9 | 48.2 | -5.4 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 11-13-1 | 45.8 | 51.0 | -5.2 | -3.03 | -12.1 |  |  | keep collecting (24/30) |
| pin_move+pin_value | spread | 3-6 | 33.3 | 50.2 | -16.9 | -3.37 | -37.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 10-11 | 47.6 | 50.8 | -3.1 | -2.28 | -10.8 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.4 | -25.4 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 7-8 | 46.7 | 51.1 | -4.4 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+money_level | spread | 4-8-1 | 33.3 | 51.2 | -17.9 | -4.53 | -34.8 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-3 | 50.0 | 51.2 | -1.2 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.9 | -25.9 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 7-9 | 43.8 | 48.7 | -4.9 | -2.36 | -14.7 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | spread | 6-4 | 60.0 | 48.9 | 11.1 | +1.64 | 16.4 |  |  | keep collecting (10/30) |
| follow_move+money_delta | spread | 2-7 | 22.2 | 49.0 | -26.8 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| money_delta+pin_move | spread | 3-7 | 30.0 | 48.9 | -18.9 | -4.1 | -41.0 |  |  | keep collecting (10/30) |
| money_delta+rlm | spread | 2-6 | 25.0 | 49.1 | -24.1 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | spread | 2-6 | 25.0 | 48.7 | -23.7 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| money_delta+pin_rlm | spread | 3-2 | 60.0 | 48.2 | 11.8 | +0.9 | 18.1 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.1 | -2.4 |  |  | keep collecting (4/30) |
| follow_move+pin_value | spread | 3-2 | 60.0 | 51.8 | 8.2 | +0.64 | 12.7 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 18-4 | 81.8 | 49.4 | 32.4 | +12.2 | 55.5 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | total | 21-13 | 61.8 | 50.7 | 11.0 | +6.02 | 17.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 19-7 | 73.1 | 49.1 | 24.0 | +10.21 | 39.3 |  |  | keep collecting (26/30) |
| follow_move+money_level | total | 17-3 | 85.0 | 53.7 | 31.3 | +12.52 | 62.6 |  |  | keep collecting (20/30) |
| follow_move+pin_move | total | 29-9 | 76.3 | 49.0 | 27.3 | +17.48 | 46.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 19-7 | 73.1 | 48.6 | 24.5 | +10.25 | 39.4 |  |  | keep collecting (26/30) |
| money_level+pin_move | total | 17-3 | 85.0 | 53.7 | 31.3 | +12.48 | 62.4 |  |  | keep collecting (20/30) |
| money_level+sharp_gap | total | 19-11 | 63.3 | 54.5 | 8.8 | +6.36 | 21.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 7-2 | 77.8 | 43.9 | 33.9 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| follow_move+rlm | total | 15-9 | 62.5 | 44.4 | 18.1 | +4.65 | 19.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-8 | 61.9 | 44.4 | 17.5 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 8-2 | 80.0 | 43.9 | 36.1 | +5.18 | 51.8 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 7-2 | 77.8 | 43.9 | 33.9 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 8-8 | 50.0 | 44.6 | 5.4 | -0.68 | -4.3 |  |  | keep collecting (16/30) |
| money_level+money_moving | total | 18-10 | 64.3 | 55.3 | 9.0 | +6.27 | 22.4 |  |  | keep collecting (28/30) |
| pin_move+rlm | total | 14-6 | 70.0 | 44.5 | 25.5 | +6.74 | 33.7 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | total | 12-5 | 70.6 | 44.6 | 26.0 | +6.0 | 35.3 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | total | 13-8 | 61.9 | 44.4 | 17.5 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 9-5 | 64.3 | 43.9 | 20.4 | +3.13 | 22.4 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | total | 7-4 | 63.6 | 43.9 | 19.8 | +2.39 | 21.7 |  |  | keep collecting (11/30) |
| money_level+pin_value | total | 8-6 | 57.1 | 55.3 | 1.9 | +1.03 | 7.4 |  |  | keep collecting (14/30) |
| money_moving+pin_value | total | 7-7 | 50.0 | 51.8 | -1.8 | -0.8 | -5.7 |  |  | keep collecting (14/30) |
| pin_move+pin_value | total | 12-3 | 80.0 | 50.4 | 29.6 | +7.63 | 50.8 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.53 | -5.3 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 14-4 | 77.8 | 48.6 | 29.1 | +8.69 | 48.3 |  |  | keep collecting (18/30) |
| money_delta+money_moving | total | 9-10 | 47.4 | 45.2 | 2.2 | -1.82 | -9.6 |  |  | keep collecting (19/30) |
| money_moving+rlm | total | 8-2 | 80.0 | 43.9 | 36.1 | +5.19 | 51.9 |  |  | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 6-1 | 85.7 | 43.9 | 41.9 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+pin_value | total | 8-3 | 72.7 | 50.6 | 22.2 | +4.11 | 37.4 |  |  | keep collecting (11/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 43.9 | 31.1 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 43.9 | 31.1 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 45.6 | -17.0 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 5-3 | 62.5 | 43.9 | 18.6 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 5-1 | 83.3 | 43.9 | 39.5 | +3.46 | 57.7 |  |  | keep collecting (6/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 43.9 | 31.1 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 5-2 | 71.4 | 43.9 | 27.6 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 5-3 | 62.5 | 43.9 | 18.6 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-2 | 60.0 | 43.9 | 16.1 | +0.72 | 14.4 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 5-3 | 62.5 | 43.9 | 18.6 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 4-0 | 100.0 | 43.9 | 56.1 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 43.9 | 36.1 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 43.9 | 56.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 44.7 | -44.7 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 55.3 | 44.7 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 8-13 | 38.1 | 46.1 | -8.0 | -5.76 | -27.4 | 0.12 | 33.3 | keep collecting (21/30) |
| pin_move | both | 47-41 | 53.4 | 53.2 | 0.2 | +2.61 | 3.0 | 0.49 | 45.5 | no edge shown yet |
| pin_rlm | both | 6-11 | 35.3 | 29.9 | 5.4 | +0.75 | 4.4 | -0.11 | 58.8 | keep collecting (17/30) |
| pre_move | both | 25-48 | 34.2 | 35.3 | -1.0 | -13.68 | -18.7 | -0.12 | 46.6 | DROP: below break-even |
| follow_move | both | 35-33-1 | 51.5 | 51.1 | 0.4 | -1.26 | -1.8 | -0.26 | 24.6 | no edge shown yet |
| rlm | both | 8-13 | 38.1 | 44.7 | -6.6 | -5.66 | -27.0 | 0.07 | 33.3 | keep collecting (21/30) |
| rlm_ratio | both | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 172-100-1 | 63.2 | 58.7 | 4.5 | +23.16 | 8.5 | -0.24 | 34.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 140-116 | 54.7 | 48.6 | 6.1 | +13.6 | 5.3 | 0.1 | 41.4 | no edge shown yet |
| money_moving | both | 28-25 | 52.8 | 51.4 | 1.4 | -0.87 | -1.6 | -0.35 | 35.8 | no edge shown yet |
| pin_value | both | 72-74 | 49.3 | 48.1 | 1.3 | -3.92 | -2.7 | 0.36 | 39.7 | no edge shown yet |
| book_lag | both | 13-8 | 61.9 | 46.5 | 15.4 | +7.3 | 34.7 | -1.26 | 42.9 | keep collecting (21/30) |
| consensus_gap | both | 44-76-1 | 36.7 | 35.1 | 1.6 | -15.72 | -13.0 | 0.54 | 52.1 | DROP: below break-even |
| follow_move+rlm | both | 8-13 | 38.1 | 44.7 | -6.6 | -5.66 | -27.0 | 0.07 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 8-13 | 38.1 | 46.1 | -8.0 | -5.76 | -27.4 | 0.12 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 19-13 | 59.4 | 52.8 | 6.5 | +4.36 | 13.6 | -0.09 | 28.1 | no edge shown yet |
| rlm+rlm_quiet | both | 7-12 | 36.8 | 44.9 | -8.1 | -5.59 | -29.4 | 0.11 | 31.6 | keep collecting (19/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.2 | 3.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-2 | 50.0 | 46.2 | 3.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 21-13 | 61.8 | 54.4 | 7.3 | +5.44 | 16.0 | 0.0 | 29.4 | no edge shown yet |
| money_level+sharp_gap | both | 97-52 | 65.1 | 56.3 | 8.8 | +26.14 | 17.5 | -0.07 | 36.2 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 26-23 | 53.1 | 46.8 | 6.3 | +3.27 | 6.7 | 0.5 | 44.9 | no edge shown yet |
| consensus_gap+pin_value | both | 11-17 | 39.3 | 39.1 | 0.2 | +0.04 | 0.1 | 1.33 | 53.6 | keep collecting (28/30) |
| money_level+pre_move | both | 4-4 | 50.0 | 43.2 | 6.8 | -0.11 | -1.4 | -0.77 | 25.0 | keep collecting (8/30) |
| pre_move+sharp_gap | both | 25-48 | 34.2 | 35.3 | -1.0 | -13.68 | -18.7 | -0.12 | 46.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-2 | 80.0 | 54.5 | 25.5 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 50.4 | -0.4 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 16-5-1 | 76.2 | 51.9 | 24.3 | +8.46 | 38.5 | 1.03 | 54.5 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 30-42 | 41.7 | 34.9 | 6.8 | -3.35 | -4.6 | 0.62 | 56.9 | DROP: below break-even |
| follow_move+money_level | both | 22-15-1 | 59.5 | 55.0 | 4.5 | +5.03 | 13.2 | -0.4 | 23.7 | no edge shown yet |
| consensus_gap+pre_move | both | 13-32 | 28.9 | 29.0 | -0.1 | -8.86 | -19.7 | -0.08 | 51.1 | DROP: below break-even |
| follow_move+money_moving | both | 7-4 | 63.6 | 54.7 | 9.0 | +2.02 | 18.4 | -0.37 | 27.3 | keep collecting (11/30) |
| money_level+money_moving | both | 17-12 | 58.6 | 57.4 | 1.2 | +1.8 | 6.2 | -0.64 | 34.5 | keep collecting (29/30) |
| money_moving+pin_value | both | 8-7 | 53.3 | 50.0 | 3.4 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 16-11 | 59.3 | 50.8 | 8.5 | +3.13 | 11.6 | -0.12 | 40.7 | keep collecting (27/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 10-8 | 55.6 | 49.4 | 6.1 | +5.73 | 31.8 | 1.09 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_move | both | 9-9 | 50.0 | 36.1 | 13.9 | +7.61 | 42.3 | 1.75 | 66.7 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 26-15 | 63.4 | 52.4 | 11.1 | +12.39 | 30.2 | 0.25 | 51.2 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.4 | 28.2 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 32-18 | 64.0 | 61.7 | 2.3 | +3.52 | 7.0 | 0.32 | 44.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 3-4 | 42.9 | 55.2 | -12.3 | -1.32 | -18.8 | -0.94 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_rlm | both | 5-11 | 31.2 | 29.0 | 2.2 | -0.2 | -1.3 | -0.18 | 56.2 | keep collecting (16/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 6-11 | 35.3 | 29.9 | 5.4 | +0.75 | 4.4 | -0.11 | 58.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-11 | 35.3 | 29.9 | 5.4 | +0.75 | 4.4 | -0.11 | 58.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-3 | 70.0 | 57.4 | 12.6 | +2.97 | 29.7 | -0.19 | 40.0 | keep collecting (10/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.9 | 28.1 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-2 | 83.3 | 45.7 | 37.7 | +8.45 | 70.4 | -1.22 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.2 | 28.8 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-13 | 23.5 | 35.4 | -11.9 | -6.09 | -35.8 | 1.17 | 64.7 | keep collecting (17/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 36.9 | 5.9 | -1.19 | -17.0 | 1.21 | 71.4 | keep collecting (7/30) |
| money_moving+pre_move | both | 3-4 | 42.9 | 38.1 | 4.7 | -1.1 | -15.7 | 1.19 | 71.4 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.0 | -9.0 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.0 | 71.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.8 | 66.2 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 9-10 | 47.4 | 55.2 | -7.8 | -1.72 | -9.1 | -0.58 | 10.5 | keep collecting (19/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 42.4 | 24.2 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 5-4 | 55.6 | 30.8 | 24.8 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 5-4 | 55.6 | 30.8 | 24.8 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.5 | 45.5 | +4.19 | 83.7 | -0.38 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.9 | 48.1 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 8-12 | 40.0 | 47.0 | -7.0 | -4.76 | -23.8 | 0.1 | 30.0 | keep collecting (20/30) |
| pin_move | moneyline | 22-16 | 57.9 | 55.5 | 2.4 | +4.93 | 13.0 | 1.14 | 57.9 | no edge shown yet |
| pin_move | spread | 15-11 | 57.7 | 53.5 | 4.2 | +2.62 | 10.1 | -0.21 | 26.9 | keep collecting (26/30) |
| pin_move | total | 10-14 | 41.7 | 49.2 | -7.5 | -4.94 | -20.6 | 0.21 | 45.8 | keep collecting (24/30) |
| pin_rlm | moneyline | 5-11 | 31.2 | 29.0 | 2.2 | -0.2 | -1.3 | -0.18 | 56.2 | keep collecting (16/30) |
| pin_rlm | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 14-32 | 30.4 | 29.0 | 1.4 | -7.66 | -16.7 | -0.35 | 50.0 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 9-13 | 40.9 | 45.5 | -4.5 | -4.8 | -21.8 | 0.45 | 45.5 | keep collecting (22/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 34-31-1 | 52.3 | 51.0 | 1.3 | +0.18 | 0.3 | -0.18 | 24.2 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.0 | -55.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 8-12 | 40.0 | 45.5 | -5.5 | -4.66 | -23.3 | 0.05 | 30.0 | keep collecting (20/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 67-24 | 73.6 | 69.2 | 4.5 | +3.57 | 3.9 | -0.26 | 42.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 56-33-1 | 62.9 | 53.5 | 9.4 | +17.77 | 19.7 | -0.09 | 27.8 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 49-43 | 53.3 | 53.5 | -0.2 | +1.82 | 2.0 | -0.36 | 31.5 | no edge shown yet |
| sharp_gap | moneyline | 39-46 | 45.9 | 43.3 | 2.6 | -7.58 | -8.9 | 0.14 | 49.4 | no edge shown yet |
| sharp_gap | spread | 50-34 | 59.5 | 52.0 | 7.5 | +10.86 | 12.9 | -0.02 | 33.3 | no edge shown yet |
| sharp_gap | total | 51-36 | 58.6 | 50.4 | 8.2 | +10.33 | 11.9 | 0.18 | 41.4 | no edge shown yet |
| money_moving | moneyline | 5-6 | 45.5 | 51.9 | -6.5 | -2.9 | -26.4 | 0.02 | 54.5 | keep collecting (11/30) |
| money_moving | spread | 13-9 | 59.1 | 52.1 | 7.0 | +2.83 | 12.8 | -0.11 | 36.4 | keep collecting (22/30) |
| money_moving | total | 10-10 | 50.0 | 50.5 | -0.5 | -0.79 | -3.9 | -0.8 | 25.0 | keep collecting (20/30) |
| pin_value | moneyline | 3-14 | 17.6 | 29.0 | -11.4 | -3.7 | -21.8 | 1.98 | 64.7 | keep collecting (17/30) |
| pin_value | spread | 24-9 | 72.7 | 53.4 | 19.3 | +11.99 | 36.3 | 0.2 | 33.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 13-21 | 38.2 | 48.5 | -10.3 | -9.47 | -27.9 | 0.09 | 35.3 | DROP: below break-even |
| pin_value | tt_away | 15-12 | 55.6 | 50.3 | 5.3 | +0.64 | 2.4 | 0.19 | 33.3 | keep collecting (27/30) |
| pin_value | tt_home | 17-18 | 48.6 | 50.1 | -1.5 | -3.38 | -9.7 | 0.14 | 42.9 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 39.5 | 18.8 | +5.05 | 42.0 | -2.21 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 6-3 | 66.7 | 55.9 | 10.8 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 28-64 | 30.4 | 30.4 | 0.1 | -17.33 | -18.8 | 0.64 | 54.3 | DROP: below break-even |
| consensus_gap | spread | 16-12-1 | 57.1 | 50.5 | 6.6 | +1.61 | 5.6 | 0.24 | 44.8 | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 24-9 | 72.7 | 65.9 | 6.8 | +3.0 | 9.1 | -0.09 | 45.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 13-32 | 28.9 | 29.0 | -0.1 | -8.86 | -19.7 | -0.08 | 51.1 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 19-38 | 33.3 | 30.5 | 2.9 | -8.68 | -15.2 | 0.59 | 54.4 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 14-32 | 30.4 | 29.0 | 1.4 | -7.66 | -16.7 | -0.35 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 31.8 | 14.9 | +6.88 | 45.9 | 1.83 | 60.0 | keep collecting (15/30) |
| money_level+money_moving | moneyline | 4-1 | 80.0 | 71.0 | 9.0 | +1.02 | 20.3 | -0.54 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | moneyline | 12-9 | 57.1 | 51.0 | 6.1 | +5.82 | 27.7 | 0.38 | 52.4 | keep collecting (21/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 71.0 | 29.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 71.0 | 29.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 47.0 | 24.4 | +2.1 | 30.0 | 2.66 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 3-13 | 18.8 | 29.0 | -10.3 | -2.7 | -16.9 | 1.98 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 5-11 | 31.2 | 29.0 | 2.2 | -0.2 | -1.3 | -0.18 | 56.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-1 | 50.0 | 29.0 | 21.0 | +0.24 | 12.0 | -3.6 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 5-11 | 31.2 | 29.0 | 2.2 | -0.2 | -1.3 | -0.18 | 56.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-11 | 31.2 | 29.0 | 2.2 | -0.2 | -1.3 | -0.18 | 56.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 39.5 | 10.5 | -0.53 | -13.2 | 1.42 | 75.0 | keep collecting (4/30) |
| pin_value+pre_move | moneyline | 1-9 | 10.0 | 29.0 | -19.0 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 1-9 | 10.0 | 29.0 | -19.0 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 1-3 | 25.0 | 29.0 | -4.0 | -1.92 | -48.0 | 2.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 29.0 | 4.3 | -0.92 | -30.7 | 3.1 | 100.0 | keep collecting (3/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.0 | -9.0 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 15-7 | 68.2 | 71.0 | -2.8 | -0.95 | -4.3 | 1.2 | 59.1 | keep collecting (22/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.0 | 33.5 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.0 | 71.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.0 | 71.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.0 | 71.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 29.0 | 21.0 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 29.0 | 21.0 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.0 | 9.7 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 29.0 | 37.7 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 71.0 | -71.0 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 8-12 | 40.0 | 45.5 | -5.5 | -4.66 | -23.3 | 0.05 | 30.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 8-12 | 40.0 | 47.0 | -7.0 | -4.76 | -23.8 | 0.1 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-13 | 59.4 | 52.8 | 6.5 | +4.36 | 13.6 | -0.09 | 28.1 | no edge shown yet |
| rlm+rlm_quiet | spread | 7-11 | 38.9 | 45.8 | -6.9 | -4.59 | -25.5 | 0.08 | 27.8 | keep collecting (18/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.2 | 3.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-2 | 50.0 | 46.2 | 3.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 52.5 | 14.1 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 40-21 | 65.6 | 53.8 | 11.7 | +15.12 | 24.8 | -0.02 | 31.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-2 | 80.0 | 54.5 | 25.5 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| pin_value+sharp_gap | spread | 16-4 | 80.0 | 53.8 | 26.2 | +10.04 | 50.2 | 0.17 | 35.0 | keep collecting (20/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 57.6 | 9.1 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 11-3-1 | 78.6 | 54.3 | 24.2 | +6.36 | 42.4 | 0.27 | 46.7 | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 11-4 | 73.3 | 51.5 | 21.8 | +5.34 | 35.6 | 0.73 | 66.7 | keep collecting (15/30) |
| follow_move+money_level | spread | 21-14-1 | 60.0 | 54.5 | 5.5 | +5.46 | 15.2 | -0.25 | 25.0 | no edge shown yet |
| money_level+pin_value | spread | 17-5 | 77.3 | 55.5 | 21.8 | +9.9 | 45.0 | 0.32 | 36.4 | keep collecting (22/30) |
| follow_move+money_moving | spread | 6-4 | 60.0 | 53.0 | 7.0 | +1.46 | 14.6 | -0.1 | 30.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 7-5 | 58.3 | 55.1 | 3.3 | +1.35 | 11.2 | -0.33 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.8 | 21.2 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 7-4 | 63.6 | 54.8 | 8.8 | +2.28 | 20.7 | -0.27 | 36.4 | keep collecting (11/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.5 | 14.1 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.5 | 19.2 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 11-8 | 57.9 | 55.2 | 2.7 | +2.02 | 10.6 | -0.34 | 26.3 | keep collecting (19/30) |
| money_moving+pin_move | spread | 3-1 | 75.0 | 53.8 | 21.2 | +1.68 | 42.1 | -0.5 | 25.0 | keep collecting (4/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 57.6 | 13.9 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 57.6 | 17.4 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 57.6 | 13.9 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.2 | 28.8 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 9-10 | 47.4 | 55.2 | -7.8 | -1.72 | -9.1 | -0.58 | 10.5 | keep collecting (19/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 57.6 | 13.9 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 8-4 | 66.7 | 56.3 | 10.4 | +3.2 | 26.7 | -0.38 | 33.3 | keep collecting (12/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 42.4 | 24.2 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 57.6 | 42.4 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 57.6 | 42.4 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 57.6 | 9.1 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.5 | 19.2 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 42.4 | -42.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 4-8 | 33.3 | 52.5 | -19.2 | -4.46 | -37.2 | -0.58 | 16.7 | keep collecting (12/30) |
| money_level+sharp_gap | total | 33-22 | 60.0 | 53.2 | 6.8 | +8.02 | 14.6 | -0.11 | 36.4 | no edge shown yet |
| pin_value+sharp_gap | total | 9-10 | 47.4 | 48.7 | -1.3 | -2.07 | -10.9 | 0.16 | 42.1 | keep collecting (19/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.3 | -15.0 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 9-13 | 40.9 | 45.5 | -4.5 | -4.8 | -21.8 | 0.45 | 45.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.35 | -29.4 | 0.38 | 37.5 | keep collecting (8/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.0 | -55.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 6-6 | 50.0 | 54.2 | -4.2 | -0.56 | -4.7 | -1.0 | 25.0 | keep collecting (12/30) |
| money_moving+sharp_gap | total | 7-5 | 58.3 | 50.8 | 7.5 | +1.39 | 11.6 | -0.5 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.3 | -15.0 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 6-3 | 66.7 | 52.8 | 13.9 | +2.46 | 27.3 | -0.44 | 44.4 | keep collecting (9/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 45.0 | 5.0 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 45.0 | 5.0 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-66-1 | 35.9 | 39.7 | -3.8 | -22.69 | -21.8 |  |  | DROP: below break-even |
| pin_move | both | 112-97 | 53.6 | 49.4 | 4.2 | +1.48 | 0.7 |  |  | no edge shown yet |
| money_delta | both | 35-61 | 36.5 | 41.8 | -5.3 | -22.2 | -23.1 |  |  | DROP: below break-even |
| pin_rlm | both | 17-30 | 36.2 | 37.1 | -0.9 | -12.38 | -26.3 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 39.5 | -12.8 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 178-166-1 | 51.7 | 49.9 | 1.9 | -9.95 | -2.9 |  |  | no edge shown yet |
| rlm | both | 42-73-1 | 36.5 | 40.0 | -3.5 | -24.14 | -20.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 17-32 | 34.7 | 38.0 | -3.3 | -13.48 | -27.5 |  |  | DROP: below break-even |
| money_level | both | 183-112-1 | 62.0 | 58.2 | 3.9 | +21.6 | 7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 133-146-1 | 47.7 | 48.5 | -0.9 | -24.34 | -8.7 |  |  | DROP: below break-even |
| money_moving | both | 111-144-1 | 43.5 | 49.0 | -5.4 | -44.95 | -17.6 |  |  | DROP: below break-even |
| pin_value | both | 126-124 | 50.4 | 48.6 | 1.8 | -7.72 | -3.1 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 59.5 | 23.8 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 43-78-1 | 35.5 | 34.5 | 1.1 | -16.44 | -13.5 |  |  | DROP: below break-even |
| follow_move+rlm | both | 42-73-1 | 36.5 | 40.0 | -3.5 | -24.14 | -20.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 37-66-1 | 35.9 | 39.7 | -3.8 | -22.69 | -21.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 17-32 | 34.7 | 38.0 | -3.3 | -13.48 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 65-63 | 50.8 | 48.4 | 2.4 | -5.78 | -4.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 35-24 | 59.3 | 53.6 | 5.8 | +6.74 | 11.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 37-64-1 | 36.6 | 39.5 | -2.9 | -20.69 | -20.3 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 17-32 | 34.7 | 38.0 | -3.3 | -13.48 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 25-43 | 36.8 | 40.9 | -4.1 | -17.03 | -25.0 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 12-25 | 32.4 | 36.5 | -4.1 | -12.03 | -32.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 20-34 | 37.0 | 40.1 | -3.1 | -13.58 | -25.2 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 17-32 | 34.7 | 38.0 | -3.3 | -13.48 | -27.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 83-59-1 | 58.5 | 56.4 | 2.0 | +7.99 | 5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 16-11-1 | 59.3 | 47.9 | 11.4 | +5.35 | 19.1 |  |  | keep collecting (27/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 39.5 | -12.8 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 73-35 | 67.6 | 59.6 | 8.0 | +15.75 | 14.6 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 66.5 | 0.1 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.0 | -12.3 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 20-43-1 | 31.7 | 33.0 | -1.3 | -14.35 | -22.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 25-18 | 58.1 | 47.5 | 10.7 | +6.42 | 14.9 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-12 | 33.3 | 38.3 | -4.9 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 6-12 | 33.3 | 38.3 | -4.9 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.3 | -1.0 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 27-31 | 46.6 | 46.1 | 0.5 | -7.75 | -13.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 17-32 | 34.7 | 32.2 | 2.5 | -6.59 | -13.4 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 13-31 | 29.5 | 29.6 | -0.1 | -8.88 | -20.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 11-29 | 27.5 | 29.7 | -2.2 | -9.78 | -24.5 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-24 | 29.4 | 34.4 | -5.0 | -7.86 | -23.1 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 13-36 | 26.5 | 31.8 | -5.3 | -14.62 | -29.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-31 | 40.4 | 45.8 | -5.4 | -10.05 | -19.3 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 1-5 | 16.7 | 38.4 | -21.7 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 74-94 | 44.0 | 47.9 | -3.8 | -24.82 | -14.8 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 50-65-1 | 43.5 | 48.9 | -5.4 | -21.72 | -18.7 |  |  | DROP: below break-even |
| money_moving+rlm | both | 21-43-1 | 32.8 | 40.8 | -7.9 | -21.12 | -32.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 16-35-1 | 31.4 | 40.0 | -8.6 | -18.67 | -35.9 |  |  | DROP: below break-even |
| money_level+money_moving | both | 70-52 | 57.4 | 57.7 | -0.3 | +2.29 | 1.9 |  |  | no edge shown yet |
| money_level+pin_move | both | 61-27 | 69.3 | 58.9 | 10.4 | +16.43 | 18.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 54-58 | 48.2 | 48.2 | 0.0 | -10.9 | -9.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-28 | 50.0 | 45.8 | 4.2 | -0.87 | -1.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 59-57 | 50.9 | 47.7 | 3.1 | -4.56 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 14-28 | 33.3 | 32.4 | 1.0 | -7.07 | -16.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 9-13 | 40.9 | 29.0 | 11.9 | +1.91 | 8.7 |  |  | keep collecting (22/30) |
| consensus_gap+pin_rlm | both | 5-18 | 21.7 | 29.0 | -7.3 | -11.34 | -49.3 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | both | 6-16 | 27.3 | 29.0 | -1.7 | -7.44 | -33.8 |  |  | keep collecting (22/30) |
| follow_move+money_delta | both | 17-28 | 37.8 | 41.3 | -3.6 | -9.72 | -21.6 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 16-25 | 39.0 | 37.6 | 1.4 | -8.38 | -20.4 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-6 | 53.8 | 39.6 | 14.3 | +2.74 | 21.1 |  |  | keep collecting (13/30) |
| money_delta+money_moving | both | 32-51 | 38.6 | 41.6 | -3.1 | -14.88 | -17.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 13-17 | 43.3 | 37.8 | 5.6 | -3.35 | -11.2 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-25 | 39.0 | 41.2 | -2.1 | -7.72 | -18.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 13-17 | 43.3 | 38.3 | 5.0 | -2.45 | -8.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 29-44 | 39.7 | 41.0 | -1.3 | -10.7 | -14.7 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 16-24 | 40.0 | 38.1 | 1.9 | -7.7 | -19.2 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 16-25 | 39.0 | 38.3 | 0.7 | -7.8 | -19.0 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 16-25 | 39.0 | 37.6 | 1.4 | -8.38 | -20.4 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 16-25 | 39.0 | 37.6 | 1.4 | -8.38 | -20.4 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 17-30 | 36.2 | 37.1 | -0.9 | -12.38 | -26.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 96-79 | 54.9 | 49.8 | 5.1 | +5.55 | 3.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 32-48 | 40.0 | 40.5 | -0.5 | -10.27 | -12.8 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 19-27 | 41.3 | 42.3 | -1.0 | -7.92 | -17.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-13 | 18.8 | 41.1 | -22.3 | -10.4 | -65.0 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 11-18 | 37.9 | 40.1 | -2.2 | -6.27 | -21.6 |  |  | keep collecting (29/30) |
| pin_move+pin_rlm | both | 17-27 | 38.6 | 37.7 | 1.0 | -9.38 | -21.3 |  |  | DROP: below break-even |
| pin_move+rlm | both | 36-53 | 40.4 | 41.0 | -0.5 | -11.62 | -13.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 16-23 | 41.0 | 38.1 | 2.9 | -6.38 | -16.4 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 2-10 | 16.7 | 34.1 | -17.5 | -8.26 | -68.8 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | both | 12-19 | 38.7 | 35.6 | 3.1 | -6.03 | -19.4 |  |  | DROP: below break-even |
| pin_value+rlm_ratio | both | 2-6 | 25.0 | 35.0 | -10.0 | -4.26 | -53.2 |  |  | keep collecting (8/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 37.1 | -17.1 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 42.4 | 7.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 11-31 | 26.2 | 30.0 | -3.8 | -11.78 | -28.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 10-23-1 | 30.3 | 47.0 | -16.7 | -13.46 | -39.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 16-12 | 57.1 | 45.7 | 11.4 | +2.56 | 9.1 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 34-37 | 47.9 | 47.9 | -0.0 | -9.69 | -13.6 |  |  | no edge shown yet |
| pin_move | spread | 27-36 | 42.9 | 50.6 | -7.7 | -11.07 | -17.6 |  |  | DROP: below break-even |
| pin_move | total | 49-23 | 68.1 | 49.9 | 18.2 | +21.5 | 29.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 47.5 | 52.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 47.5 | 2.5 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 9-15 | 37.5 | 32.5 | 5.0 | -0.09 | -0.4 |  |  | keep collecting (24/30) |
| money_delta | spread | 12-24 | 33.3 | 43.7 | -10.4 | -12.88 | -35.8 |  |  | DROP: below break-even |
| money_delta | total | 14-22 | 38.9 | 46.1 | -7.2 | -9.23 | -25.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 5-20 | 20.0 | 30.7 | -10.7 | -13.34 | -53.4 |  |  | keep collecting (25/30) |
| pin_rlm | spread | 4-7 | 36.4 | 43.8 | -7.4 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.0 | -20.7 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 42.4 | -2.4 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 45.0 | -11.7 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 43-46 | 48.3 | 49.3 | -1.0 | -12.51 | -14.1 |  |  | no edge shown yet |
| follow_move | spread | 39-47-1 | 45.3 | 51.4 | -6.1 | -10.92 | -12.5 |  |  | no edge shown yet |
| follow_move | total | 41-21 | 66.1 | 49.4 | 16.8 | +16.45 | 26.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 28-21 | 57.1 | 49.3 | 7.8 | +4.0 | 8.2 |  |  | no edge shown yet |
| follow_move | tt_home | 27-31 | 46.6 | 49.5 | -2.9 | -6.98 | -12.0 |  |  | no edge shown yet |
| rlm | moneyline | 13-34 | 27.7 | 30.8 | -3.1 | -11.88 | -25.3 |  |  | DROP: below break-even |
| rlm | spread | 10-25-1 | 28.6 | 47.2 | -18.6 | -15.46 | -43.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 19-14 | 57.6 | 45.6 | 12.0 | +3.21 | 9.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 6-18 | 25.0 | 30.8 | -5.8 | -9.44 | -39.3 |  |  | keep collecting (24/30) |
| rlm_ratio | spread | 3-10 | 23.1 | 44.8 | -21.7 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_ratio | total | 8-4 | 66.7 | 45.0 | 21.7 | +3.15 | 26.3 |  |  | keep collecting (12/30) |
| money_level | moneyline | 75-24 | 75.8 | 66.8 | 9.0 | +11.65 | 11.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 52-45-1 | 53.6 | 53.7 | -0.1 | +1.75 | 1.8 |  |  | no edge shown yet |
| money_level | total | 56-43 | 56.6 | 54.0 | 2.6 | +8.19 | 8.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 39-53 | 42.4 | 45.9 | -3.5 | -17.09 | -18.6 |  |  | DROP: below break-even |
| sharp_gap | spread | 43-48-1 | 47.3 | 49.1 | -1.8 | -8.71 | -9.5 |  |  | no edge shown yet |
| sharp_gap | total | 51-45 | 53.1 | 50.5 | 2.6 | +1.46 | 1.5 |  |  | no edge shown yet |
| money_moving | moneyline | 36-50 | 41.9 | 48.5 | -6.7 | -19.29 | -22.4 |  |  | DROP: below break-even |
| money_moving | spread | 30-52-1 | 36.6 | 47.8 | -11.2 | -24.48 | -29.5 |  |  | DROP: below break-even |
| money_moving | total | 45-42 | 51.7 | 50.5 | 1.2 | -1.19 | -1.4 |  |  | no edge shown yet |
| pin_value | moneyline | 6-21 | 22.2 | 30.6 | -8.3 | -8.62 | -31.9 |  |  | keep collecting (27/30) |
| pin_value | spread | 28-17 | 62.2 | 52.5 | 9.7 | +7.53 | 16.7 |  |  | no edge shown yet |
| pin_value | total | 26-23 | 53.1 | 50.5 | 2.6 | -0.18 | -0.4 |  |  | no edge shown yet |
| pin_value | tt_away | 29-34 | 46.0 | 50.4 | -4.4 | -8.88 | -14.1 |  |  | no edge shown yet |
| pin_value | tt_home | 37-29 | 56.1 | 50.2 | 5.8 | +2.44 | 3.7 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 71.0 | -21.0 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 53.8 | 46.2 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 33-67 | 33.0 | 30.7 | 2.3 | -13.91 | -13.9 |  |  | DROP: below break-even |
| consensus_gap | spread | 10-11-1 | 47.6 | 52.5 | -4.9 | -2.54 | -11.5 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 11-3 | 78.6 | 41.0 | 37.6 | +9.04 | 64.6 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.0 | -20.7 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 71.0 | -21.0 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.0 | -12.3 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 18-39 | 31.6 | 31.2 | 0.4 | -12.08 | -21.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 28-13 | 68.3 | 63.8 | 4.5 | +4.15 | 10.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 15-31 | 32.6 | 30.8 | 1.8 | -7.34 | -16.0 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 13-30 | 30.2 | 29.0 | 1.2 | -7.88 | -18.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 11-28 | 28.2 | 29.0 | -0.8 | -8.78 | -22.5 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 13-34 | 27.7 | 30.8 | -3.1 | -11.88 | -25.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 11-31 | 26.2 | 30.0 | -3.8 | -11.78 | -28.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 11-31 | 26.2 | 30.0 | -3.8 | -11.78 | -28.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-21 | 19.2 | 29.0 | -9.8 | -9.07 | -34.9 |  |  | keep collecting (26/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-15 | 6.2 | 31.6 | -25.4 | -14.56 | -91.0 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 30-10 | 75.0 | 67.9 | 7.1 | +1.37 | 3.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 17-22 | 43.6 | 45.2 | -1.6 | -8.65 | -22.2 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 17-27 | 38.6 | 48.1 | -9.5 | -14.11 | -32.1 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 5-20 | 20.0 | 32.4 | -12.4 | -12.76 | -51.0 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | moneyline | 3-17 | 15.0 | 31.1 | -16.1 | -12.66 | -63.3 |  |  | keep collecting (20/30) |
| consensus_gap+money_moving | moneyline | 12-32 | 27.3 | 30.0 | -2.7 | -11.4 | -25.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 13-25 | 34.2 | 30.1 | 4.1 | -4.97 | -13.1 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 13-20 | 39.4 | 45.5 | -6.2 | -10.38 | -31.5 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-12 | 20.0 | 31.8 | -11.8 | -6.79 | -45.3 |  |  | keep collecting (15/30) |
| pin_move+pin_value | moneyline | 3-12 | 20.0 | 31.8 | -11.8 | -6.99 | -46.6 |  |  | keep collecting (15/30) |
| consensus_gap+money_delta | moneyline | 9-13 | 40.9 | 29.0 | 11.9 | +1.91 | 8.7 |  |  | keep collecting (22/30) |
| consensus_gap+pin_rlm | moneyline | 5-18 | 21.7 | 29.0 | -7.3 | -11.34 | -49.3 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | moneyline | 6-16 | 27.3 | 29.0 | -1.7 | -7.44 | -33.8 |  |  | keep collecting (22/30) |
| follow_move+money_delta | moneyline | 5-11 | 31.2 | 34.2 | -3.0 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| follow_move+pin_rlm | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| follow_move+rlm_ratio | moneyline | 6-18 | 25.0 | 30.8 | -5.8 | -9.44 | -39.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 29.0 | 31.0 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 9-14 | 39.1 | 32.7 | 6.5 | +0.91 | 4.0 |  |  | keep collecting (23/30) |
| money_delta+pin_rlm | moneyline | 4-12 | 25.0 | 31.6 | -6.6 | -6.66 | -41.6 |  |  | keep collecting (16/30) |
| money_delta+rlm | moneyline | 5-11 | 31.2 | 34.2 | -3.0 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| money_delta+rlm_ratio | moneyline | 5-10 | 33.3 | 31.8 | 1.5 | -2.76 | -18.4 |  |  | keep collecting (15/30) |
| money_delta+sharp_gap | moneyline | 9-15 | 37.5 | 32.5 | 5.0 | -0.09 | -0.4 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 28-15 | 65.1 | 65.1 | -0.0 | +1.26 | 2.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 4-15 | 21.1 | 31.2 | -10.2 | -9.66 | -50.8 |  |  | keep collecting (19/30) |
| money_moving+rlm_ratio | moneyline | 5-14 | 26.3 | 31.2 | -4.9 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| money_moving+sharp_gap | moneyline | 21-36 | 36.8 | 45.2 | -8.4 | -15.07 | -26.4 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_rlm+rlm_ratio | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_rlm+sharp_gap | moneyline | 5-20 | 20.0 | 30.7 | -10.7 | -13.34 | -53.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 6-18 | 25.0 | 30.8 | -5.8 | -9.44 | -39.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 6-19 | 24.0 | 32.4 | -8.4 | -10.44 | -41.8 |  |  | keep collecting (25/30) |
| rlm_ratio+sharp_gap | moneyline | 6-18 | 25.0 | 30.8 | -5.8 | -9.44 | -39.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 32-29 | 52.5 | 49.0 | 3.5 | -3.06 | -5.0 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-9 | 18.2 | 32.8 | -14.6 | -4.96 | -45.1 |  |  | keep collecting (11/30) |
| money_delta+pin_move | moneyline | 4-10 | 28.6 | 35.0 | -6.4 | -4.66 | -33.3 |  |  | keep collecting (14/30) |
| money_delta+pin_value | moneyline | 0-5 | 0.0 | 29.0 | -29.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 3-8 | 27.3 | 32.8 | -5.5 | -3.66 | -33.3 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | moneyline | 5-17 | 22.7 | 30.9 | -8.2 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| pin_move+rlm | moneyline | 11-22 | 33.3 | 31.5 | 1.8 | -3.54 | -10.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-20 | 33.3 | 30.4 | 2.9 | -2.54 | -8.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 5-14 | 26.3 | 31.2 | -4.9 | -7.34 | -38.6 |  |  | keep collecting (19/30) |
| pin_move+sharp_gap | moneyline | 12-20 | 37.5 | 42.1 | -4.6 | -10.44 | -32.6 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-8 | 0.0 | 29.0 | -29.0 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | moneyline | 4-13 | 23.5 | 29.0 | -5.5 | -7.34 | -43.2 |  |  | keep collecting (17/30) |
| pin_value+rlm | moneyline | 1-8 | 11.1 | 29.0 | -17.9 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-8 | 11.1 | 29.0 | -17.9 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 0-5 | 0.0 | 29.0 | -29.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-15 | 21.1 | 29.0 | -7.9 | -9.34 | -49.2 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | moneyline | 4-16 | 20.0 | 31.1 | -11.1 | -10.34 | -51.7 |  |  | keep collecting (20/30) |
| money_level+pin_move | moneyline | 22-7 | 75.9 | 68.1 | 7.8 | +0.89 | 3.1 |  |  | keep collecting (29/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.0 | 23.7 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 10-25-1 | 28.6 | 47.2 | -18.6 | -15.46 | -43.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-23-1 | 30.3 | 47.0 | -16.7 | -13.46 | -39.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-10 | 23.1 | 44.8 | -21.7 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 22-27 | 44.9 | 50.5 | -5.6 | -6.75 | -13.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 19-13 | 59.4 | 53.8 | 5.6 | +3.82 | 11.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 10-21-1 | 32.3 | 46.8 | -14.6 | -11.46 | -35.8 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-10 | 23.1 | 44.8 | -21.7 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-16 | 27.3 | 46.6 | -19.3 | -10.28 | -46.7 |  |  | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 43.9 | -13.9 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 6-12 | 33.3 | 45.8 | -12.5 | -6.28 | -34.9 |  |  | keep collecting (18/30) |
| rlm_ratio+sharp_gap | spread | 3-10 | 23.1 | 44.8 | -21.7 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 20-19 | 51.3 | 55.6 | -4.4 | -0.73 | -1.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-3 | 76.9 | 56.4 | 20.5 | +5.83 | 44.8 |  |  | keep collecting (13/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 22-23-1 | 48.9 | 52.9 | -4.0 | -3.26 | -7.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 13-5 | 72.2 | 52.5 | 19.7 | +6.34 | 35.2 |  |  | keep collecting (18/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-4 | 20.0 | 48.5 | -28.5 | -3.22 | -64.4 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 51.9 | 10.6 | +1.21 | 15.1 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.7 | 2.1 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 23-31 | 42.6 | 51.1 | -8.5 | -9.75 | -18.1 |  |  | no edge shown yet |
| money_level+money_moving | spread | 15-20 | 42.9 | 52.4 | -9.5 | -6.5 | -18.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 22-33 | 40.0 | 47.9 | -7.9 | -12.81 | -23.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 7-19 | 26.9 | 47.1 | -20.2 | -12.37 | -47.6 |  |  | keep collecting (26/30) |
| money_delta+money_moving | spread | 10-21 | 32.3 | 43.9 | -11.6 | -11.65 | -37.6 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 9-16 | 36.0 | 44.2 | -8.2 | -7.65 | -30.6 |  |  | keep collecting (25/30) |
| money_delta+money_level | spread | 2-4 | 33.3 | 44.9 | -11.6 | -2.26 | -37.7 |  |  | keep collecting (6/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 42.4 | -9.1 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 42.4 | 7.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 42.4 | -9.1 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 42.4 | -2.4 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-27-1 | 32.5 | 49.6 | -17.1 | -14.84 | -36.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 13-24 | 35.1 | 48.6 | -13.4 | -11.81 | -31.9 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-17-1 | 22.7 | 46.6 | -23.8 | -12.23 | -53.2 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | spread | 5-14-1 | 26.3 | 45.6 | -19.3 | -9.23 | -46.2 |  |  | keep collecting (19/30) |
| pin_move+rlm | spread | 7-20 | 25.9 | 47.5 | -21.5 | -13.37 | -49.5 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | spread | 18-21 | 46.2 | 49.8 | -3.7 | -4.37 | -11.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-12 | 20.0 | 45.5 | -25.5 | -9.1 | -60.6 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 44.1 | -10.8 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| money_delta+pin_move | spread | 5-10 | 33.3 | 45.5 | -12.1 | -5.26 | -35.1 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 44.6 | -1.7 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm | spread | 2-10 | 16.7 | 46.2 | -29.5 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 44.6 | -16.0 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| money_level+pin_move | spread | 13-12 | 52.0 | 55.2 | -3.2 | -0.21 | -0.8 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 43.8 | -7.4 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-8 | 27.3 | 43.8 | -16.5 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 43.8 | -7.4 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 44.1 | -10.8 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 44.1 | -10.8 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 44.1 | -10.8 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 43.8 | -7.4 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-7 | 22.2 | 44.1 | -21.9 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.5 | 14.1 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.8 | -28.8 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 57.6 | -57.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 57.6 | -57.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 7-6 | 53.8 | 51.7 | 2.1 | +0.16 | 1.2 |  |  | keep collecting (13/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-8-1 | 38.5 | 55.2 | -16.8 | -3.69 | -26.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 3-4 | 42.9 | 42.4 | 0.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 42.4 | -42.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 33-23 | 58.9 | 53.9 | 5.0 | +7.11 | 12.7 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-11 | 54.2 | 50.8 | 3.3 | +0.47 | 2.0 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 45.0 | -11.7 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 14-10 | 58.3 | 54.6 | 3.7 | +2.36 | 9.8 |  |  | keep collecting (24/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 45.0 | -45.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 31-25 | 55.4 | 50.5 | 4.8 | +3.06 | 5.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 27-17 | 61.4 | 54.5 | 6.8 | +7.53 | 17.1 |  |  | no edge shown yet |
| money_level+pin_move | total | 26-8 | 76.5 | 53.8 | 22.6 | +15.75 | 46.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 28-14 | 66.7 | 50.0 | 16.7 | +11.29 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 11-13 | 45.8 | 51.2 | -5.4 | -3.3 | -13.7 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 17-10 | 63.0 | 50.6 | 12.4 | +5.08 | 18.8 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | total | 29-16 | 64.4 | 49.9 | 14.6 | +10.25 | 22.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 13-16 | 44.8 | 46.4 | -1.6 | -4.14 | -14.3 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | total | 11-13 | 45.8 | 46.2 | -0.4 | -2.95 | -12.3 |  |  | keep collecting (24/30) |
| follow_move+money_delta | total | 9-5 | 64.3 | 45.0 | 19.3 | +3.14 | 22.4 |  |  | keep collecting (14/30) |
| follow_move+money_moving | total | 20-11 | 64.5 | 49.2 | 15.3 | +7.24 | 23.4 |  |  | no edge shown yet |
| follow_move+pin_move | total | 39-18 | 68.4 | 49.6 | 18.9 | +17.63 | 30.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 10-6 | 62.5 | 50.0 | 12.5 | +2.94 | 18.4 |  |  | keep collecting (16/30) |
| follow_move+rlm | total | 19-14 | 57.6 | 45.6 | 12.0 | +3.21 | 9.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 16-12 | 57.1 | 45.7 | 11.4 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-4 | 66.7 | 45.0 | 21.7 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 26-14 | 65.0 | 49.0 | 16.0 | +9.62 | 24.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_move | total | 10-7 | 58.8 | 45.6 | 13.2 | +2.0 | 11.8 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | total | 6-1 | 85.7 | 45.0 | 40.7 | +4.41 | 63.0 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 47.0 | -27.0 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 9-4 | 69.2 | 45.0 | 24.2 | +4.14 | 31.8 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 45.0 | 21.7 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 6-2 | 75.0 | 45.0 | 30.0 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 8-2 | 80.0 | 45.0 | 35.0 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| money_moving+rlm | total | 11-6 | 64.7 | 45.6 | 19.1 | +3.88 | 22.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | total | 8-4 | 66.7 | 45.8 | 20.8 | +3.23 | 26.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 18-11 | 62.1 | 45.7 | 16.4 | +5.3 | 18.3 |  |  | keep collecting (29/30) |
| pin_move+rlm_quiet | total | 15-9 | 62.5 | 45.8 | 16.7 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 45.0 | 21.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 45.0 | 26.4 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 8-3 | 72.7 | 45.0 | 27.7 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 46.2 | 3.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 46.2 | 3.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 45.0 | 21.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 16-12 | 57.1 | 45.7 | 11.4 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 8-4 | 66.7 | 45.0 | 21.7 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 13-8 | 61.9 | 45.0 | 16.9 | +3.69 | 17.6 |  |  | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 45.0 | 17.5 | +1.5 | 18.8 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 10-6 | 62.5 | 45.0 | 17.5 | +3.04 | 19.0 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | total | 8-4 | 66.7 | 45.0 | 21.7 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 23-6 | 79.3 | 53.6 | 25.7 | +15.11 | 52.1 |  |  | keep collecting (29/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 45.0 | 55.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 47.5 | 52.5 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 47.5 | 2.5 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.2 | 50.8 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 47.5 | 52.5 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 37-66-1 | 35.9 | -3.8 | -21.8 |  |
| rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| rlm_quiet | close | pin $50k+ | 24-51-1 | 32.0 | -6.3 | -25.6 |  |
| pin_move | close | 40k+ bets | 112-97 | 53.6 | 4.2 | 0.7 |  |
| pin_move | close | pin $10-50k | 44-23 | 65.7 | 15.3 | 22.6 |  |
| pin_move | close | pin $50k+ | 66-73 | 47.5 | -1.5 | -10.4 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 19.2 | 24.4 |  |
| money_delta | close | 40k+ bets | 35-61 | 36.5 | -5.3 | -23.1 |  |
| money_delta | close | pin $10-50k | 11-21 | 34.4 | -11.4 | -34.4 |  |
| money_delta | close | pin $50k+ | 24-40 | 37.5 | -2.3 | -17.5 |  |
| pin_rlm | close | 40k+ bets | 17-30 | 36.2 | -0.9 | -26.3 |  |
| pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_rlm | close | pin $50k+ | 10-26 | 27.8 | -7.4 | -40.6 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -12.8 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -16.0 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -11.6 | -29.7 |  |
| follow_move | close | 40k+ bets | 178-166-1 | 51.7 | 1.9 | -2.9 |  |
| follow_move | close | pin $10-50k | 39-23 | 62.9 | 13.3 | 16.1 |  |
| follow_move | close | pin $50k+ | 84-91-1 | 48.0 | -2.2 | -9.6 |  |
| follow_move | close | pin limit <$10k | 55-52 | 51.4 | 2.0 | -2.8 |  |
| rlm | close | 40k+ bets | 42-73-1 | 36.5 | -3.5 | -20.8 |  |
| rlm | close | pin $10-50k | 16-17 | 48.5 | 4.6 | -7.8 |  |
| rlm | close | pin $50k+ | 26-56-1 | 31.7 | -6.8 | -26.0 |  |
| rlm_ratio | close | 40k+ bets | 17-32 | 34.7 | -3.3 | -27.5 |  |
| rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 14.7 | 10.3 |  |
| rlm_ratio | close | pin $50k+ | 10-27 | 27.0 | -9.1 | -39.8 |  |
| money_level | close | 40k+ bets | 183-112-1 | 62.0 | 3.9 | 7.3 |  |
| money_level | close | pin $10-50k | 59-38 | 60.8 | 5.3 | 10.8 |  |
| money_level | close | pin $50k+ | 124-74-1 | 62.6 | 3.1 | 5.6 |  |
| sharp_gap | close | 40k+ bets | 133-146-1 | 47.7 | -0.9 | -8.7 |  |
| sharp_gap | close | pin $10-50k | 47-45 | 51.1 | 0.4 | -4.4 |  |
| sharp_gap | close | pin $50k+ | 86-101-1 | 46.0 | -1.5 | -10.8 |  |
| money_moving | close | 40k+ bets | 111-144-1 | 43.5 | -5.4 | -17.6 |  |
| money_moving | close | pin $10-50k | 40-45 | 47.1 | -3.2 | -12.4 |  |
| money_moving | close | pin $50k+ | 71-99-1 | 41.8 | -6.6 | -20.1 |  |
| pin_value | close | 40k+ bets | 126-124 | 50.4 | 1.8 | -3.1 |  |
| pin_value | close | pin $10-50k | 25-24 | 51.0 | 1.9 | -4.2 |  |
| pin_value | close | pin $50k+ | 35-37 | 48.6 | 3.4 | 1.1 |  |
| pin_value | close | pin limit <$10k | 66-63 | 51.2 | 0.8 | -5.0 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 23.8 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 23.8 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 43-78-1 | 35.5 | 1.1 | -13.5 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.8 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 42-71-1 | 37.2 | 2.7 | -8.5 |  |
| follow_move+rlm | close | 40k+ bets | 42-73-1 | 36.5 | -3.5 | -20.8 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 37-66-1 | 35.9 | -3.8 | -21.8 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 17-32 | 34.7 | -3.3 | -27.5 |  |
| follow_move+sharp_gap | close | 40k+ bets | 65-63 | 50.8 | 2.4 | -4.5 |  |
| money_level+pin_value | close | 40k+ bets | 35-24 | 59.3 | 5.8 | 11.4 |  |
| rlm+rlm_quiet | close | 40k+ bets | 37-64-1 | 36.6 | -2.9 | -20.3 |  |
| rlm+rlm_ratio | close | 40k+ bets | 17-32 | 34.7 | -3.3 | -27.5 |  |
| rlm+sharp_gap | close | 40k+ bets | 25-43 | 36.8 | -4.1 | -25.0 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 12-25 | 32.4 | -4.1 | -32.5 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 20-34 | 37.0 | -3.1 | -25.2 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 17-32 | 34.7 | -3.3 | -27.5 |  |
| money_level+sharp_gap | close | 40k+ bets | 83-59-1 | 58.5 | 2.0 | 5.6 |  |
| consensus_gap+money_level | close | 40k+ bets | 16-11-1 | 59.3 | 11.4 | 19.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -12.8 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 73-35 | 67.6 | 8.0 | 14.6 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | 0.1 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.3 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 20-43-1 | 31.7 | -1.3 | -22.4 |  |
| follow_move+pin_value | close | 40k+ bets | 25-18 | 58.1 | 10.7 | 14.9 |  |
| pin_value+rlm | close | 40k+ bets | 6-12 | 33.3 | -4.9 | -22.2 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-12 | 33.3 | -4.9 | -22.2 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.0 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 27-31 | 46.6 | 0.5 | -13.4 |  |
| consensus_gap+follow_move | close | 40k+ bets | 17-32 | 34.7 | 2.5 | -13.4 |  |
| consensus_gap+rlm | close | 40k+ bets | 13-31 | 29.5 | -0.1 | -20.2 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 11-29 | 27.5 | -2.2 | -24.5 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-24 | 29.4 | -5.0 | -23.1 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 57.6 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 13-36 | 26.5 | -5.3 | -29.8 |  |
| money_moving+pin_value | close | 40k+ bets | 21-31 | 40.4 | -5.4 | -19.3 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -21.7 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 74-94 | 44.0 | -3.8 | -14.8 |  |
| follow_move+money_moving | close | 40k+ bets | 50-65-1 | 43.5 | -5.4 | -18.7 |  |
| money_moving+rlm | close | 40k+ bets | 21-43-1 | 32.8 | -7.9 | -32.5 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 16-35-1 | 31.4 | -8.6 | -35.9 |  |
| money_level+money_moving | close | 40k+ bets | 70-52 | 57.4 | -0.3 | 1.9 |  |
| money_level+pin_move | close | 40k+ bets | 61-27 | 69.3 | 10.4 | 18.7 |  |
| money_moving+pin_move | close | 40k+ bets | 54-58 | 48.2 | 0.0 | -9.7 |  |
| pin_move+pin_value | close | 40k+ bets | 28-28 | 50.0 | 4.2 | -1.6 |  |
| pin_move+sharp_gap | close | 40k+ bets | 59-57 | 50.9 | 3.1 | -3.9 |  |
| consensus_gap+pin_move | close | 40k+ bets | 14-28 | 33.3 | 1.0 | -16.8 |  |
| consensus_gap+money_delta | close | 40k+ bets | 9-13 | 40.9 | 11.9 | 8.7 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 5-18 | 21.7 | -7.3 | -49.3 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 6-16 | 27.3 | -1.7 | -33.8 |  |
| follow_move+money_delta | close | 40k+ bets | 17-28 | 37.8 | -3.6 | -21.6 |  |
| follow_move+pin_rlm | close | 40k+ bets | 16-25 | 39.0 | 1.4 | -20.4 |  |
| money_delta+money_level | close | 40k+ bets | 7-6 | 53.8 | 14.3 | 21.1 |  |
| money_delta+money_moving | close | 40k+ bets | 32-51 | 38.6 | -3.1 | -17.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 13-17 | 43.3 | 5.6 | -11.2 |  |
| money_delta+rlm | close | 40k+ bets | 16-25 | 39.0 | -2.1 | -18.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 13-17 | 43.3 | 5.0 | -8.2 |  |
| money_delta+sharp_gap | close | 40k+ bets | 29-44 | 39.7 | -1.3 | -14.7 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 16-24 | 40.0 | 1.9 | -19.2 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 16-25 | 39.0 | 0.7 | -19.0 |  |
| pin_rlm+rlm | close | 40k+ bets | 16-25 | 39.0 | 1.4 | -20.4 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 16-25 | 39.0 | 1.4 | -20.4 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 17-30 | 36.2 | -0.9 | -26.3 |  |
| follow_move+pin_move | close | 40k+ bets | 96-79 | 54.9 | 5.1 | 3.2 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 32-48 | 40.0 | -0.5 | -12.8 |  |
| money_delta+pin_move | close | 40k+ bets | 19-27 | 41.3 | -1.0 | -17.2 |  |
| money_delta+pin_value | close | 40k+ bets | 3-13 | 18.8 | -22.3 | -65.0 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-18 | 37.9 | -2.2 | -21.6 |  |
| pin_move+pin_rlm | close | 40k+ bets | 17-27 | 38.6 | 1.0 | -21.3 |  |
| pin_move+rlm | close | 40k+ bets | 36-53 | 40.4 | -0.5 | -13.1 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 16-23 | 41.0 | 2.9 | -16.4 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-10 | 16.7 | -17.5 | -68.8 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 12-19 | 38.7 | 3.1 | -19.4 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-6 | 25.0 | -10.0 | -53.2 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -17.1 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 7.6 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.0 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 32-21 | 60.4 | 5.2 | 12.2 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.0 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-13 | 50.0 | 0.8 | -5.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -16.0 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 14-8 | 63.6 | 9.1 | 19.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.0 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 24-5 | 82.8 | 26.6 | 49.7 |  |
| follow_move+sharp_gap | close | pin $10-50k | 23-15 | 60.5 | 10.9 | 12.4 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.0 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 26-27 | 49.1 | -1.1 | -7.3 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.0 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.5 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 18-13 | 58.1 | 8.9 | 7.5 |  |
| follow_move+rlm | close | pin $10-50k | 16-17 | 48.5 | 4.6 | -7.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| money_moving+rlm | close | pin $10-50k | 10-8 | 55.6 | 11.8 | 5.4 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-6 | 53.8 | 10.5 | 2.5 |  |
| rlm+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| money_level+money_moving | close | pin $10-50k | 25-16 | 61.0 | 5.0 | 12.0 |  |
| money_level+pin_move | close | pin $10-50k | 25-7 | 78.1 | 22.6 | 43.9 |  |
| money_moving+pin_move | close | pin $10-50k | 24-15 | 61.5 | 11.0 | 14.4 |  |
| money_moving+pin_value | close | pin $10-50k | 10-13 | 43.5 | -6.9 | -18.1 |  |
| pin_move+pin_value | close | pin $10-50k | 16-10 | 61.5 | 11.8 | 16.2 |  |
| pin_move+sharp_gap | close | pin $10-50k | 24-17 | 58.5 | 8.7 | 10.6 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 10-17 | 37.0 | -8.9 | -29.3 |  |
| money_delta+sharp_gap | close | pin $10-50k | 9-13 | 40.9 | -4.7 | -22.1 |  |
| follow_move+money_delta | close | pin $10-50k | 8-6 | 57.1 | 13.3 | 8.8 |  |
| follow_move+pin_move | close | pin $10-50k | 36-18 | 66.7 | 16.4 | 24.2 |  |
| follow_move+pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| follow_move+pin_value | close | pin $10-50k | 10-6 | 62.5 | 14.1 | 18.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 14.7 | 10.3 |  |
| money_delta+pin_move | close | pin $10-50k | 8-8 | 50.0 | 5.4 | -4.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 5-2 | 71.4 | 28.7 | 35.7 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -35.4 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 8-5 | 61.5 | 17.8 | 17.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 12.3 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 5-3 | 62.5 | 19.5 | 18.8 |  |
| money_moving+pin_rlm | close | pin $10-50k | 7-3 | 70.0 | 26.6 | 32.4 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_move+pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_move+rlm | close | pin $10-50k | 15-12 | 55.6 | 10.8 | 5.6 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.8 | 4.0 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 9.0 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 14.4 | 8.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 7-4 | 63.6 | 20.1 | 20.4 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.1 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.1 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.0 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 14.7 | 10.3 |  |
| rlm+sharp_gap | close | pin $10-50k | 11-9 | 55.0 | 10.8 | 4.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-4 | 50.0 | 7.0 | -5.1 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 8-7 | 53.3 | 9.4 | 1.3 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 7-5 | 58.3 | 14.7 | 10.3 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.0 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.0 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.0 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 26-56-1 | 31.7 | -6.8 | -26.0 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 24-51-1 | 32.0 | -6.3 | -25.6 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 10-27 | 27.0 | -9.1 | -39.8 |  |
| follow_move+sharp_gap | close | pin $50k+ | 42-48 | 46.7 | -1.2 | -11.7 |  |
| money_level+pin_value | close | pin $50k+ | 21-16 | 56.8 | 3.8 | 6.4 |  |
| rlm+rlm_quiet | close | pin $50k+ | 24-49-1 | 32.9 | -5.1 | -23.6 |  |
| rlm+rlm_ratio | close | pin $50k+ | 10-27 | 27.0 | -9.1 | -39.8 |  |
| rlm+sharp_gap | close | pin $50k+ | 14-34 | 29.2 | -10.3 | -37.2 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 8-21 | 27.6 | -7.1 | -40.1 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 12-27 | 30.8 | -7.9 | -35.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 10-27 | 27.0 | -9.1 | -39.8 |  |
| consensus_gap+money_level | close | pin $50k+ | 15-11-1 | 57.7 | 10.7 | 18.8 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -11.6 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 49-30 | 62.0 | 1.1 | 1.7 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | 0.1 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.0 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 19-40-1 | 32.2 | -0.4 | -19.4 |  |
| follow_move+pin_value | close | pin $50k+ | 12-12 | 50.0 | 3.3 | 3.6 |  |
| pin_value+rlm | close | pin $50k+ | 2-7 | 22.2 | -10.0 | -28.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-7 | 22.2 | -10.0 | -28.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 51-38-1 | 57.3 | 0.1 | 1.7 |  |
| consensus_gap+follow_move | close | pin $50k+ | 17-30 | 36.2 | 3.9 | -9.8 |  |
| consensus_gap+rlm | close | pin $50k+ | 13-29 | 31.0 | 1.3 | -16.4 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 11-27 | 28.9 | -0.8 | -20.5 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-21 | 32.3 | -2.7 | -15.7 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 14-18 | 43.8 | 0.2 | -19.4 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 57.6 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 13-33 | 28.3 | -3.8 | -25.3 |  |
| money_moving+pin_value | close | pin $50k+ | 11-18 | 37.9 | -4.2 | -20.3 |  |
| consensus_gap+pin_move | close | pin $50k+ | 14-27 | 34.1 | 1.7 | -14.8 |  |
| money_moving+pin_move | close | pin $50k+ | 30-43 | 41.1 | -5.9 | -22.6 |  |
| pin_move+pin_value | close | pin $50k+ | 11-18 | 37.9 | -4.2 | -20.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 9-12 | 42.9 | 13.9 | 13.9 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 5-17 | 22.7 | -6.3 | -47.0 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 6-15 | 28.6 | -0.4 | -30.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-22 | 29.0 | -11.2 | -35.3 |  |
| follow_move+money_moving | close | pin $50k+ | 32-52-1 | 38.1 | -10.7 | -28.3 |  |
| follow_move+pin_rlm | close | pin $50k+ | 9-21 | 30.0 | -5.5 | -35.4 |  |
| money_delta+money_level | close | pin $50k+ | 5-6 | 45.5 | 7.8 | 8.7 |  |
| money_delta+money_moving | close | pin $50k+ | 22-34 | 39.3 | -0.3 | -12.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 8-15 | 34.8 | -1.5 | -25.4 |  |
| money_delta+rlm | close | pin $50k+ | 8-20 | 28.6 | -11.4 | -35.5 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-14 | 36.4 | -0.2 | -17.9 |  |
| money_delta+sharp_gap | close | pin $50k+ | 20-31 | 39.2 | 0.2 | -11.4 |  |
| money_level+money_moving | close | pin $50k+ | 45-36 | 55.6 | -3.0 | -3.2 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 9-21 | 30.0 | -6.4 | -36.5 |  |
| money_moving+rlm | close | pin $50k+ | 11-35-1 | 23.9 | -15.7 | -47.0 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 9-21 | 30.0 | -6.4 | -33.5 |  |
| money_moving+sharp_gap | close | pin $50k+ | 48-67 | 41.7 | -5.1 | -18.2 |  |
| pin_rlm+rlm | close | pin $50k+ | 9-21 | 30.0 | -5.5 | -35.4 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 9-21 | 30.0 | -5.5 | -35.4 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 10-26 | 27.8 | -7.4 | -40.6 |  |
| follow_move+pin_move | close | pin $50k+ | 58-60 | 49.2 | -0.5 | -7.0 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 20-38 | 34.5 | -4.3 | -19.2 |  |
| money_delta+pin_move | close | pin $50k+ | 11-19 | 36.7 | -4.4 | -23.8 |  |
| money_delta+pin_value | close | pin $50k+ | 2-4 | 33.3 | -0.6 | -38.4 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-14 | 30.0 | -8.7 | -34.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 9-29-1 | 23.7 | -15.1 | -48.7 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-23 | 30.3 | -5.4 | -35.2 |  |
| pin_move+rlm | close | pin $50k+ | 21-41 | 33.9 | -5.5 | -21.2 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-19 | 32.1 | -3.8 | -30.8 |  |
| pin_move+sharp_gap | close | pin $50k+ | 35-40 | 46.7 | 0.1 | -11.9 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-8 | 0.0 | -30.7 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 8-16 | 33.3 | -0.2 | -27.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -29.0 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -17.1 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 7.6 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.1 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 36-20 | 64.3 | 3.5 | 4.3 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 19.2 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.8 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 52.5 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 8-12 | 40.0 | -6.3 | -23.8 | 0.12 |
| rlm_quiet | early | pin $10-50k | 6-6 | 50.0 | 2.5 | -4.9 | 0.33 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| pin_move | early | <10k bets | 47-41 | 53.4 | 0.2 | 3.0 | 0.49 |
| pin_move | early | pin $10-50k | 13-12 | 52.0 | -0.7 | -3.8 | -0.14 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.0 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 34-28 | 54.8 | 1.7 | 7.3 | 0.66 |
| pin_rlm | early | <10k bets | 6-11 | 35.3 | 5.4 | 4.4 | -0.11 |
| pin_rlm | early | pin $10-50k | 1-4 | 20.0 | -9.0 | -58.4 | 0.14 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 11.3 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.0 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.0 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 24-46 | 34.3 | -1.0 | -18.8 | -0.14 |
| pre_move | early | pin $10-50k | 6-10 | 37.5 | 2.2 | -19.1 | -0.59 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.0 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 17-30 | 36.2 | 0.9 | -10.5 | 0.2 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 7.6 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 33-32-1 | 50.8 | -0.5 | -2.9 | -0.27 |
| follow_move | early | pin $10-50k | 19-17 | 52.8 | 1.1 | 0.7 | -0.06 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 19.2 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 9-11-1 | 45.0 | -5.6 | -13.7 | -0.65 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm | early | <10k bets | 8-12 | 40.0 | -4.8 | -23.3 | 0.07 |
| rlm | early | pin $10-50k | 5-5 | 50.0 | 4.5 | -4.2 | 0.35 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.0 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.4 | -19.9 | -0.06 |
| money_level | early | <10k bets | 165-93-1 | 64.0 | 5.2 | 9.9 | -0.24 |
| money_level | early | pin $10-50k | 43-34 | 55.8 | -1.1 | 0.8 | -0.07 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.1 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 100-55-1 | 64.5 | 5.1 | 8.4 | -0.49 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.8 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.3 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 133-108 | 55.2 | 6.9 | 6.7 | 0.11 |
| sharp_gap | early | pin $10-50k | 39-35 | 52.7 | 2.9 | -0.6 | -0.38 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.2 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 79-63 | 55.6 | 8.1 | 9.3 | 0.28 |
| money_moving | early | <10k bets | 28-25 | 52.8 | 1.4 | -1.6 | -0.35 |
| money_moving | early | pin $10-50k | 11-8 | 57.9 | 5.9 | 11.7 | -0.07 |
| money_moving | early | pin limit <$10k | 13-14 | 48.1 | -4.1 | -13.8 | -0.47 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -19.2 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.9 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 67-70 | 48.9 | 1.0 | -3.0 | 0.39 |
| pin_value | early | pin $10-50k | 17-8 | 68.0 | 15.2 | 39.4 | 0.18 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.5 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 52-66 | 44.1 | -3.0 | -13.7 | 0.41 |
| book_lag | early | <10k bets | 13-8 | 61.9 | 15.4 | 34.7 | -1.26 |
| book_lag | early | pin $10-50k | 8-3 | 72.7 | 26.9 | 69.4 | -0.75 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.2 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.7 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.6 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 40-72-1 | 35.7 | 0.8 | -13.9 | 0.56 |
| consensus_gap | early | pin $10-50k | 15-20 | 42.9 | 2.6 | -5.8 | 1.07 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.1 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 20-44-1 | 31.2 | -1.0 | -17.4 | 0.21 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.7 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -6.3 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.0 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 21.0 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 7.6 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.9 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 1.3 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.6 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.0 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -45.0 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.6 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 21-15-1 | 58.3 | 3.4 | 11.4 | -0.41 |
| follow_move+money_moving | early | <10k bets | 7-4 | 63.6 | 9.0 | 18.4 | -0.37 |
| follow_move+pin_value | early | <10k bets | 6-2 | 75.0 | 19.3 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | <10k bets | 17-12 | 58.6 | 5.2 | 12.8 | -0.1 |
| money_level+money_moving | early | <10k bets | 17-12 | 58.6 | 1.2 | 6.2 | -0.64 |
| money_level+pin_value | early | <10k bets | 20-12 | 62.5 | 8.2 | 17.5 | 0.0 |
| money_level+sharp_gap | early | <10k bets | 93-47 | 66.4 | 10.4 | 20.6 | -0.07 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.4 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 16-11 | 59.3 | 8.5 | 11.6 | -0.12 |
| pin_value+sharp_gap | early | <10k bets | 24-22 | 52.2 | 5.7 | 5.7 | 0.53 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -14.7 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 8-12 | 40.0 | -4.8 | -23.3 | 0.07 |
| follow_move+rlm_quiet | early | <10k bets | 8-12 | 40.0 | -6.3 | -23.8 | 0.12 |
| rlm+rlm_quiet | early | <10k bets | 7-11 | 38.9 | -6.2 | -25.5 | 0.11 |
| pin_move+pin_value | early | <10k bets | 10-8 | 55.6 | 6.1 | 31.8 | 1.09 |
| consensus_gap+pin_move | early | <10k bets | 9-9 | 50.0 | 13.9 | 42.3 | 1.75 |
| consensus_gap+sharp_gap | early | <10k bets | 28-40 | 41.2 | 6.8 | -5.3 | 0.63 |
| pin_move+sharp_gap | early | <10k bets | 26-15 | 63.4 | 11.1 | 30.2 | 0.25 |
| consensus_gap+money_level | early | <10k bets | 15-5-1 | 75.0 | 23.4 | 36.4 | 1.08 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.2 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 4-3 | 57.1 | 14.2 | 12.7 | -0.89 |
| pre_move+sharp_gap | early | <10k bets | 24-46 | 34.3 | -1.0 | -18.8 | -0.14 |
| consensus_gap+pin_value | early | <10k bets | 9-17 | 34.6 | -3.6 | -6.0 | 1.43 |
| money_level+pin_move | early | <10k bets | 32-18 | 64.0 | 2.3 | 7.0 | 0.32 |
| money_moving+pin_move | early | <10k bets | 3-4 | 42.9 | -12.3 | -18.8 | -0.94 |
| consensus_gap+pin_rlm | early | <10k bets | 5-11 | 31.2 | 2.2 | -1.3 | -0.18 |
| consensus_gap+pre_move | early | <10k bets | 12-31 | 27.9 | -1.1 | -21.7 | -0.1 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 6-11 | 35.3 | 5.4 | 4.4 | -0.11 |
| pin_rlm+sharp_gap | early | <10k bets | 6-11 | 35.3 | 5.4 | 4.4 | -0.11 |
| book_lag+money_level | early | <10k bets | 7-3 | 70.0 | 12.6 | 29.7 | -0.19 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.1 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-2 | 83.3 | 37.7 | 70.4 | -1.22 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.8 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-13 | 23.5 | -11.9 | -35.8 | 1.17 |
| consensus_gap+money_moving | early | <10k bets | 3-4 | 42.9 | 5.9 | -17.0 | 1.21 |
| money_moving+pre_move | early | <10k bets | 3-4 | 42.9 | 4.7 | -15.7 | 1.19 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.0 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 71.0 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.2 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 9-10 | 47.4 | -7.8 | -9.1 | -0.58 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 24.2 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 2-2 | 50.0 | 0.0 | -4.5 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 2-2 | 50.0 | 0.0 | -4.5 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 5-4 | 55.6 | 24.8 | 74.1 | 0.64 |
| pin_move+pre_move | early | <10k bets | 5-4 | 55.6 | 24.8 | 74.1 | 0.64 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 45.5 | 83.7 | -0.38 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.1 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.6 | 83.3 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-4 | 73.3 | 16.9 | 38.4 | 0.17 |
| money_level+sharp_gap | early | pin $10-50k | 28-21 | 57.1 | 2.1 | 5.3 | -0.33 |
| pin_value+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 11.1 | 21.9 | 0.24 |
| money_level+pre_move | early | pin $10-50k | 2-2 | 50.0 | 6.5 | 2.8 | 0.85 |
| pre_move+sharp_gap | early | pin $10-50k | 6-10 | 37.5 | 2.2 | -19.1 | -0.59 |
| consensus_gap+pre_move | early | pin $10-50k | 4-6 | 40.0 | 11.0 | -11.2 | 0.37 |
| consensus_gap+sharp_gap | early | pin $10-50k | 10-9 | 52.6 | 14.8 | 5.2 | 0.34 |
| follow_move+money_level | early | pin $10-50k | 10-9 | 52.6 | -2.6 | 0.8 | -0.21 |
| follow_move+money_moving | early | pin $10-50k | 5-2 | 71.4 | 18.2 | 35.9 | -0.21 |
| follow_move+pin_value | early | pin $10-50k | 6-0 | 100.0 | 44.9 | 88.4 | 0.33 |
| follow_move+sharp_gap | early | pin $10-50k | 10-7 | 58.8 | 4.8 | 11.6 | -0.09 |
| money_level+money_moving | early | pin $10-50k | 4-5 | 44.4 | -12.9 | -14.8 | -0.46 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.0 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 5-4 | 55.6 | 6.0 | 7.5 | 0.09 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.6 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 10-8 | 55.6 | -2.5 | 2.0 | -0.24 |
| money_moving+pin_move | early | pin $10-50k | 3-2 | 60.0 | 2.8 | 13.7 | -0.32 |
| follow_move+rlm | early | pin $10-50k | 5-5 | 50.0 | 4.5 | -4.2 | 0.35 |
| follow_move+rlm_quiet | early | pin $10-50k | 6-6 | 50.0 | 2.5 | -4.9 | 0.33 |
| rlm+rlm_quiet | early | pin $10-50k | 5-5 | 50.0 | 4.5 | -4.2 | 0.35 |
| book_lag+money_level | early | pin $10-50k | 4-2 | 66.7 | 13.9 | 30.7 | 0.57 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 24.6 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-2 | 75.0 | 28.1 | 52.1 | -1.24 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.5 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-3 | 72.7 | 19.3 | 38.3 | 1.88 |
| consensus_gap+pin_value | early | pin $10-50k | 5-3 | 62.5 | 14.0 | 50.0 | 0.61 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.9 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 2-1 | 66.7 | 28.1 | 31.4 | 2.1 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-4 | 20.0 | -9.0 | -58.4 | 0.14 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-1 | 50.0 | 21.0 | 4.0 | 2.15 |
| pin_rlm+pre_move | early | pin $10-50k | 1-4 | 20.0 | -9.0 | -58.4 | 0.14 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-4 | 20.0 | -9.0 | -58.4 | 0.14 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.2 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 6-6 | 50.0 | -5.1 | -4.4 | -0.58 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 42.4 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 7-5 | 58.3 | 4.5 | 4.5 | -1.37 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 42.4 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 49.6 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-4 | 20.0 | -23.1 | -62.8 | 2.52 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-2 | 0.0 | -35.7 | -100.0 | 1.65 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 57.6 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 1-0 | 100.0 | 57.6 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 57.6 | 90.9 | 0.0 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 57.6 | 83.3 | 0.5 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 19.2 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.6 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.7 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.0 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.0 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.0 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -71.0 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 9-9 | 50.0 | -2.7 | -6.4 | -0.14 |
| money_level+sharp_gap | early | pin limit <$10k | 53-25 | 67.9 | 11.6 | 22.3 | -0.14 |
| pin_value+sharp_gap | early | pin limit <$10k | 15-18 | 45.5 | 1.6 | -4.4 | 0.64 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.3 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| pin_move+pin_value | early | pin limit <$10k | 6-8 | 42.9 | -4.3 | 15.9 | 1.05 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.1 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 14-27 | 34.1 | 1.4 | -12.1 | 0.42 |
| money_level+money_moving | early | pin limit <$10k | 10-7 | 58.8 | 1.2 | 2.7 | -0.95 |
| pin_move+sharp_gap | early | pin limit <$10k | 19-9 | 67.9 | 16.8 | 45.9 | 0.76 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 7.8 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -14.3 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.3 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 7.1 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 17-30 | 36.2 | 0.9 | -10.5 | 0.2 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.4 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 7-7 | 50.0 | -0.7 | -8.4 | -0.26 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.4 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21 | 27.6 | -1.4 | -14.1 | -0.08 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 11.3 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 11.3 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.7 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -8.7 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 14.3 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -16.0 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.0 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.0 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 22-9 | 71.0 | 7.4 | 13.4 | 0.48 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.3 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-4 | 42.9 | -12.6 | -17.0 | -0.57 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -57.6 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 40.1 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 40.1 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.1 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.5 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 42.4 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 56.7 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 71.0 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 71.0 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
