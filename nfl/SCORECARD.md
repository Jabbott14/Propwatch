# NFL scorecard

Generated 2026-12-21 20:37 UTC. 115 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 72 on or after it (forward).**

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
this sample ran **56.1% favourites** (n=114)
**55.7% overs** (n=115) and **70.2% moneyline favourites** (n=114) and **51.3% team-total overs** (n=230).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=72 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-10 | 41.2 | 49.6 | -8.5 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | both | 45-42 | 51.7 | 51.2 | 0.5 | +1.31 | 1.5 | 0.54 | 46.0 | no edge shown yet |
| pin_rlm | both | 6-8 | 42.9 | 35.8 | 7.1 | +4.87 | 34.8 | 0.42 | 50.0 | keep collecting (14/30) |
| pre_move | both | 21-39-1 | 35.0 | 37.9 | -2.9 | -6.69 | -11.0 | -0.15 | 41.0 | DROP: below break-even |
| follow_move | both | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 49.5 | -5.1 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 125-88-2 | 58.7 | 56.0 | 2.7 | +2.98 | 1.4 | -0.23 | 37.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 102-95-1 | 51.8 | 47.8 | 4.0 | +6.22 | 3.1 | -0.02 | 40.4 | no edge shown yet |
| money_moving | both | 22-21 | 51.2 | 50.0 | 1.2 | +0.19 | 0.4 | -0.72 | 30.2 | no edge shown yet |
| pin_value | both | 57-70 | 44.9 | 48.1 | -3.2 | -12.73 | -10.0 | 0.26 | 40.2 | DROP: below break-even |
| book_lag | both | 12-7 | 63.2 | 48.7 | 14.5 | +7.19 | 37.9 | -1.42 | 36.8 | keep collecting (19/30) |
| consensus_gap | both | 32-55-2 | 36.8 | 38.3 | -1.5 | -3.99 | -4.5 | 0.41 | 47.2 | DROP: below break-even |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.6 | 12.3 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 40.3 | -7.0 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 22-36-1 | 37.9 | 38.0 | -0.1 | -2.81 | -4.8 | 0.22 | 45.8 | DROP: below break-even |
| follow_move+rlm | both | 8-10 | 44.4 | 49.5 | -5.1 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-10 | 41.2 | 49.6 | -8.5 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 14-16 | 46.7 | 51.6 | -5.0 | -3.73 | -12.4 | -0.13 | 36.7 | no edge shown yet |
| money_level+sharp_gap | both | 65-43 | 60.2 | 53.5 | 6.7 | +12.13 | 11.2 | -0.18 | 38.0 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 46.0 | -7.6 | -7.47 | -19.1 | 0.26 | 43.6 | DROP: below break-even |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 49.6 | -5.8 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 28-23 | 54.9 | 56.2 | -1.3 | -3.41 | -6.7 | 0.07 | 41.2 | no edge shown yet |
| pre_move+sharp_gap | both | 21-39-1 | 35.0 | 37.9 | -2.9 | -6.69 | -11.0 | -0.15 | 41.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 12-28-1 | 30.0 | 35.2 | -5.2 | -4.18 | -10.2 | -0.09 | 39.0 | DROP: below break-even |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.0 | -17.6 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 50.4 | 3.8 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 50.4 | -7.5 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 9-9 | 50.0 | 50.3 | -0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 23-18 | 56.1 | 49.8 | 6.3 | +7.79 | 19.0 | 0.12 | 46.3 | no edge shown yet |
| book_lag+money_level | both | 6-3 | 66.7 | 52.1 | 14.6 | +2.1 | 23.3 | -0.1 | 33.3 | keep collecting (9/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 53.2 | 26.8 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 50.7 | -17.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 50.5 | -0.5 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 49.6 | -9.6 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 49.3 | 0.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 49.8 | -16.4 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 36.2 | 26.3 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 36.2 | 26.3 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_rlm+pre_move | both | 6-8 | 42.9 | 35.8 | 7.1 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-8 | 42.9 | 35.8 | 7.1 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 35.2 | 3.3 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 35.2 | -10.2 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 37.4 | 34.0 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 38.3 | 61.7 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-2 | 80.0 | 44.5 | 35.5 | +6.5 | 65.0 | -1.56 | 20.0 | keep collecting (10/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.8 | 53.2 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-11 | 47.6 | 47.4 | 0.3 | +2.55 | 12.2 | 0.72 | 47.6 | keep collecting (21/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 39.4 | 5.0 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 50.7 | 49.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-11 | 52.2 | 53.9 | -1.7 | -0.71 | -3.1 | -1.14 | 30.4 | keep collecting (23/30) |
| money_moving+sharp_gap | both | 14-9 | 60.9 | 48.8 | 12.1 | +5.42 | 23.6 | -0.65 | 43.5 | keep collecting (23/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.2 | 12.3 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-6 | 40.0 | 53.2 | -13.2 | -3.14 | -31.4 | -0.36 | 30.0 | keep collecting (10/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.4 | -11.9 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 39.4 | 3.4 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 49.3 | 50.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 49.3 | 50.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-2 | 60.0 | 38.3 | 21.7 | +1.75 | 35.0 | -0.5 | 20.0 | keep collecting (5/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.1 | -5.8 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 35.2 | 64.8 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 49.3 | 50.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 49.6 | -8.5 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | moneyline | 19-15 | 55.9 | 52.6 | 3.3 | +4.58 | 13.5 | 1.2 | 61.8 | no edge shown yet |
| pin_move | spread | 13-15 | 46.4 | 50.3 | -3.8 | -3.16 | -11.3 | 0.09 | 32.1 | keep collecting (28/30) |
| pin_move | total | 13-12 | 52.0 | 50.3 | 1.7 | -0.12 | -0.5 | 0.16 | 40.0 | keep collecting (25/30) |
| pin_rlm | moneyline | 5-8 | 38.5 | 35.2 | 3.3 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 13-28-1 | 31.7 | 35.2 | -3.5 | -2.98 | -7.1 | -0.39 | 38.1 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 7-10 | 41.2 | 43.1 | -1.9 | -3.58 | -21.1 | 0.47 | 52.9 | keep collecting (17/30) |
| follow_move | spread | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | spread | 8-10 | 44.4 | 49.5 | -5.1 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 48-23-1 | 67.6 | 61.9 | 5.7 | -2.24 | -3.1 | -0.25 | 45.8 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 37-33-1 | 52.9 | 50.4 | 2.5 | +0.2 | 0.3 | -0.12 | 29.6 | no edge shown yet |
| money_level | total | 40-32 | 55.6 | 55.8 | -0.2 | +5.02 | 7.0 | -0.32 | 36.1 | no edge shown yet |
| sharp_gap | moneyline | 27-38-1 | 41.5 | 42.9 | -1.4 | -4.6 | -7.0 | -0.31 | 40.9 | DROP: below break-even |
| sharp_gap | spread | 35-28 | 55.6 | 50.2 | 5.4 | +3.16 | 5.0 | -0.1 | 34.9 | no edge shown yet |
| sharp_gap | total | 40-29 | 58.0 | 50.1 | 7.9 | +7.66 | 11.1 | 0.33 | 44.9 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.3 | -8.8 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 12-7 | 63.2 | 50.1 | 13.0 | +4.02 | 21.2 | -0.13 | 31.6 | keep collecting (19/30) |
| money_moving | total | 7-9 | 43.8 | 51.7 | -8.0 | -2.58 | -16.1 | -0.88 | 25.0 | keep collecting (16/30) |
| pin_value | moneyline | 4-11 | 26.7 | 37.2 | -10.5 | -0.02 | -0.1 | 1.45 | 53.3 | keep collecting (15/30) |
| pin_value | spread | 12-9 | 57.1 | 50.4 | 6.8 | +1.48 | 7.1 | 0.14 | 33.3 | keep collecting (21/30) |
| pin_value | total | 12-20 | 37.5 | 47.8 | -10.3 | -9.37 | -29.3 | 0.12 | 43.8 | DROP: below break-even |
| pin_value | tt_away | 14-12 | 53.8 | 50.0 | 3.8 | +0.0 | 0.0 | -0.08 | 30.8 | keep collecting (26/30) |
| pin_value | tt_home | 15-18 | 45.5 | 50.3 | -4.8 | -4.83 | -14.6 | 0.18 | 42.4 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 47.5 | 10.8 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-2 | 71.4 | 50.7 | 20.7 | +2.38 | 34.0 | 0.07 | 28.6 | keep collecting (7/30) |
| consensus_gap | moneyline | 23-48-1 | 32.4 | 35.6 | -3.2 | -4.59 | -6.4 | 0.46 | 45.8 | DROP: below break-even |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.2 | 6.1 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 35.2 | -13.8 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 12-28-1 | 30.0 | 35.2 | -5.2 | -4.18 | -10.2 | -0.09 | 39.0 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 15-32-1 | 31.9 | 35.2 | -3.3 | -4.72 | -9.8 | 0.08 | 39.6 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 35.2 | -22.7 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 35.2 | -24.1 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 13-28-1 | 31.7 | 35.2 | -3.5 | -2.98 | -7.1 | -0.39 | 38.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.9 | 11.7 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 54.9 | 11.7 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 63.1 | -2.0 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 35.2 | 3.3 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 35.2 | -10.2 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-8 | 38.5 | 35.2 | 3.3 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-8 | 38.5 | 35.2 | 3.3 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 35.2 | 31.5 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 35.2 | 64.8 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 35.2 | 64.8 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 15-9 | 62.5 | 56.2 | 6.3 | +0.78 | 3.2 | -0.68 | 41.7 | keep collecting (24/30) |
| pin_move+sharp_gap | moneyline | 9-7 | 56.2 | 48.2 | 8.1 | +6.04 | 37.7 | 0.03 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 37.2 | 9.5 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 35.2 | 21.9 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 35.2 | 21.9 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 35.2 | 64.8 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 38.9 | 11.1 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 40.1 | 9.9 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 35.2 | 4.8 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 35.2 | 64.8 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 54.9 | 11.7 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 64.8 | -14.8 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 2-2 | 50.0 | 35.2 | 14.8 | +0.88 | 22.0 | -0.63 | 25.0 | keep collecting (4/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 35.2 | -1.9 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 35.2 | 14.8 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 50.4 | 13.2 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 50.5 | 6.6 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.1 | 13.6 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 49.5 | -5.1 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 49.6 | -8.5 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 50.5 | 8.4 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-19 | 56.8 | 50.4 | 6.4 | +3.4 | 7.7 | -0.09 | 34.1 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-8 | 50.0 | 50.4 | -0.4 | -1.0 | -6.2 | 0.0 | 31.2 | keep collecting (16/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 49.6 | -5.8 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 50.4 | 3.8 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 50.4 | -7.5 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 9-9 | 50.0 | 50.3 | -0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 50.5 | -8.4 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 6-7 | 46.2 | 50.5 | -4.3 | -1.53 | -11.8 | -0.35 | 30.8 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 50.7 | -17.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 50.5 | -0.5 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 49.6 | -9.6 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 49.3 | 0.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 49.8 | -16.4 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 49.3 | 0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-2 | 66.7 | 50.7 | 16.0 | +1.47 | 24.5 | 0.17 | 33.3 | keep collecting (6/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 50.7 | 49.3 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 50.7 | 49.3 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-2 | 66.7 | 50.7 | 16.0 | +1.52 | 25.3 | -0.25 | 16.7 | keep collecting (6/30) |
| pin_move+pin_value | spread | 3-4 | 42.9 | 50.5 | -7.6 | -1.4 | -20.0 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.7 | -17.4 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 50.7 | 49.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 5-5 | 50.0 | 50.6 | -0.6 | -0.46 | -4.6 | -0.1 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 7-2 | 77.8 | 50.4 | 27.4 | +4.29 | 47.7 | -0.11 | 44.4 | keep collecting (9/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.2 | 12.3 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 50.5 | -0.5 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 50.7 | 16.0 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 49.3 | 50.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 49.3 | 50.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 49.9 | 10.1 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-5 | 64.3 | 55.0 | 9.3 | +3.24 | 23.2 | -0.14 | 42.9 | keep collecting (14/30) |
| pre_move+sharp_gap | total | 7-10 | 41.2 | 43.1 | -1.9 | -3.58 | -21.1 | 0.47 | 52.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-15 | 62.5 | 55.2 | 7.3 | +7.96 | 19.9 | 0.03 | 40.0 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 43.1 | -3.1 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 48.0 | -5.2 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 8-4 | 66.7 | 51.2 | 15.5 | +3.28 | 27.3 | 0.75 | 58.3 | keep collecting (12/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.4 | 0.12 | 25.0 | keep collecting (8/30) |
| money_level+pin_value | total | 4-8 | 33.3 | 54.6 | -21.3 | -4.43 | -36.9 | -0.42 | 41.7 | keep collecting (12/30) |
| money_level+money_moving | total | 5-5 | 50.0 | 56.9 | -6.9 | -0.4 | -4.0 | -1.3 | 20.0 | keep collecting (10/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.6 | -28.6 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-5 | 50.0 | 52.8 | -2.8 | -0.49 | -4.9 | -0.4 | 40.0 | keep collecting (10/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 43.1 | -9.7 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 35-44-1 | 44.3 | 43.1 | 1.2 | -1.94 | -2.4 |  |  | no edge shown yet |
| pin_move | both | 91-86 | 51.4 | 49.8 | 1.6 | -2.82 | -1.6 |  |  | no edge shown yet |
| money_delta | both | 31-42 | 42.5 | 44.5 | -2.1 | -7.16 | -9.8 |  |  | DROP: below break-even |
| pin_rlm | both | 14-24 | 36.8 | 41.8 | -4.9 | -7.96 | -21.0 |  |  | DROP: below break-even |
| pre_move | both | 2-3 | 40.0 | 39.6 | 0.4 | -1.11 | -22.2 |  |  | keep collecting (5/30) |
| follow_move | both | 140-128-2 | 52.2 | 50.3 | 1.9 | -3.4 | -1.3 |  |  | no edge shown yet |
| rlm | both | 37-47-1 | 44.0 | 43.3 | 0.8 | -3.2 | -3.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 13-22 | 37.1 | 42.1 | -5.0 | -6.96 | -19.9 |  |  | DROP: below break-even |
| money_level | both | 121-92-2 | 56.8 | 55.5 | 1.3 | -2.72 | -1.3 |  |  | no edge shown yet |
| sharp_gap | both | 97-98-2 | 49.7 | 48.7 | 1.1 | -3.52 | -1.8 |  |  | no edge shown yet |
| money_moving | both | 93-108-2 | 46.3 | 50.7 | -4.4 | -22.14 | -10.9 |  |  | DROP: below break-even |
| pin_value | both | 85-96 | 47.0 | 48.6 | -1.6 | -13.22 | -7.3 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 32-56-2 | 36.4 | 38.1 | -1.7 | -3.05 | -3.4 |  |  | DROP: below break-even |
| follow_move+money_level | both | 51-30-1 | 63.0 | 57.0 | 6.0 | +4.32 | 5.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 41-47-2 | 46.6 | 51.2 | -4.6 | -11.7 | -13.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 53-48-1 | 52.5 | 56.1 | -3.7 | -6.89 | -6.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 11-23 | 32.4 | 45.1 | -12.8 | -13.2 | -38.8 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 41-45 | 47.7 | 50.3 | -2.6 | -9.69 | -11.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 63-68-1 | 48.1 | 49.7 | -1.6 | -6.57 | -5.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 48-46 | 51.1 | 48.8 | 2.3 | -2.69 | -2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 36.2 | 2.5 | +1.52 | 4.9 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 10-18 | 35.7 | 35.2 | 0.5 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 35.2 | 1.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 35.2 | -8.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 14-34-1 | 29.2 | 36.5 | -7.3 | -10.58 | -21.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 37-47-1 | 44.0 | 43.3 | 0.8 | -3.2 | -3.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 35-44-1 | 44.3 | 43.1 | 1.2 | -1.94 | -2.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-22 | 37.1 | 42.1 | -5.0 | -6.96 | -19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 47-44-1 | 51.6 | 49.1 | 2.6 | -1.16 | -1.3 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 35-43-1 | 44.9 | 43.0 | 1.9 | -0.94 | -1.2 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 13-22 | 37.1 | 42.1 | -5.0 | -6.96 | -19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 21-28 | 42.9 | 43.9 | -1.0 | -5.39 | -11.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 11-19 | 36.7 | 41.5 | -4.9 | -5.7 | -19.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 19-24 | 44.2 | 43.5 | 0.7 | -3.13 | -7.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 13-22 | 37.1 | 42.1 | -5.0 | -6.96 | -19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 76-66 | 53.5 | 50.1 | 3.4 | +2.72 | 1.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 13-18 | 41.9 | 42.3 | -0.4 | -2.96 | -9.6 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 13-17 | 43.3 | 43.2 | 0.1 | -2.28 | -7.6 |  |  | no edge shown yet |
| money_moving+rlm | both | 18-25-1 | 41.9 | 44.8 | -3.0 | -5.78 | -13.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 16-22-1 | 42.1 | 44.7 | -2.6 | -4.52 | -11.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 12-17 | 41.4 | 43.3 | -1.9 | -3.28 | -11.3 |  |  | keep collecting (29/30) |
| pin_move+pin_rlm | both | 13-23 | 36.1 | 42.1 | -6.0 | -9.41 | -26.1 |  |  | DROP: below break-even |
| pin_move+rlm | both | 31-38 | 44.9 | 43.6 | 1.3 | -2.23 | -3.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 29-35 | 45.3 | 43.4 | 1.9 | -0.97 | -1.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 12-18 | 40.0 | 42.6 | -2.6 | -5.41 | -18.0 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 13-18 | 41.9 | 42.3 | -0.4 | -2.96 | -9.6 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 11-15 | 42.3 | 41.6 | 0.7 | -1.7 | -6.5 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_ratio | both | 13-18 | 41.9 | 42.3 | -0.4 | -2.96 | -9.6 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 14-24 | 36.8 | 41.8 | -4.9 | -7.96 | -21.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 46-31 | 59.7 | 55.7 | 4.0 | +2.7 | 3.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 53-43-2 | 55.2 | 54.3 | 0.9 | +2.89 | 2.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 36.6 | -6.3 | -5.25 | -15.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 19-26 | 42.2 | 46.3 | -4.1 | -5.05 | -11.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 11-21 | 34.4 | 45.2 | -10.8 | -9.68 | -30.2 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 14-21 | 40.0 | 44.9 | -4.9 | -6.91 | -19.7 |  |  | no edge shown yet |
| money_delta+rlm | both | 11-19 | 36.7 | 44.8 | -8.2 | -7.68 | -25.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 9-17 | 34.6 | 44.5 | -9.9 | -7.42 | -28.5 |  |  | keep collecting (26/30) |
| money_delta+sharp_gap | both | 25-28 | 47.2 | 43.8 | 3.4 | +1.37 | 2.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 7-11 | 38.9 | 35.2 | 3.7 | +1.79 | 9.9 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | both | 9-26 | 25.7 | 37.7 | -12.0 | -6.96 | -19.9 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 4-14 | 22.2 | 35.2 | -13.0 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | both | 9-20 | 31.0 | 38.9 | -7.8 | -3.26 | -11.3 |  |  | keep collecting (29/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 35.2 | -35.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 28-34 | 45.2 | 44.7 | 0.4 | -1.84 | -3.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-12 | 42.9 | 42.9 | -0.0 | -2.4 | -11.4 |  |  | keep collecting (21/30) |
| money_delta+pin_value | both | 2-9 | 18.2 | 42.9 | -24.7 | -7.23 | -65.7 |  |  | keep collecting (11/30) |
| money_delta+pre_move | both | 1-2 | 33.3 | 37.8 | -4.5 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_moving+pin_value | both | 11-24 | 31.4 | 47.2 | -15.8 | -11.42 | -32.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pre_move | both | 1-2 | 33.3 | 37.8 | -4.5 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-9 | 10.0 | 39.0 | -29.0 | -8.13 | -81.3 |  |  | keep collecting (10/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 2-3 | 40.0 | 39.6 | 0.4 | -1.11 | -22.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 21-22 | 48.8 | 51.8 | -2.9 | -3.34 | -7.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 44.1 | 1.8 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 15-15 | 50.0 | 47.0 | 3.0 | +0.94 | 3.1 |  |  | no edge shown yet |
| pin_value+rlm | both | 4-8 | 33.3 | 39.1 | -5.8 | -1.74 | -14.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | both | 4-8 | 33.3 | 39.1 | -5.8 | -1.74 | -14.5 |  |  | keep collecting (12/30) |
| money_delta+rlm_ratio | both | 8-12 | 40.0 | 43.7 | -3.7 | -3.4 | -17.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_ratio | both | 1-5 | 16.7 | 39.1 | -22.4 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_delta+money_level | both | 5-3 | 62.5 | 39.9 | 22.6 | +4.22 | 52.8 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.1 | 10.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.1 | 10.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.1 | 10.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 10-18 | 35.7 | 36.3 | -0.6 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| rlm_quiet | spread | 10-17-1 | 37.0 | 49.7 | -12.6 | -7.38 | -26.4 |  |  | keep collecting (27/30) |
| rlm_quiet | total | 15-9 | 62.5 | 43.6 | 18.9 | +4.67 | 19.5 |  |  | keep collecting (24/30) |
| pin_move | moneyline | 25-32 | 43.9 | 49.2 | -5.4 | -9.08 | -15.9 |  |  | no edge shown yet |
| pin_move | spread | 22-35 | 38.6 | 50.0 | -11.4 | -14.54 | -25.5 |  |  | DROP: below break-even |
| pin_move | total | 43-17 | 71.7 | 50.2 | 21.4 | +21.92 | 36.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 47.2 | 52.8 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 7-13 | 35.0 | 38.2 | -3.2 | -0.21 | -1.0 |  |  | keep collecting (20/30) |
| money_delta | spread | 13-14 | 48.1 | 49.6 | -1.5 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| money_delta | total | 11-15 | 42.3 | 44.1 | -1.8 | -4.95 | -19.0 |  |  | keep collecting (26/30) |
| pin_rlm | moneyline | 4-15 | 21.1 | 36.8 | -15.7 | -8.13 | -42.8 |  |  | keep collecting (19/30) |
| pin_rlm | spread | 4-7 | 36.4 | 49.4 | -13.1 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pre_move | moneyline | 0-3 | 0.0 | 35.2 | -35.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| pre_move | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 34-34-1 | 50.0 | 52.2 | -2.2 | -5.92 | -8.6 |  |  | no edge shown yet |
| follow_move | spread | 26-33-1 | 44.1 | 50.1 | -6.0 | -8.78 | -14.6 |  |  | no edge shown yet |
| follow_move | total | 36-16 | 69.2 | 49.2 | 20.0 | +16.72 | 32.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 23-19 | 54.8 | 49.7 | 5.0 | +1.69 | 4.0 |  |  | no edge shown yet |
| follow_move | tt_home | 21-26 | 44.7 | 49.8 | -5.1 | -7.11 | -15.1 |  |  | no edge shown yet |
| rlm | moneyline | 10-20 | 33.3 | 37.2 | -3.8 | -1.23 | -4.1 |  |  | DROP: below break-even |
| rlm | spread | 10-17-1 | 37.0 | 49.7 | -12.7 | -7.38 | -26.4 |  |  | keep collecting (27/30) |
| rlm | total | 17-10 | 63.0 | 43.6 | 19.4 | +5.41 | 20.0 |  |  | keep collecting (27/30) |
| rlm_ratio | moneyline | 4-12 | 25.0 | 37.1 | -12.1 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 6-3 | 66.7 | 43.1 | 23.6 | +2.35 | 26.2 |  |  | keep collecting (9/30) |
| money_level | moneyline | 48-23-1 | 67.6 | 60.6 | 7.0 | +0.33 | 0.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 31-39-1 | 44.3 | 50.3 | -6.1 | -11.19 | -15.8 |  |  | no edge shown yet |
| money_level | total | 42-30 | 58.3 | 55.6 | 2.7 | +8.14 | 11.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 24-42-1 | 36.4 | 45.1 | -8.7 | -14.78 | -22.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 33-29-1 | 53.2 | 50.0 | 3.2 | +1.66 | 2.6 |  |  | no edge shown yet |
| sharp_gap | total | 40-27 | 59.7 | 50.9 | 8.8 | +9.6 | 14.3 |  |  | no edge shown yet |
| money_moving | moneyline | 30-36-1 | 45.5 | 51.8 | -6.3 | -7.67 | -11.5 |  |  | no edge shown yet |
| money_moving | spread | 26-40-1 | 39.4 | 49.9 | -10.5 | -15.96 | -23.8 |  |  | DROP: below break-even |
| money_moving | total | 37-32 | 53.6 | 50.5 | 3.1 | +1.5 | 2.2 |  |  | no edge shown yet |
| pin_value | moneyline | 5-17 | 22.7 | 35.2 | -12.5 | -3.73 | -17.0 |  |  | keep collecting (22/30) |
| pin_value | spread | 14-18 | 43.8 | 50.2 | -6.5 | -5.64 | -17.6 |  |  | no edge shown yet |
| pin_value | total | 15-14 | 51.7 | 51.2 | 0.5 | -0.79 | -2.7 |  |  | keep collecting (29/30) |
| pin_value | tt_away | 24-24 | 50.0 | 50.1 | -0.1 | -2.99 | -6.2 |  |  | no edge shown yet |
| pin_value | tt_home | 27-23 | 54.0 | 50.4 | 3.6 | -0.07 | -0.1 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 25-46-1 | 35.2 | 35.2 | 0.0 | +0.84 | 1.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 7-10-1 | 41.2 | 50.2 | -9.0 | -3.89 | -21.6 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 35.2 | -0.7 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 35.2 | 0.5 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 35.2 | 1.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 35.2 | -8.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 13-31 | 29.5 | 35.2 | -5.7 | -8.47 | -19.2 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 10-20 | 33.3 | 37.2 | -3.8 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-18 | 35.7 | 36.3 | -0.6 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-12 | 25.0 | 37.1 | -12.1 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 11-17-1 | 39.3 | 47.9 | -8.6 | -7.2 | -24.8 |  |  | keep collecting (28/30) |
| money_level+money_moving | moneyline | 23-16-1 | 59.0 | 60.2 | -1.3 | -2.0 | -5.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-18 | 35.7 | 36.3 | -0.6 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-12 | 25.0 | 37.1 | -12.1 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-13 | 23.5 | 38.7 | -15.2 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-10 | 28.6 | 35.2 | -6.6 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 4-11 | 26.7 | 37.2 | -10.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 4-12 | 25.0 | 37.1 | -12.1 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 35.2 | -5.2 | -4.14 | -13.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 23-25 | 47.9 | 50.6 | -2.7 | -4.79 | -10.0 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-13-1 | 53.6 | 56.3 | -2.8 | -1.72 | -5.9 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 17-29-1 | 37.0 | 48.1 | -11.1 | -9.59 | -20.4 |  |  | DROP: below break-even |
| pin_move+rlm | moneyline | 8-16 | 33.3 | 37.7 | -4.3 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 8-14 | 36.4 | 36.6 | -0.2 | +0.56 | 2.5 |  |  | keep collecting (22/30) |
| consensus_gap+money_delta | moneyline | 7-11 | 38.9 | 35.2 | 3.7 | +1.79 | 9.9 |  |  | keep collecting (18/30) |
| consensus_gap+money_moving | moneyline | 9-20 | 31.0 | 35.2 | -4.2 | -0.96 | -3.3 |  |  | keep collecting (29/30) |
| consensus_gap+pin_rlm | moneyline | 4-14 | 22.2 | 35.2 | -13.0 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | moneyline | 5-17 | 22.7 | 35.2 | -12.5 | -3.73 | -17.0 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 35.2 | -35.2 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 7-11 | 38.9 | 38.5 | 0.4 | +1.79 | 9.9 |  |  | keep collecting (18/30) |
| money_delta+pin_move | moneyline | 2-9 | 18.2 | 40.6 | -22.4 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | moneyline | 2-8 | 20.0 | 38.2 | -18.2 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 35.2 | -35.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 7-12 | 36.8 | 38.3 | -1.5 | +0.79 | 4.2 |  |  | keep collecting (19/30) |
| money_moving+pin_move | moneyline | 9-16 | 36.0 | 50.6 | -14.6 | -9.85 | -39.4 |  |  | keep collecting (25/30) |
| money_moving+pin_rlm | moneyline | 3-9 | 25.0 | 37.7 | -12.7 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| money_moving+pin_value | moneyline | 1-8 | 11.1 | 35.2 | -24.1 | -4.2 | -46.7 |  |  | keep collecting (9/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-14 | 17.6 | 37.0 | -19.3 | -9.58 | -56.4 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 35.2 | -19.8 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-18 | 28.0 | 44.7 | -16.7 | -12.2 | -48.8 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 0-7 | 0.0 | 35.2 | -35.2 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 35.2 | -35.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 4-15 | 21.1 | 36.8 | -15.7 | -8.13 | -42.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-12 | 0.0 | 35.2 | -35.2 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 35.2 | -35.2 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 22-11-1 | 66.7 | 63.0 | 3.7 | -3.04 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 14-18-1 | 43.8 | 53.7 | -9.9 | -7.33 | -22.2 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 62.1 | 1.5 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 35.2 | 24.8 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 35.2 | -22.7 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 35.2 | 14.8 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 35.2 | -20.9 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 35.2 | -20.9 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-10 | 28.6 | 37.3 | -8.8 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_move+rlm_ratio | moneyline | 3-10 | 23.1 | 37.5 | -14.4 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm | moneyline | 4-10 | 28.6 | 37.3 | -8.8 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | moneyline | 4-8 | 33.3 | 35.2 | -1.9 | -1.13 | -9.4 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 4-10 | 28.6 | 37.3 | -8.8 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| money_moving+rlm | moneyline | 3-10 | 23.1 | 39.8 | -16.7 | -4.45 | -34.2 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | moneyline | 3-8 | 27.3 | 37.9 | -10.6 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | moneyline | 3-8 | 27.3 | 37.9 | -10.6 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 35.2 | -35.2 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-8 | 20.0 | 41.1 | -21.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm | moneyline | 2-8 | 20.0 | 41.1 | -21.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | moneyline | 2-6 | 25.0 | 38.9 | -13.9 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 35.2 | 24.8 | +3.48 | 69.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-6 | 25.0 | 38.9 | -13.9 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 35.2 | -35.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-13 | 40.9 | 50.5 | -9.6 | -4.82 | -21.9 |  |  | keep collecting (22/30) |
| follow_move+money_moving | spread | 10-22-1 | 31.2 | 49.9 | -18.7 | -12.71 | -38.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 8-19 | 29.6 | 50.2 | -20.6 | -11.8 | -43.7 |  |  | keep collecting (27/30) |
| pin_value+sharp_gap | spread | 6-5 | 54.5 | 50.4 | 4.1 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| follow_move+pin_move | spread | 19-27 | 41.3 | 50.1 | -8.8 | -9.4 | -20.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 49.5 | -16.1 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 10-17-1 | 37.0 | 49.7 | -12.7 | -7.38 | -26.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-17-1 | 37.0 | 49.7 | -12.6 | -7.38 | -26.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-18 | 45.5 | 50.1 | -4.6 | -4.01 | -12.2 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 11-22 | 33.3 | 49.9 | -16.5 | -11.69 | -35.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 49.4 | -13.1 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-1 | 27.8 | 49.7 | -21.9 | -8.28 | -43.6 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 49.6 | -21.8 | -8.28 | -43.6 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 20-24 | 45.5 | 49.9 | -4.5 | -5.61 | -12.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 49.4 | -13.1 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 8-15 | 34.8 | 49.8 | -15.0 | -7.42 | -32.3 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | spread | 8-15 | 34.8 | 49.7 | -14.9 | -7.42 | -32.3 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 49.5 | -16.1 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 16-18 | 47.1 | 50.0 | -2.9 | -3.07 | -9.0 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 49.5 | -16.1 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 49.5 | -16.1 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 49.5 | -16.1 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 49.4 | -13.1 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 10-16-1 | 38.5 | 49.7 | -11.2 | -6.38 | -23.6 |  |  | keep collecting (26/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10 | 41.2 | 49.8 | -8.6 | -3.28 | -19.3 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9 | 43.8 | 49.7 | -6.0 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 49.4 | -19.4 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 12-16-1 | 42.9 | 50.4 | -7.5 | -5.12 | -17.6 |  |  | keep collecting (28/30) |
| pin_move+pin_value | spread | 4-10 | 28.6 | 50.2 | -21.6 | -6.46 | -46.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | spread | 11-14 | 44.0 | 50.3 | -6.3 | -4.37 | -17.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | spread | 2-7 | 22.2 | 50.2 | -28.0 | -5.3 | -58.9 |  |  | keep collecting (9/30) |
| money_level+pin_move | spread | 8-15 | 34.8 | 50.4 | -15.6 | -7.71 | -33.5 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 50.4 | -14.7 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 49.8 | -49.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 50.3 | 6.8 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.4 | -25.4 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 11-13 | 45.8 | 49.6 | -3.8 | -2.78 | -11.6 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | spread | 9-8 | 52.9 | 49.8 | 3.1 | +0.3 | 1.8 |  |  | keep collecting (17/30) |
| follow_move+money_delta | spread | 2-11 | 15.4 | 49.7 | -34.3 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 4-10 | 28.6 | 49.7 | -21.1 | -6.19 | -44.2 |  |  | keep collecting (14/30) |
| money_delta+rlm | spread | 2-9 | 18.2 | 49.7 | -31.5 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 49.6 | -31.4 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 49.5 | -6.6 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 49.5 | -20.9 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 4-4 | 50.0 | 50.7 | -0.7 | -0.46 | -5.7 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.2 | -16.9 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 21-7 | 75.0 | 50.5 | 24.5 | +11.85 | 42.3 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | total | 26-15 | 63.4 | 51.2 | 12.2 | +8.64 | 21.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 25-10 | 71.4 | 50.6 | 20.8 | +12.58 | 35.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 20-6 | 76.9 | 54.8 | 22.1 | +12.18 | 46.8 |  |  | keep collecting (26/30) |
| follow_move+pin_move | total | 33-13 | 71.7 | 49.7 | 22.0 | +17.03 | 37.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 21-9 | 70.0 | 49.1 | 20.9 | +10.05 | 33.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 24-8 | 75.0 | 55.2 | 19.8 | +13.7 | 42.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-14 | 65.0 | 55.6 | 9.4 | +9.72 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_delta | total | 7-2 | 77.8 | 43.1 | 34.7 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| follow_move+rlm | total | 17-10 | 63.0 | 43.6 | 19.4 | +5.41 | 20.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 15-9 | 62.5 | 43.6 | 18.9 | +4.67 | 19.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 8-2 | 80.0 | 43.1 | 36.9 | +5.18 | 51.8 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 7-2 | 77.8 | 43.1 | 34.7 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 43.1 | 28.4 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 9-8 | 52.9 | 43.9 | 9.1 | +0.28 | 1.6 |  |  | keep collecting (17/30) |
| money_level+money_moving | total | 22-13 | 62.9 | 56.2 | 6.7 | +6.91 | 19.7 |  |  | no edge shown yet |
| pin_move+rlm | total | 15-7 | 68.2 | 43.7 | 24.5 | +6.63 | 30.1 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | total | 13-6 | 68.4 | 43.8 | 24.6 | +5.89 | 31.0 |  |  | keep collecting (19/30) |
| rlm+rlm_quiet | total | 15-9 | 62.5 | 43.6 | 18.9 | +4.67 | 19.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 10-5 | 66.7 | 43.1 | 23.6 | +4.02 | 26.8 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | total | 8-4 | 66.7 | 43.1 | 23.6 | +3.28 | 27.4 |  |  | keep collecting (12/30) |
| money_level+pin_value | total | 9-7 | 56.2 | 56.1 | 0.2 | +0.91 | 5.7 |  |  | keep collecting (16/30) |
| money_moving+pin_value | total | 8-9 | 47.1 | 52.0 | -5.0 | -1.92 | -11.3 |  |  | keep collecting (17/30) |
| pin_move+pin_value | total | 13-4 | 76.5 | 51.2 | 25.2 | +7.5 | 44.1 |  |  | keep collecting (17/30) |
| pin_value+sharp_gap | total | 5-6 | 45.5 | 50.6 | -5.2 | -1.53 | -13.9 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 17-7 | 70.8 | 49.4 | 21.4 | +8.33 | 34.7 |  |  | keep collecting (24/30) |
| money_delta+money_moving | total | 10-10 | 50.0 | 44.4 | 5.6 | -0.86 | -4.3 |  |  | keep collecting (20/30) |
| money_moving+rlm | total | 10-2 | 83.3 | 43.1 | 40.3 | +6.95 | 57.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | total | 8-1 | 88.9 | 43.1 | 45.8 | +6.21 | 69.0 |  |  | keep collecting (9/30) |
| follow_move+pin_value | total | 9-4 | 69.2 | 51.6 | 17.6 | +3.99 | 30.7 |  |  | keep collecting (13/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 43.1 | 31.9 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 43.1 | 31.9 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 45.0 | -16.5 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-3 | 66.7 | 43.1 | 23.6 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 6-1 | 85.7 | 43.1 | 42.7 | +4.35 | 62.2 |  |  | keep collecting (7/30) |
| money_moving+rlm_ratio | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 4-1 | 80.0 | 43.1 | 36.9 | +2.62 | 52.3 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 6-2 | 75.0 | 43.1 | 31.9 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 6-3 | 66.7 | 43.1 | 23.6 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 4-2 | 66.7 | 43.1 | 23.6 | +1.61 | 26.9 |  |  | keep collecting (6/30) |
| rlm_ratio+sharp_gap | total | 6-3 | 66.7 | 43.1 | 23.6 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 4-0 | 100.0 | 43.1 | 56.9 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 43.1 | 36.9 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 43.1 | 56.9 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 47.2 | 52.8 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 47.2 | -47.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 52.8 | 47.2 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 52.8 | -52.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-16 | 36.0 | 47.2 | -11.2 | -7.85 | -31.4 | 0.3 | 36.0 | keep collecting (25/30) |
| pin_move | both | 59-57 | 50.9 | 53.4 | -2.5 | -4.26 | -3.7 | 0.67 | 48.3 | no edge shown yet |
| pin_rlm | both | 7-12 | 36.8 | 30.6 | 6.3 | +1.95 | 10.3 | 0.1 | 57.9 | keep collecting (19/30) |
| pre_move | both | 29-55-1 | 34.5 | 35.2 | -0.7 | -13.29 | -15.6 | -0.19 | 42.4 | DROP: below break-even |
| follow_move | both | 38-39-1 | 49.4 | 50.9 | -1.5 | -4.42 | -5.7 | -0.14 | 26.9 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.2 | -10.2 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 195-121-2 | 61.7 | 57.9 | 3.8 | +20.49 | 6.4 | -0.26 | 33.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 162-136-1 | 54.4 | 48.2 | 6.2 | +17.2 | 5.8 | 0.0 | 38.5 | no edge shown yet |
| money_moving | both | 37-30 | 55.2 | 50.4 | 4.8 | +3.57 | 5.3 | -0.47 | 31.3 | no edge shown yet |
| pin_value | both | 91-95 | 48.9 | 48.2 | 0.8 | -8.2 | -4.4 | 0.23 | 37.1 | no edge shown yet |
| book_lag | both | 14-10 | 58.3 | 48.7 | 9.6 | +6.14 | 25.6 | -0.96 | 45.8 | keep collecting (24/30) |
| consensus_gap | both | 49-86-2 | 36.3 | 35.2 | 1.1 | -16.58 | -12.1 | 0.31 | 48.9 | DROP: below break-even |
| follow_move+rlm | both | 9-16 | 36.0 | 46.2 | -10.2 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-16 | 36.0 | 47.2 | -11.2 | -7.85 | -31.4 | 0.3 | 36.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-15 | 57.1 | 52.6 | 4.5 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.5 | -11.7 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.4 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 25-19 | 56.8 | 53.2 | 3.6 | +3.08 | 7.0 | -0.1 | 31.8 | no edge shown yet |
| money_level+sharp_gap | both | 111-63 | 63.8 | 55.1 | 8.7 | +28.52 | 16.4 | -0.19 | 33.3 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-29 | 50.0 | 46.7 | 3.3 | -0.04 | -0.1 | 0.36 | 41.4 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 39.0 | -4.6 | -3.96 | -12.4 | 1.13 | 53.1 | DROP: below break-even |
| money_level+pre_move | both | 5-6 | 45.5 | 39.8 | 5.7 | -0.47 | -4.3 | -1.1 | 18.2 | keep collecting (11/30) |
| pre_move+sharp_gap | both | 29-55-1 | 34.5 | 35.2 | -0.7 | -13.29 | -15.6 | -0.19 | 42.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 54.1 | 12.6 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.9 | -10.9 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.6 | 19.1 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 34-51-1 | 40.0 | 34.9 | 5.1 | -4.89 | -5.7 | 0.26 | 51.2 | DROP: below break-even |
| follow_move+money_level | both | 23-17-1 | 57.5 | 54.3 | 3.2 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 16-38-1 | 29.6 | 29.8 | -0.2 | -8.42 | -15.3 | -0.14 | 45.5 | DROP: below break-even |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.4 | 8.1 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-14 | 61.1 | 56.2 | 4.9 | +3.86 | 10.7 | -0.9 | 30.6 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.5 | 3.8 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-12 | 63.6 | 48.8 | 14.9 | +8.58 | 26.0 | -0.44 | 39.4 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-14 | 48.1 | 49.0 | -0.9 | +2.2 | 8.2 | 0.74 | 51.9 | keep collecting (27/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.8 | 6.1 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 32-21 | 60.4 | 51.7 | 8.7 | +11.99 | 22.6 | 0.28 | 49.1 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.9 | 27.8 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-26 | 61.2 | 60.0 | 1.2 | +2.15 | 3.2 | 0.39 | 44.8 | no edge shown yet |
| money_moving+pin_move | both | 5-6 | 45.5 | 55.3 | -9.9 | -2.19 | -19.9 | -0.51 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 29.8 | 3.5 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 7-12 | 36.8 | 30.6 | 6.3 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-12 | 36.8 | 30.6 | 6.3 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-4 | 63.6 | 56.3 | 7.3 | +1.97 | 17.9 | -0.17 | 36.4 | keep collecting (11/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.9 | 29.1 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-3 | 76.9 | 46.0 | 30.9 | +7.45 | 57.3 | -1.13 | 30.8 | keep collecting (13/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 56.1 | -6.1 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.4 | -13.2 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 35.3 | 14.7 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.3 | 8.2 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.8 | -9.8 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.8 | 70.2 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 34.2 | 65.8 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.8 | 70.2 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.8 | -11.5 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.9 | 22.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 5-4 | 55.6 | 31.4 | 24.1 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 5-4 | 55.6 | 31.4 | 24.1 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.4 | 26.9 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.9 | 49.1 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.9 | 56.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.9 | 56.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.9 | 56.1 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 48.0 | -10.5 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| pin_move | moneyline | 26-21 | 55.3 | 56.4 | -1.1 | +1.64 | 3.5 | 1.34 | 61.7 | no edge shown yet |
| pin_move | spread | 17-18 | 48.6 | 52.6 | -4.1 | -2.47 | -7.1 | 0.04 | 31.4 | no edge shown yet |
| pin_move | total | 16-18 | 47.1 | 50.0 | -2.9 | -3.43 | -10.1 | 0.38 | 47.1 | no edge shown yet |
| pin_rlm | moneyline | 6-12 | 33.3 | 29.8 | 3.5 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| pin_rlm | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 17-38-1 | 30.9 | 29.8 | 1.1 | -7.22 | -12.9 | -0.37 | 44.6 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 10-14 | 41.7 | 44.8 | -3.2 | -4.85 | -20.2 | 0.29 | 41.7 | keep collecting (24/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-37-1 | 50.0 | 50.8 | -0.8 | -2.98 | -4.0 | -0.07 | 26.7 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 75-30-1 | 71.4 | 66.7 | 4.7 | +1.95 | 1.8 | -0.39 | 42.5 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 61-43-1 | 58.7 | 52.7 | 5.9 | +12.34 | 11.8 | -0.11 | 25.7 | no edge shown yet |
| money_level | total | 59-48 | 55.1 | 54.2 | 1.0 | +6.19 | 5.8 | -0.29 | 32.7 | no edge shown yet |
| sharp_gap | moneyline | 44-54-1 | 44.9 | 42.2 | 2.7 | -7.66 | -7.7 | -0.12 | 44.4 | no edge shown yet |
| sharp_gap | spread | 57-41 | 58.2 | 51.6 | 6.5 | +10.21 | 10.4 | -0.04 | 31.6 | no edge shown yet |
| sharp_gap | total | 61-41 | 59.8 | 50.6 | 9.2 | +14.65 | 14.4 | 0.16 | 39.2 | no edge shown yet |
| money_moving | moneyline | 8-7 | 53.3 | 48.7 | 4.7 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 17-12 | 58.6 | 51.1 | 7.6 | +3.61 | 12.4 | -0.09 | 31.0 | keep collecting (29/30) |
| money_moving | total | 12-11 | 52.2 | 50.7 | 1.4 | +0.12 | 0.5 | -0.74 | 21.7 | keep collecting (23/30) |
| pin_value | moneyline | 4-17 | 19.0 | 31.7 | -12.7 | -6.02 | -28.6 | 1.51 | 61.9 | keep collecting (21/30) |
| pin_value | spread | 25-13 | 65.8 | 52.6 | 13.2 | +8.9 | 23.4 | 0.12 | 31.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 18-26 | 40.9 | 48.7 | -7.8 | -9.97 | -22.7 | 0.09 | 36.4 | DROP: below break-even |
| pin_value | tt_away | 22-16 | 57.9 | 50.0 | 7.9 | +2.88 | 7.6 | -0.05 | 28.9 | no edge shown yet |
| pin_value | tt_home | 22-23 | 48.9 | 50.0 | -1.1 | -4.0 | -8.9 | 0.11 | 37.8 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 44.2 | 12.9 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-4 | 60.0 | 54.9 | 5.1 | +1.25 | 12.5 | 0.0 | 40.0 | keep collecting (10/30) |
| consensus_gap | moneyline | 33-73-1 | 31.1 | 31.0 | 0.2 | -17.19 | -16.1 | 0.32 | 49.5 | DROP: below break-even |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.6 | 4.5 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 27-12 | 69.2 | 60.9 | 8.4 | +3.12 | 8.0 | -0.63 | 38.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 16-38-1 | 29.6 | 29.8 | -0.2 | -8.42 | -15.3 | -0.14 | 45.5 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 23-46-1 | 33.3 | 31.0 | 2.3 | -9.22 | -13.2 | 0.15 | 47.1 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 17-38-1 | 30.9 | 29.8 | 1.1 | -7.22 | -12.9 | -0.37 | 44.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 32.2 | 9.0 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.4 | 21.3 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-10 | 54.5 | 50.0 | 4.5 | +4.82 | 21.9 | 0.25 | 50.0 | keep collecting (22/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.2 | 29.8 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.2 | 29.8 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.9 | 18.4 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 29.8 | -14.0 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 29.8 | 3.5 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 29.8 | 10.2 | -0.12 | -2.4 | -2.62 | 20.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-12 | 33.3 | 29.8 | 3.5 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-12 | 33.3 | 29.8 | 3.5 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 35.6 | 21.6 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 29.8 | -20.7 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 29.8 | -21.5 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 29.8 | 13.0 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 29.8 | 10.2 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.8 | -9.8 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 68.7 | -2.0 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.8 | 32.7 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.8 | 70.2 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.8 | 70.2 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.8 | 70.2 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.8 | 70.2 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.8 | 70.2 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 29.8 | 20.2 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 29.8 | 20.2 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.7 | 9.9 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.7 | 9.9 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.8 | 70.2 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 36.5 | 13.5 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 70.2 | -20.2 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 29.8 | -29.8 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 48.0 | -10.5 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-15 | 57.1 | 52.6 | 4.5 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.2 | -10.8 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.4 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.4 | 9.2 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-27 | 62.0 | 53.0 | 8.9 | +12.82 | 18.1 | -0.06 | 29.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-4 | 66.7 | 54.1 | 12.6 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-8 | 68.0 | 52.7 | 15.3 | +6.94 | 27.8 | 0.06 | 32.0 | keep collecting (25/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 56.1 | -6.1 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.7 | 19.6 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.5 | 17.2 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 53.9 | 4.0 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 53.8 | 15.5 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 52.0 | 6.3 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-7 | 53.3 | 53.7 | -0.4 | +0.35 | 2.3 | -0.27 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.1 | 21.9 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-4 | 69.2 | 53.3 | 15.9 | +4.15 | 31.9 | -0.15 | 38.5 | keep collecting (13/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.0 | 14.6 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 48.0 | 18.7 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 54.1 | -4.1 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.6 | 4.5 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-3 | 62.5 | 56.1 | 6.4 | +1.34 | 16.8 | 0.0 | 37.5 | keep collecting (8/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.1 | 18.9 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-3 | 62.5 | 56.1 | 6.4 | +1.39 | 17.4 | -0.31 | 25.0 | keep collecting (8/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.1 | -6.1 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.8 | -11.5 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 54.9 | -4.9 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 9-7 | 56.2 | 54.6 | 1.6 | +1.2 | 7.5 | -0.16 | 37.5 | keep collecting (16/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.9 | 22.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.1 | 43.9 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.1 | 43.9 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 56.1 | -6.1 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 48.0 | 18.7 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.9 | -43.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.1 | 43.9 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.9 | 56.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.9 | 56.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.9 | 56.1 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 7-10 | 41.2 | 53.7 | -12.5 | -3.72 | -21.9 | -0.41 | 29.4 | keep collecting (17/30) |
| money_level+sharp_gap | total | 40-24 | 62.5 | 53.9 | 8.6 | +12.57 | 19.6 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.2 | 3.2 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.1 | -14.8 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 10-14 | 41.7 | 44.8 | -3.2 | -4.85 | -20.2 | 0.29 | 41.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-6 | 45.5 | 50.5 | -5.1 | -1.56 | -14.2 | 0.36 | 36.4 | keep collecting (11/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-6 | 57.1 | 54.8 | 2.3 | +1.35 | 9.6 | -0.93 | 21.4 | keep collecting (14/30) |
| money_moving+sharp_gap | total | 8-5 | 61.5 | 51.3 | 10.2 | +2.34 | 18.0 | -0.46 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.1 | -14.8 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-5 | 68.8 | 54.2 | 14.5 | +5.06 | 31.6 | -0.06 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 11-4 | 73.3 | 51.1 | 22.2 | +5.97 | 39.8 | 0.8 | 60.0 | keep collecting (15/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.3 | 5.7 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.3 | 5.7 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-72-1 | 36.3 | 40.3 | -4.0 | -23.52 | -20.6 |  |  | DROP: below break-even |
| pin_move | both | 130-120 | 52.0 | 50.1 | 1.9 | -6.23 | -2.5 |  |  | no edge shown yet |
| money_delta | both | 42-68 | 38.2 | 42.2 | -4.1 | -21.17 | -19.2 |  |  | DROP: below break-even |
| pin_rlm | both | 19-34 | 35.8 | 37.8 | -1.9 | -13.03 | -24.6 |  |  | DROP: below break-even |
| pre_move | both | 5-11 | 31.2 | 40.4 | -9.1 | -4.5 | -28.1 |  |  | keep collecting (16/30) |
| follow_move | both | 201-193-2 | 51.0 | 50.4 | 0.6 | -17.78 | -4.5 |  |  | no edge shown yet |
| rlm | both | 46-79-1 | 36.8 | 40.5 | -3.7 | -24.97 | -19.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 19-36 | 34.5 | 38.7 | -4.2 | -14.13 | -25.7 |  |  | DROP: below break-even |
| money_level | both | 204-135-2 | 60.2 | 57.7 | 2.5 | +14.44 | 4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 156-164-2 | 48.8 | 48.7 | 0.0 | -19.2 | -6.0 |  |  | no edge shown yet |
| money_moving | both | 132-166-2 | 44.3 | 49.3 | -5.0 | -46.75 | -15.6 |  |  | DROP: below break-even |
| pin_value | both | 146-141 | 50.9 | 48.5 | 2.4 | -5.74 | -2.0 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.4 | 13.0 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 50-89-2 | 36.0 | 34.8 | 1.1 | -15.71 | -11.1 |  |  | DROP: below break-even |
| follow_move+rlm | both | 46-79-1 | 36.8 | 40.5 | -3.7 | -24.97 | -19.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-72-1 | 36.3 | 40.3 | -4.0 | -23.52 | -20.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 19-36 | 34.5 | 38.7 | -4.2 | -14.13 | -25.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 72-73-1 | 49.7 | 49.0 | 0.7 | -8.51 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 37-28 | 56.9 | 53.5 | 3.4 | +4.53 | 7.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-70-1 | 36.9 | 40.1 | -3.2 | -21.52 | -19.2 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 19-36 | 34.5 | 38.7 | -4.2 | -14.13 | -25.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 28-47 | 37.3 | 41.3 | -4.0 | -16.69 | -22.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 14-29 | 32.6 | 37.7 | -5.1 | -12.68 | -29.5 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 23-38 | 37.7 | 40.8 | -3.1 | -13.24 | -21.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-36 | 34.5 | 38.7 | -4.2 | -14.13 | -25.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 95-69-2 | 57.9 | 56.1 | 1.8 | +8.57 | 5.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 46.1 | 10.2 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 5-11 | 31.2 | 40.4 | -9.1 | -4.5 | -28.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 82-45-1 | 64.6 | 59.4 | 5.1 | +10.98 | 8.6 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-2 | 50.0 | 63.2 | -13.2 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.8 | -13.2 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 23-49-1 | 31.9 | 33.2 | -1.2 | -14.42 | -19.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 27-22 | 55.1 | 47.8 | 7.3 | +4.21 | 8.6 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-14 | 30.0 | 38.8 | -8.8 | -6.0 | -30.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | both | 6-14 | 30.0 | 38.8 | -8.8 | -6.0 | -30.0 |  |  | keep collecting (20/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.7 | -1.3 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 28-35 | 44.4 | 46.1 | -1.7 | -10.84 | -17.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 32.7 | 2.0 | -6.14 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 14-33 | 29.8 | 30.4 | -0.6 | -8.43 | -17.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 30.4 | -2.5 | -9.33 | -21.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 12-27 | 30.8 | 34.6 | -3.9 | -7.69 | -19.7 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.0 | 48.0 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.9 | 56.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.0 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 16-41 | 28.1 | 32.7 | -4.6 | -13.69 | -24.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 22-34 | 39.3 | 46.5 | -7.2 | -12.17 | -21.7 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 2-5 | 28.6 | 40.0 | -11.4 | -3.2 | -45.8 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | both | 90-107-1 | 45.7 | 48.3 | -2.6 | -21.14 | -10.7 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 58-76-2 | 43.3 | 49.7 | -6.5 | -25.67 | -18.9 |  |  | DROP: below break-even |
| money_moving+rlm | both | 24-47-1 | 33.8 | 41.2 | -7.4 | -20.95 | -29.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 19-39-1 | 32.8 | 40.6 | -7.8 | -18.5 | -31.4 |  |  | DROP: below break-even |
| money_level+money_moving | both | 79-63-1 | 55.6 | 57.4 | -1.7 | -1.64 | -1.1 |  |  | no edge shown yet |
| money_level+pin_move | both | 72-41 | 63.7 | 58.4 | 5.3 | +10.44 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 61-68 | 47.3 | 49.2 | -1.9 | -16.06 | -12.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-36 | 46.3 | 46.2 | 0.1 | -4.79 | -7.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-67 | 50.7 | 48.5 | 2.3 | -5.94 | -4.4 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 32.7 | -0.1 | -7.77 | -16.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 11-16 | 40.7 | 29.8 | 10.9 | +2.39 | 8.9 |  |  | keep collecting (27/30) |
| consensus_gap+pin_rlm | both | 6-20 | 23.1 | 29.8 | -6.7 | -10.89 | -41.9 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 29.8 | -0.7 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 17-34 | 33.3 | 41.8 | -8.5 | -15.72 | -30.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 18-28 | 39.1 | 38.4 | 0.7 | -8.03 | -17.5 |  |  | DROP: below break-even |
| money_delta+money_level | both | 8-8 | 50.0 | 40.0 | 10.0 | +2.46 | 15.4 |  |  | keep collecting (16/30) |
| money_delta+money_moving | both | 39-57 | 40.6 | 42.3 | -1.6 | -12.86 | -13.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 13-20 | 39.4 | 38.7 | 0.7 | -6.35 | -19.2 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-30 | 34.8 | 41.3 | -6.5 | -12.72 | -27.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 13-21 | 38.2 | 39.3 | -1.0 | -6.45 | -19.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 35-50 | 41.2 | 41.7 | -0.6 | -9.6 | -11.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 18-27 | 40.0 | 38.9 | 1.1 | -7.35 | -16.3 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 18-29 | 38.3 | 39.1 | -0.8 | -8.45 | -18.0 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 18-28 | 39.1 | 38.4 | 0.7 | -8.03 | -17.5 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 18-28 | 39.1 | 38.4 | 0.7 | -8.03 | -17.5 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 19-34 | 35.8 | 37.8 | -1.9 | -13.03 | -24.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 108-94 | 53.5 | 50.6 | 2.9 | -0.93 | -0.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-53 | 39.1 | 41.0 | -1.9 | -13.42 | -15.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 20-32 | 38.5 | 42.7 | -4.2 | -12.01 | -23.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-14 | 17.6 | 42.1 | -24.4 | -11.4 | -67.0 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | both | 11-23 | 32.4 | 40.5 | -8.2 | -11.27 | -33.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 18-31 | 36.7 | 38.4 | -1.7 | -12.48 | -25.5 |  |  | DROP: below break-even |
| pin_move+rlm | both | 38-58 | 39.6 | 41.4 | -1.8 | -14.77 | -15.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 17-26 | 39.5 | 39.0 | 0.6 | -8.48 | -19.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-12 | 14.3 | 35.8 | -21.5 | -10.26 | -73.3 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | both | 14-22 | 38.9 | 36.9 | 2.0 | -5.68 | -15.8 |  |  | DROP: below break-even |
| pin_value+rlm_ratio | both | 2-8 | 20.0 | 36.8 | -16.8 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+pre_move | both | 2-4 | 33.3 | 39.3 | -5.9 | -2.2 | -36.7 |  |  | keep collecting (6/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 43.9 | 6.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-33 | 26.7 | 30.7 | -4.1 | -11.33 | -25.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 11-26-1 | 29.7 | 47.8 | -18.1 | -15.51 | -40.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 18-13 | 58.1 | 45.1 | 13.0 | +3.32 | 10.7 |  |  | no edge shown yet |
| pin_move | moneyline | 40-43 | 48.2 | 49.3 | -1.1 | -11.16 | -13.5 |  |  | no edge shown yet |
| pin_move | spread | 30-45 | 40.0 | 50.7 | -10.7 | -17.3 | -23.1 |  |  | DROP: below break-even |
| pin_move | total | 57-30 | 65.5 | 50.5 | 15.1 | +21.62 | 24.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 49.6 | -16.2 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 11-18 | 37.9 | 32.6 | 5.3 | +0.39 | 1.3 |  |  | keep collecting (29/30) |
| money_delta | spread | 16-28 | 36.4 | 45.8 | -9.4 | -13.29 | -30.2 |  |  | DROP: below break-even |
| money_delta | total | 15-22 | 40.5 | 45.6 | -5.0 | -8.27 | -22.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 6-22 | 21.4 | 31.3 | -9.8 | -12.89 | -46.0 |  |  | keep collecting (28/30) |
| pin_rlm | spread | 4-9 | 30.8 | 45.7 | -15.0 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.6 | -21.3 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 43.9 | -3.9 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 2-2 | 50.0 | 44.3 | 5.7 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 51-52-1 | 49.5 | 51.0 | -1.5 | -13.05 | -12.5 |  |  | no edge shown yet |
| follow_move | spread | 42-54-1 | 43.8 | 51.2 | -7.4 | -15.1 | -15.6 |  |  | DROP: below break-even |
| follow_move | total | 46-25 | 64.8 | 49.6 | 15.2 | +16.87 | 23.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 32-26 | 55.2 | 49.8 | 5.4 | +2.65 | 4.6 |  |  | no edge shown yet |
| follow_move | tt_home | 30-36 | 45.5 | 49.8 | -4.4 | -9.15 | -13.9 |  |  | no edge shown yet |
| rlm | moneyline | 14-36 | 28.0 | 31.4 | -3.4 | -11.43 | -22.9 |  |  | DROP: below break-even |
| rlm | spread | 11-28-1 | 28.2 | 48.0 | -19.7 | -17.51 | -43.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 21-15 | 58.3 | 45.0 | 13.4 | +3.97 | 11.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-19 | 26.9 | 31.4 | -4.5 | -7.99 | -30.7 |  |  | keep collecting (26/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.2 | -27.4 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 9-4 | 69.2 | 44.3 | 24.9 | +4.04 | 31.1 |  |  | keep collecting (13/30) |
| money_level | moneyline | 83-30-1 | 73.5 | 65.5 | 7.9 | +9.7 | 8.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 56-56-1 | 50.0 | 52.9 | -2.9 | -5.56 | -4.9 |  |  | no edge shown yet |
| money_level | total | 65-49 | 57.0 | 54.7 | 2.4 | +10.3 | 9.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 45-61-1 | 42.5 | 45.8 | -3.4 | -17.58 | -16.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 50-54-1 | 48.1 | 49.4 | -1.3 | -8.25 | -7.9 |  |  | no edge shown yet |
| sharp_gap | total | 61-49 | 55.5 | 50.8 | 4.6 | +6.63 | 6.0 |  |  | no edge shown yet |
| money_moving | moneyline | 44-55-1 | 44.4 | 49.0 | -4.5 | -15.88 | -15.9 |  |  | DROP: below break-even |
| money_moving | spread | 36-61-1 | 37.1 | 48.3 | -11.2 | -28.05 | -28.6 |  |  | DROP: below break-even |
| money_moving | total | 52-50 | 51.0 | 50.4 | 0.5 | -2.82 | -2.8 |  |  | no edge shown yet |
| pin_value | moneyline | 7-24 | 22.6 | 31.1 | -8.5 | -9.32 | -30.1 |  |  | DROP: below break-even |
| pin_value | spread | 30-21 | 58.8 | 52.0 | 6.8 | +5.31 | 10.4 |  |  | no edge shown yet |
| pin_value | total | 27-25 | 51.9 | 50.7 | 1.3 | -1.31 | -2.5 |  |  | no edge shown yet |
| pin_value | tt_away | 38-36 | 51.4 | 50.1 | 1.3 | -2.84 | -3.8 |  |  | no edge shown yet |
| pin_value | tt_home | 44-35 | 55.7 | 50.0 | 5.6 | +2.43 | 3.1 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.2 | -20.2 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.7 | 26.3 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 38-76-1 | 33.3 | 31.2 | 2.1 | -12.95 | -11.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 12-13-1 | 48.0 | 51.2 | -3.2 | -2.76 | -10.6 |  |  | keep collecting (25/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 39.3 | 31.3 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.6 | -21.3 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.2 | -20.2 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.8 | -13.2 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 21-45 | 31.8 | 31.7 | 0.2 | -12.15 | -18.4 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 32-17-1 | 65.3 | 61.9 | 3.4 | +3.45 | 6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 31.5 | 1.2 | -6.89 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 29.8 | 0.6 | -7.43 | -16.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 29.8 | -1.3 | -8.33 | -19.8 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 14-36 | 28.0 | 31.4 | -3.4 | -11.43 | -22.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-33 | 26.7 | 30.7 | -4.1 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-33 | 26.7 | 30.7 | -4.1 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-24 | 20.0 | 29.8 | -9.8 | -9.77 | -32.6 |  |  | DROP: below break-even |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-17 | 5.6 | 32.1 | -26.5 | -16.56 | -92.0 |  |  | keep collecting (18/30) |
| follow_move+money_level | moneyline | 35-13-1 | 72.9 | 67.7 | 5.3 | +0.04 | 0.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 20-25-1 | 44.4 | 46.9 | -2.4 | -8.09 | -17.6 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-30-1 | 42.3 | 50.0 | -7.7 | -12.66 | -23.9 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-21 | 22.2 | 32.8 | -10.6 | -11.31 | -41.9 |  |  | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 4-18 | 18.2 | 31.7 | -13.5 | -11.21 | -51.0 |  |  | keep collecting (22/30) |
| consensus_gap+money_moving | moneyline | 15-35 | 30.0 | 30.6 | -0.6 | -8.47 | -16.9 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 30.8 | 2.5 | -5.67 | -13.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 16-22 | 42.1 | 47.9 | -5.8 | -11.05 | -29.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-12 | 20.0 | 32.5 | -12.5 | -6.79 | -45.3 |  |  | keep collecting (15/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 32.1 | -9.8 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 11-16 | 40.7 | 29.8 | 10.9 | +2.39 | 8.9 |  |  | keep collecting (27/30) |
| consensus_gap+pin_rlm | moneyline | 6-20 | 23.1 | 29.8 | -6.7 | -10.89 | -41.9 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 29.8 | -0.7 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-13 | 27.8 | 34.3 | -6.5 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | moneyline | 6-17 | 26.1 | 31.6 | -5.5 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| follow_move+rlm_ratio | moneyline | 7-19 | 26.9 | 31.4 | -4.5 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 4-3 | 57.1 | 29.8 | 27.3 | +3.94 | 56.3 |  |  | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 11-16 | 40.7 | 32.8 | 7.9 | +2.39 | 8.9 |  |  | keep collecting (27/30) |
| money_delta+pin_rlm | moneyline | 4-13 | 23.5 | 32.2 | -8.7 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm | moneyline | 5-13 | 27.8 | 34.3 | -6.5 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_ratio | moneyline | 5-11 | 31.2 | 32.3 | -1.1 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | moneyline | 11-17 | 39.3 | 32.7 | 6.6 | +1.39 | 5.0 |  |  | keep collecting (28/30) |
| money_level+money_moving | moneyline | 33-18-1 | 64.7 | 63.8 | 0.9 | +1.69 | 3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 5-16 | 23.8 | 31.7 | -7.9 | -8.21 | -39.1 |  |  | keep collecting (21/30) |
| money_moving+rlm_ratio | moneyline | 6-15 | 28.6 | 31.7 | -3.2 | -5.31 | -25.3 |  |  | keep collecting (21/30) |
| money_moving+sharp_gap | moneyline | 27-41-1 | 39.7 | 45.8 | -6.1 | -12.56 | -18.2 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 6-17 | 26.1 | 31.6 | -5.5 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | moneyline | 6-17 | 26.1 | 31.6 | -5.5 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+sharp_gap | moneyline | 6-22 | 21.4 | 31.3 | -9.8 | -12.89 | -46.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-19 | 26.9 | 31.4 | -4.5 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-20 | 25.9 | 32.8 | -6.9 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio+sharp_gap | moneyline | 7-19 | 26.9 | 31.4 | -4.5 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-34 | 52.1 | 50.9 | 1.3 | -5.83 | -8.2 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 33.2 | -16.5 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-12 | 25.0 | 34.9 | -9.9 | -6.66 | -41.6 |  |  | keep collecting (16/30) |
| money_delta+pin_value | moneyline | 0-5 | 0.0 | 29.8 | -29.8 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 3-10 | 23.1 | 32.9 | -9.9 | -5.66 | -43.5 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | moneyline | 5-19 | 20.8 | 31.5 | -10.7 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| pin_move+rlm | moneyline | 11-24 | 31.4 | 32.1 | -0.7 | -5.54 | -15.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-22 | 31.2 | 31.1 | 0.2 | -4.54 | -14.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 5-15 | 25.0 | 31.8 | -6.8 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | moneyline | 13-23 | 36.1 | 43.3 | -7.2 | -13.01 | -36.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-9 | 0.0 | 29.8 | -29.8 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | moneyline | 5-14 | 26.3 | 29.8 | -3.5 | -5.89 | -31.0 |  |  | keep collecting (19/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 29.8 | -19.8 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 29.8 | -19.8 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 29.8 | -29.8 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-16 | 23.8 | 29.8 | -6.0 | -7.89 | -37.6 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 5-17 | 22.7 | 31.7 | -8.9 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 67.8 | 5.7 | -0.23 | -0.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.3 | 23.4 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.8 | -29.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 11-28-1 | 28.2 | 48.0 | -19.7 | -17.51 | -43.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-26-1 | 29.7 | 47.8 | -18.1 | -15.51 | -40.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.2 | -27.4 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-32 | 42.9 | 50.4 | -7.6 | -9.84 | -17.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 20-16 | 55.6 | 53.1 | 2.5 | +1.73 | 4.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 11-24-1 | 31.4 | 47.7 | -16.3 | -13.51 | -37.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.2 | -27.4 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19 | 26.9 | 47.6 | -20.7 | -12.28 | -47.2 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 45.7 | -22.7 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15 | 31.8 | 47.2 | -15.4 | -8.28 | -37.7 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.2 | -27.4 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-23 | 47.7 | 54.5 | -6.7 | -3.82 | -8.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-5 | 68.8 | 55.4 | 13.4 | +4.74 | 29.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 56.1 | -6.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.1 | -6.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 23-26-1 | 46.9 | 52.4 | -5.4 | -5.35 | -10.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.0 | 48.0 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 14-6 | 70.0 | 52.5 | 17.5 | +6.25 | 31.2 |  |  | keep collecting (20/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.9 | 56.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.0 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.4 | -33.1 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 6-3 | 66.7 | 50.7 | 16.0 | +2.08 | 23.1 |  |  | keep collecting (9/30) |
| money_moving+pin_value | spread | 7-7 | 50.0 | 51.8 | -1.8 | -0.96 | -6.8 |  |  | keep collecting (14/30) |
| follow_move+pin_move | spread | 25-37 | 40.3 | 51.2 | -10.9 | -13.89 | -22.4 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-25 | 37.5 | 51.8 | -14.3 | -11.5 | -28.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 27-39 | 40.9 | 48.5 | -7.6 | -14.26 | -21.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 8-21 | 27.6 | 48.1 | -20.5 | -13.42 | -46.3 |  |  | keep collecting (29/30) |
| money_delta+money_moving | spread | 14-25 | 35.9 | 46.1 | -10.2 | -12.07 | -31.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 12-20 | 37.5 | 46.5 | -9.0 | -9.0 | -28.1 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 2-5 | 28.6 | 47.4 | -18.8 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 43.9 | -10.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 43.9 | 6.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 43.9 | -10.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 43.9 | -3.9 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-32-1 | 28.9 | 49.6 | -20.7 | -19.89 | -43.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 14-29 | 32.6 | 49.0 | -16.4 | -15.95 | -37.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 5-20-1 | 20.0 | 47.3 | -27.3 | -15.28 | -58.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-1 | 22.7 | 46.7 | -23.9 | -12.28 | -53.4 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 8-22 | 26.7 | 48.4 | -21.7 | -14.42 | -48.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 21-25 | 45.7 | 50.0 | -4.3 | -5.55 | -12.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-16 | 15.8 | 47.1 | -31.3 | -13.1 | -68.9 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.1 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 6-13 | 31.6 | 47.1 | -15.5 | -7.35 | -38.7 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 46.6 | -13.3 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13 | 13.3 | 47.1 | -33.8 | -11.1 | -74.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.3 | -26.3 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-19 | 42.4 | 53.9 | -11.5 | -6.3 | -19.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 45.7 | -15.0 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 45.6 | -24.2 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 45.7 | -15.0 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.1 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.1 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.1 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 45.7 | -15.0 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10 | 16.7 | 45.9 | -29.2 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.0 | 14.6 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.1 | -28.1 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 8-10 | 44.4 | 52.0 | -7.6 | -2.94 | -16.3 |  |  | keep collecting (18/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 56.1 | -6.1 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.7 | -13.7 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 45.2 | -11.9 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 56.1 | -56.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-26 | 60.6 | 54.6 | 6.0 | +10.47 | 15.9 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-12 | 52.0 | 51.1 | 0.9 | -0.53 | -2.1 |  |  | keep collecting (25/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 44.3 | 5.7 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 15-11 | 57.7 | 55.2 | 2.5 | +2.24 | 8.6 |  |  | keep collecting (26/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 44.3 | 5.7 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 36-27 | 57.1 | 50.8 | 6.3 | +5.67 | 9.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 31-20 | 60.8 | 55.2 | 5.6 | +8.17 | 16.0 |  |  | no edge shown yet |
| money_level+pin_move | total | 33-13 | 71.7 | 54.7 | 17.1 | +16.97 | 36.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 31-17 | 64.6 | 50.5 | 14.1 | +10.94 | 22.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 12-15 | 44.4 | 51.5 | -7.0 | -4.42 | -16.4 |  |  | keep collecting (27/30) |
| pin_move+pin_value | total | 18-11 | 62.1 | 51.0 | 11.1 | +4.96 | 17.1 |  |  | keep collecting (29/30) |
| pin_move+sharp_gap | total | 35-19 | 64.8 | 50.6 | 14.2 | +12.62 | 23.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 14-16 | 46.7 | 45.9 | 0.8 | -3.18 | -10.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 12-13 | 48.0 | 45.7 | 2.3 | -1.99 | -8.0 |  |  | keep collecting (25/30) |
| follow_move+money_delta | total | 9-5 | 64.3 | 44.3 | 19.9 | +3.14 | 22.4 |  |  | keep collecting (14/30) |
| follow_move+money_moving | total | 23-14 | 62.2 | 49.5 | 12.6 | +6.88 | 18.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 43-22 | 66.2 | 49.9 | 16.2 | +17.18 | 26.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 11-7 | 61.1 | 50.6 | 10.5 | +2.81 | 15.6 |  |  | keep collecting (18/30) |
| follow_move+rlm | total | 21-15 | 58.3 | 45.0 | 13.4 | +3.97 | 11.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 18-13 | 58.1 | 45.1 | 13.0 | +3.32 | 10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-4 | 69.2 | 44.3 | 24.9 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 28-16 | 63.6 | 49.2 | 14.4 | +9.42 | 21.4 |  |  | no edge shown yet |
| money_delta+pin_move | total | 10-7 | 58.8 | 45.0 | 13.8 | +2.0 | 11.8 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | total | 6-1 | 85.7 | 44.3 | 41.4 | +4.41 | 63.0 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 46.6 | -26.6 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 9-4 | 69.2 | 44.3 | 24.9 | +4.14 | 31.8 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 44.3 | 22.3 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 6-2 | 75.0 | 44.3 | 30.7 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 9-2 | 81.8 | 44.3 | 37.5 | +6.04 | 54.9 |  |  | keep collecting (11/30) |
| money_moving+rlm | total | 13-6 | 68.4 | 44.9 | 23.5 | +5.64 | 29.7 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | total | 10-4 | 71.4 | 45.2 | 26.3 | +4.99 | 35.6 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 19-12 | 61.3 | 45.1 | 16.2 | +5.19 | 16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 16-10 | 61.5 | 45.2 | 16.3 | +4.54 | 17.5 |  |  | keep collecting (26/30) |
| pin_move+rlm_ratio | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 44.3 | 22.3 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 6-2 | 75.0 | 44.3 | 30.7 | +3.39 | 42.4 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-3 | 75.0 | 44.3 | 30.7 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 45.8 | 4.2 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 45.8 | 4.2 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 44.3 | 22.3 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 18-13 | 58.1 | 45.1 | 13.0 | +3.32 | 10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 9-4 | 69.2 | 44.3 | 24.9 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 14-8 | 63.6 | 44.3 | 19.3 | +4.58 | 20.8 |  |  | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | total | 6-3 | 66.7 | 44.3 | 22.3 | +2.39 | 26.6 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 11-6 | 64.7 | 44.3 | 20.4 | +3.93 | 23.1 |  |  | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 9-4 | 69.2 | 44.3 | 24.9 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 26-9 | 74.3 | 54.4 | 19.9 | +14.77 | 42.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 44.3 | 55.7 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 48.7 | 1.3 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.6 | 50.4 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 41-72-1 | 36.3 | -4.0 | -20.6 |  |
| rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 5.1 | -7.9 |  |
| rlm_quiet | close | pin $50k+ | 26-56-1 | 31.7 | -7.4 | -25.4 |  |
| pin_move | close | 40k+ bets | 130-120 | 52.0 | 1.9 | -2.5 |  |
| pin_move | close | pin $10-50k | 49-30 | 62.0 | 11.3 | 16.0 |  |
| pin_move | close | pin $50k+ | 78-88 | 47.0 | -2.9 | -11.7 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 10.8 | 12.3 |  |
| money_delta | close | 40k+ bets | 42-68 | 38.2 | -4.1 | -19.2 |  |
| money_delta | close | pin $10-50k | 12-21 | 36.4 | -8.9 | -30.4 |  |
| money_delta | close | pin $50k+ | 30-47 | 39.0 | -2.0 | -14.5 |  |
| pin_rlm | close | 40k+ bets | 19-34 | 35.8 | -1.9 | -24.6 |  |
| pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_rlm | close | pin $50k+ | 11-30 | 26.8 | -9.4 | -39.4 |  |
| pre_move | close | 40k+ bets | 5-11 | 31.2 | -9.1 | -28.1 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -1.4 | -24.5 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -12.6 | -29.7 |  |
| follow_move | close | 40k+ bets | 201-193-2 | 51.0 | 0.6 | -4.5 |  |
| follow_move | close | pin $10-50k | 42-27 | 60.9 | 11.2 | 12.5 |  |
| follow_move | close | pin $50k+ | 97-104-2 | 48.3 | -2.8 | -9.8 |  |
| follow_move | close | pin limit <$10k | 62-62 | 50.0 | 0.2 | -5.2 |  |
| rlm | close | 40k+ bets | 46-79-1 | 36.8 | -3.7 | -19.8 |  |
| rlm | close | pin $10-50k | 18-18 | 50.0 | 6.5 | -5.0 |  |
| rlm | close | pin $50k+ | 28-61-1 | 31.5 | -7.8 | -25.7 |  |
| rlm_ratio | close | 40k+ bets | 19-36 | 34.5 | -4.2 | -25.7 |  |
| rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.3 | 16.4 |  |
| rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.2 | -38.7 |  |
| money_level | close | 40k+ bets | 204-135-2 | 60.2 | 2.5 | 4.2 |  |
| money_level | close | pin $10-50k | 65-44 | 59.6 | 3.7 | 9.1 |  |
| money_level | close | pin $50k+ | 139-91-2 | 60.4 | 1.9 | 2.0 |  |
| sharp_gap | close | 40k+ bets | 156-164-2 | 48.8 | 0.0 | -6.0 |  |
| sharp_gap | close | pin $10-50k | 56-48 | 53.8 | 2.9 | 1.1 |  |
| sharp_gap | close | pin $50k+ | 100-116-2 | 46.3 | -1.3 | -9.4 |  |
| money_moving | close | 40k+ bets | 132-166-2 | 44.3 | -5.0 | -15.6 |  |
| money_moving | close | pin $10-50k | 46-51 | 47.4 | -2.8 | -11.4 |  |
| money_moving | close | pin $50k+ | 86-115-2 | 42.8 | -6.0 | -17.6 |  |
| pin_value | close | 40k+ bets | 146-141 | 50.9 | 2.4 | -2.0 |  |
| pin_value | close | pin $10-50k | 25-25 | 50.0 | 0.6 | -6.1 |  |
| pin_value | close | pin $50k+ | 39-45 | 46.4 | 1.4 | -2.7 |  |
| pin_value | close | pin limit <$10k | 82-71 | 53.6 | 3.5 | -0.3 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 13.0 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 13.0 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 50-89-2 | 36.0 | 1.1 | -11.1 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.4 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 49-82-2 | 37.4 | 2.6 | -6.8 |  |
| follow_move+rlm | close | 40k+ bets | 46-79-1 | 36.8 | -3.7 | -19.8 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 41-72-1 | 36.3 | -4.0 | -20.6 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 19-36 | 34.5 | -4.2 | -25.7 |  |
| follow_move+sharp_gap | close | 40k+ bets | 72-73-1 | 49.7 | 0.7 | -5.8 |  |
| money_level+pin_value | close | 40k+ bets | 37-28 | 56.9 | 3.4 | 7.0 |  |
| rlm+rlm_quiet | close | 40k+ bets | 41-70-1 | 36.9 | -3.2 | -19.2 |  |
| rlm+rlm_ratio | close | 40k+ bets | 19-36 | 34.5 | -4.2 | -25.7 |  |
| rlm+sharp_gap | close | 40k+ bets | 28-47 | 37.3 | -4.0 | -22.3 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 14-29 | 32.6 | -5.1 | -29.5 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 23-38 | 37.7 | -3.1 | -21.7 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 19-36 | 34.5 | -4.2 | -25.7 |  |
| money_level+sharp_gap | close | 40k+ bets | 95-69-2 | 57.9 | 1.8 | 5.2 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.2 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 5-11 | 31.2 | -9.1 | -28.1 |  |
| follow_move+money_level | close | 40k+ bets | 82-45-1 | 64.6 | 5.1 | 8.6 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -13.2 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -13.2 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 23-49-1 | 31.9 | -1.2 | -19.8 |  |
| follow_move+pin_value | close | 40k+ bets | 27-22 | 55.1 | 7.3 | 8.6 |  |
| pin_value+rlm | close | 40k+ bets | 6-14 | 30.0 | -8.8 | -30.0 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-14 | 30.0 | -8.8 | -30.0 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.3 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 28-35 | 44.4 | -1.7 | -17.2 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 2.0 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -0.6 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -2.5 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 12-27 | 30.8 | -3.9 | -19.7 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 48.0 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.1 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 16-41 | 28.1 | -4.6 | -24.0 |  |
| money_moving+pin_value | close | 40k+ bets | 22-34 | 39.3 | -7.2 | -21.7 |  |
| money_moving+pre_move | close | 40k+ bets | 2-5 | 28.6 | -11.4 | -45.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 90-107-1 | 45.7 | -2.6 | -10.7 |  |
| follow_move+money_moving | close | 40k+ bets | 58-76-2 | 43.3 | -6.5 | -18.9 |  |
| money_moving+rlm | close | 40k+ bets | 24-47-1 | 33.8 | -7.4 | -29.1 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 19-39-1 | 32.8 | -7.8 | -31.4 |  |
| money_level+money_moving | close | 40k+ bets | 79-63-1 | 55.6 | -1.7 | -1.1 |  |
| money_level+pin_move | close | 40k+ bets | 72-41 | 63.7 | 5.3 | 9.2 |  |
| money_moving+pin_move | close | 40k+ bets | 61-68 | 47.3 | -1.9 | -12.4 |  |
| pin_move+pin_value | close | 40k+ bets | 31-36 | 46.3 | 0.1 | -7.1 |  |
| pin_move+sharp_gap | close | 40k+ bets | 69-67 | 50.7 | 2.3 | -4.4 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | -0.1 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 11-16 | 40.7 | 10.9 | 8.9 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 6-20 | 23.1 | -6.7 | -41.9 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -0.7 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 17-34 | 33.3 | -8.5 | -30.8 |  |
| follow_move+pin_rlm | close | 40k+ bets | 18-28 | 39.1 | 0.7 | -17.5 |  |
| money_delta+money_level | close | 40k+ bets | 8-8 | 50.0 | 10.0 | 15.4 |  |
| money_delta+money_moving | close | 40k+ bets | 39-57 | 40.6 | -1.6 | -13.4 |  |
| money_delta+pin_rlm | close | 40k+ bets | 13-20 | 39.4 | 0.7 | -19.2 |  |
| money_delta+rlm | close | 40k+ bets | 16-30 | 34.8 | -6.5 | -27.7 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 13-21 | 38.2 | -1.0 | -19.0 |  |
| money_delta+sharp_gap | close | 40k+ bets | 35-50 | 41.2 | -0.6 | -11.3 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 18-27 | 40.0 | 1.1 | -16.3 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 18-29 | 38.3 | -0.8 | -18.0 |  |
| pin_rlm+rlm | close | 40k+ bets | 18-28 | 39.1 | 0.7 | -17.5 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 18-28 | 39.1 | 0.7 | -17.5 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 19-34 | 35.8 | -1.9 | -24.6 |  |
| follow_move+pin_move | close | 40k+ bets | 108-94 | 53.5 | 2.9 | -0.5 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 34-53 | 39.1 | -1.9 | -15.4 |  |
| money_delta+pin_move | close | 40k+ bets | 20-32 | 38.5 | -4.2 | -23.1 |  |
| money_delta+pin_value | close | 40k+ bets | 3-14 | 17.6 | -24.4 | -67.0 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-23 | 32.4 | -8.2 | -33.1 |  |
| pin_move+pin_rlm | close | 40k+ bets | 18-31 | 36.7 | -1.7 | -25.5 |  |
| pin_move+rlm | close | 40k+ bets | 38-58 | 39.6 | -1.8 | -15.4 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 17-26 | 39.5 | 0.6 | -19.7 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-12 | 14.3 | -21.5 | -73.3 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 14-22 | 38.9 | 2.0 | -15.8 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-8 | 20.0 | -16.8 | -62.6 |  |
| money_delta+pre_move | close | 40k+ bets | 2-4 | 33.3 | -5.9 | -36.7 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 6.1 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.8 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.8 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -56.1 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 5.7 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.7 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-14 | 48.1 | -1.4 | -9.4 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -1.4 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 14-9 | 60.9 | 5.7 | 14.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.8 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 19.4 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 25-17 | 59.5 | 9.7 | 10.8 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -6.2 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 31-29 | 51.7 | 1.2 | -2.1 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.8 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.9 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 20-16 | 55.6 | 6.2 | 3.0 |  |
| follow_move+rlm | close | pin $10-50k | 18-18 | 50.0 | 6.5 | -5.0 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 5.1 | -7.9 |  |
| money_moving+rlm | close | pin $10-50k | 12-8 | 60.0 | 16.5 | 13.7 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 9-6 | 60.0 | 16.8 | 13.9 |  |
| rlm+rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 5.1 | -7.9 |  |
| money_level+money_moving | close | pin $10-50k | 28-19 | 59.6 | 3.2 | 10.0 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 14.8 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 26-18 | 59.1 | 8.2 | 9.9 |  |
| money_moving+pin_value | close | pin $10-50k | 10-14 | 41.7 | -9.1 | -21.5 |  |
| pin_move+pin_value | close | pin $10-50k | 16-11 | 59.3 | 9.2 | 11.9 |  |
| pin_move+sharp_gap | close | pin $10-50k | 29-20 | 59.2 | 8.6 | 11.8 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 11-17 | 39.3 | -6.2 | -24.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 10-13 | 43.5 | -1.7 | -17.0 |  |
| follow_move+money_delta | close | pin $10-50k | 8-6 | 57.1 | 13.8 | 8.8 |  |
| follow_move+pin_move | close | pin $10-50k | 38-22 | 63.3 | 13.0 | 18.1 |  |
| follow_move+pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| follow_move+pin_value | close | pin $10-50k | 10-7 | 58.8 | 10.0 | 11.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.3 | 16.4 |  |
| money_delta+pin_move | close | pin $10-50k | 8-8 | 50.0 | 5.9 | -4.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 5-2 | 71.4 | 29.2 | 35.7 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -35.2 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 8-5 | 61.5 | 18.3 | 17.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 12.8 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 5-3 | 62.5 | 20.0 | 18.8 |  |
| money_moving+pin_rlm | close | pin $10-50k | 8-3 | 72.7 | 29.7 | 37.6 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_move+pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_move+rlm | close | pin $10-50k | 16-13 | 55.2 | 10.9 | 4.9 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 13-11 | 54.2 | 10.0 | 3.2 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 9.3 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 5-3 | 62.5 | 20.0 | 18.6 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 8-4 | 66.7 | 23.5 | 26.1 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.5 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.5 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.3 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.3 | 16.4 |  |
| rlm+sharp_gap | close | pin $10-50k | 12-9 | 57.1 | 13.5 | 8.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 5-4 | 55.6 | 12.8 | 5.4 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 9-7 | 56.2 | 12.8 | 6.8 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 8-5 | 61.5 | 18.3 | 16.4 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.7 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.7 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.7 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.7 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 28-61-1 | 31.5 | -7.8 | -25.7 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 26-56-1 | 31.7 | -7.4 | -25.4 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.2 | -38.7 |  |
| follow_move+sharp_gap | close | pin $50k+ | 47-56-1 | 45.6 | -3.0 | -12.5 |  |
| money_level+pin_value | close | pin $50k+ | 23-19 | 54.8 | 2.2 | 2.8 |  |
| rlm+rlm_quiet | close | pin $50k+ | 26-54-1 | 32.5 | -6.3 | -23.5 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.2 | -38.7 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-38 | 29.6 | -10.8 | -34.1 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-25 | 26.5 | -9.9 | -38.7 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-31 | 31.1 | -8.8 | -31.8 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-31 | 26.2 | -11.2 | -38.7 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.6 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -12.6 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 57-37-1 | 60.6 | 0.2 | -1.4 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -13.2 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.8 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 22-46-1 | 32.4 | -0.4 | -17.0 |  |
| follow_move+pin_value | close | pin $50k+ | 14-15 | 48.3 | 1.2 | -1.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -16.4 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -16.4 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 57-45-2 | 55.9 | -0.6 | -0.3 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 3.2 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 0.7 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -1.2 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 12-24 | 33.3 | -1.7 | -13.0 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.8 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 15-21 | 41.7 | -1.9 | -23.1 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 48.0 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.1 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 16-38 | 29.6 | -3.2 | -19.8 |  |
| money_moving+pin_value | close | pin $50k+ | 12-20 | 37.5 | -5.7 | -21.9 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 0.5 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 35-50 | 41.2 | -7.2 | -24.0 |  |
| pin_move+pin_value | close | pin $50k+ | 14-24 | 36.8 | -6.3 | -20.8 |  |
| consensus_gap+money_delta | close | pin $50k+ | 11-15 | 42.3 | 12.5 | 13.0 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 6-19 | 24.0 | -5.8 | -39.6 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 0.6 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-28 | 24.3 | -16.9 | -45.8 |  |
| follow_move+money_moving | close | pin $50k+ | 38-60-2 | 38.8 | -11.1 | -26.8 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-24 | 29.4 | -7.3 | -32.8 |  |
| money_delta+money_level | close | pin $50k+ | 6-8 | 42.9 | 4.3 | 4.9 |  |
| money_delta+money_moving | close | pin $50k+ | 28-40 | 41.2 | 0.2 | -8.7 |  |
| money_delta+pin_rlm | close | pin $50k+ | 8-18 | 30.8 | -7.0 | -34.0 |  |
| money_delta+rlm | close | pin $50k+ | 8-25 | 24.2 | -16.3 | -45.3 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-18 | 30.8 | -7.5 | -30.6 |  |
| money_delta+sharp_gap | close | pin $50k+ | 25-37 | 40.3 | -0.1 | -9.2 |  |
| money_level+money_moving | close | pin $50k+ | 51-44-1 | 53.7 | -4.2 | -6.6 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.9 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.9 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.9 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 10-24 | 29.4 | -8.1 | -33.8 |  |
| money_moving+rlm | close | pin $50k+ | 12-39-1 | 23.5 | -16.7 | -45.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -9.1 | -33.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 59-78-1 | 43.1 | -4.3 | -14.4 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-24 | 29.4 | -7.3 | -32.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-24 | 29.4 | -7.3 | -32.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 11-30 | 26.8 | -9.4 | -39.4 |  |
| follow_move+pin_move | close | pin $50k+ | 67-71 | 48.6 | -2.3 | -9.7 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 21-42 | 33.3 | -6.4 | -22.5 |  |
| money_delta+pin_move | close | pin $50k+ | 12-24 | 33.3 | -8.7 | -31.2 |  |
| money_delta+pin_value | close | pin $50k+ | 2-5 | 28.6 | -9.1 | -47.2 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-19 | 24.0 | -15.7 | -47.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-33-1 | 23.3 | -16.5 | -46.8 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-27 | 27.0 | -9.9 | -42.2 |  |
| pin_move+rlm | close | pin $50k+ | 22-45 | 32.8 | -7.3 | -24.2 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-22 | 29.0 | -8.3 | -37.5 |  |
| pin_move+sharp_gap | close | pin $50k+ | 40-47 | 46.0 | -1.3 | -13.5 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-10 | 0.0 | -33.9 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-19 | 32.1 | -3.2 | -25.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -34.2 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -18.2 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 6.1 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -15.4 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 43-29 | 59.7 | -0.1 | -3.0 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.8 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.8 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -56.1 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 26.3 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.4 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-15 | 37.5 | -9.9 | -28.5 | 0.31 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.3 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 59-57 | 50.9 | -2.5 | -3.7 | 0.67 |
| pin_move | early | pin $10-50k | 19-22 | 46.3 | -7.3 | -17.9 | 0.18 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.2 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 40-34 | 54.1 | 1.0 | 5.5 | 0.87 |
| pin_rlm | early | <10k bets | 7-12 | 36.8 | 6.3 | 10.3 | 0.1 |
| pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.3 | -24.6 | 0.64 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 10.6 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.2 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 28-53-1 | 34.6 | -0.7 | -15.5 | -0.21 |
| pre_move | early | pin $10-50k | 9-16 | 36.0 | 2.4 | -10.4 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.8 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 18-31-1 | 36.7 | 0.8 | -9.9 | 0.12 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.1 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-38-1 | 48.6 | -2.3 | -6.8 | -0.14 |
| follow_move | early | pin $10-50k | 21-22 | 48.8 | -2.4 | -6.6 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.7 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.1 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -8.8 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.1 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.1 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.7 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.8 | -19.9 | -0.06 |
| money_level | early | <10k bets | 188-114-2 | 62.3 | 4.4 | 7.5 | -0.27 |
| money_level | early | pin $10-50k | 54-49 | 52.4 | -3.6 | -7.1 | -0.11 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.9 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 112-61-2 | 64.7 | 6.1 | 10.5 | -0.51 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.8 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.2 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 155-128-1 | 54.8 | 6.9 | 6.9 | -0.0 |
| sharp_gap | early | pin $10-50k | 49-50 | 49.5 | 1.5 | -3.1 | -0.38 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.8 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 91-68-1 | 57.2 | 9.4 | 12.2 | 0.14 |
| money_moving | early | <10k bets | 37-30 | 55.2 | 4.8 | 5.3 | -0.47 |
| money_moving | early | pin $10-50k | 17-12 | 58.6 | 8.5 | 16.3 | -0.03 |
| money_moving | early | pin limit <$10k | 16-15 | 51.6 | 0.2 | -5.8 | -0.85 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.7 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.6 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 86-91 | 48.6 | 0.5 | -4.7 | 0.24 |
| pin_value | early | pin $10-50k | 18-15 | 54.5 | 3.8 | 10.7 | 0.11 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.0 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 70-80 | 46.7 | -1.0 | -9.4 | 0.26 |
| book_lag | early | <10k bets | 14-10 | 58.3 | 9.6 | 25.6 | -0.96 |
| book_lag | early | pin $10-50k | 9-5 | 64.3 | 14.5 | 46.3 | -0.35 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.3 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.0 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 16.7 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 45-82-2 | 35.4 | 0.4 | -12.9 | 0.31 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 0.8 | -8.0 | 0.57 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 17.8 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 21-44-2 | 32.3 | -0.6 | -15.3 | 0.0 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.0 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.9 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.2 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.2 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 6.1 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.7 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.5 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.2 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.1 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.1 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 2.1 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.1 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.1 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 18-14 | 56.2 | 3.2 | 8.4 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-14 | 61.1 | 4.9 | 10.7 | -0.9 |
| money_level+pin_value | early | <10k bets | 24-18 | 57.1 | 4.1 | 7.8 | -0.1 |
| money_level+sharp_gap | early | <10k bets | 107-58 | 64.8 | 10.0 | 18.9 | -0.2 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.8 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-12 | 63.6 | 14.9 | 26.0 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 27-28 | 49.1 | 2.7 | -1.3 | 0.38 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.6 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.8 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.8 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -8.8 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-15 | 37.5 | -9.9 | -28.5 | 0.31 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.2 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-14 | 48.1 | -0.9 | 8.2 | 0.74 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.1 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 32-49-1 | 39.5 | 5.0 | -6.3 | 0.25 |
| pin_move+sharp_gap | early | <10k bets | 32-21 | 60.4 | 8.7 | 22.6 | 0.28 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.2 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 27.8 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-5 | 50.0 | 10.7 | 5.3 | -1.21 |
| pre_move+sharp_gap | early | <10k bets | 28-53-1 | 34.6 | -0.7 | -15.5 | -0.21 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -8.2 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-26 | 61.2 | 1.2 | 3.2 | 0.39 |
| money_moving+pin_move | early | <10k bets | 5-6 | 45.5 | -9.9 | -19.9 | -0.51 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 3.5 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 15-37-1 | 28.8 | -1.0 | -16.8 | -0.17 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.8 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 7-12 | 36.8 | 6.3 | 10.3 | 0.1 |
| pin_rlm+sharp_gap | early | <10k bets | 7-12 | 36.8 | 6.3 | 10.3 | 0.1 |
| book_lag+money_level | early | <10k bets | 7-4 | 63.6 | 7.3 | 17.9 | -0.17 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.1 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-3 | 76.9 | 30.9 | 57.3 | -1.13 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.1 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -6.1 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.2 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 14.7 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 8.2 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.8 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.2 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 65.8 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.2 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 2.0 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -11.5 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 22.8 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 5-4 | 55.6 | 24.1 | 74.1 | 0.64 |
| pin_move+pre_move | early | <10k bets | 5-4 | 55.6 | 24.1 | 74.1 | 0.64 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 26.9 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.1 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.1 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.1 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -56.1 | -100.0 | 0.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 4.5 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 33-30 | 52.4 | -0.7 | -2.4 | -0.4 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -5.3 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.2 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-16 | 36.0 | 2.4 | -10.4 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 7.0 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 6.1 | -5.1 | -0.08 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -4.5 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.6 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 20.4 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 11-9 | 55.0 | 1.3 | 4.9 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-7 | 46.2 | -10.3 | -17.0 | -0.32 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.0 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-5 | 61.5 | 15.4 | 31.9 | 0.17 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.1 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.5 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.0 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.3 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-3 | 57.1 | 4.8 | 12.0 | 0.49 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.4 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-3 | 66.7 | 19.3 | 35.2 | -1.1 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.0 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -6.1 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.0 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.5 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.2 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.6 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 24.9 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.3 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.2 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 20.2 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-5 | 28.6 | -1.3 | -24.6 | 0.64 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-5 | 28.6 | -1.3 | -24.6 | 0.64 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -9.0 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -1.1 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 8-9 | 47.1 | -4.6 | -14.4 | -0.99 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -6.1 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 5.8 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.4 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.9 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -29.8 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -29.8 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -34.5 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.1 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.8 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.1 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -56.1 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.7 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.6 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.0 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.8 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.8 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.2 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.2 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 13-11 | 54.2 | 1.3 | 2.1 | -0.23 |
| money_level+sharp_gap | early | pin limit <$10k | 62-27 | 69.7 | 13.9 | 26.9 | -0.29 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.5 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.0 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.8 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.8 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.1 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-9 | 47.1 | -0.8 | 17.7 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 27.7 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 15-27-1 | 35.7 | 2.4 | -9.2 | 0.09 |
| money_level+money_moving | early | pin limit <$10k | 13-7 | 65.0 | 8.9 | 16.9 | -1.49 |
| pin_move+sharp_gap | early | pin limit <$10k | 24-11 | 68.6 | 17.4 | 44.1 | 0.75 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.5 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.2 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.8 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.6 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 18-31-1 | 36.7 | 0.8 | -9.9 | 0.12 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -12.1 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-7 | 56.2 | 6.5 | 5.0 | -1.02 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 6.5 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21-1 | 27.6 | -2.2 | -13.6 | -0.11 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.8 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 10.6 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 10.6 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.8 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.0 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 32.2 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -15.7 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.5 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.8 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-11 | 71.1 | 9.4 | 17.8 | 0.47 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 4.9 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -17.1 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.1 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 39.5 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 39.5 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 1.2 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 48.0 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.9 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.0 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.2 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.2 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.1 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.1 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.1 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.1 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.1 | 92.6 | 0.5 |
