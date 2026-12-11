# NFL scorecard

Generated 2026-12-11 12:08 UTC. 86 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 43 on or after it (forward).**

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
this sample ran **60.0% favourites** (n=85)
**52.3% overs** (n=86) and **72.1% moneyline favourites** (n=86) and **50.0% team-total overs** (n=172).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=43 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 3-6 | 33.3 | 47.4 | -14.0 | -3.07 | -34.2 | 0.17 | 33.3 | keep collecting (9/30) |
| pin_move | both | 22-18 | 55.0 | 51.9 | 3.1 | +5.75 | 14.4 | 0.77 | 52.5 | no edge shown yet |
| pin_rlm | both | 3-6 | 33.3 | 36.4 | -3.1 | +2.05 | 22.8 | 0.39 | 55.6 | keep collecting (9/30) |
| pre_move | both | 11-23 | 32.4 | 39.9 | -7.5 | -4.86 | -14.3 | -0.31 | 41.2 | DROP: below break-even |
| follow_move | both | 15-15-1 | 50.0 | 50.3 | -0.3 | -1.09 | -3.5 | -0.4 | 25.8 | no edge shown yet |
| rlm | both | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | keep collecting (8/30) |
| rlm_ratio | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | both | 74-53-1 | 58.3 | 56.0 | 2.3 | -1.57 | -1.2 | -0.26 | 37.5 | no edge shown yet |
| sharp_gap | both | 56-57 | 49.6 | 48.8 | 0.8 | -1.37 | -1.2 | 0.08 | 43.4 | no edge shown yet |
| money_moving | both | 7-5 | 58.3 | 50.8 | 7.5 | +1.36 | 11.4 | -0.86 | 33.3 | keep collecting (12/30) |
| pin_value | both | 31-37 | 45.6 | 48.7 | -3.1 | -2.5 | -3.7 | 0.5 | 45.6 | no edge shown yet |
| book_lag | both | 9-5 | 64.3 | 49.9 | 14.4 | +5.91 | 42.2 | -2.24 | 28.6 | keep collecting (14/30) |
| consensus_gap | both | 21-32-1 | 39.6 | 38.7 | 1.0 | +2.6 | 4.8 | 1.11 | 53.7 | DROP: below break-even |
| consensus_gap+money_level | both | 8-3-1 | 72.7 | 52.2 | 20.6 | +3.9 | 32.5 | 2.3 | 58.3 | keep collecting (11/30) |
| consensus_gap+pin_value | both | 7-8 | 46.7 | 42.2 | 4.5 | +5.7 | 38.0 | 1.67 | 46.7 | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 12-19 | 38.7 | 38.5 | 0.3 | -0.55 | -1.8 | 1.06 | 51.6 | DROP: below break-even |
| follow_move+rlm | both | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 3-6 | 33.3 | 47.4 | -14.0 | -3.07 | -34.2 | 0.17 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 9-8 | 52.9 | 53.0 | -0.1 | -0.21 | -1.3 | -0.12 | 29.4 | keep collecting (17/30) |
| money_level+sharp_gap | both | 35-26 | 57.4 | 54.4 | 3.0 | +2.45 | 4.0 | -0.08 | 44.3 | no edge shown yet |
| pin_value+sharp_gap | both | 10-13 | 43.5 | 47.1 | -3.7 | -0.87 | -3.8 | 0.38 | 43.5 | keep collecting (23/30) |
| rlm+rlm_quiet | both | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| money_level+pin_move | both | 14-12 | 53.8 | 57.0 | -3.2 | -2.68 | -10.3 | 0.27 | 46.2 | keep collecting (26/30) |
| pre_move+sharp_gap | both | 11-23 | 32.4 | 39.9 | -7.5 | -4.86 | -14.3 | -0.31 | 41.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 5-16 | 23.8 | 34.9 | -11.1 | -3.58 | -17.0 | 0.01 | 42.9 | keep collecting (21/30) |
| pin_value+pre_move | both | 2-7 | 22.2 | 39.1 | -16.9 | -1.87 | -20.7 | 0.91 | 55.6 | keep collecting (9/30) |
| follow_move+money_level | both | 9-7-1 | 56.2 | 52.4 | 3.9 | +1.28 | 7.5 | -0.62 | 23.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 3-4 | 42.9 | 53.4 | -10.5 | -1.27 | -18.1 | -1.0 | 14.3 | keep collecting (7/30) |
| follow_move+sharp_gap | both | 5-5 | 50.0 | 52.9 | -2.9 | -0.33 | -3.3 | -0.6 | 30.0 | keep collecting (10/30) |
| pin_move+sharp_gap | both | 12-10 | 54.5 | 52.4 | 2.1 | +4.84 | 22.0 | 0.14 | 54.5 | keep collecting (22/30) |
| book_lag+money_level | both | 5-2 | 71.4 | 57.7 | 13.7 | +1.86 | 26.5 | -0.61 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | both | 3-0 | 100.0 | 58.2 | 41.8 | +2.12 | 70.6 | -0.17 | 66.7 | keep collecting (3/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 54.8 | -4.8 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 3-1 | 75.0 | 52.4 | 22.6 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 3-2 | 60.0 | 37.7 | 22.3 | +6.05 | 121.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_move+pre_move | both | 3-2 | 60.0 | 37.7 | 22.3 | +6.05 | 121.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | both | 3-6 | 33.3 | 36.4 | -3.1 | +2.05 | 22.8 | 0.39 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 3-6 | 33.3 | 36.4 | -3.1 | +2.05 | 22.8 | 0.39 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 2-6 | 25.0 | 34.9 | -9.9 | +1.1 | 13.7 | 0.31 | 50.0 | keep collecting (8/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 34.9 | -9.9 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 3-2 | 60.0 | 38.9 | 21.1 | +3.8 | 76.0 | 0.14 | 60.0 | keep collecting (5/30) |
| book_lag+pre_move | both | 3-0 | 100.0 | 41.5 | 58.5 | +3.41 | 113.7 | -5.03 | 0.0 | keep collecting (3/30) |
| book_lag+sharp_gap | both | 6-1 | 85.7 | 49.1 | 36.6 | +5.06 | 72.3 | -2.37 | 14.3 | keep collecting (7/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 49.8 | 50.2 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 6-4 | 60.0 | 48.9 | 11.1 | +6.21 | 62.1 | 1.53 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 5-4 | 55.6 | 42.7 | 12.9 | +7.64 | 84.9 | 3.73 | 88.9 | keep collecting (9/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 54.8 | 45.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 5-4 | 55.6 | 52.8 | 2.8 | +0.45 | 5.0 | -1.06 | 33.3 | keep collecting (9/30) |
| money_moving+sharp_gap | both | 5-3 | 62.5 | 53.0 | 9.5 | +1.5 | 18.8 | -1.0 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | both | 2-1 | 66.7 | 51.6 | 15.1 | +0.94 | 31.4 | 0.17 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 53.0 | -3.0 | -0.14 | -6.9 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 2-2 | 50.0 | 53.0 | -3.0 | -0.23 | -5.7 | -1.38 | 25.0 | keep collecting (4/30) |
| consensus_gap+money_moving | both | 1-1 | 50.0 | 44.8 | 5.2 | -0.14 | -6.9 | 0.35 | 50.0 | keep collecting (2/30) |
| money_moving+rlm | both | 1-0 | 100.0 | 45.2 | 54.8 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | both | 1-0 | 100.0 | 45.2 | 54.8 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pre_move | both | 1-0 | 100.0 | 54.8 | 45.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 3-6 | 33.3 | 47.4 | -14.0 | -3.07 | -34.2 | 0.17 | 33.3 | keep collecting (9/30) |
| pin_move | moneyline | 10-6 | 62.5 | 53.8 | 8.7 | +6.96 | 43.5 | 1.83 | 68.8 | keep collecting (16/30) |
| pin_move | spread | 7-5 | 58.3 | 51.6 | 6.7 | +1.25 | 10.4 | -0.04 | 41.7 | keep collecting (12/30) |
| pin_move | total | 5-7 | 41.7 | 49.8 | -8.1 | -2.46 | -20.5 | 0.17 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 2-6 | 25.0 | 34.9 | -9.9 | +1.1 | 13.7 | 0.31 | 50.0 | keep collecting (8/30) |
| pin_rlm | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 6-16 | 27.3 | 34.9 | -7.6 | -2.38 | -10.8 | -0.57 | 40.9 | keep collecting (22/30) |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 4-6 | 40.0 | 48.8 | -8.8 | -2.35 | -23.5 | 0.3 | 50.0 | keep collecting (10/30) |
| follow_move | spread | 15-15-1 | 50.0 | 50.3 | -0.3 | -1.09 | -3.5 | -0.4 | 25.8 | no edge shown yet |
| rlm | spread | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | keep collecting (8/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | moneyline | 30-13 | 69.8 | 64.4 | 5.4 | -1.27 | -3.0 | -0.15 | 44.2 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 24-17-1 | 58.5 | 52.4 | 6.1 | +4.29 | 10.2 | -0.13 | 33.3 | no edge shown yet |
| money_level | total | 20-23 | 46.5 | 50.9 | -4.4 | -4.59 | -10.7 | -0.51 | 34.9 | no edge shown yet |
| sharp_gap | moneyline | 14-24 | 36.8 | 45.2 | -8.4 | -6.15 | -16.2 | 0.07 | 44.7 | DROP: below break-even |
| sharp_gap | spread | 20-15 | 57.1 | 51.2 | 5.9 | +2.72 | 7.8 | -0.23 | 34.3 | no edge shown yet |
| sharp_gap | total | 22-18 | 55.0 | 49.9 | 5.1 | +2.06 | 5.2 | 0.35 | 50.0 | no edge shown yet |
| money_moving | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 | -1.3 | 0.0 | keep collecting (1/30) |
| money_moving | spread | 5-1 | 83.3 | 53.2 | 30.2 | +3.58 | 59.7 | 0.17 | 50.0 | keep collecting (6/30) |
| money_moving | total | 2-3 | 40.0 | 51.2 | -11.2 | -1.22 | -24.4 | -2.0 | 20.0 | keep collecting (5/30) |
| pin_value | moneyline | 3-6 | 33.3 | 34.9 | -1.6 | +4.3 | 47.8 | 2.5 | 55.6 | keep collecting (9/30) |
| pin_value | spread | 11-4 | 73.3 | 52.9 | 20.5 | +5.57 | 37.2 | 0.3 | 33.3 | keep collecting (15/30) |
| pin_value | total | 4-11 | 26.7 | 49.6 | -22.9 | -7.44 | -49.6 | -0.07 | 40.0 | keep collecting (15/30) |
| pin_value | tt_away | 3-6 | 33.3 | 50.4 | -17.1 | -3.71 | -41.3 | 0.11 | 44.4 | keep collecting (9/30) |
| pin_value | tt_home | 10-10 | 50.0 | 50.2 | -0.2 | -1.21 | -6.1 | 0.35 | 55.0 | keep collecting (20/30) |
| book_lag | moneyline | 4-4 | 50.0 | 46.2 | 3.8 | +2.53 | 31.6 | -3.98 | 25.0 | keep collecting (8/30) |
| book_lag | spread | 5-1 | 83.3 | 54.8 | 28.6 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 13-30 | 30.2 | 35.6 | -5.4 | -2.17 | -5.0 | 1.3 | 53.5 | DROP: below break-even |
| consensus_gap | spread | 8-2-1 | 80.0 | 51.9 | 28.1 | +4.77 | 43.3 | 0.36 | 54.5 | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 3-6 | 33.3 | 34.9 | -1.6 | +4.3 | 47.8 | 2.5 | 55.6 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 5-16 | 23.8 | 34.9 | -11.1 | -3.58 | -17.0 | 0.01 | 42.9 | keep collecting (21/30) |
| consensus_gap+sharp_gap | moneyline | 6-18 | 25.0 | 34.9 | -9.9 | -4.62 | -19.2 | 1.1 | 45.8 | keep collecting (24/30) |
| pin_value+pre_move | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -0.7 | -11.7 | 1.2 | 50.0 | keep collecting (6/30) |
| pin_value+sharp_gap | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -0.7 | -11.7 | 1.2 | 50.0 | keep collecting (6/30) |
| pre_move+sharp_gap | moneyline | 6-16 | 27.3 | 34.9 | -7.6 | -2.38 | -10.8 | -0.57 | 40.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 65.1 | -15.1 | -0.61 | -30.8 | -2.65 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 65.1 | 34.9 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 6-4 | 60.0 | 65.1 | -5.1 | -1.82 | -18.2 | 1.14 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | moneyline | 2-6 | 25.0 | 34.9 | -9.9 | +1.1 | 13.7 | 0.31 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 34.9 | -9.9 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 2-6 | 25.0 | 34.9 | -9.9 | +1.1 | 13.7 | 0.31 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 2-6 | 25.0 | 34.9 | -9.9 | +1.1 | 13.7 | 0.31 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 2-2 | 50.0 | 34.9 | 15.1 | +2.94 | 73.5 | -0.32 | 50.0 | keep collecting (4/30) |
| book_lag+pre_move | moneyline | 2-0 | 100.0 | 34.9 | 65.1 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | moneyline | 2-0 | 100.0 | 34.9 | 65.1 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| money_level+sharp_gap | moneyline | 8-6 | 57.1 | 63.0 | -5.8 | -1.77 | -12.6 | 0.13 | 50.0 | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 5-5 | 50.0 | 53.0 | -3.0 | +3.57 | 35.7 | 0.46 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_move | moneyline | 4-3 | 57.1 | 39.2 | 17.9 | +7.78 | 111.1 | 4.37 | 85.7 | keep collecting (7/30) |
| pin_move+pin_rlm | moneyline | 2-2 | 50.0 | 34.9 | 15.1 | +5.1 | 127.5 | 1.3 | 75.0 | keep collecting (4/30) |
| pin_move+pre_move | moneyline | 2-2 | 50.0 | 34.9 | 15.1 | +5.1 | 127.5 | 1.3 | 75.0 | keep collecting (4/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 34.9 | 65.1 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.04 | -1.9 | 12.8 | 100.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-0 | 100.0 | 34.9 | 65.1 | +6.7 | 335.0 | 5.15 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 | -1.3 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| consensus_gap+money_level | spread | 7-2-1 | 77.8 | 52.6 | 25.1 | +3.93 | 39.3 | 0.2 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 53.2 | 13.5 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 6-1 | 85.7 | 50.7 | 35.0 | +4.07 | 58.2 | 0.93 | 71.4 | keep collecting (7/30) |
| follow_move+rlm | spread | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 3-6 | 33.3 | 47.4 | -14.0 | -3.07 | -34.2 | 0.17 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-3 | 75.0 | 54.0 | 21.0 | +4.79 | 39.9 | 0.42 | 33.3 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 15-9 | 62.5 | 52.8 | 9.7 | +4.26 | 17.8 | -0.15 | 37.5 | keep collecting (24/30) |
| pin_value+sharp_gap | spread | 7-3 | 70.0 | 52.9 | 17.1 | +3.09 | 30.9 | 0.15 | 30.0 | keep collecting (10/30) |
| rlm+rlm_quiet | spread | 3-5 | 37.5 | 46.4 | -8.9 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+money_level | spread | 9-7-1 | 56.2 | 52.4 | 3.9 | +1.28 | 7.5 | -0.62 | 23.5 | keep collecting (16/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 53.4 | -10.5 | -1.27 | -18.1 | -1.0 | 14.3 | keep collecting (7/30) |
| follow_move+sharp_gap | spread | 5-5 | 50.0 | 52.9 | -2.9 | -0.33 | -3.3 | -0.6 | 30.0 | keep collecting (10/30) |
| money_level+pin_move | spread | 5-5 | 50.0 | 52.9 | -2.9 | -0.54 | -5.4 | -0.35 | 30.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 4-3 | 57.1 | 53.4 | 3.7 | +0.6 | 8.6 | -0.79 | 28.6 | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 54.8 | -4.8 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 52.4 | 22.6 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 54.8 | 25.2 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 54.8 | 45.2 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 54.8 | 45.2 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 54.8 | 25.2 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 54.8 | 20.2 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 54.8 | -4.8 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 54.8 | 45.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 3-1 | 75.0 | 54.8 | 20.2 | +1.67 | 41.9 | 0.12 | 50.0 | keep collecting (4/30) |
| money_moving+sharp_gap | spread | 3-1 | 75.0 | 54.8 | 20.2 | +1.72 | 43.0 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 51.6 | 15.1 | +0.94 | 31.4 | 0.17 | 66.7 | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 2-0 | 100.0 | 54.8 | 45.2 | +1.77 | 88.5 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 1-0 | 100.0 | 45.2 | 54.8 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 45.2 | 54.8 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 3-3 | 50.0 | 50.4 | -0.4 | -0.32 | -5.4 | -0.17 | 50.0 | keep collecting (6/30) |
| pre_move+sharp_gap | total | 4-6 | 40.0 | 48.8 | -8.8 | -2.35 | -23.5 | 0.3 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 12-11 | 52.2 | 50.8 | 1.4 | -0.04 | -0.2 | -0.13 | 47.8 | keep collecting (23/30) |
| pin_value+pre_move | total | 1-1 | 50.0 | 48.8 | 1.2 | -0.17 | -8.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 2-5 | 28.6 | 49.5 | -20.9 | -3.26 | -46.5 | 0.0 | 57.1 | keep collecting (7/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 49.8 | 10.2 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 0-5 | 0.0 | 50.7 | -50.7 | -5.0 | -100.0 | -1.4 | 20.0 | keep collecting (5/30) |
| money_level+money_moving | total | 2-3 | 40.0 | 51.2 | -11.2 | -1.22 | -24.4 | -2.0 | 20.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_moving+pin_move | total | 0-1 | 0.0 | 51.2 | -51.2 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 0-2 | 0.0 | 51.2 | -51.2 | -2.0 | -100.0 | -3.5 | 0.0 | keep collecting (2/30) |
| money_moving+sharp_gap | total | 2-2 | 50.0 | 51.2 | -1.2 | -0.22 | -5.5 | -1.5 | 25.0 | keep collecting (4/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 24-26-1 | 48.0 | 44.0 | 4.0 | +3.3 | 6.5 |  |  | no edge shown yet |
| pin_move | both | 55-50 | 52.4 | 49.5 | 2.9 | +2.03 | 1.9 |  |  | no edge shown yet |
| money_delta | both | 19-26 | 42.2 | 46.3 | -4.0 | -4.14 | -9.2 |  |  | no edge shown yet |
| pin_rlm | both | 7-16 | 30.4 | 42.4 | -11.9 | -8.74 | -38.0 |  |  | keep collecting (23/30) |
| pre_move | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 92-75-1 | 55.1 | 50.2 | 4.9 | +8.71 | 5.2 |  |  | no edge shown yet |
| rlm | both | 25-30-1 | 45.5 | 44.6 | 0.9 | +0.17 | 0.3 |  |  | no edge shown yet |
| rlm_ratio | both | 6-12 | 33.3 | 43.3 | -10.0 | -5.74 | -31.9 |  |  | keep collecting (18/30) |
| money_level | both | 73-54-1 | 57.5 | 54.7 | 2.7 | -0.54 | -0.4 |  |  | no edge shown yet |
| sharp_gap | both | 49-66-1 | 42.6 | 48.6 | -6.0 | -17.56 | -15.1 |  |  | DROP: below break-even |
| money_moving | both | 55-63-1 | 46.6 | 50.7 | -4.1 | -12.54 | -10.5 |  |  | no edge shown yet |
| pin_value | both | 49-62 | 44.1 | 48.4 | -4.3 | -11.85 | -10.7 |  |  | DROP: below break-even |
| consensus_gap | both | 19-34-1 | 35.8 | 38.3 | -2.4 | +0.14 | 0.3 |  |  | DROP: below break-even |
| follow_move+money_level | both | 32-18 | 64.0 | 55.8 | 8.2 | +4.44 | 8.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 24-25-1 | 49.0 | 51.3 | -2.3 | -4.71 | -9.4 |  |  | no edge shown yet |
| money_level+money_moving | both | 32-28 | 53.3 | 55.3 | -1.9 | -4.12 | -6.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 8-15 | 34.8 | 46.2 | -11.4 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| money_moving+pin_move | both | 25-27 | 48.1 | 49.9 | -1.9 | -4.75 | -9.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 31-43 | 41.9 | 49.6 | -7.7 | -12.5 | -16.9 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 28-32 | 46.7 | 48.6 | -2.0 | -6.8 | -11.3 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 7-13 | 35.0 | 35.9 | -0.9 | +0.43 | 2.2 |  |  | keep collecting (20/30) |
| consensus_gap+rlm | both | 6-12 | 33.3 | 34.9 | -1.6 | +0.54 | 3.0 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | both | 6-11 | 35.3 | 34.9 | 0.4 | +1.54 | 9.1 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | both | 1-6 | 14.3 | 34.9 | -20.6 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | both | 7-23-1 | 23.3 | 37.2 | -13.9 | -10.65 | -34.3 |  |  | DROP: below break-even |
| follow_move+rlm | both | 25-30-1 | 45.5 | 44.6 | 0.9 | +0.17 | 0.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 24-26-1 | 48.0 | 44.0 | 4.0 | +3.3 | 6.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 6-12 | 33.3 | 43.3 | -10.0 | -5.74 | -31.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 27-28 | 49.1 | 49.5 | -0.4 | -3.76 | -6.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 24-26-1 | 48.0 | 44.0 | 4.0 | +3.3 | 6.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 6-12 | 33.3 | 43.3 | -10.0 | -5.74 | -31.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 11-18 | 37.9 | 46.7 | -8.7 | -7.07 | -24.4 |  |  | keep collecting (29/30) |
| rlm_quiet+rlm_ratio | both | 5-9 | 35.7 | 41.6 | -5.9 | -3.61 | -25.8 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | both | 10-14 | 41.7 | 45.9 | -4.2 | -3.94 | -16.4 |  |  | keep collecting (24/30) |
| rlm_ratio+sharp_gap | both | 6-12 | 33.3 | 43.3 | -10.0 | -5.74 | -31.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 50-40 | 55.6 | 50.0 | 5.6 | +7.51 | 8.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 6-11 | 35.3 | 43.8 | -8.5 | -4.74 | -27.9 |  |  | keep collecting (17/30) |
| money_moving+pin_rlm | both | 7-11 | 38.9 | 44.5 | -5.6 | -3.74 | -20.8 |  |  | keep collecting (18/30) |
| money_moving+rlm | both | 11-14-1 | 44.0 | 47.5 | -3.5 | -3.1 | -11.9 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | both | 10-10-1 | 50.0 | 46.7 | 3.3 | +0.03 | 0.1 |  |  | keep collecting (20/30) |
| money_moving+rlm_ratio | both | 6-8 | 42.9 | 45.7 | -2.9 | -1.74 | -12.4 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | both | 7-15 | 31.8 | 42.7 | -10.9 | -7.74 | -35.2 |  |  | keep collecting (22/30) |
| pin_move+rlm | both | 23-25 | 47.9 | 45.3 | 2.6 | +2.37 | 4.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 22-21 | 51.2 | 44.7 | 6.5 | +5.5 | 12.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 6-11 | 35.3 | 43.8 | -8.5 | -4.74 | -27.9 |  |  | keep collecting (17/30) |
| pin_rlm+rlm | both | 6-11 | 35.3 | 43.8 | -8.5 | -4.74 | -27.9 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_quiet | both | 5-8 | 38.5 | 42.1 | -3.6 | -2.61 | -20.0 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | both | 6-11 | 35.3 | 43.8 | -8.5 | -4.74 | -27.9 |  |  | keep collecting (17/30) |
| pin_rlm+sharp_gap | both | 7-16 | 30.4 | 42.4 | -11.9 | -8.74 | -38.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 26-16 | 61.9 | 54.5 | 7.4 | +3.12 | 7.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 26-28-1 | 48.1 | 53.3 | -5.1 | -5.12 | -9.3 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 6-15 | 28.6 | 37.3 | -8.7 | -3.33 | -15.8 |  |  | keep collecting (21/30) |
| pin_move+pin_value | both | 13-15 | 46.4 | 45.6 | 0.9 | -0.87 | -3.1 |  |  | keep collecting (28/30) |
| follow_move+money_delta | both | 8-9 | 47.1 | 49.0 | -1.9 | -0.88 | -5.2 |  |  | keep collecting (17/30) |
| money_delta+pin_move | both | 10-12 | 45.5 | 47.5 | -2.0 | -2.02 | -9.2 |  |  | keep collecting (22/30) |
| money_delta+rlm | both | 8-9 | 47.1 | 49.0 | -1.9 | -0.88 | -5.2 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | both | 7-6 | 53.8 | 48.4 | 5.5 | +1.25 | 9.6 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | both | 14-17 | 45.2 | 45.7 | -0.6 | +0.31 | 1.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 4-5 | 44.4 | 34.9 | 9.6 | +2.93 | 32.6 |  |  | keep collecting (9/30) |
| consensus_gap+money_moving | both | 5-15 | 25.0 | 37.9 | -12.9 | -3.27 | -16.3 |  |  | keep collecting (20/30) |
| consensus_gap+pin_rlm | both | 1-9 | 10.0 | 34.9 | -24.9 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | both | 7-13 | 35.0 | 40.4 | -5.4 | +0.57 | 2.8 |  |  | keep collecting (20/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 34.9 | -34.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 16-20 | 44.4 | 46.3 | -1.9 | -0.83 | -2.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 6-7 | 46.2 | 43.6 | 2.5 | -0.61 | -4.7 |  |  | keep collecting (13/30) |
| money_delta+pin_value | both | 2-4 | 33.3 | 46.9 | -13.6 | -2.23 | -37.1 |  |  | keep collecting (6/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 9-14 | 39.1 | 46.2 | -7.1 | -3.21 | -13.9 |  |  | keep collecting (23/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-5 | 16.7 | 38.9 | -22.3 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 16-14 | 53.3 | 50.1 | 3.2 | +0.22 | 0.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 8-8-1 | 50.0 | 46.1 | 3.9 | +1.37 | 8.1 |  |  | keep collecting (16/30) |
| follow_move+pin_value | both | 11-9 | 55.0 | 46.2 | 8.8 | +3.33 | 16.7 |  |  | keep collecting (20/30) |
| pin_value+rlm | both | 4-5 | 44.4 | 41.1 | 3.4 | +1.26 | 14.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | both | 4-5 | 44.4 | 41.1 | 3.4 | +1.26 | 14.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | both | 5-4 | 55.6 | 46.3 | 9.2 | +1.39 | 15.5 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | both | 1-2 | 33.3 | 39.5 | -6.2 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_delta+money_level | both | 3-1 | 75.0 | 38.4 | 36.6 | +3.63 | 90.8 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 41.9 | 8.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 41.9 | 8.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 41.9 | 8.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 6-12 | 33.3 | 36.6 | -3.2 | +0.54 | 3.0 |  |  | keep collecting (18/30) |
| rlm_quiet | spread | 6-11-1 | 35.3 | 47.5 | -12.2 | -5.24 | -29.1 |  |  | keep collecting (17/30) |
| rlm_quiet | total | 12-3 | 80.0 | 49.0 | 31.0 | +8.0 | 53.3 |  |  | keep collecting (15/30) |
| pin_move | moneyline | 13-21 | 38.2 | 49.1 | -10.9 | -7.34 | -21.6 |  |  | DROP: below break-even |
| pin_move | spread | 14-21 | 40.0 | 49.6 | -9.6 | -7.98 | -22.8 |  |  | no edge shown yet |
| pin_move | total | 28-7 | 80.0 | 49.8 | 30.2 | +18.35 | 52.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 48.8 | -48.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 4-7 | 36.4 | 40.4 | -4.0 | +0.93 | 8.5 |  |  | keep collecting (11/30) |
| money_delta | spread | 6-7 | 46.2 | 46.7 | -0.5 | -1.33 | -10.2 |  |  | keep collecting (13/30) |
| money_delta | total | 9-12 | 42.9 | 49.1 | -6.2 | -3.75 | -17.8 |  |  | keep collecting (21/30) |
| pin_rlm | moneyline | 1-10 | 9.1 | 37.6 | -28.5 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| pin_rlm | spread | 2-5 | 28.6 | 45.2 | -16.7 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| pin_rlm | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| pre_move | moneyline | 0-3 | 0.0 | 34.9 | -34.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 45.2 | 54.8 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 18-22 | 45.0 | 50.8 | -5.8 | -5.13 | -12.8 |  |  | no edge shown yet |
| follow_move | spread | 17-21-1 | 44.7 | 50.5 | -5.8 | -5.18 | -13.3 |  |  | no edge shown yet |
| follow_move | total | 25-7 | 78.1 | 49.8 | 28.3 | +15.75 | 49.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 17-9 | 65.4 | 49.7 | 15.7 | +6.08 | 23.4 |  |  | keep collecting (26/30) |
| follow_move | tt_home | 15-16 | 48.4 | 49.9 | -1.5 | -2.8 | -9.0 |  |  | no edge shown yet |
| rlm | moneyline | 6-14 | 30.0 | 37.9 | -7.9 | -1.46 | -7.3 |  |  | keep collecting (20/30) |
| rlm | spread | 6-12-1 | 33.3 | 47.9 | -14.6 | -6.24 | -32.9 |  |  | keep collecting (18/30) |
| rlm | total | 13-4 | 76.5 | 49.0 | 27.5 | +7.87 | 46.3 |  |  | keep collecting (17/30) |
| rlm_ratio | moneyline | 1-7 | 12.5 | 38.7 | -26.2 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level | moneyline | 30-13 | 69.8 | 60.9 | 8.9 | +1.8 | 4.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 20-21-1 | 48.8 | 52.4 | -3.7 | -3.18 | -7.6 |  |  | no edge shown yet |
| money_level | total | 23-20 | 53.5 | 50.8 | 2.7 | +0.85 | 2.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 11-28 | 28.2 | 45.0 | -16.8 | -14.66 | -37.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| sharp_gap | spread | 17-20-1 | 45.9 | 50.9 | -5.0 | -4.19 | -11.0 |  |  | no edge shown yet |
| sharp_gap | total | 21-18 | 53.8 | 50.0 | 3.9 | +1.29 | 3.3 |  |  | no edge shown yet |
| money_moving | moneyline | 19-21 | 47.5 | 53.0 | -5.5 | -3.49 | -8.7 |  |  | no edge shown yet |
| money_moving | spread | 15-22-1 | 40.5 | 49.1 | -8.6 | -8.04 | -21.2 |  |  | no edge shown yet |
| money_moving | total | 21-20 | 51.2 | 50.0 | 1.2 | -1.01 | -2.5 |  |  | no edge shown yet |
| pin_value | moneyline | 4-10 | 28.6 | 34.9 | -6.3 | +0.97 | 6.9 |  |  | keep collecting (14/30) |
| pin_value | spread | 10-10 | 50.0 | 51.0 | -1.0 | -1.2 | -6.0 |  |  | keep collecting (20/30) |
| pin_value | total | 11-9 | 55.0 | 50.2 | 4.8 | +0.64 | 3.2 |  |  | keep collecting (20/30) |
| pin_value | tt_away | 8-19 | 29.6 | 50.2 | -20.6 | -11.83 | -43.8 |  |  | keep collecting (27/30) |
| pin_value | tt_home | 16-14 | 53.3 | 50.3 | 3.0 | -0.44 | -1.5 |  |  | no edge shown yet |
| consensus_gap | moneyline | 15-28 | 34.9 | 34.9 | -0.0 | +2.67 | 6.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 4-6-1 | 40.0 | 52.9 | -12.9 | -2.53 | -23.0 |  |  | keep collecting (10/30) |
| consensus_gap+follow_move | moneyline | 6-13 | 31.6 | 34.9 | -3.3 | -0.46 | -2.4 |  |  | keep collecting (19/30) |
| consensus_gap+rlm | moneyline | 6-12 | 33.3 | 34.9 | -1.6 | +0.54 | 3.0 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_quiet | moneyline | 6-11 | 35.3 | 34.9 | 0.4 | +1.54 | 9.1 |  |  | keep collecting (17/30) |
| consensus_gap+rlm_ratio | moneyline | 1-6 | 14.3 | 34.9 | -20.6 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | moneyline | 6-20 | 23.1 | 34.9 | -11.8 | -8.54 | -32.8 |  |  | keep collecting (26/30) |
| follow_move+rlm | moneyline | 6-14 | 30.0 | 37.9 | -7.9 | -1.46 | -7.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 6-12 | 33.3 | 36.6 | -3.2 | +0.54 | 3.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-7 | 12.5 | 38.7 | -26.2 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-10 | 23.1 | 46.5 | -23.4 | -7.68 | -59.1 |  |  | keep collecting (13/30) |
| money_level+money_moving | moneyline | 16-10 | 61.5 | 60.5 | 1.1 | -0.46 | -1.8 |  |  | keep collecting (26/30) |
| rlm+rlm_quiet | moneyline | 6-12 | 33.3 | 36.6 | -3.2 | +0.54 | 3.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 1-7 | 12.5 | 38.7 | -26.2 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 1-8 | 11.1 | 41.6 | -30.5 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | moneyline | 1-6 | 14.3 | 39.2 | -24.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| rlm_ratio+sharp_gap | moneyline | 1-7 | 12.5 | 38.7 | -26.2 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 5-13 | 27.8 | 34.9 | -7.1 | -2.22 | -12.3 |  |  | keep collecting (18/30) |
| follow_move+pin_move | moneyline | 13-17 | 43.3 | 50.0 | -6.7 | -3.34 | -11.1 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 7-8 | 46.7 | 57.1 | -10.4 | -2.36 | -15.8 |  |  | keep collecting (15/30) |
| money_moving+sharp_gap | moneyline | 8-18 | 30.8 | 48.8 | -18.1 | -8.52 | -32.8 |  |  | keep collecting (26/30) |
| pin_move+rlm | moneyline | 5-11 | 31.2 | 38.7 | -7.4 | -0.22 | -1.4 |  |  | keep collecting (16/30) |
| pin_move+rlm_quiet | moneyline | 5-9 | 35.7 | 37.0 | -1.3 | +1.78 | 12.7 |  |  | keep collecting (14/30) |
| consensus_gap+money_delta | moneyline | 4-5 | 44.4 | 34.9 | 9.6 | +2.93 | 32.6 |  |  | keep collecting (9/30) |
| consensus_gap+money_moving | moneyline | 5-11 | 31.2 | 34.9 | -3.6 | +0.73 | 4.6 |  |  | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 1-9 | 10.0 | 34.9 | -24.9 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+pin_value | moneyline | 4-10 | 28.6 | 34.9 | -6.3 | +0.97 | 6.9 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 34.9 | -34.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 4-6 | 40.0 | 40.9 | -0.9 | +1.93 | 19.3 |  |  | keep collecting (10/30) |
| money_delta+pin_move | moneyline | 1-5 | 16.7 | 45.0 | -28.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_delta+pin_rlm | moneyline | 1-5 | 16.7 | 39.9 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_delta+pin_value | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 4-7 | 36.4 | 40.4 | -4.0 | +0.93 | 8.5 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 4-10 | 28.6 | 52.2 | -23.6 | -6.91 | -49.3 |  |  | keep collecting (14/30) |
| money_moving+pin_rlm | moneyline | 1-5 | 16.7 | 39.9 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_moving+pin_value | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -1.2 | -20.0 |  |  | keep collecting (6/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 1-9 | 10.0 | 37.9 | -27.9 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| pin_move+pin_value | moneyline | 1-7 | 12.5 | 34.9 | -22.4 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 3-12 | 20.0 | 45.0 | -25.0 | -9.68 | -64.5 |  |  | keep collecting (15/30) |
| pin_rlm+pin_value | moneyline | 0-4 | 0.0 | 34.9 | -34.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-10 | 9.1 | 37.6 | -28.5 | -8.28 | -75.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-7 | 0.0 | 34.9 | -34.9 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 34.9 | -34.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 12-7 | 63.2 | 61.9 | 1.2 | -2.67 | -14.1 |  |  | keep collecting (19/30) |
| follow_move+money_moving | moneyline | 6-9 | 40.0 | 55.0 | -15.0 | -5.19 | -34.6 |  |  | keep collecting (15/30) |
| money_level+pin_move | moneyline | 8-6 | 57.1 | 60.8 | -3.7 | -3.12 | -22.3 |  |  | keep collecting (14/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 34.9 | 31.8 | +3.9 | 65.0 |  |  | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-5 | 16.7 | 34.9 | -18.2 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 34.9 | 15.1 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-4 | 20.0 | 34.9 | -14.9 | -0.4 | -8.0 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | moneyline | 1-4 | 20.0 | 34.9 | -14.9 | -0.4 | -8.0 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-6 | 14.3 | 39.2 | -24.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| pin_move+rlm_ratio | moneyline | 1-6 | 14.3 | 39.2 | -24.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm | moneyline | 1-6 | 14.3 | 39.2 | -24.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_quiet | moneyline | 1-4 | 20.0 | 34.9 | -14.9 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 1-6 | 14.3 | 39.2 | -24.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| money_moving+rlm | moneyline | 1-5 | 16.7 | 45.0 | -28.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_moving+rlm_quiet | moneyline | 1-3 | 25.0 | 42.4 | -17.4 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_moving+rlm_ratio | moneyline | 1-3 | 25.0 | 42.4 | -17.4 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_ratio | moneyline | 0-2 | 0.0 | 34.9 | -34.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_delta+rlm | moneyline | 1-3 | 25.0 | 50.0 | -25.0 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | moneyline | 1-2 | 33.3 | 45.0 | -11.6 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 34.9 | 31.8 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | +0.72 | 36.0 |  |  | keep collecting (2/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 34.9 | -34.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 7-8 | 46.7 | 53.5 | -6.8 | -1.64 | -10.9 |  |  | keep collecting (15/30) |
| follow_move+money_moving | spread | 8-13-1 | 38.1 | 49.8 | -11.7 | -5.57 | -25.3 |  |  | keep collecting (21/30) |
| money_level+money_moving | spread | 6-10 | 37.5 | 51.8 | -14.3 | -4.61 | -28.8 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | spread | 4-4 | 50.0 | 52.4 | -2.4 | -0.45 | -5.6 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 13-16 | 44.8 | 50.2 | -5.3 | -3.98 | -13.7 |  |  | keep collecting (29/30) |
| follow_move+pin_rlm | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| follow_move+rlm | spread | 6-12-1 | 33.3 | 47.9 | -14.6 | -6.24 | -32.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-11-1 | 35.3 | 47.5 | -12.2 | -5.24 | -29.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 10-13 | 43.5 | 51.0 | -7.6 | -3.78 | -16.4 |  |  | keep collecting (23/30) |
| money_moving+pin_move | spread | 7-13 | 35.0 | 48.6 | -13.6 | -6.4 | -32.0 |  |  | keep collecting (20/30) |
| money_moving+pin_rlm | spread | 2-5 | 28.6 | 45.2 | -16.7 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 3-8-1 | 27.3 | 47.8 | -20.6 | -5.14 | -42.9 |  |  | keep collecting (11/30) |
| money_moving+rlm_quiet | spread | 3-7-1 | 30.0 | 47.1 | -17.1 | -4.14 | -37.7 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 10-15 | 40.0 | 50.2 | -10.2 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | spread | 2-5 | 28.6 | 45.2 | -16.7 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 5-11 | 31.2 | 48.2 | -17.0 | -6.28 | -39.3 |  |  | keep collecting (16/30) |
| pin_move+rlm_quiet | spread | 5-10 | 33.3 | 47.8 | -14.4 | -5.28 | -35.2 |  |  | keep collecting (15/30) |
| pin_move+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 10-14 | 41.7 | 50.0 | -8.3 | -4.69 | -19.5 |  |  | keep collecting (24/30) |
| pin_rlm+rlm | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 2-5 | 28.6 | 45.2 | -16.7 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 6-11-1 | 35.3 | 47.5 | -12.2 | -5.24 | -29.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-7 | 30.0 | 49.0 | -19.0 | -4.14 | -41.4 |  |  | keep collecting (10/30) |
| rlm_quiet+rlm_ratio | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 3-6 | 33.3 | 48.4 | -15.1 | -3.14 | -34.9 |  |  | keep collecting (9/30) |
| rlm_ratio+sharp_gap | spread | 1-4 | 20.0 | 45.2 | -25.2 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-11-1 | 38.9 | 53.2 | -14.3 | -4.72 | -24.8 |  |  | keep collecting (18/30) |
| pin_move+pin_value | spread | 2-5 | 28.6 | 49.3 | -20.7 | -3.27 | -46.8 |  |  | keep collecting (7/30) |
| money_level+pin_value | spread | 9-8 | 52.9 | 51.4 | 1.5 | -0.15 | -0.9 |  |  | keep collecting (17/30) |
| money_moving+pin_value | spread | 2-4 | 33.3 | 50.0 | -16.7 | -2.3 | -38.3 |  |  | keep collecting (6/30) |
| money_level+pin_move | spread | 5-7 | 41.7 | 52.4 | -10.7 | -2.47 | -20.6 |  |  | keep collecting (12/30) |
| consensus_gap+money_level | spread | 4-6-1 | 40.0 | 52.9 | -12.9 | -2.53 | -23.0 |  |  | redundant -- identical record to consensus_gap alone, not independent confirmation |
| consensus_gap+money_moving | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 45.2 | 54.8 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-3 | 50.0 | 53.2 | -3.2 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 52.4 | -27.4 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 4-6 | 40.0 | 47.1 | -7.1 | -2.11 | -21.1 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | spread | 3-4 | 42.9 | 48.0 | -5.1 | -1.1 | -15.8 |  |  | keep collecting (7/30) |
| follow_move+money_delta | spread | 1-5 | 16.7 | 48.4 | -31.7 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 2-5 | 28.6 | 48.0 | -19.4 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| money_delta+rlm | spread | 1-5 | 16.7 | 48.4 | -31.7 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 1-4 | 20.0 | 47.1 | -27.1 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| money_delta+pin_rlm | spread | 2-2 | 50.0 | 45.2 | 4.8 | -0.05 | -1.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | spread | 1-2 | 33.3 | 45.2 | -11.9 | -1.05 | -34.9 |  |  | keep collecting (3/30) |
| follow_move+pin_value | spread | 2-1 | 66.7 | 54.8 | 11.9 | +0.73 | 24.2 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 1-0 | 100.0 | 54.8 | 45.2 | +0.89 | 89.3 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 51.6 | -18.3 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 45.2 | -45.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 14-4 | 77.8 | 49.7 | 28.0 | +8.56 | 47.6 |  |  | keep collecting (18/30) |
| money_moving+sharp_gap | total | 13-10 | 56.5 | 49.9 | 6.6 | +1.78 | 7.7 |  |  | keep collecting (23/30) |
| pin_move+sharp_gap | total | 15-6 | 71.4 | 49.7 | 21.7 | +7.57 | 36.0 |  |  | keep collecting (21/30) |
| follow_move+money_level | total | 13-3 | 81.2 | 50.6 | 30.7 | +8.75 | 54.7 |  |  | keep collecting (16/30) |
| follow_move+pin_move | total | 24-6 | 80.0 | 49.8 | 30.2 | +15.84 | 52.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 14-5 | 73.7 | 49.7 | 24.0 | +7.7 | 40.5 |  |  | keep collecting (19/30) |
| money_level+pin_move | total | 13-3 | 81.2 | 50.6 | 30.7 | +8.71 | 54.4 |  |  | keep collecting (16/30) |
| money_level+sharp_gap | total | 12-9 | 57.1 | 50.7 | 6.4 | +1.96 | 9.3 |  |  | keep collecting (21/30) |
| follow_move+money_delta | total | 6-1 | 85.7 | 48.8 | 36.9 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+rlm | total | 13-4 | 76.5 | 49.0 | 27.5 | +7.87 | 46.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 12-3 | 80.0 | 49.0 | 31.0 | +8.0 | 53.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 7-2 | 77.8 | 48.8 | 28.9 | +4.31 | 47.9 |  |  | keep collecting (9/30) |
| money_delta+rlm | total | 6-1 | 85.7 | 48.8 | 36.9 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | total | 5-1 | 83.3 | 48.8 | 34.5 | +3.58 | 59.6 |  |  | keep collecting (6/30) |
| money_delta+sharp_gap | total | 7-6 | 53.8 | 49.0 | 4.8 | +0.48 | 3.7 |  |  | keep collecting (13/30) |
| money_level+money_moving | total | 10-8 | 55.6 | 50.9 | 4.7 | +0.96 | 5.3 |  |  | keep collecting (18/30) |
| pin_move+rlm | total | 13-3 | 81.2 | 49.0 | 32.3 | +8.87 | 55.4 |  |  | keep collecting (16/30) |
| pin_move+rlm_quiet | total | 12-2 | 85.7 | 49.0 | 36.7 | +9.0 | 64.3 |  |  | keep collecting (14/30) |
| rlm+rlm_quiet | total | 12-3 | 80.0 | 49.0 | 31.0 | +8.0 | 53.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 7-3 | 70.0 | 48.8 | 21.2 | +3.35 | 33.5 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | total | 6-2 | 75.0 | 48.8 | 26.2 | +3.48 | 43.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | total | 6-5 | 54.5 | 51.0 | 3.6 | +0.25 | 2.3 |  |  | keep collecting (11/30) |
| money_moving+pin_value | total | 6-5 | 54.5 | 50.3 | 4.2 | +0.29 | 2.6 |  |  | keep collecting (11/30) |
| pin_move+pin_value | total | 10-3 | 76.9 | 50.1 | 26.8 | +5.81 | 44.7 |  |  | keep collecting (13/30) |
| pin_value+sharp_gap | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.5 |  |  | keep collecting (8/30) |
| follow_move+money_moving | total | 10-3 | 76.9 | 49.6 | 27.4 | +6.05 | 46.5 |  |  | keep collecting (13/30) |
| money_delta+money_moving | total | 8-8 | 50.0 | 49.1 | 0.9 | -0.66 | -4.1 |  |  | keep collecting (16/30) |
| money_moving+rlm | total | 7-1 | 87.5 | 48.8 | 38.7 | +5.32 | 66.5 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | total | 6-0 | 100.0 | 48.8 | 51.2 | +5.45 | 90.8 |  |  | keep collecting (6/30) |
| follow_move+pin_value | total | 7-3 | 70.0 | 50.0 | 20.0 | +3.21 | 32.1 |  |  | keep collecting (10/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 48.8 | 26.2 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 48.8 | 26.2 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-3 | 40.0 | 49.3 | -9.3 | -1.23 | -24.6 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| rlm_ratio+sharp_gap | total | 4-1 | 80.0 | 48.8 | 31.2 | +2.59 | 51.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_delta+rlm_ratio | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 48.8 | 51.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 48.8 | -48.8 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 51.2 | 48.8 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 5-12 | 29.4 | 46.3 | -16.9 | -7.41 | -43.6 | 0.12 | 29.4 | keep collecting (17/30) |
| pin_move | both | 36-33 | 52.2 | 55.4 | -3.2 | +0.18 | 0.3 | 0.88 | 53.6 | no edge shown yet |
| pin_rlm | both | 4-10 | 28.6 | 29.3 | -0.7 | -0.87 | -6.2 | -0.04 | 64.3 | keep collecting (14/30) |
| pre_move | both | 19-39 | 32.8 | 35.5 | -2.8 | -11.46 | -19.8 | -0.3 | 43.1 | DROP: below break-even |
| follow_move | both | 28-28-1 | 50.0 | 52.0 | -2.0 | -2.65 | -4.6 | -0.25 | 24.6 | no edge shown yet |
| rlm | both | 4-11 | 26.7 | 44.5 | -17.9 | -7.24 | -48.3 | 0.1 | 26.7 | keep collecting (15/30) |
| rlm_ratio | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | both | 144-86-1 | 62.6 | 58.7 | 3.9 | +15.94 | 6.9 | -0.3 | 32.5 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 116-98 | 54.2 | 49.0 | 5.2 | +9.61 | 4.5 | 0.06 | 39.3 | no edge shown yet |
| money_moving | both | 22-14 | 61.1 | 51.9 | 9.2 | +4.75 | 13.2 | -0.31 | 33.3 | no edge shown yet |
| pin_value | both | 65-62 | 51.2 | 48.4 | 2.8 | +2.03 | 1.6 | 0.35 | 38.6 | no edge shown yet |
| book_lag | both | 11-8 | 57.9 | 49.0 | 8.9 | +4.86 | 25.6 | -1.45 | 42.1 | keep collecting (19/30) |
| consensus_gap | both | 38-63-1 | 37.6 | 34.5 | 3.1 | -9.99 | -9.8 | 0.65 | 52.9 | DROP: below break-even |
| follow_move+rlm | both | 4-11 | 26.7 | 44.5 | -17.9 | -7.24 | -48.3 | 0.1 | 26.7 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 5-12 | 29.4 | 46.3 | -16.9 | -7.41 | -43.6 | 0.12 | 29.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 16-11 | 59.3 | 54.8 | 4.4 | +3.73 | 13.8 | -0.07 | 25.9 | keep collecting (27/30) |
| rlm+rlm_quiet | both | 4-11 | 26.7 | 44.5 | -17.9 | -7.24 | -48.3 | 0.1 | 26.7 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 20-11 | 64.5 | 55.3 | 9.2 | +6.6 | 21.3 | -0.08 | 25.8 | no edge shown yet |
| money_level+sharp_gap | both | 81-46 | 63.8 | 56.5 | 7.3 | +18.84 | 14.8 | -0.15 | 34.6 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 24-18 | 57.1 | 47.3 | 9.8 | +6.56 | 15.6 | 0.46 | 40.5 | no edge shown yet |
| consensus_gap+pin_value | both | 11-15 | 42.3 | 39.6 | 2.7 | +2.04 | 7.8 | 1.39 | 53.8 | keep collecting (26/30) |
| money_level+pre_move | both | 3-4 | 42.9 | 45.1 | -2.2 | -1.35 | -19.3 | -1.37 | 14.3 | keep collecting (7/30) |
| pre_move+sharp_gap | both | 19-39 | 32.8 | 35.5 | -2.8 | -11.46 | -19.8 | -0.3 | 43.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-2 | 80.0 | 56.0 | 24.0 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 52.0 | -2.0 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 15-4-1 | 78.9 | 53.7 | 25.3 | +8.22 | 41.1 | 0.96 | 55.0 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 24-34 | 41.4 | 34.7 | 6.7 | -2.62 | -4.5 | 0.72 | 56.9 | DROP: below break-even |
| follow_move+money_level | both | 19-13-1 | 59.4 | 56.4 | 3.0 | +4.23 | 12.8 | -0.38 | 24.2 | no edge shown yet |
| consensus_gap+pre_move | both | 9-26 | 25.7 | 27.9 | -2.2 | -7.82 | -22.3 | -0.11 | 51.4 | DROP: below break-even |
| follow_move+money_moving | both | 5-3 | 62.5 | 56.5 | 6.0 | +1.32 | 16.5 | -0.33 | 25.0 | keep collecting (8/30) |
| money_level+money_moving | both | 15-7 | 68.2 | 57.0 | 11.2 | +5.02 | 22.8 | -0.71 | 31.8 | keep collecting (22/30) |
| money_moving+pin_value | both | 7-4 | 63.6 | 50.9 | 12.7 | +2.33 | 21.2 | 0.14 | 36.4 | keep collecting (11/30) |
| money_moving+sharp_gap | both | 12-6 | 66.7 | 52.5 | 14.2 | +4.65 | 25.8 | -0.43 | 27.8 | keep collecting (18/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 9-7 | 56.2 | 51.8 | 4.5 | +5.86 | 36.6 | 1.27 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_move | both | 6-6 | 50.0 | 39.6 | 10.4 | +6.51 | 54.3 | 2.77 | 83.3 | keep collecting (12/30) |
| pin_move+sharp_gap | both | 21-13 | 61.8 | 55.0 | 6.8 | +9.05 | 26.6 | 0.39 | 55.9 | no edge shown yet |
| book_lag+consensus_gap | both | 5-4 | 55.6 | 36.4 | 19.2 | +3.75 | 41.7 | 0.72 | 77.8 | keep collecting (9/30) |
| money_level+pin_move | both | 27-15 | 64.3 | 62.4 | 1.9 | +2.89 | 6.9 | 0.7 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 2-1 | 66.7 | 50.8 | 15.9 | +0.81 | 27.1 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_rlm | both | 3-10 | 23.1 | 27.9 | -4.8 | -1.82 | -14.0 | -0.12 | 61.5 | keep collecting (13/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 4-10 | 28.6 | 29.3 | -0.7 | -0.87 | -6.2 | -0.04 | 64.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 4-10 | 28.6 | 29.3 | -0.7 | -0.87 | -6.2 | -0.04 | 64.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 6-3 | 66.7 | 62.7 | 4.0 | +1.73 | 19.2 | -0.59 | 33.3 | keep collecting (9/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 53.6 | 26.4 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-2 | 80.0 | 50.4 | 29.6 | +6.01 | 60.1 | -1.57 | 30.0 | keep collecting (10/30) |
| money_moving+rlm_quiet | both | 2-1 | 66.7 | 46.7 | 20.0 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 60.0 | 40.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 3-10 | 23.1 | 33.4 | -10.3 | -3.96 | -30.4 | 1.33 | 61.5 | keep collecting (13/30) |
| consensus_gap+money_moving | both | 3-2 | 60.0 | 36.7 | 23.3 | +0.81 | 16.2 | 1.72 | 80.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 34.5 | 32.2 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 27.9 | -7.9 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 27.9 | 72.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 4-0 | 100.0 | 35.9 | 64.1 | +4.49 | 112.2 | -3.3 | 25.0 | keep collecting (4/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 27.9 | 72.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 5-7 | 41.7 | 58.3 | -16.7 | -2.41 | -20.1 | -0.58 | 16.7 | keep collecting (12/30) |
| money_moving+rlm | both | 1-1 | 50.0 | 40.0 | 10.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 60.0 | -60.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 60.0 | -60.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 3-3 | 50.0 | 31.2 | 18.8 | +5.05 | 84.2 | 1.2 | 83.3 | keep collecting (6/30) |
| pin_move+pre_move | both | 3-3 | 50.0 | 31.2 | 18.8 | +5.05 | 84.2 | 1.2 | 83.3 | keep collecting (6/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 63.0 | 37.0 | +2.99 | 74.7 | 0.12 | 75.0 | keep collecting (4/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 53.6 | 46.4 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 5-11 | 31.2 | 47.5 | -16.3 | -6.41 | -40.0 | 0.09 | 25.0 | keep collecting (16/30) |
| pin_move | moneyline | 17-12 | 58.6 | 59.9 | -1.3 | +4.02 | 13.9 | 1.78 | 65.5 | keep collecting (29/30) |
| pin_move | spread | 11-8 | 57.9 | 54.7 | 3.2 | +1.93 | 10.2 | -0.08 | 36.8 | keep collecting (19/30) |
| pin_move | total | 8-13 | 38.1 | 49.7 | -11.6 | -5.77 | -27.5 | 0.52 | 52.4 | keep collecting (21/30) |
| pin_rlm | moneyline | 3-10 | 23.1 | 27.9 | -4.8 | -1.82 | -14.0 | -0.12 | 61.5 | keep collecting (13/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 10-26 | 27.8 | 27.9 | -0.1 | -6.62 | -18.4 | -0.46 | 50.0 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 7-10 | 41.2 | 47.9 | -6.8 | -3.62 | -21.3 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 27-26-1 | 50.9 | 52.1 | -1.1 | -1.21 | -2.2 | -0.16 | 24.1 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 4-10 | 28.6 | 45.7 | -17.1 | -6.24 | -44.6 | 0.07 | 21.4 | keep collecting (14/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | moneyline | 57-20 | 74.0 | 70.4 | 3.7 | +2.92 | 3.8 | -0.38 | 40.3 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 48-27-1 | 64.0 | 54.1 | 9.9 | +16.43 | 21.6 | -0.12 | 26.3 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 39-39 | 50.0 | 51.6 | -1.6 | -3.42 | -4.4 | -0.38 | 30.8 | no edge shown yet |
| sharp_gap | moneyline | 31-40 | 43.7 | 44.1 | -0.4 | -9.2 | -13.0 | 0.16 | 47.9 | no edge shown yet |
| sharp_gap | spread | 42-28 | 60.0 | 52.9 | 7.1 | +9.76 | 13.9 | -0.08 | 30.0 | no edge shown yet |
| sharp_gap | total | 43-30 | 58.9 | 50.2 | 8.7 | +9.05 | 12.4 | 0.1 | 39.7 | no edge shown yet |
| money_moving | moneyline | 5-3 | 62.5 | 50.0 | 12.5 | +0.1 | 1.2 | 0.12 | 50.0 | keep collecting (8/30) |
| money_moving | spread | 10-6 | 62.5 | 53.8 | 8.8 | +3.17 | 19.8 | 0.06 | 37.5 | keep collecting (16/30) |
| money_moving | total | 7-5 | 58.3 | 50.8 | 7.6 | +1.48 | 12.3 | -1.08 | 16.7 | keep collecting (12/30) |
| pin_value | moneyline | 3-12 | 20.0 | 27.9 | -7.9 | -1.7 | -11.3 | 2.17 | 66.7 | keep collecting (15/30) |
| pin_value | spread | 24-8 | 75.0 | 54.4 | 20.6 | +12.99 | 40.6 | 0.19 | 31.2 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 10-17 | 37.0 | 49.6 | -12.5 | -8.05 | -29.8 | -0.04 | 29.6 | keep collecting (27/30) |
| pin_value | tt_away | 11-10 | 52.4 | 50.0 | 2.4 | -0.83 | -4.0 | 0.05 | 33.3 | keep collecting (21/30) |
| pin_value | tt_home | 17-15 | 53.1 | 50.0 | 3.1 | -0.38 | -1.2 | 0.19 | 43.8 | no edge shown yet |
| book_lag | moneyline | 5-5 | 50.0 | 41.2 | 8.8 | +2.61 | 26.1 | -2.75 | 40.0 | keep collecting (10/30) |
| book_lag | spread | 6-3 | 66.7 | 57.8 | 8.9 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 23-55 | 29.5 | 29.6 | -0.1 | -14.77 | -18.9 | 0.74 | 55.1 | DROP: below break-even |
| consensus_gap | spread | 15-8-1 | 65.2 | 51.3 | 13.9 | +4.78 | 19.9 | 0.33 | 45.8 | keep collecting (23/30) |
| money_level+sharp_gap | moneyline | 20-9 | 69.0 | 67.5 | 1.4 | +0.58 | 2.0 | -0.21 | 41.4 | keep collecting (29/30) |
| consensus_gap+pre_move | moneyline | 9-26 | 25.7 | 27.9 | -2.2 | -7.82 | -22.3 | -0.11 | 51.4 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 14-32 | 30.4 | 29.8 | 0.6 | -9.12 | -19.8 | 0.72 | 54.3 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 10-26 | 27.8 | 27.9 | -0.1 | -6.62 | -18.4 | -0.46 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 4-5 | 44.4 | 32.8 | 11.6 | +5.78 | 64.2 | 3.24 | 77.8 | keep collecting (9/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 72.1 | 27.9 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 8-8 | 50.0 | 55.5 | -5.5 | +2.35 | 14.7 | 0.6 | 56.2 | keep collecting (16/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 72.1 | 27.9 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 72.1 | 27.9 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 50.0 | 16.7 | +0.86 | 14.3 | 2.53 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 27.9 | -6.5 | -0.7 | -5.0 | 2.19 | 64.3 | keep collecting (14/30) |
| consensus_gap+pin_rlm | moneyline | 3-10 | 23.1 | 27.9 | -4.8 | -1.82 | -14.0 | -0.12 | 61.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 3-10 | 23.1 | 27.9 | -4.8 | -1.82 | -14.0 | -0.12 | 61.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 3-10 | 23.1 | 27.9 | -4.8 | -1.82 | -14.0 | -0.12 | 61.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 42.6 | 24.0 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 1-8 | 11.1 | 27.9 | -16.8 | -3.7 | -41.1 | 1.81 | 66.7 | keep collecting (9/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 27.9 | -16.8 | -3.7 | -41.1 | 1.81 | 66.7 | keep collecting (9/30) |
| consensus_gap+money_moving | moneyline | 1-2 | 33.3 | 27.9 | 5.4 | -0.92 | -30.7 | 1.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 27.9 | -27.9 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 27.9 | 22.1 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 27.9 | -7.9 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 13-6 | 68.4 | 72.1 | -3.7 | -0.76 | -4.0 | 1.73 | 63.2 | keep collecting (19/30) |
| book_lag+consensus_gap | moneyline | 3-3 | 50.0 | 27.9 | 22.1 | +3.02 | 50.3 | 0.5 | 66.7 | keep collecting (6/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 27.9 | 72.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 27.9 | 72.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 3-0 | 100.0 | 27.9 | 72.1 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | moneyline | 3-0 | 100.0 | 27.9 | 72.1 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 27.9 | 72.1 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 2-3 | 40.0 | 27.9 | 12.1 | +4.1 | 82.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_move+pre_move | moneyline | 2-3 | 40.0 | 27.9 | 12.1 | +4.1 | 82.0 | 1.24 | 80.0 | keep collecting (5/30) |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 72.1 | -22.1 | -0.61 | -30.8 | -2.65 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 72.1 | 27.9 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 27.9 | 72.1 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-0 | 100.0 | 27.9 | 72.1 | +6.7 | 335.0 | 5.15 | 100.0 | keep collecting (2/30) |
| follow_move+rlm | spread | 4-10 | 28.6 | 45.7 | -17.1 | -6.24 | -44.6 | 0.07 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 5-11 | 31.2 | 47.5 | -16.3 | -6.41 | -40.0 | 0.09 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 16-11 | 59.3 | 54.8 | 4.4 | +3.73 | 13.8 | -0.07 | 25.9 | keep collecting (27/30) |
| rlm+rlm_quiet | spread | 4-10 | 28.6 | 45.7 | -17.1 | -6.24 | -44.6 | 0.07 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 46.7 | -13.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 53.3 | 13.3 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 34-17 | 66.7 | 54.9 | 11.8 | +13.69 | 26.8 | -0.08 | 29.4 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-2 | 80.0 | 56.0 | 24.0 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| pin_value+sharp_gap | spread | 16-3 | 84.2 | 54.7 | 29.5 | +11.04 | 58.1 | 0.16 | 31.6 | keep collecting (19/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 60.0 | 6.7 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 11-2-1 | 84.6 | 55.4 | 29.2 | +7.36 | 52.6 | 0.29 | 50.0 | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 10-2 | 83.3 | 53.3 | 30.0 | +6.5 | 54.2 | 0.75 | 66.7 | keep collecting (12/30) |
| follow_move+money_level | spread | 18-12-1 | 60.0 | 56.0 | 4.0 | +4.67 | 15.1 | -0.21 | 25.8 | no edge shown yet |
| money_level+pin_value | spread | 17-4 | 81.0 | 57.1 | 23.8 | +10.9 | 51.9 | 0.31 | 33.3 | keep collecting (21/30) |
| follow_move+money_moving | spread | 4-3 | 57.1 | 54.3 | 2.9 | +0.76 | 10.8 | 0.07 | 28.6 | keep collecting (7/30) |
| money_level+money_moving | spread | 6-3 | 66.7 | 55.6 | 11.1 | +2.48 | 27.5 | -0.28 | 33.3 | keep collecting (9/30) |
| money_moving+pin_value | spread | 6-1 | 85.7 | 54.3 | 31.4 | +4.41 | 62.9 | 0.5 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 5-3 | 62.5 | 57.5 | 5.0 | +1.57 | 19.7 | -0.38 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 53.3 | 13.3 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 46.7 | 20.0 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.0 | -8.0 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 9-6 | 60.0 | 56.0 | 4.0 | +2.15 | 14.3 | -0.23 | 33.3 | keep collecting (15/30) |
| money_moving+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.81 | 90.7 | 0.0 | 50.0 | keep collecting (2/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 60.0 | 11.4 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 60.0 | 15.0 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 60.0 | 11.4 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 46.7 | 20.0 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 60.0 | 40.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 5-7 | 41.7 | 58.3 | -16.7 | -2.41 | -20.1 | -0.58 | 16.7 | keep collecting (12/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 60.0 | 11.4 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 7-3 | 70.0 | 58.0 | 12.0 | +3.33 | 33.3 | -0.35 | 40.0 | keep collecting (10/30) |
| money_moving+rlm | spread | 1-1 | 50.0 | 40.0 | 10.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 60.0 | -60.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 60.0 | -60.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 60.0 | 40.0 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 60.0 | 40.0 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 60.0 | 6.7 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 1.5 | 100.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 60.0 | 40.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-7 | 30.0 | 51.4 | -21.4 | -4.29 | -43.0 | -0.9 | 10.0 | keep collecting (10/30) |
| money_level+sharp_gap | total | 27-20 | 57.4 | 51.4 | 6.0 | +4.57 | 9.7 | -0.19 | 36.2 | no edge shown yet |
| pin_value+sharp_gap | total | 7-7 | 50.0 | 49.7 | 0.3 | -0.77 | -5.5 | 0.0 | 35.7 | keep collecting (14/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.2 | -15.9 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 7-10 | 41.2 | 47.9 | -6.8 | -3.62 | -21.3 | 0.12 | 35.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 2-5 | 28.6 | 50.3 | -21.8 | -3.22 | -46.0 | 0.43 | 42.9 | keep collecting (7/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 5-4 | 55.6 | 51.8 | 3.7 | +0.53 | 5.9 | -1.11 | 22.2 | keep collecting (9/30) |
| money_moving+sharp_gap | total | 5-2 | 71.4 | 51.0 | 20.4 | +2.61 | 37.3 | -1.14 | 14.3 | keep collecting (7/30) |
| money_moving+pin_value | total | 1-2 | 33.3 | 50.8 | -17.4 | -1.07 | -35.8 | -2.33 | 0.0 | keep collecting (3/30) |
| money_level+pin_move | total | 5-3 | 62.5 | 51.2 | 11.3 | +1.5 | 18.7 | 0.0 | 50.0 | keep collecting (8/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 47.7 | 19.0 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 30-54-1 | 35.7 | 39.8 | -4.0 | -18.28 | -21.5 |  |  | DROP: below break-even |
| pin_move | both | 94-84 | 52.8 | 49.9 | 2.9 | -1.38 | -0.8 |  |  | no edge shown yet |
| money_delta | both | 30-52 | 36.6 | 42.1 | -5.5 | -18.16 | -22.1 |  |  | DROP: below break-even |
| pin_rlm | both | 12-26 | 31.6 | 37.1 | -5.6 | -13.81 | -36.3 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 38.8 | -12.2 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 153-140-1 | 52.2 | 50.3 | 1.9 | -5.67 | -1.9 |  |  | no edge shown yet |
| rlm | both | 34-62-1 | 35.4 | 40.1 | -4.7 | -21.61 | -22.3 |  |  | DROP: below break-even |
| rlm_ratio | both | 12-26 | 31.6 | 38.3 | -6.7 | -12.91 | -34.0 |  |  | DROP: below break-even |
| money_level | both | 156-97-1 | 61.7 | 58.0 | 3.7 | +16.62 | 6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 108-132-1 | 45.0 | 48.6 | -3.6 | -33.24 | -13.8 |  |  | DROP: below break-even |
| money_moving | both | 94-121-1 | 43.7 | 48.6 | -4.9 | -37.16 | -17.2 |  |  | DROP: below break-even |
| pin_value | both | 110-107 | 50.7 | 48.4 | 2.3 | -4.37 | -2.0 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 60.7 | 22.6 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 37-67-1 | 35.6 | 34.0 | 1.6 | -12.52 | -11.9 |  |  | DROP: below break-even |
| follow_move+rlm | both | 34-62-1 | 35.4 | 40.1 | -4.7 | -21.61 | -22.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 30-54-1 | 35.7 | 39.8 | -4.0 | -18.28 | -21.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 12-26 | 31.6 | 38.3 | -6.7 | -12.91 | -34.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 52-57 | 47.7 | 49.2 | -1.5 | -11.11 | -10.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 32-20 | 61.5 | 52.7 | 8.8 | +8.08 | 15.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 30-53-1 | 36.1 | 39.5 | -3.4 | -17.28 | -20.6 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 12-26 | 31.6 | 38.3 | -6.7 | -12.91 | -34.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 18-37 | 32.7 | 42.0 | -9.3 | -18.37 | -33.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 8-19 | 29.6 | 36.6 | -7.0 | -10.59 | -39.2 |  |  | keep collecting (27/30) |
| rlm_quiet+sharp_gap | both | 14-28 | 33.3 | 41.3 | -8.0 | -14.05 | -33.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 12-26 | 31.6 | 38.3 | -6.7 | -12.91 | -34.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 68-54-1 | 55.7 | 56.2 | -0.5 | +0.56 | 0.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 15-9-1 | 62.5 | 48.3 | 14.2 | +6.23 | 24.9 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 38.8 | -12.2 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 63-33 | 65.6 | 59.7 | 6.0 | +11.1 | 11.6 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 68.1 | -1.4 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 27.9 | -11.2 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 16-38-1 | 29.6 | 32.8 | -3.2 | -14.49 | -26.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 23-16 | 59.0 | 47.7 | 11.3 | +6.6 | 16.9 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-11 | 35.3 | 39.4 | -4.1 | -3.0 | -17.7 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 6-11 | 35.3 | 39.4 | -4.1 | -3.0 | -17.7 |  |  | keep collecting (17/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.5 | -1.2 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 25-27 | 48.1 | 46.5 | 1.6 | -5.53 | -10.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 13-28 | 31.7 | 31.6 | 0.1 | -7.23 | -17.6 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 10-27 | 27.0 | 28.8 | -1.7 | -8.66 | -23.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 8-25 | 24.2 | 28.9 | -4.6 | -9.56 | -29.0 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-20 | 33.3 | 34.5 | -1.1 | -3.86 | -12.9 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 53.3 | 46.7 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 40.0 | 60.0 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 12-30 | 28.6 | 31.4 | -2.8 | -10.0 | -23.8 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 20-24 | 45.5 | 45.5 | -0.0 | -3.96 | -9.0 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 37.2 | -20.6 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 58-82 | 41.4 | 47.7 | -6.2 | -27.07 | -19.3 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 41-54-1 | 43.2 | 49.2 | -6.0 | -18.68 | -19.5 |  |  | DROP: below break-even |
| money_moving+rlm | both | 17-36-1 | 32.1 | 41.3 | -9.2 | -18.28 | -33.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 13-27-1 | 32.5 | 40.3 | -7.8 | -13.96 | -34.0 |  |  | DROP: below break-even |
| money_level+money_moving | both | 58-43 | 57.4 | 57.3 | 0.2 | +1.14 | 1.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 52-26 | 66.7 | 58.7 | 8.0 | +10.86 | 13.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 45-50 | 47.4 | 48.6 | -1.3 | -11.11 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 25-25 | 50.0 | 45.5 | 4.5 | -0.6 | -1.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 49-53 | 48.0 | 48.2 | -0.2 | -10.05 | -9.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 11-23 | 32.4 | 32.4 | -0.0 | -5.85 | -17.2 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 8-10 | 44.4 | 27.9 | 16.5 | +3.53 | 19.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_rlm | both | 3-15 | 16.7 | 27.9 | -11.2 | -11.04 | -61.3 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | both | 4-12 | 25.0 | 27.9 | -2.9 | -6.14 | -38.4 |  |  | keep collecting (16/30) |
| follow_move+money_delta | both | 14-22 | 38.9 | 42.6 | -3.8 | -6.92 | -19.2 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 11-21 | 34.4 | 38.1 | -3.7 | -9.81 | -30.6 |  |  | DROP: below break-even |
| money_delta+money_level | both | 6-6 | 50.0 | 38.3 | 11.7 | +1.87 | 15.6 |  |  | keep collecting (12/30) |
| money_delta+money_moving | both | 27-43 | 38.6 | 42.0 | -3.4 | -11.85 | -16.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 10-15 | 40.0 | 38.1 | 1.9 | -4.55 | -18.2 |  |  | keep collecting (25/30) |
| money_delta+rlm | both | 13-20 | 39.4 | 42.7 | -3.3 | -5.92 | -17.9 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 10-13 | 43.5 | 39.0 | 4.5 | -1.65 | -7.2 |  |  | keep collecting (23/30) |
| money_delta+sharp_gap | both | 24-39 | 38.1 | 41.3 | -3.2 | -10.66 | -16.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.7 | -20.7 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.7 | -20.7 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.7 | -20.7 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 12-21 | 36.4 | 38.5 | -2.2 | -8.81 | -26.7 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 12-20 | 37.5 | 38.9 | -1.4 | -6.91 | -21.6 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 11-21 | 34.4 | 38.1 | -3.7 | -9.81 | -30.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 11-21 | 34.4 | 38.1 | -3.7 | -9.81 | -30.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-26 | 31.6 | 37.1 | -5.6 | -13.81 | -36.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 82-68 | 54.7 | 50.5 | 4.1 | +3.86 | 2.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 27-39 | 40.9 | 41.0 | -0.1 | -6.96 | -10.5 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 16-23 | 41.0 | 43.7 | -2.6 | -7.13 | -18.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 3-9 | 25.0 | 42.9 | -17.9 | -6.4 | -53.3 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 9-12 | 42.9 | 41.9 | 0.9 | -2.6 | -12.4 |  |  | keep collecting (21/30) |
| pin_move+pin_rlm | both | 12-23 | 34.3 | 37.9 | -3.6 | -10.81 | -30.9 |  |  | DROP: below break-even |
| pin_move+rlm | both | 30-45 | 40.0 | 41.6 | -1.6 | -10.18 | -13.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 11-19 | 36.7 | 38.8 | -2.1 | -7.81 | -26.0 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-8 | 20.0 | 35.0 | -15.0 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | both | 8-15 | 34.8 | 35.7 | -0.9 | -6.59 | -28.6 |  |  | keep collecting (23/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 36.4 | -7.8 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 35.2 | -15.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 40.0 | 10.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 8-27 | 22.9 | 29.2 | -6.3 | -11.56 | -33.0 |  |  | DROP: below break-even |
| rlm_quiet | spread | 7-20-1 | 25.9 | 46.7 | -20.7 | -13.37 | -47.8 |  |  | keep collecting (27/30) |
| rlm_quiet | total | 15-7 | 68.2 | 48.1 | 20.1 | +6.65 | 30.2 |  |  | keep collecting (22/30) |
| pin_move | moneyline | 28-32 | 46.7 | 49.3 | -2.6 | -9.42 | -15.7 |  |  | no edge shown yet |
| pin_move | spread | 22-31 | 41.5 | 50.6 | -9.1 | -10.74 | -20.3 |  |  | DROP: below break-even |
| pin_move | total | 42-20 | 67.7 | 50.0 | 17.7 | +18.04 | 29.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-12 | 40.0 | 32.3 | 7.7 | +1.53 | 7.7 |  |  | keep collecting (20/30) |
| money_delta | spread | 9-21 | 30.0 | 42.0 | -12.0 | -12.62 | -42.1 |  |  | DROP: below break-even |
| money_delta | total | 13-19 | 40.6 | 48.3 | -7.6 | -7.07 | -22.1 |  |  | no edge shown yet |
| pin_rlm | moneyline | 3-17 | 15.0 | 30.1 | -15.1 | -13.04 | -65.2 |  |  | keep collecting (20/30) |
| pin_rlm | spread | 2-7 | 22.2 | 42.2 | -20.0 | -5.05 | -56.1 |  |  | keep collecting (9/30) |
| pin_rlm | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| pre_move | moneyline | 1-6 | 14.3 | 34.2 | -19.9 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 40.0 | 0.0 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 47.7 | -14.3 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 35-40 | 46.7 | 49.1 | -2.4 | -12.26 | -16.3 |  |  | no edge shown yet |
| follow_move | spread | 33-42-1 | 44.0 | 52.3 | -8.3 | -11.51 | -15.1 |  |  | no edge shown yet |
| follow_move | total | 35-16 | 68.6 | 49.8 | 18.9 | +15.9 | 31.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 26-16 | 61.9 | 50.0 | 11.9 | +7.04 | 16.8 |  |  | no edge shown yet |
| follow_move | tt_home | 24-26 | 48.0 | 50.0 | -2.0 | -4.85 | -9.7 |  |  | no edge shown yet |
| rlm | moneyline | 10-30 | 25.0 | 30.1 | -5.1 | -11.66 | -29.1 |  |  | DROP: below break-even |
| rlm | spread | 7-23-1 | 23.3 | 46.7 | -23.3 | -16.37 | -52.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 17-9 | 65.4 | 48.0 | 17.4 | +6.43 | 24.7 |  |  | keep collecting (26/30) |
| rlm_ratio | moneyline | 4-14 | 22.2 | 30.4 | -8.1 | -8.14 | -45.2 |  |  | keep collecting (18/30) |
| rlm_ratio | spread | 1-10 | 9.1 | 43.6 | -34.5 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| money_level | moneyline | 65-20 | 76.5 | 67.4 | 9.1 | +11.17 | 13.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 45-38-1 | 54.2 | 54.7 | -0.5 | +2.44 | 2.9 |  |  | no edge shown yet |
| money_level | total | 46-39 | 54.1 | 51.8 | 2.3 | +3.01 | 3.5 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-47 | 40.5 | 46.4 | -5.9 | -17.46 | -22.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 34-45-1 | 43.0 | 49.1 | -6.1 | -14.09 | -17.6 |  |  | DROP: below break-even |
| sharp_gap | total | 42-40 | 51.2 | 50.2 | 1.0 | -1.69 | -2.1 |  |  | no edge shown yet |
| money_moving | moneyline | 33-40 | 45.2 | 48.5 | -3.3 | -11.7 | -16.0 |  |  | no edge shown yet |
| money_moving | spread | 25-43-1 | 36.8 | 47.1 | -10.3 | -20.12 | -29.2 |  |  | DROP: below break-even |
| money_moving | total | 36-38 | 48.6 | 50.1 | -1.4 | -5.33 | -7.2 |  |  | no edge shown yet |
| pin_value | moneyline | 6-17 | 26.1 | 29.8 | -3.7 | -4.62 | -20.1 |  |  | keep collecting (23/30) |
| pin_value | spread | 26-13 | 66.7 | 52.8 | 13.8 | +9.74 | 25.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 23-20 | 53.5 | 50.3 | 3.2 | +0.13 | 0.3 |  |  | no edge shown yet |
| pin_value | tt_away | 22-31 | 41.5 | 50.0 | -8.5 | -11.68 | -22.0 |  |  | DROP: below break-even |
| pin_value | tt_home | 33-26 | 55.9 | 50.0 | 5.9 | +2.06 | 3.5 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 72.1 | -22.1 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 55.0 | 45.0 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 28-58 | 32.6 | 30.0 | 2.6 | -11.13 | -12.9 |  |  | DROP: below break-even |
| consensus_gap | spread | 9-9-1 | 50.0 | 53.3 | -3.3 | -1.4 | -7.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_level | moneyline | 10-3 | 76.9 | 41.5 | 35.4 | +7.92 | 60.9 |  |  | keep collecting (13/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 34.2 | -19.9 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 72.1 | -22.1 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 27.9 | -11.2 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 14-34 | 29.2 | 30.7 | -1.5 | -12.22 | -25.5 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 24-12 | 66.7 | 64.7 | 1.9 | +2.8 | 7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 12-27 | 30.8 | 30.2 | 0.6 | -7.12 | -18.3 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 10-26 | 27.8 | 27.9 | -0.1 | -7.66 | -21.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 8-24 | 25.0 | 27.9 | -2.9 | -8.56 | -26.7 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 10-30 | 25.0 | 30.1 | -5.1 | -11.66 | -29.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 8-27 | 22.9 | 29.2 | -6.3 | -11.56 | -33.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 8-27 | 22.9 | 29.2 | -6.3 | -11.56 | -33.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-17 | 22.7 | 27.9 | -5.2 | -5.07 | -23.0 |  |  | keep collecting (22/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-12 | 7.7 | 31.3 | -23.6 | -11.56 | -88.9 |  |  | keep collecting (13/30) |
| follow_move+money_level | moneyline | 25-9 | 73.5 | 68.2 | 5.3 | +0.4 | 1.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 12-18 | 40.0 | 45.6 | -5.6 | -8.57 | -28.6 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-21 | 40.0 | 48.1 | -8.1 | -10.52 | -30.1 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 4-16 | 20.0 | 32.3 | -12.3 | -10.14 | -50.7 |  |  | keep collecting (20/30) |
| money_moving+rlm_quiet | moneyline | 2-13 | 13.3 | 30.9 | -17.5 | -10.04 | -66.9 |  |  | keep collecting (15/30) |
| consensus_gap+money_moving | moneyline | 11-26 | 29.7 | 29.1 | 0.6 | -6.78 | -18.3 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 10-20 | 33.3 | 29.4 | 4.0 | -3.75 | -12.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 11-16 | 40.7 | 47.5 | -6.8 | -8.11 | -30.0 |  |  | keep collecting (27/30) |
| money_moving+pin_value | moneyline | 3-9 | 25.0 | 31.6 | -6.6 | -3.79 | -31.6 |  |  | keep collecting (12/30) |
| pin_move+pin_value | moneyline | 3-10 | 23.1 | 31.3 | -8.2 | -4.99 | -38.4 |  |  | keep collecting (13/30) |
| consensus_gap+money_delta | moneyline | 8-10 | 44.4 | 27.9 | 16.5 | +3.53 | 19.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 3-15 | 16.7 | 27.9 | -11.2 | -11.04 | -61.3 |  |  | keep collecting (18/30) |
| consensus_gap+rlm_ratio | moneyline | 4-12 | 25.0 | 27.9 | -2.9 | -6.14 | -38.4 |  |  | keep collecting (16/30) |
| follow_move+money_delta | moneyline | 4-8 | 33.3 | 35.3 | -1.9 | -2.14 | -17.8 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | moneyline | 3-13 | 18.8 | 30.7 | -11.9 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| follow_move+rlm_ratio | moneyline | 4-14 | 22.2 | 30.4 | -8.1 | -8.14 | -45.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 27.9 | 32.1 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 8-11 | 42.1 | 32.6 | 9.5 | +2.53 | 13.3 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | moneyline | 3-10 | 23.1 | 31.3 | -8.2 | -6.04 | -46.5 |  |  | keep collecting (13/30) |
| money_delta+rlm | moneyline | 4-8 | 33.3 | 35.3 | -1.9 | -2.14 | -17.8 |  |  | keep collecting (12/30) |
| money_delta+rlm_ratio | moneyline | 4-7 | 36.4 | 31.9 | 4.4 | -1.14 | -10.4 |  |  | keep collecting (11/30) |
| money_delta+sharp_gap | moneyline | 8-12 | 40.0 | 32.3 | 7.7 | +1.53 | 7.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 26-12 | 68.4 | 65.1 | 3.3 | +3.23 | 8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 3-12 | 20.0 | 30.9 | -10.9 | -8.04 | -53.6 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | moneyline | 4-10 | 28.6 | 31.1 | -2.5 | -4.14 | -29.6 |  |  | keep collecting (14/30) |
| money_moving+sharp_gap | moneyline | 18-30 | 37.5 | 45.4 | -7.9 | -11.48 | -23.9 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 3-13 | 18.8 | 30.7 | -11.9 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| pin_rlm+rlm_ratio | moneyline | 3-13 | 18.8 | 30.7 | -11.9 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| pin_rlm+sharp_gap | moneyline | 3-17 | 15.0 | 30.1 | -15.1 | -13.04 | -65.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-14 | 22.2 | 30.4 | -8.1 | -8.14 | -45.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-15 | 21.1 | 32.6 | -11.5 | -9.14 | -48.1 |  |  | keep collecting (19/30) |
| rlm_ratio+sharp_gap | moneyline | 4-14 | 22.2 | 30.4 | -8.1 | -8.14 | -45.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 27-26 | 50.9 | 50.4 | 0.5 | -4.38 | -8.3 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-8 | 20.0 | 32.3 | -12.3 | -3.96 | -39.6 |  |  | keep collecting (10/30) |
| money_delta+pin_move | moneyline | 3-8 | 27.3 | 35.9 | -8.7 | -4.04 | -36.7 |  |  | keep collecting (11/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 27.9 | -27.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-5 | 28.6 | 34.2 | -5.6 | -2.04 | -29.1 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | moneyline | 3-14 | 17.6 | 30.5 | -12.9 | -10.04 | -59.1 |  |  | keep collecting (17/30) |
| pin_move+rlm | moneyline | 8-19 | 29.6 | 31.2 | -1.6 | -4.32 | -16.0 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | moneyline | 7-17 | 29.2 | 29.7 | -0.6 | -3.32 | -13.8 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | moneyline | 3-11 | 21.4 | 31.1 | -9.6 | -7.04 | -50.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | moneyline | 9-17 | 34.6 | 43.2 | -8.6 | -10.49 | -40.3 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 27.9 | -27.9 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | moneyline | 2-10 | 16.7 | 27.9 | -11.2 | -7.04 | -58.7 |  |  | keep collecting (12/30) |
| pin_value+rlm | moneyline | 1-7 | 12.5 | 27.9 | -15.4 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | moneyline | 1-7 | 12.5 | 27.9 | -15.4 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 27.9 | -27.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | moneyline | 2-11 | 15.4 | 27.9 | -12.5 | -8.04 | -61.8 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | moneyline | 2-12 | 14.3 | 31.1 | -16.8 | -9.04 | -64.6 |  |  | keep collecting (14/30) |
| money_level+pin_move | moneyline | 19-7 | 73.1 | 68.7 | 4.4 | -0.06 | -0.2 |  |  | keep collecting (26/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.6 | 24.0 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 27.9 | -27.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 7-23-1 | 23.3 | 46.7 | -23.3 | -16.37 | -52.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-20-1 | 25.9 | 46.7 | -20.7 | -13.37 | -47.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-10 | 9.1 | 43.6 | -34.5 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-27 | 41.3 | 51.3 | -10.0 | -9.61 | -20.9 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 18-10 | 64.3 | 54.3 | 10.0 | +5.94 | 21.2 |  |  | keep collecting (28/30) |
| rlm+rlm_quiet | spread | 7-19-1 | 26.9 | 46.2 | -19.2 | -12.37 | -45.8 |  |  | keep collecting (26/30) |
| rlm+rlm_ratio | spread | 1-10 | 9.1 | 43.6 | -34.5 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-16 | 15.8 | 46.3 | -30.5 | -13.14 | -69.2 |  |  | keep collecting (19/30) |
| rlm_quiet+rlm_ratio | spread | 1-7 | 12.5 | 42.5 | -30.0 | -6.05 | -75.6 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | spread | 3-12 | 20.0 | 45.3 | -25.3 | -9.14 | -61.0 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | spread | 1-10 | 9.1 | 43.6 | -34.5 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 19-18 | 51.4 | 57.3 | -5.9 | -0.64 | -1.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-2 | 81.8 | 58.2 | 23.6 | +5.92 | 53.8 |  |  | keep collecting (11/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 60.0 | 40.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 60.0 | 40.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 18-21-1 | 46.2 | 53.8 | -7.7 | -4.95 | -12.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 53.3 | 46.7 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 12-5 | 70.6 | 52.9 | 17.6 | +5.46 | 32.1 |  |  | keep collecting (17/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 40.0 | 60.0 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-4 | 20.0 | 48.0 | -28.0 | -3.22 | -64.4 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 52.5 | 10.0 | +1.21 | 15.1 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 7-4 | 63.6 | 50.9 | 12.7 | +2.04 | 18.6 |  |  | keep collecting (11/30) |
| follow_move+pin_move | spread | 19-26 | 42.2 | 51.6 | -9.3 | -8.48 | -18.8 |  |  | no edge shown yet |
| money_level+money_moving | spread | 13-16 | 44.8 | 53.1 | -8.3 | -4.31 | -14.9 |  |  | keep collecting (29/30) |
| money_moving+sharp_gap | spread | 17-30 | 36.2 | 47.7 | -11.5 | -14.41 | -30.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 5-16 | 23.8 | 46.7 | -22.9 | -11.28 | -53.7 |  |  | keep collecting (21/30) |
| money_delta+money_moving | spread | 7-18 | 28.0 | 42.4 | -14.4 | -11.4 | -45.6 |  |  | keep collecting (25/30) |
| money_delta+sharp_gap | spread | 6-16 | 27.3 | 42.7 | -15.5 | -10.4 | -47.3 |  |  | keep collecting (22/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 44.0 | -24.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 40.0 | -6.7 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 40.0 | 10.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 40.0 | -6.7 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 40.0 | 0.0 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 11-23-1 | 32.4 | 50.0 | -17.6 | -12.75 | -36.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 10-20 | 33.3 | 48.0 | -14.7 | -10.66 | -35.5 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 3-15-1 | 16.7 | 45.6 | -28.9 | -12.14 | -63.9 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 3-11-1 | 21.4 | 44.3 | -22.9 | -8.14 | -54.3 |  |  | keep collecting (14/30) |
| pin_move+rlm | spread | 5-18 | 21.7 | 47.0 | -25.2 | -13.28 | -57.8 |  |  | keep collecting (23/30) |
| pin_move+sharp_gap | spread | 15-21 | 41.7 | 50.0 | -8.3 | -7.17 | -19.9 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 2-10 | 16.7 | 45.0 | -28.3 | -8.05 | -67.1 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | spread | 1-6 | 14.3 | 42.9 | -28.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 4-8 | 33.3 | 45.0 | -11.7 | -4.21 | -35.1 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | spread | 2-4 | 33.3 | 43.3 | -10.0 | -2.05 | -34.1 |  |  | keep collecting (6/30) |
| money_delta+rlm | spread | 1-9 | 10.0 | 46.0 | -36.0 | -8.05 | -80.5 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | spread | 1-5 | 16.7 | 43.3 | -26.7 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_level+pin_move | spread | 11-11 | 50.0 | 56.4 | -6.4 | -1.06 | -4.8 |  |  | keep collecting (22/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 2-7 | 22.2 | 42.2 | -20.0 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-8 | 11.1 | 42.2 | -31.1 | -7.05 | -78.3 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | spread | 2-7 | 22.2 | 42.2 | -20.0 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-6 | 14.3 | 42.9 | -28.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm | spread | 1-6 | 14.3 | 42.9 | -28.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 1-6 | 14.3 | 42.9 | -28.6 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | spread | 2-7 | 22.2 | 42.2 | -20.0 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-5 | 16.7 | 43.3 | -26.7 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 60.0 | -10.0 | -0.11 | -5.3 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 55.0 | -30.0 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 60.0 | -60.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 60.0 | -60.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 40.0 | 60.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 6-5 | 54.5 | 50.9 | 3.6 | +0.25 | 2.2 |  |  | keep collecting (11/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 60.0 | 40.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6-1 | 45.5 | 56.4 | -10.9 | -1.69 | -14.1 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 40.0 | -20.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 40.0 | -40.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 26-21 | 55.3 | 51.7 | 3.6 | +2.71 | 5.8 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 12-10 | 54.5 | 50.4 | 4.1 | +0.56 | 2.6 |  |  | keep collecting (22/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 47.7 | -14.3 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 12-9 | 57.1 | 52.1 | 5.0 | +1.58 | 7.5 |  |  | keep collecting (21/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 23-22 | 51.1 | 50.1 | 1.1 | -1.18 | -2.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 19-15 | 55.9 | 52.1 | 3.8 | +2.22 | 6.5 |  |  | no edge shown yet |
| money_level+pin_move | total | 22-8 | 73.3 | 51.7 | 21.6 | +11.98 | 39.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 24-14 | 63.2 | 49.9 | 13.3 | +7.65 | 20.1 |  |  | no edge shown yet |
| money_moving+pin_value | total | 10-11 | 47.6 | 50.6 | -2.9 | -2.21 | -10.5 |  |  | keep collecting (21/30) |
| pin_move+pin_value | total | 15-10 | 60.0 | 50.3 | 9.7 | +3.26 | 13.1 |  |  | keep collecting (25/30) |
| pin_move+sharp_gap | total | 25-15 | 62.5 | 49.9 | 12.6 | +7.61 | 19.0 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 12-14 | 46.2 | 48.4 | -2.2 | -2.98 | -11.4 |  |  | keep collecting (26/30) |
| money_delta+sharp_gap | total | 10-11 | 47.6 | 48.3 | -0.7 | -1.79 | -8.5 |  |  | keep collecting (21/30) |
| follow_move+money_delta | total | 8-4 | 66.7 | 47.7 | 19.0 | +3.27 | 27.2 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 16-10 | 61.5 | 49.5 | 12.1 | +4.6 | 17.7 |  |  | keep collecting (26/30) |
| follow_move+pin_move | total | 34-15 | 69.4 | 49.8 | 19.6 | +15.99 | 32.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 9-6 | 60.0 | 49.8 | 10.2 | +2.03 | 13.5 |  |  | keep collecting (15/30) |
| follow_move+rlm | total | 17-9 | 65.4 | 48.0 | 17.4 | +6.43 | 24.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 15-7 | 68.2 | 48.1 | 20.1 | +6.65 | 30.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 21-12 | 63.6 | 49.5 | 14.1 | +7.07 | 21.4 |  |  | no edge shown yet |
| money_delta+pin_move | total | 9-7 | 56.2 | 48.0 | 8.3 | +1.13 | 7.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | total | 5-1 | 83.3 | 47.7 | 35.7 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 2-6 | 25.0 | 48.8 | -23.8 | -4.23 | -52.9 |  |  | keep collecting (8/30) |
| money_delta+rlm | total | 8-3 | 72.7 | 47.7 | 25.1 | +4.27 | 38.8 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | total | 6-2 | 75.0 | 47.7 | 27.3 | +3.49 | 43.6 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 5-1 | 83.3 | 47.7 | 35.7 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_moving+pin_rlm | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 10-5 | 66.7 | 48.0 | 18.7 | +4.01 | 26.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | total | 8-3 | 72.7 | 48.1 | 24.6 | +4.23 | 38.4 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 17-8 | 68.0 | 48.0 | 20.0 | +7.43 | 29.7 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | total | 15-6 | 71.4 | 48.1 | 23.3 | +7.65 | 36.4 |  |  | keep collecting (21/30) |
| pin_move+rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 47.7 | 19.0 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-1 | 83.3 | 47.7 | 35.7 | +3.5 | 58.4 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 48.3 | 1.7 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 48.3 | 1.7 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 47.7 | 19.0 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 15-7 | 68.2 | 48.1 | 20.1 | +6.65 | 30.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 11-6 | 64.7 | 47.7 | 17.0 | +3.91 | 23.0 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | total | 5-1 | 83.3 | 47.7 | 35.7 | +3.5 | 58.4 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | total | 9-4 | 69.2 | 47.7 | 21.6 | +4.13 | 31.8 |  |  | keep collecting (13/30) |
| rlm_ratio+sharp_gap | total | 7-2 | 77.8 | 47.7 | 30.1 | +4.28 | 47.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 19-6 | 76.0 | 51.6 | 24.4 | +11.34 | 45.4 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.0 | 50.0 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 50.0 | 50.0 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 30-54-1 | 35.7 | -4.0 | -21.5 |  |
| rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.4 | 4.0 |  |
| rlm_quiet | close | pin $50k+ | 18-44-1 | 29.0 | -8.8 | -30.4 |  |
| pin_move | close | 40k+ bets | 94-84 | 52.8 | 2.9 | -0.8 |  |
| pin_move | close | pin $10-50k | 38-20 | 65.5 | 14.8 | 21.7 |  |
| pin_move | close | pin $50k+ | 54-63 | 46.2 | -3.3 | -12.6 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 16.7 | 24.4 |  |
| money_delta | close | 40k+ bets | 30-52 | 36.6 | -5.5 | -22.1 |  |
| money_delta | close | pin $10-50k | 10-18 | 35.7 | -11.9 | -31.6 |  |
| money_delta | close | pin $50k+ | 20-34 | 37.0 | -2.2 | -17.3 |  |
| pin_rlm | close | 40k+ bets | 12-26 | 31.6 | -5.6 | -36.3 |  |
| pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_rlm | close | pin $50k+ | 6-23 | 20.7 | -13.9 | -55.8 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -12.2 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -17.7 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -10.1 | -29.7 |  |
| follow_move | close | 40k+ bets | 153-140-1 | 52.2 | 1.9 | -1.9 |  |
| follow_move | close | pin $10-50k | 34-18 | 65.4 | 15.2 | 19.9 |  |
| follow_move | close | pin $50k+ | 69-80-1 | 46.3 | -4.2 | -12.1 |  |
| follow_move | close | pin limit <$10k | 50-42 | 54.3 | 4.3 | 2.4 |  |
| rlm | close | 40k+ bets | 34-62-1 | 35.4 | -4.7 | -22.3 |  |
| rlm | close | pin $10-50k | 14-12 | 53.8 | 8.3 | 2.5 |  |
| rlm | close | pin $50k+ | 20-50-1 | 28.6 | -9.6 | -31.3 |  |
| rlm_ratio | close | 40k+ bets | 12-26 | 31.6 | -6.7 | -34.0 |  |
| rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| rlm_ratio | close | pin $50k+ | 6-23 | 20.7 | -15.4 | -52.7 |  |
| money_level | close | 40k+ bets | 156-97-1 | 61.7 | 3.7 | 6.5 |  |
| money_level | close | pin $10-50k | 50-34 | 59.5 | 5.8 | 7.4 |  |
| money_level | close | pin $50k+ | 106-63-1 | 62.7 | 2.6 | 6.1 |  |
| sharp_gap | close | 40k+ bets | 108-132-1 | 45.0 | -3.6 | -13.8 |  |
| sharp_gap | close | pin $10-50k | 39-40 | 49.4 | -0.9 | -8.0 |  |
| sharp_gap | close | pin $50k+ | 69-92-1 | 42.9 | -4.9 | -16.6 |  |
| money_moving | close | 40k+ bets | 94-121-1 | 43.7 | -4.9 | -17.2 |  |
| money_moving | close | pin $10-50k | 32-41 | 43.8 | -5.9 | -18.9 |  |
| money_moving | close | pin $50k+ | 62-80-1 | 43.7 | -4.3 | -16.3 |  |
| pin_value | close | 40k+ bets | 110-107 | 50.7 | 2.3 | -2.0 |  |
| pin_value | close | pin $10-50k | 22-21 | 51.2 | 2.5 | -4.0 |  |
| pin_value | close | pin $50k+ | 33-29 | 53.2 | 7.8 | 11.3 |  |
| pin_value | close | pin limit <$10k | 55-57 | 49.1 | -0.9 | -8.6 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 22.6 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 22.6 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 37-67-1 | 35.6 | 1.6 | -11.9 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -20.9 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 36-60-1 | 37.5 | 3.4 | -6.0 |  |
| follow_move+rlm | close | 40k+ bets | 34-62-1 | 35.4 | -4.7 | -22.3 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 30-54-1 | 35.7 | -4.0 | -21.5 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 12-26 | 31.6 | -6.7 | -34.0 |  |
| follow_move+sharp_gap | close | 40k+ bets | 52-57 | 47.7 | -1.5 | -10.2 |  |
| money_level+pin_value | close | 40k+ bets | 32-20 | 61.5 | 8.8 | 15.5 |  |
| rlm+rlm_quiet | close | 40k+ bets | 30-53-1 | 36.1 | -3.4 | -20.6 |  |
| rlm+rlm_ratio | close | 40k+ bets | 12-26 | 31.6 | -6.7 | -34.0 |  |
| rlm+sharp_gap | close | 40k+ bets | 18-37 | 32.7 | -9.3 | -33.4 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 8-19 | 29.6 | -7.0 | -39.2 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 14-28 | 33.3 | -8.0 | -33.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 12-26 | 31.6 | -6.7 | -34.0 |  |
| money_level+sharp_gap | close | 40k+ bets | 68-54-1 | 55.7 | -0.5 | 0.5 |  |
| consensus_gap+money_level | close | 40k+ bets | 15-9-1 | 62.5 | 14.2 | 24.9 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -12.2 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 63-33 | 65.6 | 6.0 | 11.6 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -1.4 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -11.2 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 16-38-1 | 29.6 | -3.2 | -26.3 |  |
| follow_move+pin_value | close | 40k+ bets | 23-16 | 59.0 | 11.3 | 16.9 |  |
| pin_value+rlm | close | 40k+ bets | 6-11 | 35.3 | -4.1 | -17.7 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-11 | 35.3 | -4.1 | -17.7 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.2 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 25-27 | 48.1 | 1.6 | -10.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 13-28 | 31.7 | 0.1 | -17.6 |  |
| consensus_gap+rlm | close | 40k+ bets | 10-27 | 27.0 | -1.7 | -23.4 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 8-25 | 24.2 | -4.6 | -29.0 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-20 | 33.3 | -1.1 | -12.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 46.7 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 60.0 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 12-30 | 28.6 | -2.8 | -23.8 |  |
| money_moving+pin_value | close | 40k+ bets | 20-24 | 45.5 | -0.0 | -9.0 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -20.6 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 58-82 | 41.4 | -6.2 | -19.3 |  |
| follow_move+money_moving | close | 40k+ bets | 41-54-1 | 43.2 | -6.0 | -19.5 |  |
| money_moving+rlm | close | 40k+ bets | 17-36-1 | 32.1 | -9.2 | -33.8 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 13-27-1 | 32.5 | -7.8 | -34.0 |  |
| money_level+money_moving | close | 40k+ bets | 58-43 | 57.4 | 0.2 | 1.1 |  |
| money_level+pin_move | close | 40k+ bets | 52-26 | 66.7 | 8.0 | 13.9 |  |
| money_moving+pin_move | close | 40k+ bets | 45-50 | 47.4 | -1.3 | -11.7 |  |
| pin_move+pin_value | close | 40k+ bets | 25-25 | 50.0 | 4.5 | -1.2 |  |
| pin_move+sharp_gap | close | 40k+ bets | 49-53 | 48.0 | -0.2 | -9.9 |  |
| consensus_gap+pin_move | close | 40k+ bets | 11-23 | 32.4 | -0.0 | -17.2 |  |
| consensus_gap+money_delta | close | 40k+ bets | 8-10 | 44.4 | 16.5 | 19.6 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 3-15 | 16.7 | -11.2 | -61.3 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 4-12 | 25.0 | -2.9 | -38.4 |  |
| follow_move+money_delta | close | 40k+ bets | 14-22 | 38.9 | -3.8 | -19.2 |  |
| follow_move+pin_rlm | close | 40k+ bets | 11-21 | 34.4 | -3.7 | -30.6 |  |
| money_delta+money_level | close | 40k+ bets | 6-6 | 50.0 | 11.7 | 15.6 |  |
| money_delta+money_moving | close | 40k+ bets | 27-43 | 38.6 | -3.4 | -16.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 10-15 | 40.0 | 1.9 | -18.2 |  |
| money_delta+rlm | close | 40k+ bets | 13-20 | 39.4 | -3.3 | -17.9 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 10-13 | 43.5 | 4.5 | -7.2 |  |
| money_delta+sharp_gap | close | 40k+ bets | 24-39 | 38.1 | -3.2 | -16.9 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.7 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.7 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.7 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 12-21 | 36.4 | -2.2 | -26.7 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 12-20 | 37.5 | -1.4 | -21.6 |  |
| pin_rlm+rlm | close | 40k+ bets | 11-21 | 34.4 | -3.7 | -30.6 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 11-21 | 34.4 | -3.7 | -30.6 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 12-26 | 31.6 | -5.6 | -36.3 |  |
| follow_move+pin_move | close | 40k+ bets | 82-68 | 54.7 | 4.1 | 2.6 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 27-39 | 40.9 | -0.1 | -10.5 |  |
| money_delta+pin_move | close | 40k+ bets | 16-23 | 41.0 | -2.6 | -18.3 |  |
| money_delta+pin_value | close | 40k+ bets | 3-9 | 25.0 | -17.9 | -53.3 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 9-12 | 42.9 | 0.9 | -12.4 |  |
| pin_move+pin_rlm | close | 40k+ bets | 12-23 | 34.3 | -3.6 | -30.9 |  |
| pin_move+rlm | close | 40k+ bets | 30-45 | 40.0 | -1.6 | -13.6 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 11-19 | 36.7 | -2.1 | -26.0 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-8 | 20.0 | -15.0 | -62.6 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 8-15 | 34.8 | -0.9 | -28.6 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -7.8 | -46.6 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -15.2 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 10.0 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -27.9 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -27.9 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 26-19 | 57.8 | 4.5 | 6.6 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 12-12 | 50.0 | 1.5 | -6.0 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -17.7 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 12-7 | 63.2 | 11.1 | 18.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -27.9 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 21-5 | 80.8 | 25.9 | 44.4 |  |
| follow_move+sharp_gap | close | pin $10-50k | 19-13 | 59.4 | 9.0 | 9.7 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.8 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 19-24 | 44.2 | -5.4 | -16.8 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 27.9 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.0 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 15-12 | 55.6 | 6.0 | 2.2 |  |
| follow_move+rlm | close | pin $10-50k | 14-12 | 53.8 | 8.3 | 2.5 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.4 | 4.0 |  |
| money_moving+rlm | close | pin $10-50k | 9-7 | 56.2 | 10.8 | 6.9 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 13.6 | 11.0 |  |
| rlm+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.4 | 4.0 |  |
| money_level+money_moving | close | pin $10-50k | 18-14 | 56.2 | 2.2 | 1.6 |  |
| money_level+pin_move | close | pin $10-50k | 22-7 | 75.9 | 22.0 | 38.6 |  |
| money_moving+pin_move | close | pin $10-50k | 21-15 | 58.3 | 7.8 | 8.0 |  |
| money_moving+pin_value | close | pin $10-50k | 9-11 | 45.0 | -4.5 | -15.3 |  |
| pin_move+pin_value | close | pin $10-50k | 14-10 | 58.3 | 9.0 | 10.0 |  |
| pin_move+sharp_gap | close | pin $10-50k | 21-16 | 56.8 | 6.8 | 7.1 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 9-15 | 37.5 | -10.1 | -28.1 |  |
| money_delta+sharp_gap | close | pin $10-50k | 8-11 | 42.1 | -5.3 | -19.5 |  |
| follow_move+money_delta | close | pin $10-50k | 7-5 | 58.3 | 12.3 | 11.3 |  |
| follow_move+pin_move | close | pin $10-50k | 32-15 | 68.1 | 17.4 | 26.2 |  |
| follow_move+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| follow_move+pin_value | close | pin $10-50k | 9-6 | 60.0 | 11.8 | 13.5 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| money_delta+pin_move | close | pin $10-50k | 7-8 | 46.7 | 0.0 | -10.9 |  |
| money_delta+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.3 | 27.2 |  |
| money_delta+pin_value | close | pin $10-50k | 1-7 | 12.5 | -33.9 | -76.1 |  |
| money_delta+rlm | close | pin $10-50k | 7-4 | 63.6 | 17.8 | 21.4 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-3 | 62.5 | 17.3 | 19.7 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.3 | 27.2 |  |
| money_moving+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_move+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_move+rlm | close | pin $10-50k | 14-9 | 60.9 | 13.9 | 15.9 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-7 | 63.2 | 16.3 | 20.4 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 7.3 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-2 | 66.7 | 22.3 | 26.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | -1.6 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | -1.6 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 7.3 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| rlm+sharp_gap | close | pin $10-50k | 9-7 | 56.2 | 9.8 | 6.6 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.3 | 26.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 7-5 | 58.3 | 12.3 | 10.7 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 6-3 | 66.7 | 21.2 | 26.3 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 20-50-1 | 28.6 | -9.6 | -31.3 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 18-44-1 | 29.0 | -8.8 | -30.4 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 6-23 | 20.7 | -15.4 | -52.7 |  |
| follow_move+sharp_gap | close | pin $50k+ | 33-44 | 42.9 | -5.9 | -18.4 |  |
| money_level+pin_value | close | pin $50k+ | 20-13 | 60.6 | 7.5 | 13.6 |  |
| rlm+rlm_quiet | close | pin $50k+ | 18-43-1 | 29.5 | -7.9 | -29.3 |  |
| rlm+rlm_ratio | close | pin $50k+ | 6-23 | 20.7 | -15.4 | -52.7 |  |
| rlm+sharp_gap | close | pin $50k+ | 9-30 | 23.1 | -17.1 | -49.8 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 4-17 | 19.0 | -15.4 | -58.0 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 7-23 | 23.3 | -16.1 | -51.1 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 6-23 | 20.7 | -15.4 | -52.7 |  |
| consensus_gap+money_level | close | pin $50k+ | 14-9-1 | 60.9 | 13.6 | 24.8 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -10.1 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 42-28 | 60.0 | -1.5 | -0.6 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -1.4 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -7.9 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 15-35-1 | 30.0 | -2.3 | -23.1 |  |
| follow_move+pin_value | close | pin $50k+ | 11-10 | 52.4 | 5.3 | 9.3 |  |
| pin_value+rlm | close | pin $50k+ | 2-6 | 25.0 | -6.9 | -19.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-6 | 25.0 | -6.9 | -19.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 42-35-1 | 54.5 | -3.5 | -3.1 |  |
| consensus_gap+follow_move | close | pin $50k+ | 13-26 | 33.3 | 1.5 | -13.4 |  |
| consensus_gap+rlm | close | pin $50k+ | 10-25 | 28.6 | -0.3 | -19.0 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 8-23 | 25.8 | -3.1 | -24.4 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-17 | 37.0 | 1.8 | -3.2 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.9 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 13-15 | 46.4 | 1.7 | -14.6 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 46.7 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 60.0 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 12-27 | 30.8 | -0.8 | -18.0 |  |
| money_moving+pin_value | close | pin $50k+ | 11-13 | 45.8 | 3.7 | -3.7 |  |
| consensus_gap+pin_move | close | pin $50k+ | 11-22 | 33.3 | 0.8 | -14.7 |  |
| money_moving+pin_move | close | pin $50k+ | 24-35 | 40.7 | -6.8 | -23.7 |  |
| pin_move+pin_value | close | pin $50k+ | 10-15 | 40.0 | -1.6 | -15.5 |  |
| consensus_gap+money_delta | close | pin $50k+ | 8-9 | 47.1 | 19.2 | 26.6 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 3-14 | 17.6 | -10.3 | -59.1 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 4-11 | 26.7 | -1.2 | -34.3 |  |
| follow_move+money_delta | close | pin $50k+ | 7-17 | 29.2 | -11.8 | -34.5 |  |
| follow_move+money_moving | close | pin $50k+ | 26-42-1 | 38.2 | -10.8 | -27.9 |  |
| follow_move+pin_rlm | close | pin $50k+ | 5-18 | 21.7 | -13.5 | -53.0 |  |
| money_delta+money_level | close | pin $50k+ | 4-6 | 40.0 | 4.0 | 0.9 |  |
| money_delta+money_moving | close | pin $50k+ | 18-28 | 39.1 | 0.1 | -11.1 |  |
| money_delta+pin_rlm | close | pin $50k+ | 6-13 | 31.6 | -4.6 | -32.5 |  |
| money_delta+rlm | close | pin $50k+ | 6-16 | 27.3 | -13.8 | -37.6 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 6-11 | 35.3 | -1.8 | -19.3 |  |
| money_delta+sharp_gap | close | pin $50k+ | 16-28 | 36.4 | -2.3 | -15.8 |  |
| money_level+money_moving | close | pin $50k+ | 40-29 | 58.0 | -0.8 | 0.9 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.0 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.0 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.0 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 6-18 | 25.0 | -10.9 | -46.6 |  |
| money_moving+rlm | close | pin $50k+ | 8-29-1 | 21.6 | -17.8 | -51.0 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 6-17 | 26.1 | -10.2 | -40.3 |  |
| money_moving+sharp_gap | close | pin $50k+ | 39-58 | 40.2 | -6.6 | -20.5 |  |
| pin_rlm+rlm | close | pin $50k+ | 5-18 | 21.7 | -13.5 | -53.0 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 5-18 | 21.7 | -13.5 | -53.0 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 6-23 | 20.7 | -13.9 | -55.8 |  |
| follow_move+pin_move | close | pin $50k+ | 48-52 | 48.0 | -2.5 | -9.2 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 15-32 | 31.9 | -6.7 | -23.0 |  |
| money_delta+pin_move | close | pin $50k+ | 9-15 | 37.5 | -4.3 | -22.8 |  |
| money_delta+pin_value | close | pin $50k+ | 2-2 | 50.0 | 14.1 | -7.6 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 4-9 | 30.8 | -9.2 | -32.1 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 6-22-1 | 21.4 | -17.0 | -52.7 |  |
| pin_move+pin_rlm | close | pin $50k+ | 6-20 | 23.1 | -12.2 | -50.7 |  |
| pin_move+rlm | close | pin $50k+ | 16-36 | 30.8 | -8.5 | -26.6 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 5-16 | 23.8 | -12.1 | -48.5 |  |
| pin_move+sharp_gap | close | pin $50k+ | 28-37 | 43.1 | -4.2 | -19.5 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-6 | 0.0 | -29.9 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 4-13 | 23.5 | -9.1 | -48.1 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -27.9 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -15.2 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 10.0 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -12.0 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 30-19 | 61.2 | -0.3 | -0.7 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.9 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.9 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 16.7 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.0 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 50.0 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 5-11 | 31.2 | -15.5 | -40.0 | 0.12 |
| rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.4 | -14.8 | 0.28 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -28.0 | -67.9 | -0.08 |
| pin_move | early | <10k bets | 36-33 | 52.2 | -3.2 | 0.3 | 0.88 |
| pin_move | early | pin $10-50k | 9-6 | 60.0 | 7.2 | 12.7 | 0.21 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.1 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 27-26 | 50.9 | -4.8 | -1.4 | 0.99 |
| pin_rlm | early | <10k bets | 4-10 | 28.6 | -0.7 | -6.2 | -0.04 |
| pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -2.9 | -48.0 | 0.37 |
| pin_rlm | early | pin limit <$10k | 3-7 | 30.0 | 0.1 | 10.5 | -0.2 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.1 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 18-37 | 32.7 | -2.8 | -19.9 | -0.33 |
| pre_move | early | pin $10-50k | 4-8 | 33.3 | -3.6 | -28.2 | -1.18 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -27.9 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 13-24 | 35.1 | 0.4 | -9.1 | -0.04 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 10.0 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 26-27-1 | 49.1 | -3.3 | -6.1 | -0.26 |
| follow_move | early | pin $10-50k | 14-13 | 51.9 | -0.7 | -1.2 | 0.0 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 20.0 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 7-10-1 | 41.2 | -11.3 | -20.6 | -0.67 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm | early | <10k bets | 4-10 | 28.6 | -16.3 | -44.6 | 0.11 |
| rlm | early | pin $10-50k | 3-4 | 42.9 | -2.9 | -16.7 | 0.29 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 1-5 | 16.7 | -28.0 | -67.9 | -0.08 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.4 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -11.1 | -19.9 | -0.06 |
| money_level | early | <10k bets | 137-79-1 | 63.4 | 4.8 | 8.5 | -0.31 |
| money_level | early | pin $10-50k | 33-28 | 54.1 | -2.9 | -2.0 | -0.07 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -1.0 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 85-47-1 | 64.4 | 5.2 | 7.3 | -0.55 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.3 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.1 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 109-90 | 54.8 | 6.0 | 6.1 | 0.06 |
| sharp_gap | early | pin $10-50k | 29-29 | 50.0 | -0.5 | -5.2 | -0.54 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.7 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 67-52 | 56.3 | 8.4 | 10.6 | 0.2 |
| money_moving | early | <10k bets | 22-14 | 61.1 | 9.2 | 13.2 | -0.31 |
| money_moving | early | pin $10-50k | 8-3 | 72.7 | 21.1 | 41.5 | 0.04 |
| money_moving | early | pin limit <$10k | 10-9 | 52.6 | -0.7 | -7.7 | -0.51 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -20.0 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 19.6 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 60-58 | 50.8 | 2.5 | 1.6 | 0.38 |
| pin_value | early | pin $10-50k | 17-7 | 70.8 | 17.2 | 45.2 | 0.16 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 53.3 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 45-55 | 45.0 | -2.2 | -11.3 | 0.41 |
| book_lag | early | <10k bets | 11-8 | 57.9 | 8.9 | 25.6 | -1.45 |
| book_lag | early | pin $10-50k | 7-3 | 70.0 | 21.6 | 63.9 | -1.17 |
| book_lag | early | pin limit <$10k | 2-4 | 33.3 | -14.7 | -45.8 | 0.02 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.0 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 19.1 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 34-59-1 | 36.6 | 2.3 | -10.7 | 0.68 |
| consensus_gap | early | pin $10-50k | 12-14 | 46.2 | 4.3 | 3.0 | 1.22 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.3 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 17-39-1 | 30.4 | -0.9 | -18.2 | 0.18 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.0 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -6.2 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.1 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 22.1 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 10.0 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -52.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -18.4 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 3.8 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 60.0 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 60.0 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 18-13-1 | 58.1 | 1.8 | 10.7 | -0.39 |
| follow_move+money_moving | early | <10k bets | 5-3 | 62.5 | 6.0 | 16.5 | -0.33 |
| follow_move+pin_value | early | <10k bets | 6-2 | 75.0 | 17.5 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | <10k bets | 14-10 | 58.3 | 2.5 | 12.8 | -0.08 |
| money_level+money_moving | early | <10k bets | 15-7 | 68.2 | 11.2 | 22.8 | -0.71 |
| money_level+pin_value | early | <10k bets | 19-10 | 65.5 | 10.3 | 23.4 | -0.09 |
| money_level+sharp_gap | early | <10k bets | 77-41 | 65.3 | 9.0 | 18.2 | -0.16 |
| money_moving+pin_value | early | <10k bets | 7-4 | 63.6 | 12.7 | 21.2 | 0.14 |
| money_moving+sharp_gap | early | <10k bets | 12-6 | 66.7 | 14.2 | 25.8 | -0.43 |
| pin_value+sharp_gap | early | <10k bets | 22-17 | 56.4 | 9.4 | 15.2 | 0.49 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -16.0 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -27.9 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -27.9 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 4-10 | 28.6 | -16.3 | -44.6 | 0.11 |
| follow_move+rlm_quiet | early | <10k bets | 5-11 | 31.2 | -15.5 | -40.0 | 0.12 |
| rlm+rlm_quiet | early | <10k bets | 4-10 | 28.6 | -16.3 | -44.6 | 0.11 |
| pin_move+pin_value | early | <10k bets | 9-7 | 56.2 | 4.5 | 36.6 | 1.27 |
| consensus_gap+pin_move | early | <10k bets | 6-6 | 50.0 | 10.4 | 54.3 | 2.77 |
| consensus_gap+sharp_gap | early | <10k bets | 22-32 | 40.7 | 6.7 | -5.4 | 0.75 |
| pin_move+sharp_gap | early | <10k bets | 21-13 | 61.8 | 6.8 | 26.6 | 0.39 |
| consensus_gap+money_level | early | <10k bets | 14-4-1 | 77.8 | 24.4 | 39.0 | 1.01 |
| book_lag+consensus_gap | early | <10k bets | 5-4 | 55.6 | 19.2 | 41.7 | 0.72 |
| money_level+pre_move | early | <10k bets | 3-3 | 50.0 | 5.3 | -5.9 | -1.6 |
| pre_move+sharp_gap | early | <10k bets | 18-37 | 32.7 | -2.8 | -19.9 | -0.33 |
| consensus_gap+pin_value | early | <10k bets | 9-15 | 37.5 | -1.3 | 1.8 | 1.51 |
| money_level+pin_move | early | <10k bets | 27-15 | 64.3 | 1.9 | 6.9 | 0.7 |
| money_moving+pin_move | early | <10k bets | 2-1 | 66.7 | 15.9 | 27.1 | -1.0 |
| consensus_gap+pin_rlm | early | <10k bets | 3-10 | 23.1 | -4.8 | -14.0 | -0.12 |
| consensus_gap+pre_move | early | <10k bets | 8-25 | 24.2 | -3.7 | -25.1 | -0.15 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -27.9 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 4-10 | 28.6 | -0.7 | -6.2 | -0.04 |
| pin_rlm+sharp_gap | early | <10k bets | 4-10 | 28.6 | -0.7 | -6.2 | -0.04 |
| book_lag+money_level | early | <10k bets | 6-3 | 66.7 | 4.0 | 19.2 | -0.59 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 26.4 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 8-2 | 80.0 | 29.6 | 60.1 | -1.57 |
| money_moving+rlm_quiet | early | <10k bets | 2-1 | 66.7 | 20.0 | 27.8 | 0.33 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 40.0 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 3-10 | 23.1 | -10.3 | -30.4 | 1.33 |
| consensus_gap+money_moving | early | <10k bets | 3-2 | 60.0 | 23.3 | 16.2 | 1.72 |
| money_moving+pre_move | early | <10k bets | 2-1 | 66.7 | 32.2 | 34.4 | 1.63 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -7.9 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 1-0 | 100.0 | 72.1 | 108.0 | 1.9 |
| book_lag+pre_move | early | <10k bets | 4-0 | 100.0 | 64.1 | 112.2 | -3.3 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 72.1 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | <10k bets | 5-7 | 41.7 | -16.7 | -20.1 | -0.58 |
| money_moving+rlm | early | <10k bets | 1-1 | 50.0 | 10.0 | 0.0 | 0.5 |
| pin_move+rlm | early | <10k bets | 0-2 | 0.0 | -60.0 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 0-2 | 0.0 | -60.0 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 3-3 | 50.0 | 18.8 | 84.2 | 1.2 |
| pin_move+pre_move | early | <10k bets | 3-3 | 50.0 | 18.8 | 84.2 | 1.2 |
| book_lag+pin_move | early | <10k bets | 4-0 | 100.0 | 37.0 | 74.7 | 0.12 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 46.4 | 142.2 | 0.72 |
| money_level+pin_value | early | pin $10-50k | 11-3 | 78.6 | 20.5 | 48.3 | 0.14 |
| money_level+sharp_gap | early | pin $10-50k | 21-18 | 53.8 | -1.7 | -0.5 | -0.45 |
| pin_value+sharp_gap | early | pin $10-50k | 9-4 | 69.2 | 15.4 | 31.3 | 0.22 |
| money_level+pre_move | early | pin $10-50k | 1-2 | 33.3 | -15.9 | -37.7 | 0.0 |
| pre_move+sharp_gap | early | pin $10-50k | 4-8 | 33.3 | -3.6 | -28.2 | -1.18 |
| consensus_gap+pre_move | early | pin $10-50k | 2-4 | 33.3 | 5.4 | -24.3 | -0.15 |
| consensus_gap+sharp_gap | early | pin $10-50k | 7-5 | 58.3 | 20.4 | 15.1 | 0.12 |
| follow_move+money_level | early | pin $10-50k | 8-7 | 53.3 | -2.7 | 1.8 | -0.07 |
| follow_move+money_moving | early | pin $10-50k | 3-1 | 75.0 | 20.0 | 45.3 | 0.0 |
| follow_move+pin_value | early | pin $10-50k | 6-0 | 100.0 | 43.3 | 88.4 | 0.33 |
| follow_move+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 1.4 | 9.1 | -0.07 |
| money_level+money_moving | early | pin $10-50k | 3-2 | 60.0 | 4.0 | 15.9 | -0.6 |
| money_moving+pin_value | early | pin $10-50k | 5-1 | 83.3 | 26.7 | 58.9 | 0.42 |
| money_moving+sharp_gap | early | pin $10-50k | 3-2 | 60.0 | 6.4 | 19.4 | -0.32 |
| book_lag+consensus_gap | early | pin $10-50k | 3-1 | 75.0 | 36.0 | 113.5 | 0.88 |
| money_level+pin_move | early | pin $10-50k | 7-5 | 58.3 | 1.3 | 9.3 | 0.02 |
| money_moving+pin_move | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 90.7 | 0.0 |
| follow_move+rlm | early | pin $10-50k | 3-4 | 42.9 | -2.9 | -16.7 | 0.29 |
| follow_move+rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.4 | -14.8 | 0.28 |
| rlm+rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -2.9 | -16.7 | 0.29 |
| book_lag+money_level | early | pin $10-50k | 3-2 | 60.0 | 0.0 | 12.0 | 0.0 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 23.0 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 5-2 | 71.4 | 20.6 | 41.8 | -1.9 |
| money_moving+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 91.6 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 40.0 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 7-2 | 77.8 | 20.9 | 44.1 | 1.92 |
| consensus_gap+pin_value | early | pin $10-50k | 5-3 | 62.5 | 13.0 | 50.0 | 0.61 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.1 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 3-0 | 100.0 | 61.4 | 105.0 | -3.6 |
| consensus_gap+money_moving | early | pin $10-50k | 2-0 | 100.0 | 56.0 | 97.1 | 1.95 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -2.9 | -48.0 | 0.37 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.1 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 72.1 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-3 | 25.0 | -2.9 | -48.0 | 0.37 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-3 | 25.0 | -2.9 | -48.0 | 0.37 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 3-3 | 50.0 | -6.7 | -5.2 | -0.67 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 40.0 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 5-3 | 62.5 | 7.5 | 16.3 | -1.57 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 40.0 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 40.0 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 48.0 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-2 | 33.3 | -20.0 | -37.9 | 4.93 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 | 0.0 |
| pin_value+pre_move | early | pin $10-50k | 0-2 | 0.0 | -34.0 | -100.0 | 1.65 |
| money_moving+rlm | early | pin $10-50k | 1-0 | 100.0 | 60.0 | 100.0 | 1.0 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -27.9 | -100.0 | 4.3 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 20.0 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -40.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -27.3 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -16.0 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 40.0 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -27.9 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -27.9 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.1 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -72.1 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 8-8 | 50.0 | -2.6 | -6.1 | -0.28 |
| money_level+sharp_gap | early | pin limit <$10k | 46-22 | 67.6 | 11.4 | 21.6 | -0.25 |
| pin_value+sharp_gap | early | pin limit <$10k | 13-14 | 48.1 | 4.2 | 3.1 | 0.61 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -44.0 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -27.9 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -27.9 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 1-5 | 16.7 | -28.0 | -67.9 | -0.08 |
| follow_move+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -28.0 | -67.9 | -0.08 |
| rlm+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -28.0 | -67.9 | -0.08 |
| pin_move+pin_value | early | pin limit <$10k | 5-7 | 41.7 | -7.3 | 19.6 | 1.28 |
| consensus_gap+pin_move | early | pin limit <$10k | 5-4 | 55.6 | 20.5 | 85.0 | 2.04 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 11-24 | 31.4 | -1.2 | -17.3 | 0.36 |
| money_level+money_moving | early | pin limit <$10k | 9-5 | 64.3 | 7.0 | 11.0 | -1.01 |
| pin_move+sharp_gap | early | pin limit <$10k | 16-9 | 64.0 | 9.7 | 35.0 | 0.81 |
| follow_move+money_level | early | pin limit <$10k | 6-4-1 | 60.0 | 1.6 | 12.5 | -1.05 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -16.0 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.0 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 8.0 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 13-24 | 35.1 | 0.4 | -9.1 | -0.04 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-12 | 25.0 | -8.4 | -22.2 | 1.96 |
| money_moving+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 4.8 | 0.5 | -0.62 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 2-7 | 22.2 | -5.7 | 1.1 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 6-18 | 25.0 | -2.9 | -15.4 | -0.22 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -27.9 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 3-7 | 30.0 | 0.1 | 10.5 | -0.2 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 3-7 | 30.0 | 0.1 | 10.5 | -0.2 |
| money_moving+pin_value | early | pin limit <$10k | 2-3 | 40.0 | -4.0 | -24.1 | -0.2 |
| pin_value+pre_move | early | pin limit <$10k | 3-8 | 27.3 | -6.0 | -17.8 | 1.27 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 16.0 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 0-1 | 0.0 | -27.9 | -100.0 | 5.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 4-3 | 57.1 | 0.0 | 12.2 | 0.14 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -2.9 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 20-9 | 69.0 | 4.7 | 9.5 | 0.82 |
| book_lag+consensus_gap | early | pin limit <$10k | 1-3 | 25.0 | -10.9 | -53.2 | 1.35 |
| follow_move+pin_move | early | pin limit <$10k | 2-4 | 33.3 | -26.7 | -34.9 | -0.5 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -60.0 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 0-2 | 0.0 | -60.0 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | pin limit <$10k | 0-2 | 0.0 | -60.0 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | pin limit <$10k | 3-2 | 60.0 | 28.1 | 121.0 | 1.44 |
| pin_move+pre_move | early | pin limit <$10k | 3-2 | 60.0 | 28.1 | 121.0 | 1.44 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | -1.4 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 2-0 | 100.0 | 34.0 | 62.7 | -1.75 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 40.0 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 40.0 | 87.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$10k | 0-1 | 0.0 | -52.3 | -100.0 | -3.0 |
