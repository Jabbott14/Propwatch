# NFL scorecard

Generated 2026-12-06 21:04 UTC. 73 graded games (6 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 30 on or after it (forward).**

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
this sample ran **61.1% favourites** (n=72)
**52.1% overs** (n=73) and **74.0% moneyline favourites** (n=73) and **49.3% team-total overs** (n=146).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=30 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-6 | 25.0 | 47.4 | -22.4 | -4.07 | -50.9 | 0.06 | 25.0 | keep collecting (8/30) |
| pin_move | both | 11-10 | 52.4 | 55.5 | -3.1 | -2.18 | -10.4 | 0.16 | 47.6 | keep collecting (21/30) |
| pin_rlm | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.05 | -51.2 | -0.93 | 25.0 | keep collecting (4/30) |
| pre_move | both | 8-19 | 29.6 | 39.5 | -9.9 | -8.83 | -32.7 | -0.62 | 37.0 | keep collecting (27/30) |
| follow_move | both | 11-13-1 | 45.8 | 50.0 | -4.2 | -2.78 | -11.1 | -0.52 | 20.0 | keep collecting (24/30) |
| rlm | both | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | both | 53-35-1 | 60.2 | 56.0 | 4.2 | +1.92 | 2.2 | -0.14 | 36.0 | no edge shown yet |
| sharp_gap | both | 36-39 | 48.0 | 47.5 | 0.5 | -5.19 | -6.9 | 0.08 | 44.0 | no edge shown yet |
| money_moving | both | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_value | both | 17-22 | 43.6 | 48.7 | -5.1 | -4.37 | -11.2 | 0.45 | 41.0 | no edge shown yet |
| book_lag | both | 6-2 | 75.0 | 47.1 | 27.9 | +6.27 | 78.3 | -3.85 | 25.0 | keep collecting (8/30) |
| consensus_gap | both | 14-24-1 | 36.8 | 38.3 | -1.4 | -3.71 | -9.5 | 1.2 | 48.7 | DROP: below break-even |
| consensus_gap+money_level | both | 6-3-1 | 66.7 | 52.9 | 13.8 | +2.16 | 21.6 | 2.41 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 4-6 | 40.0 | 43.2 | -3.2 | +0.14 | 1.4 | 1.07 | 30.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 9-15 | 37.5 | 37.9 | -0.4 | -4.52 | -18.8 | 1.02 | 45.8 | keep collecting (24/30) |
| follow_move+rlm | both | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 2-6 | 25.0 | 47.4 | -22.4 | -4.07 | -50.9 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 6-5 | 54.5 | 52.8 | 1.7 | +0.19 | 1.7 | 0.23 | 27.3 | keep collecting (11/30) |
| money_level+sharp_gap | both | 21-14 | 60.0 | 53.7 | 6.3 | +3.42 | 9.8 | 0.2 | 48.6 | no edge shown yet |
| pin_value+sharp_gap | both | 6-8 | 42.9 | 47.5 | -4.7 | -2.81 | -20.1 | 0.56 | 50.0 | keep collecting (14/30) |
| rlm+rlm_quiet | both | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| money_level+pin_move | both | 10-8 | 55.6 | 57.3 | -1.8 | -1.13 | -6.3 | 0.19 | 50.0 | keep collecting (18/30) |
| pre_move+sharp_gap | both | 8-19 | 29.6 | 39.5 | -9.9 | -8.83 | -32.7 | -0.62 | 37.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 3-13 | 18.8 | 33.3 | -14.6 | -7.68 | -48.0 | -0.44 | 31.2 | keep collecting (16/30) |
| pin_value+pre_move | both | 1-4 | 20.0 | 40.0 | -20.0 | -3.17 | -63.3 | 0.86 | 60.0 | keep collecting (5/30) |
| follow_move+money_level | both | 7-5-1 | 58.3 | 51.7 | 6.6 | +1.47 | 11.3 | -0.69 | 23.1 | keep collecting (12/30) |
| follow_move+pin_move | both | 2-3 | 40.0 | 53.1 | -13.1 | -1.14 | -22.8 | -1.2 | 20.0 | keep collecting (5/30) |
| follow_move+sharp_gap | both | 3-3 | 50.0 | 51.7 | -1.7 | -0.14 | -2.3 | -0.75 | 33.3 | keep collecting (6/30) |
| pin_move+sharp_gap | both | 7-5 | 58.3 | 54.1 | 4.3 | +1.16 | 9.6 | -0.3 | 58.3 | keep collecting (12/30) |
| book_lag+money_level | both | 3-0 | 100.0 | 59.0 | 41.0 | +2.12 | 70.8 | -1.17 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | both | 2-0 | 100.0 | 60.9 | 39.1 | +1.25 | 62.7 | -1.25 | 50.0 | keep collecting (2/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 41.7 | 8.3 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | both | 1-1 | 50.0 | 41.7 | 8.3 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 2-1 | 66.7 | 33.3 | 33.3 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | both | 2-0 | 100.0 | 33.3 | 66.7 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 4-0 | 100.0 | 44.3 | 55.7 | +4.28 | 107.0 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 44.3 | 55.7 | +4.47 | 223.5 | 0.55 | 50.0 | keep collecting (2/30) |
| pin_move+pin_value | both | 1-2 | 33.3 | 53.4 | -20.1 | -1.13 | -37.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_move | both | 0-3 | 0.0 | 51.7 | -51.7 | -3.0 | -100.0 | 4.6 | 66.7 | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_level+money_moving | both | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_moving+sharp_gap | both | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| rlm_quiet | spread | 2-6 | 25.0 | 47.4 | -22.4 | -4.07 | -50.9 | 0.06 | 25.0 | keep collecting (8/30) |
| pin_move | moneyline | 4-4 | 50.0 | 62.5 | -12.5 | -2.54 | -31.7 | 0.99 | 62.5 | keep collecting (8/30) |
| pin_move | spread | 3-4 | 42.9 | 52.2 | -9.4 | -1.27 | -18.1 | -0.64 | 28.6 | keep collecting (7/30) |
| pin_move | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.0 | 50.0 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 4-13 | 23.5 | 33.3 | -9.8 | -6.48 | -38.1 | -1.16 | 29.4 | keep collecting (17/30) |
| pre_move | total | 4-6 | 40.0 | 50.0 | -10.0 | -2.35 | -23.5 | 0.3 | 50.0 | keep collecting (10/30) |
| follow_move | spread | 11-13-1 | 45.8 | 50.0 | -4.2 | -2.78 | -11.1 | -0.52 | 20.0 | keep collecting (24/30) |
| rlm | spread | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | moneyline | 22-8 | 73.3 | 65.6 | 7.8 | +0.97 | 3.2 | 0.13 | 46.7 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 17-11-1 | 60.7 | 52.2 | 8.5 | +4.1 | 14.1 | -0.22 | 27.6 | keep collecting (28/30) |
| money_level | total | 14-16 | 46.7 | 50.0 | -3.3 | -3.14 | -10.5 | -0.33 | 33.3 | no edge shown yet |
| sharp_gap | moneyline | 9-17 | 34.6 | 42.3 | -7.7 | -7.31 | -28.1 | 0.15 | 42.3 | keep collecting (26/30) |
| sharp_gap | spread | 14-8 | 63.6 | 50.5 | 13.2 | +4.38 | 19.9 | -0.09 | 40.9 | keep collecting (22/30) |
| sharp_gap | total | 13-14 | 48.1 | 50.0 | -1.9 | -2.26 | -8.4 | 0.15 | 48.1 | keep collecting (27/30) |
| money_moving | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_value | moneyline | 1-4 | 20.0 | 33.3 | -13.3 | -0.4 | -8.0 | 2.04 | 40.0 | keep collecting (5/30) |
| pin_value | spread | 6-2 | 75.0 | 53.9 | 21.1 | +3.19 | 39.8 | 0.31 | 25.0 | keep collecting (8/30) |
| pin_value | total | 3-6 | 33.3 | 50.0 | -16.7 | -3.35 | -37.2 | 0.33 | 55.6 | keep collecting (9/30) |
| pin_value | tt_away | 2-3 | 40.0 | 50.0 | -10.0 | -1.42 | -28.4 | 0.2 | 40.0 | keep collecting (5/30) |
| pin_value | tt_home | 5-7 | 41.7 | 50.0 | -8.3 | -2.39 | -19.9 | 0.08 | 41.7 | keep collecting (12/30) |
| book_lag | moneyline | 4-2 | 66.7 | 44.4 | 22.2 | +4.53 | 75.4 | -5.3 | 16.7 | keep collecting (6/30) |
| book_lag | spread | 2-0 | 100.0 | 55.2 | 44.8 | +1.74 | 87.0 | 0.5 | 50.0 | keep collecting (2/30) |
| consensus_gap | moneyline | 8-22 | 26.7 | 34.4 | -7.8 | -6.75 | -22.5 | 1.54 | 50.0 | DROP: below break-even |
| consensus_gap | spread | 6-2-1 | 75.0 | 52.6 | 22.4 | +3.04 | 33.7 | 0.06 | 44.4 | keep collecting (8/30) |
| consensus_gap+pin_value | moneyline | 1-4 | 20.0 | 33.3 | -13.3 | -0.4 | -8.0 | 2.04 | 40.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 3-13 | 18.8 | 33.3 | -14.6 | -7.68 | -48.0 | -0.44 | 31.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 4-14 | 22.2 | 33.3 | -11.1 | -7.72 | -42.9 | 1.08 | 38.9 | keep collecting (18/30) |
| pin_value+pre_move | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pin_value+sharp_gap | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | moneyline | 4-13 | 23.5 | 33.3 | -9.8 | -6.48 | -38.1 | -1.16 | 29.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 66.7 | 33.3 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 66.7 | 33.3 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 4-3 | 57.1 | 66.7 | -9.5 | -1.54 | -22.0 | 1.13 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_rlm | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 2-1 | 66.7 | 33.3 | 33.3 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | moneyline | 2-0 | 100.0 | 33.3 | 66.7 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | moneyline | 2-0 | 100.0 | 33.3 | 66.7 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| money_level+sharp_gap | moneyline | 5-3 | 62.5 | 62.5 | 0.0 | +0.17 | 2.1 | 1.24 | 62.5 | keep collecting (8/30) |
| pin_move+sharp_gap | moneyline | 1-3 | 25.0 | 58.3 | -33.3 | -2.25 | -56.4 | -1.02 | 50.0 | keep collecting (4/30) |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 6.4 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pre_move | moneyline | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 33.3 | 66.7 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.04 | -1.9 | 12.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | spread | 5-2-1 | 71.4 | 53.7 | 17.7 | +2.2 | 27.5 | -0.19 | 37.5 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 3-2 | 60.0 | 53.1 | 6.9 | +0.54 | 10.7 | 0.1 | 20.0 | keep collecting (5/30) |
| consensus_gap+sharp_gap | spread | 5-1 | 83.3 | 51.7 | 31.6 | +3.2 | 53.4 | 0.83 | 66.7 | keep collecting (6/30) |
| follow_move+rlm | spread | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 2-6 | 25.0 | 47.4 | -22.4 | -4.07 | -50.9 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 6-2 | 75.0 | 53.9 | 21.1 | +3.19 | 39.8 | 0.31 | 25.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| money_level+sharp_gap | spread | 10-4 | 71.4 | 52.2 | 19.2 | +4.84 | 34.6 | -0.07 | 42.9 | keep collecting (14/30) |
| pin_value+sharp_gap | spread | 4-1 | 80.0 | 53.1 | 26.9 | +2.44 | 48.9 | 0.5 | 40.0 | keep collecting (5/30) |
| rlm+rlm_quiet | spread | 2-5 | 28.6 | 46.3 | -17.7 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+money_level | spread | 7-5-1 | 58.3 | 51.7 | 6.6 | +1.47 | 11.3 | -0.69 | 23.1 | keep collecting (12/30) |
| follow_move+pin_move | spread | 2-3 | 40.0 | 53.1 | -13.1 | -1.14 | -22.8 | -1.2 | 20.0 | keep collecting (5/30) |
| follow_move+sharp_gap | spread | 3-3 | 50.0 | 51.7 | -1.7 | -0.14 | -2.3 | -0.75 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | spread | 3-4 | 42.9 | 52.2 | -9.4 | -1.27 | -18.1 | -0.64 | 28.6 | redundant -- identical record to pin_move alone, not independent confirmation |
| pin_move+sharp_gap | spread | 3-2 | 60.0 | 53.1 | 6.9 | +0.73 | 14.6 | -0.9 | 40.0 | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 2-0 | 100.0 | 55.2 | 44.8 | +1.74 | 87.0 | 0.5 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | 2.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_value | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | 2.0 | 100.0 | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 2-0 | 100.0 | 55.2 | 44.8 | +1.74 | 87.0 | 0.5 | 50.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| pin_move+pin_value | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.13 | -6.5 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_level+money_moving | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_moving+sharp_gap | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | -1.0 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_level+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.68 | 41.9 | 0.0 | 50.0 | keep collecting (4/30) |
| pre_move+sharp_gap | total | 4-6 | 40.0 | 50.0 | -10.0 | -2.35 | -23.5 | 0.3 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 6-7 | 46.2 | 50.0 | -3.8 | -1.59 | -12.2 | -0.15 | 46.2 | keep collecting (13/30) |
| pin_value+pre_move | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 2-4 | 33.3 | 50.0 | -16.7 | -2.26 | -37.6 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-0 | 100.0 | 50.0 | 50.0 | +2.68 | 89.3 | 1.67 | 100.0 | keep collecting (3/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 0-3 | 0.0 | 50.0 | -50.0 | -3.0 | -100.0 | 0.0 | 33.3 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 14-24-1 | 36.8 | 45.2 | -8.4 | -10.19 | -26.1 |  |  | DROP: below break-even |
| pin_move | both | 34-40 | 45.9 | 50.2 | -4.3 | -11.36 | -15.4 |  |  | no edge shown yet |
| money_delta | both | 11-17 | 39.3 | 47.3 | -8.0 | -3.48 | -12.4 |  |  | keep collecting (28/30) |
| pin_rlm | both | 1-11 | 8.3 | 41.3 | -33.0 | -10.13 | -84.4 |  |  | keep collecting (12/30) |
| pre_move | both | 1-3 | 25.0 | 36.2 | -11.2 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 56-58-1 | 49.1 | 50.9 | -1.7 | -9.79 | -8.5 |  |  | no edge shown yet |
| rlm | both | 14-26-1 | 35.0 | 46.0 | -11.0 | -12.19 | -29.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 1-9 | 10.0 | 42.9 | -32.9 | -8.13 | -81.3 |  |  | keep collecting (10/30) |
| money_level | both | 53-35-1 | 60.2 | 54.5 | 5.7 | +4.54 | 5.1 |  |  | no edge shown yet |
| sharp_gap | both | 30-47-1 | 39.0 | 47.4 | -8.5 | -15.06 | -19.3 |  |  | DROP: below break-even |
| money_moving | both | 40-43-1 | 48.2 | 50.8 | -2.6 | -4.79 | -5.7 |  |  | no edge shown yet |
| pin_value | both | 34-43 | 44.2 | 47.6 | -3.5 | -8.71 | -11.3 |  |  | no edge shown yet |
| consensus_gap | both | 12-22-1 | 35.3 | 35.9 | -0.6 | -0.45 | -1.3 |  |  | DROP: below break-even |
| follow_move+money_level | both | 18-15 | 54.5 | 56.5 | -2.0 | -1.97 | -6.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 14-21-1 | 40.0 | 52.4 | -12.4 | -9.11 | -25.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 25-19 | 56.8 | 54.9 | 1.9 | +1.06 | 2.4 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 6-11 | 35.3 | 44.7 | -9.4 | -5.62 | -33.1 |  |  | keep collecting (17/30) |
| money_moving+pin_move | both | 15-19 | 44.1 | 50.7 | -6.6 | -6.11 | -18.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 20-29 | 40.8 | 49.1 | -8.2 | -8.18 | -16.7 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 14-23 | 37.8 | 47.9 | -10.0 | -10.13 | -27.4 |  |  | DROP: below break-even |
| consensus_gap+follow_move | both | 1-10 | 9.1 | 33.3 | -24.2 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| consensus_gap+rlm | both | 1-9 | 10.0 | 33.3 | -23.3 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm_quiet | both | 1-9 | 10.0 | 33.3 | -23.3 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm_ratio | both | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+sharp_gap | both | 5-16-1 | 23.8 | 34.4 | -10.6 | -6.26 | -28.5 |  |  | keep collecting (21/30) |
| follow_move+rlm | both | 14-26-1 | 35.0 | 46.0 | -11.0 | -12.19 | -29.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 14-24-1 | 36.8 | 45.2 | -8.4 | -10.19 | -26.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-9 | 10.0 | 42.9 | -32.9 | -8.13 | -81.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 13-23 | 36.1 | 49.8 | -13.7 | -11.0 | -30.5 |  |  | DROP: below break-even |
| rlm+rlm_quiet | both | 14-24-1 | 36.8 | 45.2 | -8.4 | -10.19 | -26.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-9 | 10.0 | 42.9 | -32.9 | -8.13 | -81.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 6-15 | 28.6 | 48.2 | -19.6 | -9.46 | -45.1 |  |  | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | both | 1-8 | 11.1 | 40.3 | -29.2 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | both | 6-13 | 31.6 | 46.8 | -15.2 | -7.46 | -39.3 |  |  | keep collecting (19/30) |
| rlm_ratio+sharp_gap | both | 1-9 | 10.0 | 42.9 | -32.9 | -8.13 | -81.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 30-35 | 46.2 | 51.2 | -5.0 | -9.87 | -15.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 1-8 | 11.1 | 44.0 | -32.9 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | both | 1-7 | 12.5 | 45.3 | -32.8 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| money_moving+rlm | both | 5-12-1 | 29.4 | 49.1 | -19.7 | -7.45 | -41.4 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | both | 5-10-1 | 33.3 | 47.5 | -14.2 | -5.45 | -34.1 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | both | 1-6 | 14.3 | 47.0 | -32.8 | -5.13 | -73.3 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | both | 1-11 | 8.3 | 41.3 | -33.0 | -10.13 | -84.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | both | 13-22 | 37.1 | 46.7 | -9.6 | -9.23 | -26.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | both | 13-20 | 39.4 | 45.8 | -6.4 | -7.23 | -21.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 1-8 | 11.1 | 44.0 | -32.9 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| pin_rlm+rlm | both | 1-8 | 11.1 | 44.0 | -32.9 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | both | 1-7 | 12.5 | 41.2 | -28.7 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | both | 1-8 | 11.1 | 44.0 | -32.9 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | both | 1-11 | 8.3 | 41.3 | -33.0 | -10.13 | -84.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 17-11 | 60.7 | 55.3 | 5.4 | +1.32 | 4.7 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | both | 15-18-1 | 45.5 | 51.8 | -6.3 | -3.25 | -9.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 1-11 | 8.3 | 33.3 | -25.0 | -9.28 | -77.3 |  |  | keep collecting (12/30) |
| pin_move+pin_value | both | 9-11 | 45.0 | 43.6 | 1.4 | -3.1 | -15.5 |  |  | keep collecting (20/30) |
| follow_move+money_delta | both | 3-8 | 27.3 | 52.6 | -25.3 | -5.27 | -47.9 |  |  | keep collecting (11/30) |
| money_delta+pin_move | both | 4-10 | 28.6 | 49.6 | -21.1 | -6.41 | -45.8 |  |  | keep collecting (14/30) |
| money_delta+rlm | both | 3-8 | 27.3 | 52.6 | -25.3 | -5.27 | -47.9 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | both | 3-6 | 33.3 | 50.7 | -17.4 | -3.27 | -36.4 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | both | 7-12 | 36.8 | 47.1 | -10.3 | -2.03 | -10.7 |  |  | keep collecting (19/30) |
| consensus_gap+money_delta | both | 3-2 | 60.0 | 33.3 | 26.7 | +4.21 | 84.2 |  |  | keep collecting (5/30) |
| consensus_gap+money_moving | both | 4-10 | 28.6 | 36.5 | -7.9 | +0.01 | 0.1 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | both | 0-6 | 0.0 | 33.3 | -33.3 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | both | 5-9 | 35.7 | 38.0 | -2.3 | +0.07 | 0.5 |  |  | keep collecting (14/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 8-12 | 40.0 | 47.8 | -7.8 | -1.17 | -5.8 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | both | 0-5 | 0.0 | 44.6 | -44.6 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+pin_value | both | 2-3 | 40.0 | 46.7 | -6.7 | -1.23 | -24.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 8-10 | 44.4 | 44.7 | -0.3 | -0.04 | -0.2 |  |  | keep collecting (18/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 36.7 | -16.7 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 36.2 | -11.2 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 12-7 | 63.2 | 48.2 | 14.9 | +3.75 | 19.7 |  |  | keep collecting (19/30) |
| consensus_gap+money_level | both | 6-3-1 | 66.7 | 43.0 | 23.6 | +4.6 | 46.0 |  |  | keep collecting (9/30) |
| follow_move+pin_value | both | 6-7 | 46.2 | 43.6 | 2.6 | -1.7 | -13.1 |  |  | keep collecting (13/30) |
| pin_value+rlm | both | 3-5 | 37.5 | 41.7 | -4.2 | -2.34 | -29.3 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | both | 3-5 | 37.5 | 41.7 | -4.2 | -2.34 | -29.3 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | both | 0-3 | 0.0 | 52.1 | -52.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_value+rlm_ratio | both | 1-2 | 33.3 | 38.9 | -5.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_delta+money_level | both | 2-0 | 100.0 | 33.3 | 66.7 | +3.76 | 188.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 1-10 | 9.1 | 36.4 | -27.3 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| rlm_quiet | spread | 3-11-1 | 21.4 | 47.8 | -26.4 | -8.06 | -53.7 |  |  | keep collecting (14/30) |
| rlm_quiet | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.15 | 47.3 |  |  | keep collecting (13/30) |
| pin_move | moneyline | 7-18 | 28.0 | 50.7 | -22.7 | -14.0 | -56.0 |  |  | keep collecting (25/30) |
| pin_move | spread | 5-17 | 22.7 | 50.0 | -27.3 | -12.29 | -55.9 |  |  | keep collecting (22/30) |
| pin_move | total | 22-4 | 84.6 | 50.0 | 34.6 | +15.93 | 61.3 |  |  | keep collecting (26/30) |
| pin_move | tt_home | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 3-4 | 42.9 | 42.9 | 0.0 | +2.21 | 31.6 |  |  | keep collecting (7/30) |
| money_delta | spread | 3-6 | 33.3 | 47.1 | -13.8 | -3.28 | -36.4 |  |  | keep collecting (9/30) |
| money_delta | total | 5-7 | 41.7 | 50.0 | -8.3 | -2.41 | -20.1 |  |  | keep collecting (12/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 38.1 | -38.1 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pre_move | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 8-19 | 29.6 | 53.1 | -23.5 | -14.33 | -53.1 |  |  | keep collecting (27/30) |
| follow_move | spread | 8-19-1 | 29.6 | 50.6 | -20.9 | -11.42 | -40.8 |  |  | keep collecting (27/30) |
| follow_move | total | 18-5 | 78.3 | 50.0 | 28.3 | +11.42 | 49.7 |  |  | keep collecting (23/30) |
| follow_move | tt_away | 12-5 | 70.6 | 50.0 | 20.6 | +5.72 | 33.7 |  |  | keep collecting (17/30) |
| follow_move | tt_home | 10-10 | 50.0 | 50.0 | 0.0 | -1.19 | -5.9 |  |  | keep collecting (20/30) |
| rlm | moneyline | 1-11 | 8.3 | 38.9 | -30.6 | -9.28 | -77.3 |  |  | keep collecting (12/30) |
| rlm | spread | 3-12-1 | 20.0 | 48.3 | -28.3 | -9.06 | -56.6 |  |  | keep collecting (15/30) |
| rlm | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.15 | 47.3 |  |  | keep collecting (13/30) |
| rlm_ratio | moneyline | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level | moneyline | 23-7 | 76.7 | 61.1 | 15.6 | +5.53 | 18.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 15-13-1 | 53.6 | 52.2 | 1.4 | +0.38 | 1.3 |  |  | keep collecting (28/30) |
| money_level | total | 15-15 | 50.0 | 50.0 | 0.0 | -1.37 | -4.6 |  |  | no edge shown yet |
| sharp_gap | moneyline | 7-19 | 26.9 | 41.0 | -14.1 | -8.31 | -32.0 |  |  | keep collecting (26/30) |
| sharp_gap | spread | 10-15-1 | 40.0 | 51.4 | -11.4 | -5.68 | -21.9 |  |  | keep collecting (25/30) |
| sharp_gap | total | 13-13 | 50.0 | 50.0 | 0.0 | -1.07 | -4.1 |  |  | keep collecting (26/30) |
| money_moving | moneyline | 14-14 | 50.0 | 52.4 | -2.4 | +0.57 | 2.0 |  |  | keep collecting (28/30) |
| money_moving | spread | 9-17-1 | 34.6 | 50.0 | -15.4 | -8.68 | -32.2 |  |  | keep collecting (26/30) |
| money_moving | total | 17-12 | 58.6 | 50.0 | 8.6 | +3.32 | 11.5 |  |  | keep collecting (29/30) |
| pin_value | moneyline | 3-8 | 27.3 | 33.3 | -6.1 | -0.63 | -5.7 |  |  | keep collecting (11/30) |
| pin_value | spread | 8-4 | 66.7 | 50.0 | 16.7 | +3.07 | 25.6 |  |  | keep collecting (12/30) |
| pin_value | total | 9-6 | 60.0 | 50.0 | 10.0 | +1.9 | 12.7 |  |  | keep collecting (15/30) |
| pin_value | tt_away | 5-14 | 26.3 | 50.0 | -23.7 | -9.55 | -50.3 |  |  | keep collecting (19/30) |
| pin_value | tt_home | 9-11 | 45.0 | 50.0 | -5.0 | -3.5 | -17.5 |  |  | keep collecting (20/30) |
| consensus_gap | moneyline | 10-20 | 33.3 | 33.3 | 0.0 | -0.15 | -0.5 |  |  | DROP: below break-even |
| consensus_gap | spread | 2-2-1 | 50.0 | 55.2 | -5.2 | -0.3 | -5.9 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | moneyline | 1-10 | 9.1 | 33.3 | -24.2 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| consensus_gap+rlm | moneyline | 1-9 | 10.0 | 33.3 | -23.3 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm_quiet | moneyline | 1-9 | 10.0 | 33.3 | -23.3 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm_ratio | moneyline | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+sharp_gap | moneyline | 5-15 | 25.0 | 33.3 | -8.3 | -5.26 | -26.3 |  |  | keep collecting (20/30) |
| follow_move+rlm | moneyline | 1-11 | 8.3 | 38.9 | -30.6 | -9.28 | -77.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 1-10 | 9.1 | 36.4 | -27.3 | -8.28 | -75.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 0-8 | 0.0 | 45.8 | -45.8 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| money_level+money_moving | moneyline | 12-5 | 70.6 | 60.8 | 9.8 | +3.32 | 19.5 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | moneyline | 1-10 | 9.1 | 36.4 | -27.3 | -8.28 | -75.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 0-6 | 0.0 | 44.4 | -44.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | moneyline | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | moneyline | 0-5 | 0.0 | 40.0 | -40.0 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 1-11 | 8.3 | 33.3 | -25.0 | -9.28 | -77.3 |  |  | keep collecting (12/30) |
| follow_move+pin_move | moneyline | 7-15 | 31.8 | 53.0 | -21.2 | -11.0 | -50.0 |  |  | keep collecting (22/30) |
| money_level+sharp_gap | moneyline | 4-3 | 57.1 | 52.4 | 4.8 | +1.71 | 24.5 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | moneyline | 5-11 | 31.2 | 45.8 | -14.6 | -3.84 | -24.0 |  |  | keep collecting (16/30) |
| pin_move+rlm | moneyline | 1-9 | 10.0 | 40.0 | -30.0 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| pin_move+rlm_quiet | moneyline | 1-8 | 11.1 | 37.0 | -25.9 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+money_delta | moneyline | 3-2 | 60.0 | 33.3 | 26.7 | +4.21 | 84.2 |  |  | keep collecting (5/30) |
| consensus_gap+money_moving | moneyline | 4-8 | 33.3 | 33.3 | -0.0 | +2.01 | 16.8 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | moneyline | 0-6 | 0.0 | 33.3 | -33.3 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 3-8 | 27.3 | 33.3 | -6.1 | -0.63 | -5.7 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-3 | 50.0 | 44.4 | 5.6 | +3.21 | 53.5 |  |  | keep collecting (6/30) |
| money_delta+pin_move | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+pin_rlm | moneyline | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_value | moneyline | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 3-4 | 42.9 | 42.9 | 0.0 | +2.21 | 31.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 2-8 | 20.0 | 53.3 | -33.3 | -6.91 | -69.0 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 1-5 | 16.7 | 33.3 | -16.7 | -1.2 | -20.0 |  |  | keep collecting (6/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-7 | 0.0 | 38.1 | -38.1 | -7.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | moneyline | 0-7 | 0.0 | 33.3 | -33.3 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-9 | 0.0 | 40.7 | -40.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | moneyline | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 38.1 | -38.1 | -7.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 33.3 | -33.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-6 | 0.0 | 33.3 | -33.3 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 7-6 | 53.8 | 64.1 | -10.3 | -3.05 | -23.4 |  |  | keep collecting (13/30) |
| follow_move+money_moving | moneyline | 3-8 | 27.3 | 57.6 | -30.3 | -6.23 | -56.6 |  |  | keep collecting (11/30) |
| money_level+pin_move | moneyline | 6-4 | 60.0 | 63.3 | -3.3 | -1.72 | -17.2 |  |  | keep collecting (10/30) |
| consensus_gap+money_level | moneyline | 4-1 | 80.0 | 33.3 | 46.7 | +4.9 | 98.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 0-5 | 0.0 | 33.3 | -33.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 33.3 | 16.7 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | moneyline | 0-4 | 0.0 | 33.3 | -33.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 41.7 | -41.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_move+rlm_ratio | moneyline | 0-4 | 0.0 | 41.7 | -41.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm | moneyline | 0-4 | 0.0 | 41.7 | -41.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 33.3 | -33.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 41.7 | -41.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+rlm | moneyline | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+rlm_quiet | moneyline | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 0-2 | 0.0 | 33.3 | -33.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 0-2 | 0.0 | 66.7 | -66.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm | moneyline | 0-2 | 0.0 | 66.7 | -66.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_ratio | moneyline | 0-1 | 0.0 | 66.7 | -66.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | moneyline | 2-0 | 100.0 | 33.3 | 66.7 | +3.76 | 188.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_quiet | moneyline | 0-1 | 0.0 | 66.7 | -66.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 3-7 | 30.0 | 53.1 | -23.1 | -4.2 | -42.0 |  |  | keep collecting (10/30) |
| follow_move+money_moving | spread | 4-12-1 | 25.0 | 50.0 | -25.0 | -8.21 | -48.3 |  |  | keep collecting (16/30) |
| money_level+money_moving | spread | 4-8 | 33.3 | 52.6 | -19.3 | -4.35 | -36.3 |  |  | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 52.6 | -2.6 | -0.18 | -4.4 |  |  | keep collecting (4/30) |
| follow_move+pin_move | spread | 5-15 | 25.0 | 50.5 | -25.5 | -10.29 | -51.5 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm | spread | 3-12-1 | 20.0 | 48.3 | -28.3 | -9.06 | -56.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 3-11-1 | 21.4 | 47.8 | -26.4 | -8.06 | -53.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 5-12 | 29.4 | 51.5 | -22.1 | -7.28 | -42.8 |  |  | keep collecting (17/30) |
| money_moving+pin_move | spread | 2-10 | 16.7 | 49.1 | -32.5 | -8.05 | -67.1 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 1-8-1 | 11.1 | 48.3 | -37.2 | -7.05 | -70.5 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 1-7-1 | 12.5 | 47.4 | -34.9 | -6.05 | -67.2 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 6-12 | 33.3 | 51.1 | -17.8 | -6.46 | -35.9 |  |  | keep collecting (18/30) |
| pin_move+pin_rlm | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 2-11 | 15.4 | 48.8 | -33.4 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| pin_move+rlm_quiet | spread | 2-10 | 16.7 | 48.3 | -31.6 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| pin_move+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 4-11 | 26.7 | 50.3 | -23.7 | -7.19 | -47.9 |  |  | keep collecting (15/30) |
| pin_rlm+rlm | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 3-11-1 | 21.4 | 47.8 | -26.4 | -8.06 | -53.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-7 | 22.2 | 49.4 | -27.2 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| rlm_quiet+rlm_ratio | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 2-6 | 25.0 | 48.7 | -23.7 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| rlm_ratio+sharp_gap | spread | 0-4 | 0.0 | 44.8 | -44.8 | -4.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-8-1 | 33.3 | 53.4 | -20.1 | -4.35 | -33.5 |  |  | keep collecting (12/30) |
| pin_move+pin_value | spread | 0-2 | 0.0 | 44.8 | -44.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +3.12 | 31.2 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pin_move | spread | 2-5 | 28.6 | 52.2 | -23.6 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_level | spread | 2-2-1 | 50.0 | 55.2 | -5.2 | -0.3 | -5.9 |  |  | redundant -- identical record to consensus_gap alone, not independent confirmation |
| consensus_gap+money_moving | spread | 0-2 | 0.0 | 55.2 | -55.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 2-1 | 66.7 | 55.2 | 11.5 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| consensus_gap+sharp_gap | spread | 0-1-1 | 0.0 | 55.2 | -55.2 | -1.0 | -50.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-5 | 16.7 | 48.3 | -31.6 | -4.06 | -67.6 |  |  | keep collecting (6/30) |
| money_delta+sharp_gap | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.06 | -61.1 |  |  | keep collecting (5/30) |
| follow_move+money_delta | spread | 0-5 | 0.0 | 49.0 | -49.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+pin_move | spread | 0-5 | 0.0 | 49.0 | -49.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm | spread | 0-5 | 0.0 | 49.0 | -49.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | spread | 0-4 | 0.0 | 47.4 | -47.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+pin_rlm | spread | 0-2 | 0.0 | 44.8 | -44.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_ratio | spread | 0-2 | 0.0 | 44.8 | -44.8 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_move | total | 11-1 | 91.7 | 50.0 | 41.7 | +8.84 | 73.7 |  |  | keep collecting (12/30) |
| money_moving+sharp_gap | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.12 | 14.1 |  |  | keep collecting (15/30) |
| pin_move+sharp_gap | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.06 | 46.6 |  |  | keep collecting (13/30) |
| follow_move+money_level | total | 8-2 | 80.0 | 50.0 | 30.0 | +5.28 | 52.8 |  |  | keep collecting (10/30) |
| follow_move+pin_move | total | 18-4 | 81.8 | 50.0 | 31.8 | +12.42 | 56.5 |  |  | keep collecting (22/30) |
| follow_move+sharp_gap | total | 8-3 | 72.7 | 50.0 | 22.7 | +4.28 | 38.9 |  |  | keep collecting (11/30) |
| money_level+pin_move | total | 9-2 | 81.8 | 50.0 | 31.8 | +6.15 | 55.9 |  |  | keep collecting (11/30) |
| money_level+sharp_gap | total | 7-7 | 50.0 | 50.0 | 0.0 | -0.61 | -4.4 |  |  | keep collecting (14/30) |
| follow_move+money_delta | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| follow_move+rlm | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 4-1 | 80.0 | 50.0 | 30.0 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_delta+rlm | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_quiet | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| money_delta+sharp_gap | total | 3-4 | 42.9 | 50.0 | -7.1 | -1.18 | -16.9 |  |  | keep collecting (7/30) |
| money_level+money_moving | total | 9-6 | 60.0 | 50.0 | 10.0 | +2.09 | 13.9 |  |  | keep collecting (15/30) |
| pin_move+rlm | total | 10-2 | 83.3 | 50.0 | 33.3 | +7.15 | 59.6 |  |  | keep collecting (12/30) |
| pin_move+rlm_quiet | total | 10-2 | 83.3 | 50.0 | 33.3 | +7.15 | 59.6 |  |  | keep collecting (12/30) |
| rlm+rlm_quiet | total | 10-3 | 76.9 | 50.0 | 26.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+sharp_gap | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 |  |  | keep collecting (6/30) |
| money_level+pin_value | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| money_moving+pin_value | total | 6-3 | 66.7 | 50.0 | 16.7 | +2.29 | 25.4 |  |  | keep collecting (9/30) |
| pin_move+pin_value | total | 9-2 | 81.8 | 50.0 | 31.8 | +5.9 | 53.6 |  |  | keep collecting (11/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 50.0 | 7.1 | +0.56 | 8.0 |  |  | keep collecting (7/30) |
| follow_move+money_moving | total | 7-1 | 87.5 | 50.0 | 37.5 | +5.33 | 66.6 |  |  | keep collecting (8/30) |
| money_delta+money_moving | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.32 | -4.0 |  |  | keep collecting (8/30) |
| money_moving+rlm | total | 4-0 | 100.0 | 50.0 | 50.0 | +3.6 | 89.9 |  |  | keep collecting (4/30) |
| money_moving+rlm_quiet | total | 4-0 | 100.0 | 50.0 | 50.0 | +3.6 | 89.9 |  |  | keep collecting (4/30) |
| follow_move+pin_value | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.3 | 41.2 |  |  | keep collecting (8/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |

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
| rlm_quiet | both | 4-12 | 25.0 | 46.4 | -21.4 | -8.41 | -52.5 | 0.06 | 25.0 | keep collecting (16/30) |
| pin_move | both | 25-25 | 50.0 | 58.9 | -8.9 | -7.74 | -15.5 | 0.67 | 52.0 | no edge shown yet |
| pin_rlm | both | 2-7 | 22.2 | 28.5 | -6.2 | -4.97 | -55.2 | -0.86 | 55.6 | keep collecting (9/30) |
| pre_move | both | 16-35 | 31.4 | 34.6 | -3.2 | -15.43 | -30.3 | -0.46 | 41.2 | DROP: below break-even |
| follow_move | both | 24-26-1 | 48.0 | 52.0 | -4.0 | -4.34 | -8.5 | -0.29 | 21.6 | no edge shown yet |
| rlm | both | 3-11 | 21.4 | 44.3 | -22.9 | -8.24 | -58.9 | 0.04 | 21.4 | keep collecting (14/30) |
| rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | both | 123-68-1 | 64.4 | 59.0 | 5.4 | +19.43 | 10.1 | -0.24 | 30.7 | PROMOTE: beats break-even and its own base rate |
| sharp_gap | both | 96-80 | 54.5 | 48.2 | 6.3 | +5.8 | 3.3 | 0.06 | 38.6 | no edge shown yet |
| money_moving | both | 16-9 | 64.0 | 52.2 | 11.8 | +4.25 | 17.0 | -0.07 | 32.0 | keep collecting (25/30) |
| pin_value | both | 51-47 | 52.0 | 48.5 | 3.6 | +0.15 | 0.2 | 0.29 | 34.7 | no edge shown yet |
| book_lag | both | 8-5 | 61.5 | 45.2 | 16.4 | +5.22 | 40.1 | -2.08 | 46.2 | keep collecting (13/30) |
| consensus_gap | both | 31-55-1 | 36.0 | 33.9 | 2.1 | -16.3 | -18.7 | 0.6 | 50.6 | DROP: below break-even |
| follow_move+rlm | both | 3-11 | 21.4 | 44.3 | -22.9 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 4-12 | 25.0 | 46.4 | -21.4 | -8.41 | -52.5 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 14-9 | 60.9 | 54.3 | 6.5 | +3.91 | 17.0 | -0.02 | 26.1 | keep collecting (23/30) |
| rlm+rlm_quiet | both | 3-11 | 21.4 | 44.3 | -22.9 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 17-8 | 68.0 | 55.2 | 12.8 | +7.0 | 28.0 | 0.08 | 24.0 | keep collecting (25/30) |
| money_level+sharp_gap | both | 67-34 | 66.3 | 56.3 | 10.0 | +19.8 | 19.6 | -0.08 | 33.7 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 20-13 | 60.6 | 47.5 | 13.1 | +4.61 | 14.0 | 0.56 | 42.4 | no edge shown yet |
| consensus_gap+pin_value | both | 8-13 | 38.1 | 40.2 | -2.1 | -3.52 | -16.8 | 1.04 | 47.6 | keep collecting (21/30) |
| money_level+pre_move | both | 2-4 | 33.3 | 42.0 | -8.6 | -2.22 | -37.0 | -1.6 | 16.7 | keep collecting (6/30) |
| pre_move+sharp_gap | both | 16-35 | 31.4 | 34.6 | -3.2 | -15.43 | -30.3 | -0.46 | 41.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 6-2 | 75.0 | 58.3 | 16.7 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 52.3 | -2.3 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 13-4-1 | 76.5 | 54.6 | 21.9 | +6.49 | 36.1 | 0.87 | 50.0 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 21-30 | 41.2 | 34.2 | 7.0 | -6.59 | -12.9 | 0.66 | 54.9 | DROP: below break-even |
| follow_move+money_level | both | 17-11-1 | 60.7 | 56.5 | 4.2 | +4.42 | 15.2 | -0.38 | 24.1 | keep collecting (28/30) |
| consensus_gap+pre_move | both | 7-23 | 23.3 | 26.0 | -2.7 | -11.92 | -39.7 | -0.37 | 46.7 | DROP: below break-even |
| follow_move+money_moving | both | 3-2 | 60.0 | 59.2 | 0.8 | +0.38 | 7.5 | -0.62 | 0.0 | keep collecting (5/30) |
| money_level+money_moving | both | 11-3 | 78.6 | 58.7 | 19.8 | +5.44 | 38.8 | -0.51 | 28.6 | keep collecting (14/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 47.9 | 23.6 | +2.56 | 36.6 | 1.0 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | both | 8-3 | 72.7 | 50.7 | 22.1 | +4.02 | 36.6 | -0.06 | 27.3 | keep collecting (11/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 4-5 | 44.4 | 56.6 | -12.2 | -1.48 | -16.5 | 0.78 | 66.7 | keep collecting (9/30) |
| consensus_gap+pin_move | both | 1-5 | 16.7 | 45.7 | -29.0 | -4.13 | -68.8 | 2.23 | 66.7 | keep collecting (6/30) |
| pin_move+sharp_gap | both | 16-8 | 66.7 | 56.6 | 10.1 | +5.36 | 22.3 | 0.27 | 58.3 | keep collecting (24/30) |
| book_lag+consensus_gap | both | 4-3 | 57.1 | 32.9 | 24.3 | +3.89 | 55.6 | 0.53 | 71.4 | keep collecting (7/30) |
| money_level+pin_move | both | 23-11 | 67.6 | 63.4 | 4.3 | +4.43 | 13.0 | 0.76 | 52.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 1-0 | 100.0 | 38.9 | 61.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | both | 1-7 | 12.5 | 26.0 | -13.5 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 2-7 | 22.2 | 28.5 | -6.2 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 2-7 | 22.2 | 28.5 | -6.2 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 4-1 | 80.0 | 63.7 | 16.3 | +2.0 | 39.9 | -0.9 | 40.0 | keep collecting (5/30) |
| book_lag+money_moving | both | 2-1 | 66.7 | 49.4 | 17.3 | +0.95 | 31.7 | -0.37 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | both | 6-1 | 85.7 | 46.1 | 39.6 | +5.23 | 74.7 | -1.89 | 42.9 | keep collecting (7/30) |
| money_moving+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 61.1 | 38.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 2-7 | 22.2 | 33.3 | -11.1 | -5.26 | -58.4 | 1.49 | 66.7 | keep collecting (9/30) |
| consensus_gap+money_moving | both | 2-1 | 66.7 | 30.3 | 36.4 | +0.95 | 31.7 | 2.63 | 100.0 | keep collecting (3/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 33.3 | 33.3 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 26.0 | 74.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 3-0 | 100.0 | 26.0 | 74.0 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 26.0 | 74.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 4-6 | 40.0 | 58.9 | -18.9 | -2.28 | -22.8 | -0.6 | 20.0 | keep collecting (10/30) |
| money_moving+rlm | both | 0-1 | 0.0 | 38.9 | -38.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 61.1 | -61.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 61.1 | -61.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 33.3 | 0.0 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 33.3 | 0.0 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| book_lag+pin_move | both | 3-0 | 100.0 | 65.4 | 34.6 | +2.12 | 70.8 | -0.5 | 66.7 | keep collecting (3/30) |
| book_lag+pin_value | both | 3-0 | 100.0 | 49.4 | 50.6 | +5.34 | 178.0 | 0.7 | 66.7 | keep collecting (3/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 4-11 | 26.7 | 47.8 | -21.1 | -7.41 | -49.4 | 0.03 | 20.0 | keep collecting (15/30) |
| pin_move | moneyline | 11-10 | 52.4 | 67.1 | -14.7 | -5.48 | -26.1 | 1.44 | 61.9 | keep collecting (21/30) |
| pin_move | spread | 7-7 | 50.0 | 56.3 | -6.3 | -0.59 | -4.2 | -0.39 | 28.6 | keep collecting (14/30) |
| pin_move | total | 7-8 | 46.7 | 49.9 | -3.2 | -1.68 | -11.2 | 0.6 | 60.0 | keep collecting (15/30) |
| pin_rlm | moneyline | 1-7 | 12.5 | 26.0 | -13.5 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 8-23 | 25.8 | 26.0 | -0.2 | -10.72 | -34.6 | -0.77 | 45.2 | DROP: below break-even |
| pre_move | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.09 | -36.4 | -0.5 | 33.3 | keep collecting (3/30) |
| pre_move | total | 7-10 | 41.2 | 48.2 | -7.0 | -3.62 | -21.3 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 23-24-1 | 48.9 | 52.1 | -3.2 | -2.9 | -6.0 | -0.19 | 20.8 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 3-10 | 23.1 | 45.7 | -22.6 | -7.24 | -55.7 | 0.0 | 15.4 | keep collecting (13/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | moneyline | 49-15 | 76.6 | 71.7 | 4.8 | +5.16 | 8.1 | -0.3 | 40.6 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 41-21-1 | 66.1 | 53.9 | 12.2 | +16.24 | 25.8 | -0.16 | 22.2 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 33-32 | 50.8 | 51.2 | -0.5 | -1.97 | -3.0 | -0.28 | 29.2 | no edge shown yet |
| sharp_gap | moneyline | 26-33 | 44.1 | 42.3 | 1.8 | -10.37 | -17.6 | 0.22 | 47.5 | no edge shown yet |
| sharp_gap | spread | 36-21 | 63.2 | 52.5 | 10.6 | +11.43 | 20.1 | 0.01 | 31.6 | PROMOTE: beats break-even and its own base rate |
| sharp_gap | total | 34-26 | 56.7 | 50.0 | 6.7 | +4.74 | 7.9 | -0.05 | 36.7 | no edge shown yet |
| money_moving | moneyline | 5-2 | 71.4 | 53.4 | 18.0 | +1.1 | 15.6 | 0.33 | 57.1 | keep collecting (7/30) |
| money_moving | spread | 6-5 | 54.5 | 53.0 | 1.5 | +0.46 | 4.2 | -0.09 | 27.3 | keep collecting (11/30) |
| money_moving | total | 5-2 | 71.4 | 49.7 | 21.7 | +2.7 | 38.6 | -0.43 | 14.3 | keep collecting (7/30) |
| pin_value | moneyline | 1-10 | 9.1 | 26.0 | -16.9 | -6.4 | -58.2 | 1.85 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 19-6 | 76.0 | 54.9 | 21.1 | +10.6 | 42.4 | 0.16 | 28.0 | keep collecting (25/30) |
| pin_value | total | 9-12 | 42.9 | 49.7 | -6.8 | -3.96 | -18.8 | 0.14 | 33.3 | keep collecting (21/30) |
| pin_value | tt_away | 10-7 | 58.8 | 50.0 | 8.9 | +1.46 | 8.6 | 0.06 | 29.4 | keep collecting (17/30) |
| pin_value | tt_home | 12-12 | 50.0 | 50.0 | 0.0 | -1.56 | -6.5 | 0.0 | 33.3 | keep collecting (24/30) |
| book_lag | moneyline | 5-3 | 62.5 | 38.0 | 24.5 | +4.61 | 57.6 | -3.44 | 37.5 | keep collecting (8/30) |
| book_lag | spread | 3-2 | 60.0 | 56.7 | 3.3 | +0.61 | 12.2 | 0.1 | 60.0 | keep collecting (5/30) |
| consensus_gap | moneyline | 18-47 | 27.7 | 28.2 | -0.5 | -19.35 | -29.8 | 0.74 | 53.8 | DROP: below break-even |
| consensus_gap | spread | 13-8-1 | 61.9 | 51.6 | 10.3 | +3.05 | 13.9 | 0.2 | 40.9 | keep collecting (21/30) |
| money_level+sharp_gap | moneyline | 17-6 | 73.9 | 67.7 | 6.2 | +2.51 | 10.9 | 0.08 | 43.5 | keep collecting (23/30) |
| consensus_gap+pre_move | moneyline | 7-23 | 23.3 | 26.0 | -2.7 | -11.92 | -39.7 | -0.37 | 46.7 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 12-28 | 30.0 | 28.4 | 1.6 | -12.22 | -30.6 | 0.65 | 52.5 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 8-23 | 25.8 | 26.0 | -0.2 | -10.72 | -34.6 | -0.77 | 45.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 38.0 | -38.0 | -4.0 | -100.0 | 2.85 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 74.0 | 26.0 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 4-6 | 40.0 | 59.6 | -19.6 | -3.47 | -34.7 | 0.09 | 50.0 | keep collecting (10/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 74.0 | 26.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 74.0 | 26.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 50.0 | 16.7 | +0.86 | 14.3 | 2.53 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 1-9 | 10.0 | 26.0 | -16.0 | -5.4 | -54.0 | 1.84 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | moneyline | 1-7 | 12.5 | 26.0 | -13.5 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 1-7 | 12.5 | 26.0 | -13.5 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 1-7 | 12.5 | 26.0 | -13.5 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 42.0 | 24.7 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 0-6 | 0.0 | 26.0 | -26.0 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| pin_value+sharp_gap | moneyline | 0-6 | 0.0 | 26.0 | -26.0 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 1-1 | 50.0 | 26.0 | 24.0 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 26.0 | 24.0 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 11-5 | 68.8 | 74.0 | -5.2 | -0.48 | -3.0 | 1.83 | 68.8 | keep collecting (16/30) |
| book_lag+consensus_gap | moneyline | 3-2 | 60.0 | 26.0 | 34.0 | +4.02 | 80.4 | 0.44 | 60.0 | keep collecting (5/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 26.0 | 74.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 26.0 | 74.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 3-0 | 100.0 | 26.0 | 74.0 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | moneyline | 3-0 | 100.0 | 26.0 | 74.0 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 26.0 | 74.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 74.0 | 26.0 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 74.0 | 26.0 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 26.0 | 74.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 3-10 | 23.1 | 45.7 | -22.6 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-11 | 26.7 | 47.8 | -21.1 | -7.41 | -49.4 | 0.03 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 14-9 | 60.9 | 54.3 | 6.5 | +3.91 | 17.0 | -0.02 | 26.1 | keep collecting (23/30) |
| rlm+rlm_quiet | spread | 3-10 | 23.1 | 45.7 | -22.6 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 7-4 | 63.6 | 53.0 | 10.6 | +1.88 | 17.1 | 0.32 | 36.4 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 29-12 | 70.7 | 54.6 | 16.1 | +14.27 | 34.8 | -0.04 | 29.3 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 6-2 | 75.0 | 58.3 | 16.7 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| pin_value+sharp_gap | spread | 13-1 | 92.9 | 54.8 | 38.1 | +10.39 | 74.2 | 0.29 | 35.7 | keep collecting (14/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 61.1 | 5.6 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 9-2-1 | 81.8 | 57.1 | 24.7 | +5.63 | 46.9 | 0.04 | 41.7 | keep collecting (11/30) |
| consensus_gap+sharp_gap | spread | 9-2 | 81.8 | 55.1 | 26.8 | +5.63 | 51.2 | 0.68 | 63.6 | keep collecting (11/30) |
| follow_move+money_level | spread | 16-10-1 | 61.5 | 56.0 | 5.6 | +4.86 | 18.0 | -0.19 | 25.9 | keep collecting (26/30) |
| money_level+pin_value | spread | 14-3 | 82.4 | 57.2 | 25.2 | +9.3 | 54.7 | 0.24 | 29.4 | keep collecting (17/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 55.6 | -5.6 | -0.19 | -4.7 | 0.0 | 0.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 4-2 | 66.7 | 53.7 | 13.0 | +1.67 | 27.9 | -0.67 | 16.7 | keep collecting (6/30) |
| money_moving+pin_value | spread | 4-1 | 80.0 | 52.2 | 27.8 | +2.63 | 52.7 | 0.4 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 3-2 | 60.0 | 56.7 | 3.3 | +0.72 | 14.4 | -0.4 | 20.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 38.9 | 11.1 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.09 | -36.4 | -0.5 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 7-5 | 58.3 | 55.6 | 2.8 | +1.41 | 11.8 | -0.38 | 33.3 | keep collecting (12/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 38.9 | 61.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+money_level | spread | 3-1 | 75.0 | 61.1 | 13.9 | +1.61 | 40.2 | 0.0 | 50.0 | keep collecting (4/30) |
| book_lag+money_moving | spread | 1-1 | 50.0 | 61.1 | -11.1 | -0.13 | -6.5 | -1.5 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | spread | 3-1 | 75.0 | 61.1 | 13.9 | +1.61 | 40.2 | 0.0 | 50.0 | keep collecting (4/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.1 | 38.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 4-6 | 40.0 | 58.9 | -18.9 | -2.28 | -22.8 | -0.6 | 20.0 | keep collecting (10/30) |
| pin_move+pin_value | spread | 3-2 | 60.0 | 61.1 | -1.1 | +0.65 | 13.0 | 1.0 | 80.0 | keep collecting (5/30) |
| pin_move+sharp_gap | spread | 6-2 | 75.0 | 58.3 | 16.7 | +3.46 | 43.3 | -0.31 | 50.0 | keep collecting (8/30) |
| money_moving+rlm | spread | 0-1 | 0.0 | 38.9 | -38.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 61.1 | -61.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 61.1 | -61.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 61.1 | 38.9 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 61.1 | 38.9 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 61.1 | -11.1 | -0.13 | -6.5 | 1.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 38.9 | 61.1 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-5 | 37.5 | 51.0 | -13.5 | -2.29 | -28.7 | -0.25 | 12.5 | keep collecting (8/30) |
| money_level+sharp_gap | total | 21-16 | 56.8 | 51.1 | 5.7 | +3.02 | 8.2 | -0.22 | 32.4 | no edge shown yet |
| pin_value+sharp_gap | total | 7-6 | 53.8 | 49.5 | 4.3 | +0.23 | 1.7 | 0.23 | 38.5 | keep collecting (13/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.3 | -16.0 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 7-10 | 41.2 | 48.2 | -7.0 | -3.62 | -21.3 | 0.12 | 35.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 1-3 | 25.0 | 51.0 | -26.0 | -2.13 | -53.2 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 52.1 | -52.1 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 3-1 | 75.0 | 51.0 | 24.0 | +1.75 | 43.7 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+sharp_gap | total | 3-0 | 100.0 | 49.3 | 50.7 | +2.83 | 94.3 | -0.67 | 0.0 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.93 | 92.6 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 5-1 | 83.3 | 50.7 | 32.6 | +3.5 | 58.3 | 0.17 | 50.0 | keep collecting (6/30) |
| pin_move+sharp_gap | total | 6-0 | 100.0 | 49.3 | 50.7 | +5.37 | 89.4 | 1.33 | 83.3 | keep collecting (6/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 47.9 | 18.7 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 20-52-1 | 27.8 | 40.0 | -12.2 | -31.77 | -43.5 |  |  | DROP: below break-even |
| pin_move | both | 73-74 | 49.7 | 50.6 | -1.0 | -14.77 | -10.0 |  |  | no edge shown yet |
| money_delta | both | 22-43 | 33.8 | 41.7 | -7.8 | -17.5 | -26.9 |  |  | DROP: below break-even |
| pin_rlm | both | 6-21 | 22.2 | 35.5 | -13.3 | -15.2 | -56.3 |  |  | keep collecting (27/30) |
| pre_move | both | 4-11 | 26.7 | 37.9 | -11.2 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 117-123-1 | 48.8 | 50.7 | -2.0 | -24.16 | -10.0 |  |  | no edge shown yet |
| rlm | both | 23-58-1 | 28.4 | 40.3 | -11.9 | -33.96 | -41.4 |  |  | DROP: below break-even |
| rlm_ratio | both | 7-23 | 23.3 | 37.0 | -13.7 | -15.3 | -51.0 |  |  | DROP: below break-even |
| money_level | both | 136-78-1 | 63.6 | 58.3 | 5.2 | +21.69 | 10.1 |  |  | PROMOTE: beats break-even and its own base rate |
| sharp_gap | both | 89-113-1 | 44.1 | 48.0 | -4.0 | -30.74 | -15.1 |  |  | DROP: below break-even |
| money_moving | both | 79-101-1 | 43.9 | 48.1 | -4.2 | -29.4 | -16.2 |  |  | DROP: below break-even |
| pin_value | both | 95-88 | 51.9 | 48.1 | 3.8 | -1.23 | -0.7 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 61.7 | 21.6 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 30-55-1 | 35.3 | 32.2 | 3.1 | -13.12 | -15.2 |  |  | DROP: below break-even |
| follow_move+rlm | both | 23-58-1 | 28.4 | 40.3 | -11.9 | -33.96 | -41.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 20-52-1 | 27.8 | 40.0 | -12.2 | -31.77 | -43.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 7-23 | 23.3 | 37.0 | -13.7 | -15.3 | -51.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 38-52 | 42.2 | 49.2 | -7.0 | -18.35 | -20.4 |  |  | DROP: below break-even |
| money_level+pin_value | both | 28-13 | 68.3 | 52.1 | 16.2 | +11.62 | 28.3 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm+rlm_quiet | both | 20-51-1 | 28.2 | 39.7 | -11.5 | -30.77 | -42.7 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 7-23 | 23.3 | 37.0 | -13.7 | -15.3 | -51.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 13-34 | 27.7 | 41.9 | -14.2 | -20.77 | -44.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 4-18 | 18.2 | 35.1 | -16.9 | -14.11 | -64.1 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | both | 10-27 | 27.0 | 41.1 | -14.1 | -17.58 | -47.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 7-23 | 23.3 | 37.0 | -13.7 | -15.3 | -51.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 57-44-1 | 56.4 | 56.1 | 0.3 | +2.43 | 2.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 13-4-1 | 76.5 | 47.6 | 28.8 | +9.46 | 52.6 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 37.9 | -11.2 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 49-30 | 62.0 | 60.7 | 1.3 | +4.7 | 5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-1 | 66.7 | 69.7 | -3.0 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 26.0 | -9.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 14-31-1 | 31.1 | 30.6 | 0.5 | -10.1 | -22.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 18-14 | 56.2 | 46.7 | 9.6 | +1.57 | 4.9 |  |  | no edge shown yet |
| pin_value+rlm | both | 5-11 | 31.2 | 39.4 | -8.2 | -6.6 | -41.3 |  |  | keep collecting (16/30) |
| pin_value+rlm_quiet | both | 5-11 | 31.2 | 39.4 | -8.2 | -6.6 | -41.3 |  |  | keep collecting (16/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 33.3 | 0.0 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 23-23 | 50.0 | 45.6 | 4.4 | -3.26 | -7.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 7-25 | 21.9 | 30.1 | -8.2 | -15.94 | -49.8 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 5-24 | 17.2 | 27.2 | -10.0 | -16.48 | -56.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm_quiet | both | 3-23 | 11.5 | 27.4 | -15.8 | -18.38 | -70.7 |  |  | keep collecting (26/30) |
| consensus_gap+pin_value | both | 8-16 | 33.3 | 31.5 | 1.8 | -4.35 | -18.1 |  |  | keep collecting (24/30) |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 53.7 | 46.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 38.9 | 61.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 11-25 | 30.6 | 29.7 | 0.9 | -6.72 | -18.7 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 19-20 | 48.7 | 44.7 | 4.0 | -0.79 | -2.0 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 36.1 | -19.4 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 47-68 | 40.9 | 46.8 | -5.9 | -22.75 | -19.8 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 31-50-1 | 38.3 | 49.2 | -10.9 | -23.08 | -28.1 |  |  | DROP: below break-even |
| money_moving+rlm | both | 11-34-1 | 24.4 | 40.6 | -16.2 | -22.62 | -49.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm_quiet | both | 8-27-1 | 22.9 | 39.5 | -16.6 | -19.43 | -54.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | both | 51-34 | 60.0 | 57.2 | 2.8 | +6.31 | 7.4 |  |  | no edge shown yet |
| money_level+pin_move | both | 43-21 | 67.2 | 60.0 | 7.2 | +9.06 | 14.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 35-42 | 45.5 | 48.8 | -3.4 | -12.48 | -16.2 |  |  | no edge shown yet |
| pin_move+pin_value | both | 21-21 | 50.0 | 44.4 | 5.6 | -2.83 | -6.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 35-44 | 44.3 | 47.7 | -3.4 | -13.37 | -16.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 6-19 | 24.0 | 29.3 | -5.3 | -11.81 | -47.2 |  |  | keep collecting (25/30) |
| consensus_gap+money_delta | both | 7-7 | 50.0 | 26.0 | 24.0 | +4.81 | 34.4 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | both | 2-12 | 14.3 | 26.0 | -11.7 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | both | 3-10 | 23.1 | 26.0 | -3.0 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| follow_move+money_delta | both | 9-21 | 30.0 | 42.7 | -12.7 | -11.32 | -37.7 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 6-18 | 25.0 | 36.7 | -11.7 | -12.2 | -50.8 |  |  | keep collecting (24/30) |
| money_delta+money_level | both | 5-5 | 50.0 | 37.3 | 12.7 | +2.0 | 20.0 |  |  | keep collecting (10/30) |
| money_delta+money_moving | both | 19-35 | 35.2 | 41.6 | -6.5 | -12.18 | -22.6 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 4-13 | 23.5 | 37.0 | -13.5 | -8.94 | -52.6 |  |  | keep collecting (17/30) |
| money_delta+rlm | both | 8-19 | 29.6 | 42.8 | -13.2 | -10.32 | -38.2 |  |  | keep collecting (27/30) |
| money_delta+rlm_ratio | both | 5-12 | 29.4 | 37.8 | -8.4 | -6.04 | -35.5 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | both | 17-34 | 33.3 | 40.9 | -7.6 | -13.0 | -25.5 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | both | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | both | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | both | 6-17 | 26.1 | 37.2 | -11.1 | -11.2 | -48.7 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 7-18 | 28.0 | 37.3 | -9.3 | -10.3 | -41.2 |  |  | keep collecting (25/30) |
| pin_rlm+rlm | both | 6-18 | 25.0 | 36.7 | -11.7 | -12.2 | -50.8 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | both | 6-18 | 25.0 | 36.7 | -11.7 | -12.2 | -50.8 |  |  | keep collecting (24/30) |
| pin_rlm+sharp_gap | both | 6-21 | 22.2 | 35.5 | -13.3 | -15.2 | -56.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 62-63 | 49.6 | 51.6 | -2.0 | -13.53 | -10.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 18-38 | 32.1 | 41.4 | -9.2 | -19.68 | -35.1 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 10-21 | 32.3 | 44.0 | -11.8 | -11.52 | -37.2 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-8 | 27.3 | 41.9 | -14.6 | -5.4 | -49.1 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | both | 5-12 | 29.4 | 41.7 | -12.3 | -7.12 | -41.9 |  |  | keep collecting (17/30) |
| pin_move+pin_rlm | both | 6-19 | 24.0 | 36.3 | -12.3 | -13.2 | -52.8 |  |  | keep collecting (25/30) |
| pin_move+rlm | both | 20-42 | 32.3 | 42.1 | -9.9 | -21.77 | -35.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 6-16 | 27.3 | 37.7 | -10.4 | -10.2 | -46.4 |  |  | keep collecting (22/30) |
| pin_rlm+pin_value | both | 2-7 | 22.2 | 33.3 | -11.1 | -5.26 | -58.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | both | 4-14 | 22.2 | 33.8 | -11.5 | -10.11 | -56.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 35.4 | -6.8 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 33.7 | -13.7 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 38.9 | 11.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 3-25 | 10.7 | 27.7 | -17.0 | -20.38 | -72.8 |  |  | keep collecting (28/30) |
| rlm_quiet | spread | 4-20-1 | 16.7 | 47.2 | -30.6 | -16.19 | -64.7 |  |  | keep collecting (24/30) |
| rlm_quiet | total | 13-7 | 65.0 | 48.4 | 16.6 | +4.8 | 24.0 |  |  | keep collecting (20/30) |
| pin_move | moneyline | 22-29 | 43.1 | 50.5 | -7.3 | -16.08 | -31.5 |  |  | no edge shown yet |
| pin_move | spread | 13-27 | 32.5 | 51.7 | -19.2 | -15.05 | -37.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move | total | 36-17 | 67.9 | 50.0 | 17.9 | +15.63 | 29.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 50.7 | 49.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 50.7 | -0.7 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 7-9 | 43.8 | 32.0 | 11.7 | +2.81 | 17.6 |  |  | keep collecting (16/30) |
| money_delta | spread | 6-20 | 23.1 | 41.5 | -18.4 | -14.58 | -56.1 |  |  | keep collecting (26/30) |
| money_delta | total | 9-14 | 39.1 | 48.7 | -9.5 | -5.73 | -24.9 |  |  | keep collecting (23/30) |
| pin_rlm | moneyline | 2-14 | 12.5 | 29.0 | -16.5 | -11.76 | -73.5 |  |  | keep collecting (16/30) |
| pin_rlm | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | keep collecting (5/30) |
| pre_move | moneyline | 1-6 | 14.3 | 32.9 | -18.6 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 38.9 | 1.1 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 47.9 | -14.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 25-37 | 40.3 | 50.0 | -9.7 | -21.45 | -34.6 |  |  | DROP: below break-even |
| follow_move | spread | 24-40-1 | 37.5 | 52.8 | -15.3 | -17.74 | -27.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| follow_move | total | 28-14 | 66.7 | 49.7 | 17.0 | +11.57 | 27.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 21-12 | 63.6 | 50.2 | 13.4 | +6.68 | 20.2 |  |  | no edge shown yet |
| follow_move | tt_home | 19-20 | 48.7 | 50.1 | -1.4 | -3.23 | -8.3 |  |  | no edge shown yet |
| rlm | moneyline | 5-27 | 15.6 | 29.0 | -13.4 | -19.48 | -60.9 |  |  | DROP: below break-even |
| rlm | spread | 4-23-1 | 14.8 | 47.1 | -32.3 | -19.19 | -68.5 |  |  | keep collecting (27/30) |
| rlm | total | 14-8 | 63.6 | 48.3 | 15.3 | +4.71 | 21.4 |  |  | keep collecting (22/30) |
| rlm_ratio | moneyline | 3-12 | 20.0 | 29.2 | -9.2 | -7.86 | -52.4 |  |  | keep collecting (15/30) |
| rlm_ratio | spread | 0-10 | 0.0 | 43.3 | -43.3 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | keep collecting (5/30) |
| money_level | moneyline | 58-14 | 80.6 | 68.6 | 11.9 | +14.9 | 20.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 40-30-1 | 57.1 | 54.8 | 2.4 | +6.01 | 8.5 |  |  | no edge shown yet |
| money_level | total | 38-34 | 52.8 | 51.5 | 1.2 | +0.79 | 1.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 28-38 | 42.4 | 44.9 | -2.5 | -11.1 | -16.8 |  |  | DROP: below break-even |
| sharp_gap | spread | 27-40-1 | 40.3 | 48.8 | -8.5 | -15.59 | -22.9 |  |  | DROP: below break-even |
| sharp_gap | total | 34-35 | 49.3 | 50.2 | -0.9 | -4.04 | -5.9 |  |  | no edge shown yet |
| money_moving | moneyline | 28-33 | 45.9 | 46.5 | -0.6 | -7.63 | -12.5 |  |  | no edge shown yet |
| money_moving | spread | 19-38-1 | 33.3 | 47.5 | -14.1 | -20.77 | -35.8 |  |  | DROP: below break-even |
| money_moving | total | 32-30 | 51.6 | 50.3 | 1.3 | -1.0 | -1.6 |  |  | no edge shown yet |
| pin_value | moneyline | 5-15 | 25.0 | 28.4 | -3.4 | -6.22 | -31.1 |  |  | keep collecting (20/30) |
| pin_value | spread | 24-7 | 77.4 | 52.5 | 24.9 | +14.02 | 45.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 21-17 | 55.3 | 50.1 | 5.2 | +1.39 | 3.6 |  |  | no edge shown yet |
| pin_value | tt_away | 19-26 | 42.2 | 49.9 | -7.7 | -9.4 | -20.9 |  |  | no edge shown yet |
| pin_value | tt_home | 26-23 | 53.1 | 50.0 | 3.0 | -1.01 | -2.1 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 74.0 | -24.0 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 55.6 | 44.4 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 23-50 | 31.5 | 28.7 | 2.9 | -13.95 | -19.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 7-5-1 | 58.3 | 53.7 | 4.6 | +0.83 | 6.4 |  |  | keep collecting (12/30) |
| consensus_gap+money_level | moneyline | 10-2 | 83.3 | 42.0 | 41.3 | +8.92 | 74.4 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 32.9 | -18.6 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 74.0 | -24.0 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 26.0 | -9.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 13-29 | 31.0 | 29.5 | 1.5 | -8.94 | -21.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 21-7 | 75.0 | 65.4 | 9.6 | +6.88 | 24.6 |  |  | keep collecting (28/30) |
| consensus_gap+follow_move | moneyline | 7-24 | 22.6 | 29.1 | -6.5 | -14.94 | -48.2 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 5-23 | 17.9 | 26.0 | -8.2 | -15.48 | -55.3 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 3-22 | 12.0 | 26.0 | -14.0 | -17.38 | -69.5 |  |  | keep collecting (25/30) |
| follow_move+rlm | moneyline | 5-27 | 15.6 | 29.0 | -13.4 | -19.48 | -60.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 3-25 | 10.7 | 27.7 | -17.0 | -20.38 | -72.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 3-25 | 10.7 | 27.7 | -17.0 | -20.38 | -72.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 4-15 | 21.1 | 26.0 | -5.0 | -6.67 | -35.1 |  |  | keep collecting (19/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 30.0 | -21.7 | -10.56 | -88.0 |  |  | keep collecting (12/30) |
| follow_move+money_level | moneyline | 20-8 | 71.4 | 70.5 | 0.9 | +0.03 | 0.1 |  |  | keep collecting (28/30) |
| follow_move+sharp_gap | moneyline | 9-16 | 36.0 | 45.2 | -9.2 | -8.89 | -35.6 |  |  | keep collecting (25/30) |
| follow_move+money_moving | moneyline | 11-20 | 35.5 | 47.7 | -12.2 | -11.56 | -37.3 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 3-15 | 16.7 | 31.4 | -14.7 | -10.86 | -60.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | moneyline | 1-13 | 7.1 | 29.5 | -22.3 | -11.76 | -84.0 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | moneyline | 10-23 | 30.3 | 27.5 | 2.8 | -5.5 | -16.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 6-18 | 25.0 | 28.0 | -3.0 | -10.81 | -45.0 |  |  | keep collecting (24/30) |
| money_moving+pin_move | moneyline | 9-14 | 39.1 | 46.9 | -7.7 | -8.1 | -35.2 |  |  | keep collecting (23/30) |
| money_moving+pin_value | moneyline | 3-9 | 25.0 | 30.0 | -5.0 | -3.79 | -31.6 |  |  | keep collecting (12/30) |
| pin_move+pin_value | moneyline | 2-10 | 16.7 | 30.0 | -13.4 | -8.59 | -71.6 |  |  | keep collecting (12/30) |
| consensus_gap+money_delta | moneyline | 7-7 | 50.0 | 26.0 | 24.0 | +4.81 | 34.4 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | moneyline | 2-12 | 14.3 | 26.0 | -11.7 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | moneyline | 3-10 | 23.1 | 26.0 | -3.0 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| follow_move+money_delta | moneyline | 3-7 | 30.0 | 35.6 | -5.6 | -2.86 | -28.6 |  |  | keep collecting (10/30) |
| follow_move+pin_rlm | moneyline | 2-11 | 15.4 | 29.7 | -14.3 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| follow_move+rlm_ratio | moneyline | 3-12 | 20.0 | 29.2 | -9.2 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-1 | 75.0 | 26.0 | 49.0 | +4.22 | 105.5 |  |  | keep collecting (4/30) |
| money_delta+money_moving | moneyline | 7-8 | 46.7 | 32.4 | 14.2 | +3.81 | 25.4 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | moneyline | 2-8 | 20.0 | 30.8 | -10.8 | -5.76 | -57.6 |  |  | keep collecting (10/30) |
| money_delta+rlm | moneyline | 3-7 | 30.0 | 35.6 | -5.6 | -2.86 | -28.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | moneyline | 3-6 | 33.3 | 31.4 | 2.0 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | moneyline | 7-9 | 43.8 | 32.0 | 11.7 | +2.81 | 17.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 22-7 | 75.9 | 65.7 | 10.2 | +7.01 | 24.2 |  |  | keep collecting (29/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 26.0 | -26.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 2-10 | 16.7 | 30.0 | -13.4 | -7.76 | -64.7 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 3-9 | 25.0 | 30.0 | -5.0 | -4.86 | -40.5 |  |  | keep collecting (12/30) |
| money_moving+sharp_gap | moneyline | 15-23 | 39.5 | 42.4 | -3.0 | -6.8 | -17.9 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 2-11 | 15.4 | 29.7 | -14.3 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 2-11 | 15.4 | 29.7 | -14.3 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| pin_rlm+sharp_gap | moneyline | 2-14 | 12.5 | 29.0 | -16.5 | -11.76 | -73.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-12 | 20.0 | 29.2 | -9.2 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-13 | 18.8 | 32.0 | -13.3 | -8.86 | -55.4 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 3-12 | 20.0 | 29.2 | -9.2 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 21-24 | 46.7 | 52.7 | -6.0 | -12.04 | -26.8 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 1-8 | 11.1 | 31.4 | -20.2 | -7.56 | -84.0 |  |  | keep collecting (9/30) |
| money_delta+pin_move | moneyline | 2-7 | 22.2 | 36.7 | -14.5 | -4.76 | -52.9 |  |  | keep collecting (9/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 26.0 | -26.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-5 | 16.7 | 34.0 | -17.4 | -3.76 | -62.7 |  |  | keep collecting (6/30) |
| pin_move+pin_rlm | moneyline | 2-12 | 14.3 | 29.5 | -15.2 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| pin_move+rlm | moneyline | 4-17 | 19.0 | 30.6 | -11.5 | -11.38 | -54.2 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 3-16 | 15.8 | 28.6 | -12.8 | -11.38 | -59.9 |  |  | keep collecting (19/30) |
| pin_move+rlm_ratio | moneyline | 2-9 | 18.2 | 30.4 | -12.2 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| pin_move+sharp_gap | moneyline | 6-14 | 30.0 | 40.4 | -10.4 | -9.81 | -49.1 |  |  | keep collecting (20/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 26.0 | -26.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | moneyline | 1-9 | 10.0 | 26.0 | -16.0 | -7.76 | -77.6 |  |  | keep collecting (10/30) |
| pin_value+rlm | moneyline | 0-7 | 0.0 | 26.0 | -26.0 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 0-7 | 0.0 | 26.0 | -26.0 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 26.0 | -26.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-10 | 9.1 | 26.0 | -16.9 | -8.76 | -79.6 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | moneyline | 1-11 | 8.3 | 30.0 | -21.7 | -9.76 | -81.3 |  |  | keep collecting (12/30) |
| money_level+pin_move | moneyline | 17-5 | 77.3 | 71.8 | 5.5 | +1.34 | 6.1 |  |  | keep collecting (22/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.0 | 24.7 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 26.0 | -26.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 4-23-1 | 14.8 | 47.1 | -32.3 | -19.19 | -68.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-20-1 | 16.7 | 47.2 | -30.6 | -16.19 | -64.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-10 | 0.0 | 43.3 | -43.3 | -10.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 14-26 | 35.0 | 51.7 | -16.7 | -13.11 | -32.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+pin_value | spread | 16-5 | 76.2 | 53.7 | 22.5 | +9.21 | 43.9 |  |  | keep collecting (21/30) |
| rlm+rlm_quiet | spread | 4-19-1 | 17.4 | 46.6 | -29.2 | -15.19 | -63.3 |  |  | keep collecting (23/30) |
| rlm+rlm_ratio | spread | 0-10 | 0.0 | 43.3 | -43.3 | -10.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-16 | 11.1 | 46.3 | -35.2 | -14.1 | -78.3 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | spread | 0-7 | 0.0 | 42.1 | -42.1 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| rlm_quiet+sharp_gap | spread | 2-12 | 14.3 | 45.2 | -31.0 | -10.1 | -72.1 |  |  | keep collecting (14/30) |
| rlm_ratio+sharp_gap | spread | 0-10 | 0.0 | 43.3 | -43.3 | -10.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 15-17 | 46.9 | 57.6 | -10.8 | -3.2 | -10.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 7-1 | 87.5 | 58.3 | 29.2 | +5.19 | 64.9 |  |  | keep collecting (8/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 61.1 | 38.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.1 | 38.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-18-1 | 45.5 | 53.7 | -8.2 | -4.58 | -13.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 1-2-1 | 33.3 | 46.3 | -13.0 | -1.17 | -29.2 |  |  | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 53.7 | 46.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 10-3 | 76.9 | 52.6 | 24.4 | +5.74 | 44.1 |  |  | keep collecting (13/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 38.9 | 61.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-2 | 33.3 | 53.7 | -20.4 | -1.22 | -40.6 |  |  | keep collecting (3/30) |
| consensus_gap+pin_value | spread | 4-1 | 80.0 | 52.2 | 27.8 | +2.32 | 46.3 |  |  | keep collecting (5/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.8 | 22.2 | +3.21 | 40.1 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 11-25 | 30.6 | 52.5 | -21.9 | -14.79 | -41.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 11-14 | 44.0 | 54.0 | -10.0 | -4.05 | -16.2 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | spread | 13-27 | 32.5 | 47.8 | -15.3 | -15.1 | -37.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+rlm_quiet | spread | 2-16 | 11.1 | 47.5 | -36.4 | -14.1 | -78.3 |  |  | keep collecting (18/30) |
| money_delta+money_moving | spread | 4-17 | 19.0 | 42.1 | -23.0 | -13.35 | -63.6 |  |  | keep collecting (21/30) |
| money_delta+sharp_gap | spread | 4-16 | 20.0 | 42.2 | -22.2 | -12.35 | -61.8 |  |  | keep collecting (20/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 43.3 | -23.3 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 38.9 | -5.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 38.9 | 11.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 38.9 | -5.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 38.9 | 1.1 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 7-22-1 | 24.1 | 50.4 | -26.2 | -15.4 | -51.3 |  |  | keep collecting (29/30) |
| money_moving+pin_move | spread | 5-17 | 22.7 | 49.0 | -26.3 | -12.31 | -55.9 |  |  | keep collecting (22/30) |
| money_moving+rlm | spread | 1-15-1 | 6.2 | 45.8 | -39.6 | -14.05 | -82.6 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | spread | 1-11-1 | 8.3 | 44.4 | -36.1 | -10.05 | -77.3 |  |  | keep collecting (12/30) |
| pin_move+rlm | spread | 2-18 | 10.0 | 47.8 | -37.8 | -16.1 | -80.5 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | spread | 9-18 | 33.3 | 50.4 | -17.1 | -9.67 | -35.8 |  |  | keep collecting (27/30) |
| follow_move+money_delta | spread | 1-10 | 9.1 | 44.9 | -35.9 | -9.0 | -81.8 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-8 | 20.0 | 45.6 | -25.6 | -6.17 | -61.7 |  |  | keep collecting (10/30) |
| money_delta+pin_rlm | spread | 0-4 | 0.0 | 44.4 | -44.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+rlm | spread | 0-9 | 0.0 | 46.3 | -46.3 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | spread | 0-5 | 0.0 | 43.3 | -43.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_level+pin_move | spread | 8-9 | 47.1 | 57.2 | -10.1 | -1.69 | -10.0 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 0-8 | 0.0 | 41.7 | -41.7 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+rlm | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-6 | 0.0 | 42.6 | -42.6 | -6.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 0-5 | 0.0 | 43.3 | -43.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 0-1 | 0.0 | 61.1 | -61.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 61.1 | -61.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 61.1 | -61.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 61.1 | -61.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 38.9 | 61.1 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.52 | 25.3 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 61.1 | 38.9 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 3-2-1 | 60.0 | 61.1 | -1.1 | +0.54 | 8.9 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 0-4 | 0.0 | 38.9 | -38.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+sharp_gap | total | 21-19 | 52.5 | 51.5 | 1.0 | +0.14 | 0.4 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 47.9 | 52.1 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 12-9 | 57.1 | 50.3 | 6.8 | +1.56 | 7.4 |  |  | keep collecting (21/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 47.9 | -14.6 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 10-7 | 58.8 | 51.8 | 7.0 | +1.84 | 10.8 |  |  | keep collecting (17/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 47.9 | -47.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 19-18 | 51.4 | 50.3 | 1.1 | -0.85 | -2.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 18-13 | 58.1 | 51.9 | 6.1 | +3.35 | 10.8 |  |  | no edge shown yet |
| money_level+pin_move | total | 18-7 | 72.0 | 51.6 | 20.4 | +9.41 | 37.6 |  |  | keep collecting (25/30) |
| money_moving+pin_move | total | 21-11 | 65.6 | 50.1 | 15.5 | +7.93 | 24.8 |  |  | no edge shown yet |
| money_moving+pin_value | total | 10-9 | 52.6 | 50.5 | 2.1 | -0.21 | -1.1 |  |  | keep collecting (19/30) |
| pin_move+pin_value | total | 14-9 | 60.9 | 50.1 | 10.8 | +3.35 | 14.6 |  |  | keep collecting (23/30) |
| pin_move+sharp_gap | total | 20-12 | 62.5 | 50.0 | 12.5 | +6.1 | 19.1 |  |  | no edge shown yet |
| money_delta+money_level | total | 1-0 | 100.0 | 52.1 | 47.9 | +0.91 | 90.9 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 8-10 | 44.4 | 48.9 | -4.4 | -2.64 | -14.7 |  |  | keep collecting (18/30) |
| money_delta+sharp_gap | total | 6-9 | 40.0 | 48.8 | -8.8 | -3.46 | -23.0 |  |  | keep collecting (15/30) |
| follow_move+money_delta | total | 5-4 | 55.6 | 47.9 | 7.6 | +0.55 | 6.1 |  |  | keep collecting (9/30) |
| follow_move+money_moving | total | 13-8 | 61.9 | 49.7 | 12.2 | +3.88 | 18.5 |  |  | keep collecting (21/30) |
| follow_move+pin_move | total | 28-13 | 68.3 | 49.7 | 18.5 | +12.57 | 30.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 8-5 | 61.5 | 49.5 | 12.0 | +2.12 | 16.3 |  |  | keep collecting (13/30) |
| follow_move+rlm | total | 14-8 | 63.6 | 48.3 | 15.3 | +4.71 | 21.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-7 | 65.0 | 48.4 | 16.6 | +4.8 | 24.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 15-10 | 60.0 | 49.4 | 10.6 | +3.65 | 14.6 |  |  | keep collecting (25/30) |
| money_delta+pin_move | total | 6-6 | 50.0 | 48.3 | 1.7 | -0.59 | -4.9 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | total | 2-1 | 66.7 | 47.9 | 18.7 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 49.1 | -20.5 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| money_delta+rlm | total | 5-3 | 62.5 | 47.9 | 14.6 | +1.55 | 19.3 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 4-2 | 66.7 | 47.9 | 18.7 | +1.64 | 27.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | total | 2-1 | 66.7 | 47.9 | 18.7 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 7-4 | 63.6 | 48.3 | 15.3 | +2.29 | 20.8 |  |  | keep collecting (11/30) |
| money_moving+rlm_quiet | total | 6-3 | 66.7 | 48.4 | 18.3 | +2.38 | 26.4 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 14-7 | 66.7 | 48.3 | 18.3 | +5.71 | 27.2 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | total | 13-6 | 68.4 | 48.4 | 20.0 | +5.8 | 30.5 |  |  | keep collecting (19/30) |
| pin_move+rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 47.9 | 18.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 47.9 | 27.1 | +1.65 | 41.2 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 48.5 | 1.5 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 48.5 | 1.5 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 47.9 | 18.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 13-7 | 65.0 | 48.4 | 16.6 | +4.8 | 24.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 8-5 | 61.5 | 47.9 | 13.6 | +2.19 | 16.8 |  |  | keep collecting (13/30) |
| rlm_quiet+rlm_ratio | total | 3-1 | 75.0 | 47.9 | 27.1 | +1.65 | 41.2 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | total | 7-4 | 63.6 | 47.9 | 15.7 | +2.28 | 20.7 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 4-1 | 80.0 | 47.9 | 32.1 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 14-5 | 73.7 | 51.4 | 22.3 | +7.87 | 41.4 |  |  | keep collecting (19/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 50.7 | 49.3 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 50.7 | -0.7 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 2-0 | 100.0 | 50.7 | 49.3 | +1.81 | 90.5 |  |  | keep collecting (2/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 50.7 | 49.3 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 20-52-1 | 27.8 | -12.2 | -43.5 |  |
| rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 7.4 | -0.3 |  |
| rlm_quiet | close | pin $50k+ | 9-42-1 | 17.6 | -20.2 | -61.0 |  |
| pin_move | close | 40k+ bets | 73-74 | 49.7 | -1.0 | -10.0 |  |
| pin_move | close | pin $10-50k | 33-17 | 66.0 | 15.0 | 22.2 |  |
| pin_move | close | pin $50k+ | 38-56 | 40.4 | -10.1 | -28.3 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 16.0 | 24.4 |  |
| money_delta | close | 40k+ bets | 22-43 | 33.8 | -7.8 | -26.9 |  |
| money_delta | close | pin $10-50k | 7-13 | 35.0 | -12.7 | -33.0 |  |
| money_delta | close | pin $50k+ | 15-30 | 33.3 | -5.7 | -24.2 |  |
| pin_rlm | close | 40k+ bets | 6-21 | 22.2 | -13.3 | -56.3 |  |
| pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_rlm | close | pin $50k+ | 2-19 | 9.5 | -23.5 | -79.8 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -11.2 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -17.5 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -9.0 | -29.7 |  |
| follow_move | close | 40k+ bets | 117-123-1 | 48.8 | -2.0 | -10.0 |  |
| follow_move | close | pin $10-50k | 28-16 | 63.6 | 13.4 | 15.7 |  |
| follow_move | close | pin $50k+ | 49-75-1 | 39.5 | -11.7 | -27.6 |  |
| follow_move | close | pin limit <$10k | 40-32 | 55.6 | 5.4 | 4.8 |  |
| rlm | close | 40k+ bets | 23-58-1 | 28.4 | -11.9 | -41.4 |  |
| rlm | close | pin $10-50k | 12-11 | 52.2 | 6.9 | -0.7 |  |
| rlm | close | pin $50k+ | 11-47-1 | 19.0 | -19.4 | -57.3 |  |
| rlm_ratio | close | 40k+ bets | 7-23 | 23.3 | -13.7 | -51.0 |  |
| rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| rlm_ratio | close | pin $50k+ | 3-21 | 12.5 | -22.7 | -70.2 |  |
| money_level | close | 40k+ bets | 136-78-1 | 63.6 | 5.2 | 10.1 |  |
| money_level | close | pin $10-50k | 42-30 | 58.3 | 4.2 | 4.1 |  |
| money_level | close | pin $50k+ | 94-48-1 | 66.2 | 5.7 | 13.1 |  |
| sharp_gap | close | 40k+ bets | 89-113-1 | 44.1 | -4.0 | -15.1 |  |
| sharp_gap | close | pin $10-50k | 32-35 | 47.8 | -2.5 | -11.5 |  |
| sharp_gap | close | pin $50k+ | 57-78-1 | 42.2 | -4.7 | -16.9 |  |
| money_moving | close | 40k+ bets | 79-101-1 | 43.9 | -4.2 | -16.2 |  |
| money_moving | close | pin $10-50k | 29-33 | 46.8 | -3.1 | -13.8 |  |
| money_moving | close | pin $50k+ | 50-68-1 | 42.4 | -4.8 | -17.5 |  |
| pin_value | close | 40k+ bets | 95-88 | 51.9 | 3.8 | -0.7 |  |
| pin_value | close | pin $10-50k | 20-18 | 52.6 | 4.5 | -1.3 |  |
| pin_value | close | pin $50k+ | 30-21 | 58.8 | 14.3 | 18.9 |  |
| pin_value | close | pin limit <$10k | 45-49 | 47.9 | -2.1 | -11.1 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 21.6 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 21.6 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 30-55-1 | 35.3 | 3.1 | -15.2 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -19.5 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 29-48-1 | 37.7 | 5.5 | -8.2 |  |
| follow_move+rlm | close | 40k+ bets | 23-58-1 | 28.4 | -11.9 | -41.4 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 20-52-1 | 27.8 | -12.2 | -43.5 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 7-23 | 23.3 | -13.7 | -51.0 |  |
| follow_move+sharp_gap | close | 40k+ bets | 38-52 | 42.2 | -7.0 | -20.4 |  |
| money_level+pin_value | close | 40k+ bets | 28-13 | 68.3 | 16.2 | 28.3 |  |
| rlm+rlm_quiet | close | 40k+ bets | 20-51-1 | 28.2 | -11.5 | -42.7 |  |
| rlm+rlm_ratio | close | 40k+ bets | 7-23 | 23.3 | -13.7 | -51.0 |  |
| rlm+sharp_gap | close | 40k+ bets | 13-34 | 27.7 | -14.2 | -44.2 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 4-18 | 18.2 | -16.9 | -64.1 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 10-27 | 27.0 | -14.1 | -47.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 7-23 | 23.3 | -13.7 | -51.0 |  |
| money_level+sharp_gap | close | 40k+ bets | 57-44-1 | 56.4 | 0.3 | 2.4 |  |
| consensus_gap+money_level | close | 40k+ bets | 13-4-1 | 76.5 | 28.8 | 52.6 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -11.2 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 49-30 | 62.0 | 1.3 | 5.9 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -3.0 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -9.4 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 14-31-1 | 31.1 | 0.5 | -22.0 |  |
| follow_move+pin_value | close | 40k+ bets | 18-14 | 56.2 | 9.6 | 4.9 |  |
| pin_value+rlm | close | 40k+ bets | 5-11 | 31.2 | -8.2 | -41.3 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 5-11 | 31.2 | -8.2 | -41.3 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | 0.0 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 23-23 | 50.0 | 4.4 | -7.1 |  |
| consensus_gap+follow_move | close | 40k+ bets | 7-25 | 21.9 | -8.2 | -49.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 5-24 | 17.2 | -10.0 | -56.8 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 3-23 | 11.5 | -15.8 | -70.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 8-16 | 33.3 | 1.8 | -18.1 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 46.3 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 61.1 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 11-25 | 30.6 | 0.9 | -18.7 |  |
| money_moving+pin_value | close | 40k+ bets | 19-20 | 48.7 | 4.0 | -2.0 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -19.4 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 47-68 | 40.9 | -5.9 | -19.8 |  |
| follow_move+money_moving | close | 40k+ bets | 31-50-1 | 38.3 | -10.9 | -28.1 |  |
| money_moving+rlm | close | 40k+ bets | 11-34-1 | 24.4 | -16.2 | -49.2 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 8-27-1 | 22.9 | -16.6 | -54.0 |  |
| money_level+money_moving | close | 40k+ bets | 51-34 | 60.0 | 2.8 | 7.4 |  |
| money_level+pin_move | close | 40k+ bets | 43-21 | 67.2 | 7.2 | 14.1 |  |
| money_moving+pin_move | close | 40k+ bets | 35-42 | 45.5 | -3.4 | -16.2 |  |
| pin_move+pin_value | close | 40k+ bets | 21-21 | 50.0 | 5.6 | -6.7 |  |
| pin_move+sharp_gap | close | 40k+ bets | 35-44 | 44.3 | -3.4 | -16.9 |  |
| consensus_gap+pin_move | close | 40k+ bets | 6-19 | 24.0 | -5.3 | -47.2 |  |
| consensus_gap+money_delta | close | 40k+ bets | 7-7 | 50.0 | 24.0 | 34.4 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 2-12 | 14.3 | -11.7 | -69.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 3-10 | 23.1 | -3.0 | -45.1 |  |
| follow_move+money_delta | close | 40k+ bets | 9-21 | 30.0 | -12.7 | -37.7 |  |
| follow_move+pin_rlm | close | 40k+ bets | 6-18 | 25.0 | -11.7 | -50.8 |  |
| money_delta+money_level | close | 40k+ bets | 5-5 | 50.0 | 12.7 | 20.0 |  |
| money_delta+money_moving | close | 40k+ bets | 19-35 | 35.2 | -6.5 | -22.6 |  |
| money_delta+pin_rlm | close | 40k+ bets | 4-13 | 23.5 | -13.5 | -52.6 |  |
| money_delta+rlm | close | 40k+ bets | 8-19 | 29.6 | -13.2 | -38.2 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 5-12 | 29.4 | -8.4 | -35.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 17-34 | 33.3 | -7.6 | -25.5 |  |
| money_level+pin_rlm | close | 40k+ bets | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_level+rlm | close | 40k+ bets | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_level+rlm_ratio | close | 40k+ bets | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_moving+pin_rlm | close | 40k+ bets | 6-17 | 26.1 | -11.1 | -48.7 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 7-18 | 28.0 | -9.3 | -41.2 |  |
| pin_rlm+rlm | close | 40k+ bets | 6-18 | 25.0 | -11.7 | -50.8 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 6-18 | 25.0 | -11.7 | -50.8 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 6-21 | 22.2 | -13.3 | -56.3 |  |
| follow_move+pin_move | close | 40k+ bets | 62-63 | 49.6 | -2.0 | -10.8 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 18-38 | 32.1 | -9.2 | -35.1 |  |
| money_delta+pin_move | close | 40k+ bets | 10-21 | 32.3 | -11.8 | -37.2 |  |
| money_delta+pin_value | close | 40k+ bets | 3-8 | 27.3 | -14.6 | -49.1 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 5-12 | 29.4 | -12.3 | -41.9 |  |
| pin_move+pin_rlm | close | 40k+ bets | 6-19 | 24.0 | -12.3 | -52.8 |  |
| pin_move+rlm | close | 40k+ bets | 20-42 | 32.3 | -9.9 | -35.1 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 6-16 | 27.3 | -10.4 | -46.4 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-7 | 22.2 | -11.1 | -58.4 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 4-14 | 22.2 | -11.5 | -56.2 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -6.8 | -46.6 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -13.7 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 11.1 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -26.0 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -26.0 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 21-17 | 55.3 | 1.8 | 1.0 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 52.1 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 12-11 | 52.2 | 4.0 | -1.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -17.5 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 10-5 | 66.7 | 14.9 | 25.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -26.0 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 16-4 | 80.0 | 24.0 | 40.4 |  |
| follow_move+sharp_gap | close | pin $10-50k | 14-11 | 56.0 | 5.5 | 2.3 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.0 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 16-20 | 44.4 | -5.2 | -16.6 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 26.0 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -13.0 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 13-10 | 56.5 | 6.8 | 3.4 |  |
| follow_move+rlm | close | pin $10-50k | 12-11 | 52.2 | 6.9 | -0.7 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 7.4 | -0.3 |  |
| money_moving+rlm | close | pin $10-50k | 7-6 | 53.8 | 9.0 | 2.2 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 6-5 | 54.5 | 10.2 | 3.4 |  |
| rlm+rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 7.4 | -0.3 |  |
| money_level+money_moving | close | pin $10-50k | 17-12 | 58.6 | 4.3 | 5.7 |  |
| money_level+pin_move | close | pin $10-50k | 18-6 | 75.0 | 20.5 | 35.9 |  |
| money_moving+pin_move | close | pin $10-50k | 19-12 | 61.3 | 10.4 | 13.1 |  |
| money_moving+pin_value | close | pin $10-50k | 9-9 | 50.0 | 0.8 | -5.9 |  |
| pin_move+pin_value | close | pin $10-50k | 13-9 | 59.1 | 10.1 | 11.3 |  |
| pin_move+sharp_gap | close | pin $10-50k | 17-13 | 56.7 | 6.7 | 6.8 |  |
| money_delta+money_level | close | pin $10-50k | 1-0 | 100.0 | 47.9 | 90.9 |  |
| money_delta+money_moving | close | pin $10-50k | 6-11 | 35.3 | -12.3 | -32.4 |  |
| money_delta+sharp_gap | close | pin $10-50k | 5-9 | 35.7 | -11.5 | -31.8 |  |
| follow_move+money_delta | close | pin $10-50k | 5-5 | 50.0 | 4.2 | -4.5 |  |
| follow_move+pin_move | close | pin $10-50k | 27-13 | 67.5 | 16.6 | 24.6 |  |
| follow_move+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| follow_move+pin_value | close | pin $10-50k | 8-5 | 61.5 | 14.0 | 16.3 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| money_delta+pin_move | close | pin $10-50k | 5-7 | 41.7 | -4.8 | -20.5 |  |
| money_delta+pin_rlm | close | pin $10-50k | 2-2 | 50.0 | 7.5 | -4.5 |  |
| money_delta+pin_value | close | pin $10-50k | 1-6 | 14.3 | -31.7 | -72.7 |  |
| money_delta+rlm | close | pin $10-50k | 5-4 | 55.6 | 10.0 | 6.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 12.3 | 9.1 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 7.5 | -4.5 |  |
| money_moving+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_move+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_move+rlm | close | pin $10-50k | 12-8 | 60.0 | 12.9 | 14.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 11-7 | 61.1 | 14.2 | 16.3 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 7.5 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 3-2 | 60.0 | 16.4 | 13.0 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | -1.5 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | -1.5 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 7.5 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| rlm+sharp_gap | close | pin $10-50k | 7-6 | 53.8 | 7.6 | 1.9 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 16.4 | 13.0 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 6-5 | 54.5 | 8.6 | 3.1 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 4-2 | 66.7 | 22.4 | 26.0 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 |  |
| follow_move+rlm | close | pin $50k+ | 11-47-1 | 19.0 | -19.4 | -57.3 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 9-42-1 | 17.6 | -20.2 | -61.0 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 3-21 | 12.5 | -22.7 | -70.2 |  |
| follow_move+sharp_gap | close | pin $50k+ | 24-41 | 36.9 | -11.9 | -29.1 |  |
| money_level+pin_value | close | pin $50k+ | 18-8 | 69.2 | 17.0 | 29.9 |  |
| rlm+rlm_quiet | close | pin $50k+ | 9-41-1 | 18.0 | -19.4 | -60.2 |  |
| rlm+rlm_ratio | close | pin $50k+ | 3-21 | 12.5 | -22.7 | -70.2 |  |
| rlm+sharp_gap | close | pin $50k+ | 6-28 | 17.6 | -22.6 | -61.8 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 1-16 | 5.9 | -26.7 | -86.8 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 4-22 | 15.4 | -23.7 | -68.9 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 3-21 | 12.5 | -22.7 | -70.2 |  |
| consensus_gap+money_level | close | pin $50k+ | 12-4-1 | 75.0 | 29.0 | 54.0 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -9.0 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 33-26 | 55.9 | -6.4 | -5.7 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -3.0 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -6.0 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 13-28-1 | 31.7 | 1.9 | -17.6 |  |
| follow_move+pin_value | close | pin $50k+ | 8-9 | 47.1 | 1.5 | -13.9 |  |
| pin_value+rlm | close | pin $50k+ | 1-6 | 14.3 | -16.8 | -73.3 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 1-6 | 14.3 | -16.8 | -73.3 |  |
| money_level+sharp_gap | close | pin $50k+ | 36-27-1 | 57.1 | -0.5 | 3.2 |  |
| consensus_gap+follow_move | close | pin $50k+ | 7-23 | 23.3 | -7.1 | -46.5 |  |
| consensus_gap+rlm | close | pin $50k+ | 5-22 | 18.5 | -8.8 | -53.6 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 3-21 | 12.5 | -15.0 | -68.2 |  |
| consensus_gap+pin_value | close | pin $50k+ | 8-13 | 38.1 | 5.8 | -6.4 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -26.0 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 11-12 | 47.8 | 4.7 | -12.3 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 46.3 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 61.1 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 11-22 | 33.3 | 3.3 | -11.3 |  |
| money_moving+pin_value | close | pin $50k+ | 10-11 | 47.6 | 6.8 | 1.3 |  |
| consensus_gap+pin_move | close | pin $50k+ | 6-18 | 25.0 | -4.5 | -45.0 |  |
| money_moving+pin_move | close | pin $50k+ | 16-30 | 34.8 | -12.6 | -36.0 |  |
| pin_move+pin_value | close | pin $50k+ | 7-12 | 36.8 | -1.8 | -32.7 |  |
| consensus_gap+money_delta | close | pin $50k+ | 7-6 | 53.8 | 27.8 | 44.7 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 2-11 | 15.4 | -10.6 | -67.4 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 3-9 | 25.0 | -1.0 | -40.5 |  |
| follow_move+money_delta | close | pin $50k+ | 4-16 | 20.0 | -21.2 | -54.3 |  |
| follow_move+money_moving | close | pin $50k+ | 18-40-1 | 31.0 | -17.9 | -40.4 |  |
| follow_move+pin_rlm | close | pin $50k+ | 2-16 | 11.1 | -23.1 | -76.4 |  |
| money_delta+money_level | close | pin $50k+ | 4-5 | 44.4 | 8.8 | 12.1 |  |
| money_delta+money_moving | close | pin $50k+ | 13-24 | 35.1 | -3.8 | -18.1 |  |
| money_delta+pin_rlm | close | pin $50k+ | 2-11 | 15.4 | -20.0 | -67.4 |  |
| money_delta+rlm | close | pin $50k+ | 3-15 | 16.7 | -24.8 | -60.3 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 3-10 | 23.1 | -13.3 | -45.1 |  |
| money_delta+sharp_gap | close | pin $50k+ | 12-25 | 32.4 | -6.1 | -23.1 |  |
| money_level+money_moving | close | pin $50k+ | 34-22 | 60.7 | 2.0 | 8.3 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -42.0 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 2-15 | 11.8 | -22.9 | -75.1 |  |
| money_moving+rlm | close | pin $50k+ | 4-28-1 | 12.5 | -26.4 | -69.4 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 3-16 | 15.8 | -19.3 | -62.4 |  |
| money_moving+sharp_gap | close | pin $50k+ | 31-48 | 39.2 | -6.3 | -21.2 |  |
| pin_rlm+rlm | close | pin $50k+ | 2-16 | 11.1 | -23.1 | -76.4 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 2-16 | 11.1 | -23.1 | -76.4 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 2-19 | 9.5 | -23.5 | -79.8 |  |
| follow_move+pin_move | close | pin $50k+ | 33-49 | 40.2 | -11.7 | -29.4 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 7-31 | 18.4 | -20.3 | -59.5 |  |
| money_delta+pin_move | close | pin $50k+ | 5-14 | 26.3 | -16.2 | -47.7 |  |
| money_delta+pin_value | close | pin $50k+ | 2-2 | 50.0 | 15.3 | -7.6 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 1-9 | 10.0 | -29.5 | -77.6 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 2-22-1 | 8.3 | -28.9 | -79.2 |  |
| pin_move+pin_rlm | close | pin $50k+ | 2-17 | 10.5 | -23.3 | -77.7 |  |
| pin_move+rlm | close | pin $50k+ | 8-34 | 19.0 | -20.8 | -58.6 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 2-14 | 12.5 | -22.7 | -73.5 |  |
| pin_move+sharp_gap | close | pin $50k+ | 18-31 | 36.7 | -9.6 | -31.4 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-5 | 0.0 | -26.0 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 1-12 | 7.7 | -22.3 | -82.8 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -26.0 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -13.7 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 11.1 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -10.7 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 25-15 | 62.5 | -0.8 | 1.1 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -26.0 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -26.0 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 16.0 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 2-0 | 100.0 | 49.3 | 90.5 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 49.3 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 4-11 | 26.7 | -20.3 | -49.4 | 0.07 |
| rlm_quiet | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -29.2 | 0.19 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.5 | -67.9 | -0.08 |
| pin_move | early | <10k bets | 25-25 | 50.0 | -8.9 | -15.5 | 0.67 |
| pin_move | early | pin $10-50k | 5-5 | 50.0 | -3.5 | -6.1 | -0.08 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -74.0 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 20-19 | 51.3 | -8.7 | -15.7 | 0.75 |
| pin_rlm | early | <10k bets | 2-7 | 22.2 | -6.2 | -55.2 | -0.86 |
| pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 7.3 | -30.7 | -0.93 |
| pin_rlm | early | pin limit <$10k | 1-5 | 16.7 | -13.0 | -67.5 | -0.82 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 24.0 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.9 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 15-33 | 31.2 | -3.4 | -31.0 | -0.51 |
| pre_move | early | pin $10-50k | 3-6 | 33.3 | -0.5 | -25.1 | -1.93 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -26.0 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 11-22 | 33.3 | -1.2 | -25.7 | -0.13 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 11.1 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 22-25-1 | 46.8 | -5.6 | -10.4 | -0.3 |
| follow_move | early | pin $10-50k | 11-11 | 50.0 | -3.0 | -4.8 | 0.0 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 20.4 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 7-10-1 | 41.2 | -11.6 | -20.6 | -0.67 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm | early | <10k bets | 3-10 | 23.1 | -21.7 | -55.7 | 0.04 |
| rlm | early | pin $10-50k | 2-4 | 33.3 | -13.0 | -36.1 | 0.17 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.5 | -67.9 | -0.08 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -8.0 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -12.0 | -19.9 | -0.06 |
| money_level | early | <10k bets | 116-61-1 | 65.5 | 6.7 | 12.3 | -0.25 |
| money_level | early | pin $10-50k | 26-22 | 54.2 | -2.8 | -0.6 | 0.02 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -2.3 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 74-35-1 | 67.9 | 8.4 | 13.2 | -0.49 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.6 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.5 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 89-72 | 55.3 | 7.5 | 5.1 | 0.06 |
| sharp_gap | early | pin $10-50k | 25-20 | 55.6 | 5.0 | 5.5 | -0.61 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -23.2 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 54-43 | 55.7 | 9.0 | 5.6 | 0.22 |
| money_moving | early | <10k bets | 16-9 | 64.0 | 11.8 | 17.0 | -0.07 |
| money_moving | early | pin $10-50k | 5-2 | 71.4 | 21.7 | 40.0 | -0.16 |
| money_moving | early | pin limit <$10k | 9-6 | 60.0 | 6.1 | 4.2 | 0.16 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -20.4 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 20.1 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 46-43 | 51.7 | 3.2 | -0.0 | 0.32 |
| pin_value | early | pin $10-50k | 13-4 | 76.5 | 20.6 | 60.7 | -0.05 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 53.7 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 35-43 | 44.9 | -2.1 | -16.2 | 0.37 |
| book_lag | early | <10k bets | 8-5 | 61.5 | 16.4 | 40.1 | -2.08 |
| book_lag | early | pin $10-50k | 4-2 | 66.7 | 26.8 | 79.2 | -1.87 |
| book_lag | early | pin limit <$10k | 2-2 | 50.0 | 3.2 | -18.6 | 0.02 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.4 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 20.8 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 27-51-1 | 34.6 | 0.9 | -20.7 | 0.64 |
| consensus_gap | early | pin $10-50k | 10-12 | 45.5 | 3.7 | 4.8 | 1.09 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 19.3 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 12-34-1 | 26.1 | -4.4 | -38.3 | 0.06 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.4 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -6.6 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 24.0 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 24.0 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 11.1 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -52.1 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -19.3 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 4.5 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.1 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.9 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -47.9 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.1 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 16-11-1 | 59.3 | 2.9 | 12.8 | -0.4 |
| follow_move+money_moving | early | <10k bets | 3-2 | 60.0 | 0.8 | 7.5 | -0.62 |
| follow_move+pin_value | early | <10k bets | 4-2 | 66.7 | 5.6 | 25.9 | 0.33 |
| follow_move+sharp_gap | early | <10k bets | 12-8 | 60.0 | 4.4 | 16.3 | -0.03 |
| money_level+money_moving | early | <10k bets | 11-3 | 78.6 | 19.8 | 38.8 | -0.51 |
| money_level+pin_value | early | <10k bets | 16-7 | 69.6 | 14.5 | 31.2 | 0.09 |
| money_level+sharp_gap | early | <10k bets | 63-29 | 68.5 | 12.6 | 24.4 | -0.08 |
| money_moving+pin_value | early | <10k bets | 5-2 | 71.4 | 23.6 | 36.6 | 1.0 |
| money_moving+sharp_gap | early | <10k bets | 8-3 | 72.7 | 22.1 | 36.6 | -0.06 |
| pin_value+sharp_gap | early | <10k bets | 18-12 | 60.0 | 12.8 | 13.2 | 0.61 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -16.1 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -26.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -26.0 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 3-10 | 23.1 | -21.7 | -55.7 | 0.04 |
| follow_move+rlm_quiet | early | <10k bets | 4-11 | 26.7 | -20.3 | -49.4 | 0.07 |
| rlm+rlm_quiet | early | <10k bets | 3-10 | 23.1 | -21.7 | -55.7 | 0.04 |
| pin_move+pin_value | early | <10k bets | 4-5 | 44.4 | -12.2 | -16.5 | 0.78 |
| consensus_gap+pin_move | early | <10k bets | 1-5 | 16.7 | -29.0 | -68.8 | 2.23 |
| consensus_gap+sharp_gap | early | <10k bets | 19-28 | 40.4 | 7.1 | -14.6 | 0.68 |
| pin_move+sharp_gap | early | <10k bets | 16-8 | 66.7 | 10.1 | 22.3 | 0.27 |
| consensus_gap+money_level | early | <10k bets | 12-4-1 | 75.0 | 20.8 | 33.4 | 0.92 |
| book_lag+consensus_gap | early | <10k bets | 4-3 | 57.1 | 24.3 | 55.6 | 0.53 |
| money_level+pre_move | early | <10k bets | 2-3 | 40.0 | -0.8 | -24.4 | -1.92 |
| pre_move+sharp_gap | early | <10k bets | 15-33 | 31.2 | -3.4 | -31.0 | -0.51 |
| consensus_gap+pin_value | early | <10k bets | 6-13 | 31.6 | -7.6 | -27.0 | 1.15 |
| money_level+pin_move | early | <10k bets | 23-11 | 67.6 | 4.3 | 13.0 | 0.76 |
| money_moving+pin_move | early | <10k bets | 1-0 | 100.0 | 61.1 | 95.2 | -2.0 |
| consensus_gap+pin_rlm | early | <10k bets | 1-7 | 12.5 | -13.5 | -74.0 | -1.09 |
| consensus_gap+pre_move | early | <10k bets | 6-22 | 21.4 | -4.6 | -44.2 | -0.44 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -26.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 2-7 | 22.2 | -6.2 | -55.2 | -0.86 |
| pin_rlm+sharp_gap | early | <10k bets | 2-7 | 22.2 | -6.2 | -55.2 | -0.86 |
| book_lag+money_level | early | <10k bets | 4-1 | 80.0 | 16.3 | 39.9 | -0.9 |
| book_lag+money_moving | early | <10k bets | 2-1 | 66.7 | 17.3 | 31.7 | -0.37 |
| book_lag+sharp_gap | early | <10k bets | 6-1 | 85.7 | 39.6 | 74.7 | -1.89 |
| money_moving+rlm_quiet | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 38.9 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 2-7 | 22.2 | -11.1 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | <10k bets | 2-1 | 66.7 | 36.4 | 31.7 | 2.63 |
| money_moving+pre_move | early | <10k bets | 2-1 | 66.7 | 33.3 | 34.4 | 1.63 |
| pin_rlm+pin_value | early | <10k bets | 0-2 | 0.0 | -26.0 | -100.0 | 0.9 |
| book_lag+pin_rlm | early | <10k bets | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| book_lag+pre_move | early | <10k bets | 3-0 | 100.0 | 74.0 | 120.7 | -4.4 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | <10k bets | 4-6 | 40.0 | -18.9 | -22.8 | -0.6 |
| money_moving+rlm | early | <10k bets | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| pin_move+rlm | early | <10k bets | 0-2 | 0.0 | -61.1 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 0-2 | 0.0 | -61.1 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 1-2 | 33.3 | 0.0 | -34.9 | 0.67 |
| pin_move+pre_move | early | <10k bets | 1-2 | 33.3 | 0.0 | -34.9 | 0.67 |
| book_lag+pin_move | early | <10k bets | 3-0 | 100.0 | 34.6 | 70.8 | -0.5 |
| book_lag+pin_value | early | <10k bets | 3-0 | 100.0 | 50.6 | 178.0 | 0.7 |
| money_level+pin_value | early | pin $10-50k | 9-2 | 81.8 | 23.6 | 54.8 | 0.09 |
| money_level+sharp_gap | early | pin $10-50k | 18-13 | 58.1 | 2.6 | 7.1 | -0.42 |
| pin_value+sharp_gap | early | pin $10-50k | 7-1 | 87.5 | 30.3 | 66.1 | 0.12 |
| money_level+pre_move | early | pin $10-50k | 0-2 | 0.0 | -43.4 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | pin $10-50k | 3-6 | 33.3 | -0.5 | -25.1 | -1.93 |
| consensus_gap+pre_move | early | pin $10-50k | 2-3 | 40.0 | 14.0 | -9.2 | -1.04 |
| consensus_gap+sharp_gap | early | pin $10-50k | 6-3 | 66.7 | 27.5 | 32.7 | -0.47 |
| follow_move+money_level | early | pin $10-50k | 7-5 | 58.3 | 2.8 | 11.7 | 0.08 |
| follow_move+money_moving | early | pin $10-50k | 2-0 | 100.0 | 38.9 | 90.6 | 0.0 |
| follow_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 38.9 | 88.9 | 0.25 |
| follow_move+sharp_gap | early | pin $10-50k | 7-4 | 63.6 | 8.6 | 21.9 | 0.09 |
| money_level+money_moving | early | pin $10-50k | 2-1 | 66.7 | 13.0 | 31.1 | -1.33 |
| money_moving+pin_value | early | pin $10-50k | 3-1 | 75.0 | 19.4 | 44.1 | 0.25 |
| money_moving+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 17.3 | 35.3 | -0.03 |
| book_lag+consensus_gap | early | pin $10-50k | 2-1 | 66.7 | 36.4 | 122.7 | 0.5 |
| money_level+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.0 | 4.3 | -0.09 |
| money_moving+pin_move | early | pin $10-50k | 1-0 | 100.0 | 61.1 | 95.2 | -2.0 |
| follow_move+rlm | early | pin $10-50k | 2-4 | 33.3 | -13.0 | -36.1 | 0.17 |
| follow_move+rlm_quiet | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -29.2 | 0.19 |
| rlm+rlm_quiet | early | pin $10-50k | 2-4 | 33.3 | -13.0 | -36.1 | 0.17 |
| book_lag+money_level | early | pin $10-50k | 1-1 | 50.0 | -11.1 | -6.5 | 0.0 |
| book_lag+money_moving | early | pin $10-50k | 1-1 | 50.0 | 6.4 | 4.0 | -0.05 |
| book_lag+sharp_gap | early | pin $10-50k | 3-1 | 75.0 | 31.4 | 53.8 | -2.7 |
| money_moving+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 38.9 | 83.3 | 0.0 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 38.9 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 5-2 | 71.4 | 11.7 | 32.0 | 1.97 |
| consensus_gap+pin_value | early | pin $10-50k | 4-2 | 66.7 | 15.1 | 68.9 | -0.23 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 2-0 | 100.0 | 74.0 | 114.0 | -5.4 |
| consensus_gap+money_moving | early | pin $10-50k | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 7.3 | -30.7 | -0.93 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 74.0 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-2 | 33.3 | 7.3 | -30.7 | -0.93 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-2 | 33.3 | 7.3 | -30.7 | -0.93 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 2-2 | 50.0 | -5.6 | -4.5 | -0.75 |
| pin_move+pin_value | early | pin $10-50k | 2-0 | 100.0 | 38.9 | 88.9 | 1.5 |
| pin_move+sharp_gap | early | pin $10-50k | 4-2 | 66.7 | 13.0 | 23.9 | -1.93 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 38.9 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 1-0 | 100.0 | 38.9 | 87.0 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 2-0 | 100.0 | 56.4 | 223.5 | 0.55 |
| consensus_gap+pin_move | early | pin $10-50k | 0-2 | 0.0 | -50.0 | -100.0 | 6.4 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -26.0 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 20.4 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -28.8 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -16.1 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 38.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -26.0 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -26.0 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -74.0 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -74.0 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 7-6 | 53.8 | 1.7 | 1.1 | 0.08 |
| money_level+sharp_gap | early | pin limit <$10k | 38-15 | 71.7 | 15.9 | 29.2 | -0.12 |
| pin_value+sharp_gap | early | pin limit <$10k | 11-12 | 47.8 | 4.0 | -10.1 | 0.76 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.6 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -26.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -26.0 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.5 | -67.9 | -0.08 |
| follow_move+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.5 | -67.9 | -0.08 |
| rlm+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.5 | -67.9 | -0.08 |
| pin_move+pin_value | early | pin limit <$10k | 2-5 | 28.6 | -26.8 | -46.6 | 0.57 |
| consensus_gap+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -18.6 | -53.2 | 0.15 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 9-22 | 29.0 | -2.8 | -36.0 | 0.31 |
| money_level+money_moving | early | pin limit <$10k | 8-2 | 80.0 | 20.0 | 36.3 | -0.21 |
| pin_move+sharp_gap | early | pin limit <$10k | 12-5 | 70.6 | 14.0 | 29.0 | 0.74 |
| follow_move+money_level | early | pin limit <$10k | 6-4-1 | 60.0 | 0.7 | 12.5 | -1.05 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -17.5 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 19.8 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 8.8 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 11-22 | 33.3 | -1.2 | -25.7 | -0.13 |
| consensus_gap+pin_value | early | pin limit <$10k | 2-11 | 15.4 | -18.0 | -71.2 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 4-2 | 66.7 | 16.7 | 19.0 | 0.4 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 0-5 | 0.0 | -26.0 | -100.0 | -1.18 |
| consensus_gap+pre_move | early | pin limit <$10k | 4-16 | 20.0 | -6.0 | -44.0 | -0.41 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -26.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 1-5 | 16.7 | -13.0 | -67.5 | -0.82 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 1-5 | 16.7 | -13.0 | -67.5 | -0.82 |
| money_moving+pin_value | early | pin limit <$10k | 2-1 | 66.7 | 29.0 | 26.5 | 2.0 |
| pin_value+pre_move | early | pin limit <$10k | 2-7 | 22.2 | -11.1 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 17.5 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 0-1 | 0.0 | -26.0 | -100.0 | 5.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 4-3 | 57.1 | -0.8 | 12.2 | 0.14 |
| pin_rlm+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -26.0 | -100.0 | 0.9 |
| money_level+pin_move | early | pin limit <$10k | 18-6 | 75.0 | 9.5 | 21.0 | 0.88 |
| book_lag+consensus_gap | early | pin limit <$10k | 1-2 | 33.3 | -4.4 | -37.7 | 1.53 |
| follow_move+pin_move | early | pin limit <$10k | 2-4 | 33.3 | -27.8 | -34.9 | -0.5 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -61.1 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 0-2 | 0.0 | -61.1 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | pin limit <$10k | 0-2 | 0.0 | -61.1 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | pin limit <$10k | 1-1 | 50.0 | 13.0 | -2.4 | 1.0 |
| pin_move+pre_move | early | pin limit <$10k | 1-1 | 50.0 | 13.0 | -2.4 | 1.0 |
| book_lag+money_level | early | pin limit <$10k | 2-0 | 100.0 | 32.5 | 62.7 | -1.75 |
| book_lag+pin_move | early | pin limit <$10k | 2-0 | 100.0 | 32.5 | 62.7 | -1.75 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 38.9 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 38.9 | 87.0 | 1.0 |
