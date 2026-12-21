# NFL scorecard

Generated 2026-12-21 00:41 UTC. 114 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 71 on or after it (forward).**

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
this sample ran **56.6% favourites** (n=113)
**55.3% overs** (n=114) and **70.8% moneyline favourites** (n=113) and **51.3% team-total overs** (n=228).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=71 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-9 | 43.8 | 49.1 | -5.4 | -2.51 | -15.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_move | both | 45-40 | 52.9 | 51.2 | 1.8 | +3.31 | 3.9 | 0.54 | 45.9 | no edge shown yet |
| pin_rlm | both | 6-8 | 42.9 | 35.0 | 7.9 | +4.87 | 34.8 | 0.42 | 50.0 | keep collecting (14/30) |
| pre_move | both | 20-38-1 | 34.5 | 37.4 | -2.9 | -7.33 | -12.4 | -0.12 | 42.4 | DROP: below break-even |
| follow_move | both | 25-25-1 | 50.0 | 50.0 | 0.0 | -1.87 | -3.7 | -0.18 | 29.4 | no edge shown yet |
| rlm | both | 8-9 | 47.1 | 48.9 | -1.8 | -1.59 | -9.3 | 0.35 | 41.2 | keep collecting (17/30) |
| rlm_ratio | both | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 122-88-2 | 58.1 | 56.4 | 1.7 | -0.49 | -0.2 | -0.23 | 37.3 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 101-93-1 | 52.1 | 47.7 | 4.3 | +6.58 | 3.4 | -0.01 | 41.0 | no edge shown yet |
| money_moving | both | 22-21 | 51.2 | 50.0 | 1.2 | +0.19 | 0.4 | -0.72 | 30.2 | no edge shown yet |
| pin_value | both | 55-69 | 44.4 | 48.0 | -3.6 | -13.56 | -10.9 | 0.25 | 39.5 | DROP: below break-even |
| book_lag | both | 12-6 | 66.7 | 47.9 | 18.7 | +8.19 | 45.5 | -1.55 | 33.3 | keep collecting (18/30) |
| consensus_gap | both | 31-55-2 | 36.0 | 37.6 | -1.6 | -5.63 | -6.4 | 0.43 | 47.7 | DROP: below break-even |
| consensus_gap+money_level | both | 10-8-1 | 55.6 | 46.2 | 9.4 | +1.16 | 6.1 | 0.64 | 47.4 | keep collecting (18/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 39.9 | -6.5 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 21-36-1 | 36.8 | 37.3 | -0.5 | -4.45 | -7.7 | 0.25 | 46.6 | DROP: below break-even |
| follow_move+rlm | both | 8-9 | 47.1 | 48.9 | -1.8 | -1.59 | -9.3 | 0.35 | 41.2 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-9 | 43.8 | 49.1 | -5.4 | -2.51 | -15.7 | 0.44 | 43.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 13-16 | 44.8 | 51.5 | -6.7 | -4.68 | -16.2 | -0.17 | 34.5 | keep collecting (29/30) |
| money_level+sharp_gap | both | 64-43 | 59.8 | 53.7 | 6.1 | +10.49 | 9.8 | -0.17 | 38.3 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 15-23 | 39.5 | 45.9 | -6.4 | -6.47 | -17.0 | 0.27 | 44.7 | DROP: below break-even |
| rlm+rlm_quiet | both | 7-8 | 46.7 | 49.0 | -2.3 | -1.51 | -10.1 | 0.43 | 40.0 | keep collecting (15/30) |
| money_level+pin_move | both | 28-23 | 54.9 | 56.5 | -1.6 | -3.41 | -6.7 | 0.07 | 41.2 | no edge shown yet |
| pre_move+sharp_gap | both | 20-38-1 | 34.5 | 37.4 | -2.9 | -7.33 | -12.4 | -0.12 | 42.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 11-28-1 | 28.2 | 34.3 | -6.1 | -5.82 | -14.6 | -0.06 | 40.0 | DROP: below break-even |
| pin_value+pre_move | both | 3-11 | 21.4 | 38.7 | -17.2 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 50.8 | 3.3 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-11 | 45.0 | 50.7 | -5.7 | -2.67 | -13.4 | -0.2 | 25.0 | keep collecting (20/30) |
| follow_move+sharp_gap | both | 9-8 | 52.9 | 50.6 | 2.4 | +0.3 | 1.8 | -0.29 | 41.2 | keep collecting (17/30) |
| pin_move+sharp_gap | both | 23-17 | 57.5 | 49.8 | 7.7 | +8.79 | 22.0 | 0.12 | 47.5 | no edge shown yet |
| book_lag+money_level | both | 6-3 | 66.7 | 52.7 | 14.0 | +2.1 | 23.3 | -0.1 | 33.3 | keep collecting (9/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.7 | 49.3 | +3.32 | 82.9 | -0.72 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 51.4 | -18.1 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-2 | 60.0 | 50.9 | 9.1 | +0.58 | 11.6 | 0.6 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 48.6 | 1.4 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-1 | 50.0 | 48.6 | 1.4 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 35.5 | 27.0 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 35.5 | 27.0 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_rlm+pre_move | both | 6-8 | 42.9 | 35.0 | 7.9 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-8 | 42.9 | 35.0 | 7.9 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 34.3 | 4.2 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 34.3 | -9.3 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 36.7 | 34.7 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 37.7 | 62.3 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-2 | 80.0 | 44.6 | 35.4 | +6.5 | 65.0 | -1.56 | 20.0 | keep collecting (10/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.1 | 52.9 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-10 | 50.0 | 47.1 | 2.9 | +3.55 | 17.8 | 0.76 | 50.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 38.9 | 5.6 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.4 | 48.6 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-11 | 52.2 | 53.9 | -1.8 | -0.71 | -3.1 | -1.14 | 30.4 | keep collecting (23/30) |
| money_moving+sharp_gap | both | 14-9 | 60.9 | 48.7 | 12.2 | +5.42 | 23.6 | -0.65 | 43.5 | keep collecting (23/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-6 | 40.0 | 53.7 | -13.7 | -3.14 | -31.4 | -0.36 | 30.0 | keep collecting (10/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.7 | -12.2 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 38.8 | 4.1 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 48.6 | 51.4 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 48.6 | 51.4 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 2-2 | 50.0 | 38.6 | 11.4 | +0.11 | 2.7 | -0.35 | 25.0 | keep collecting (4/30) |
| pin_move+rlm | both | 3-1 | 75.0 | 49.3 | 25.7 | +1.73 | 43.2 | 1.0 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | both | 3-1 | 75.0 | 49.3 | 25.7 | +1.73 | 43.2 | 1.0 | 50.0 | keep collecting (4/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.0 | -5.6 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 34.3 | 65.7 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 48.6 | 51.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 48.6 | 51.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 48.6 | 51.4 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-9 | 43.8 | 49.1 | -5.4 | -2.51 | -15.7 | 0.44 | 43.8 | keep collecting (16/30) |
| pin_move | moneyline | 19-14 | 57.6 | 52.4 | 5.2 | +5.58 | 16.9 | 1.21 | 60.6 | no edge shown yet |
| pin_move | spread | 13-14 | 48.1 | 50.5 | -2.3 | -2.16 | -8.0 | 0.09 | 33.3 | keep collecting (27/30) |
| pin_move | total | 13-12 | 52.0 | 50.3 | 1.7 | -0.12 | -0.5 | 0.16 | 40.0 | keep collecting (25/30) |
| pin_rlm | moneyline | 5-8 | 38.5 | 34.3 | 4.2 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 12-28-1 | 30.0 | 34.3 | -4.3 | -4.62 | -11.3 | -0.37 | 39.0 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 7-9 | 43.8 | 43.7 | 0.1 | -2.58 | -16.1 | 0.56 | 56.2 | keep collecting (16/30) |
| follow_move | spread | 25-25-1 | 50.0 | 50.0 | 0.0 | -1.87 | -3.7 | -0.18 | 29.4 | no edge shown yet |
| rlm | spread | 8-9 | 47.1 | 48.9 | -1.8 | -1.59 | -9.3 | 0.35 | 41.2 | keep collecting (17/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 47-23-1 | 67.1 | 63.0 | 4.1 | -3.88 | -5.5 | -0.24 | 46.5 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 36-33-1 | 52.2 | 50.8 | 1.4 | -0.67 | -1.0 | -0.12 | 30.0 | no edge shown yet |
| money_level | total | 39-32 | 54.9 | 55.3 | -0.3 | +4.06 | 5.7 | -0.34 | 35.2 | no edge shown yet |
| sharp_gap | moneyline | 26-38-1 | 40.6 | 42.6 | -2.0 | -6.24 | -9.6 | -0.3 | 41.5 | DROP: below break-even |
| sharp_gap | spread | 35-27 | 56.5 | 50.3 | 6.1 | +4.16 | 6.7 | -0.1 | 35.5 | no edge shown yet |
| sharp_gap | total | 40-28 | 58.8 | 50.2 | 8.6 | +8.66 | 12.7 | 0.35 | 45.6 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.1 | -8.6 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 12-7 | 63.2 | 50.2 | 12.9 | +4.02 | 21.2 | -0.13 | 31.6 | keep collecting (19/30) |
| money_moving | total | 7-9 | 43.8 | 51.6 | -7.8 | -2.58 | -16.1 | -0.88 | 25.0 | keep collecting (16/30) |
| pin_value | moneyline | 4-11 | 26.7 | 36.4 | -9.7 | -0.02 | -0.1 | 1.45 | 53.3 | keep collecting (15/30) |
| pin_value | spread | 12-8 | 60.0 | 50.7 | 9.3 | +2.48 | 12.4 | 0.15 | 35.0 | keep collecting (20/30) |
| pin_value | total | 11-20 | 35.5 | 47.8 | -12.3 | -10.32 | -33.3 | 0.1 | 41.9 | DROP: below break-even |
| pin_value | tt_away | 13-12 | 52.0 | 49.9 | 2.1 | -0.88 | -3.5 | -0.12 | 28.0 | keep collecting (25/30) |
| pin_value | tt_home | 15-18 | 45.5 | 50.3 | -4.8 | -4.83 | -14.6 | 0.18 | 42.4 | no edge shown yet |
| book_lag | moneyline | 7-4 | 63.6 | 45.7 | 17.9 | +5.81 | 52.8 | -2.58 | 36.4 | keep collecting (11/30) |
| book_lag | spread | 5-2 | 71.4 | 51.4 | 20.0 | +2.38 | 34.0 | 0.07 | 28.6 | keep collecting (7/30) |
| consensus_gap | moneyline | 22-48-1 | 31.4 | 34.7 | -3.3 | -6.23 | -8.8 | 0.48 | 46.5 | DROP: below break-even |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.4 | 5.9 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 34.3 | -12.9 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 11-28-1 | 28.2 | 34.3 | -6.1 | -5.82 | -14.6 | -0.06 | 40.0 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 14-32-1 | 30.4 | 34.3 | -3.9 | -6.36 | -13.5 | 0.1 | 40.4 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 34.3 | -21.8 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 34.3 | -23.2 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 12-28-1 | 30.0 | 34.3 | -4.3 | -4.62 | -11.3 | -0.37 | 39.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.2 | 11.4 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 64.0 | -2.9 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 34.3 | 4.2 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 34.3 | -9.3 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-8 | 38.5 | 34.3 | 4.2 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-8 | 38.5 | 34.3 | 4.2 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 34.3 | 32.4 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 34.3 | 65.7 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 34.3 | 65.7 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 14-9 | 60.9 | 57.5 | 3.4 | -0.86 | -3.8 | -0.67 | 43.5 | keep collecting (23/30) |
| pin_move+sharp_gap | moneyline | 9-7 | 56.2 | 48.0 | 8.2 | +6.04 | 37.7 | 0.03 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 36.4 | 10.3 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 34.3 | 22.9 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 34.3 | 22.9 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 34.3 | 65.7 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 3-4 | 42.9 | 38.8 | 4.1 | -0.78 | -11.1 | 1.3 | 42.9 | keep collecting (7/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 39.5 | 10.5 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 34.3 | 5.7 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 34.3 | 65.7 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 55.2 | 11.4 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 65.7 | -15.7 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 1-2 | 33.3 | 34.3 | -1.0 | -0.76 | -25.3 | -0.47 | 33.3 | keep collecting (3/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 34.3 | -1.0 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 34.3 | 15.7 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 50.9 | 12.7 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.1 | 13.5 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-9 | 47.1 | 48.9 | -1.8 | -1.59 | -9.3 | 0.35 | 41.2 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-9 | 43.8 | 49.1 | -5.4 | -2.51 | -15.7 | 0.44 | 43.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 50.9 | 7.9 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-19 | 56.8 | 50.8 | 6.0 | +3.4 | 7.7 | -0.09 | 34.1 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-7 | 53.3 | 50.7 | 2.7 | +0.0 | 0.0 | 0.0 | 33.3 | keep collecting (15/30) |
| rlm+rlm_quiet | spread | 7-8 | 46.7 | 49.0 | -2.3 | -1.51 | -10.1 | 0.43 | 40.0 | keep collecting (15/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 50.8 | 3.3 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-11 | 45.0 | 50.7 | -5.7 | -2.67 | -13.4 | -0.2 | 25.0 | keep collecting (20/30) |
| follow_move+sharp_gap | spread | 9-8 | 52.9 | 50.6 | 2.4 | +0.3 | 1.8 | -0.29 | 41.2 | keep collecting (17/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 51.0 | -8.9 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 6-6 | 50.0 | 51.0 | -1.0 | -0.53 | -4.4 | -0.38 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 51.4 | -18.1 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-2 | 60.0 | 50.9 | 9.1 | +0.58 | 11.6 | 0.6 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 48.6 | 1.4 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 48.6 | 1.4 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 48.6 | 1.4 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-2 | 66.7 | 51.4 | 15.2 | +1.47 | 24.5 | 0.17 | 33.3 | keep collecting (6/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.4 | 48.6 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.4 | 48.6 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-2 | 66.7 | 51.4 | 15.2 | +1.52 | 25.3 | -0.25 | 16.7 | keep collecting (6/30) |
| pin_move+pin_value | spread | 3-3 | 50.0 | 51.0 | -1.0 | -0.4 | -6.6 | 1.0 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 51.4 | -18.1 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.4 | 48.6 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 5-5 | 50.0 | 51.1 | -1.1 | -0.46 | -4.6 | -0.1 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 7-2 | 77.8 | 50.8 | 27.0 | +4.29 | 47.7 | -0.11 | 44.4 | keep collecting (9/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.4 | 48.6 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 51.0 | -1.0 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 51.4 | 15.2 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 48.6 | -48.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 48.6 | 51.4 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.6 | 51.4 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.4 | 48.6 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 51.4 | 48.6 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-1 | 75.0 | 49.3 | 25.7 | +1.73 | 43.2 | 1.0 | 50.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | spread | 3-1 | 75.0 | 49.3 | 25.7 | +1.73 | 43.2 | 1.0 | 50.0 | keep collecting (4/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 48.6 | 51.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 48.6 | 51.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.6 | 51.4 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-5 | 64.3 | 54.5 | 9.8 | +3.24 | 23.2 | -0.14 | 42.9 | keep collecting (14/30) |
| pre_move+sharp_gap | total | 7-9 | 43.8 | 43.7 | 0.1 | -2.58 | -16.1 | 0.56 | 56.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-15 | 62.5 | 54.8 | 7.7 | +7.96 | 19.9 | 0.03 | 40.0 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 43.7 | -3.7 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 48.2 | -5.3 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 8-4 | 66.7 | 51.1 | 15.6 | +3.28 | 27.3 | 0.75 | 58.3 | keep collecting (12/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.4 | 0.12 | 25.0 | keep collecting (8/30) |
| money_level+pin_value | total | 3-8 | 27.3 | 54.0 | -26.8 | -5.38 | -48.9 | -0.55 | 36.4 | keep collecting (11/30) |
| money_level+money_moving | total | 5-5 | 50.0 | 56.3 | -6.3 | -0.4 | -4.0 | -1.3 | 20.0 | keep collecting (10/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.7 | -28.7 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-5 | 50.0 | 52.5 | -2.5 | -0.49 | -4.9 | -0.4 | 40.0 | keep collecting (10/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 43.7 | -10.3 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 35-43-1 | 44.9 | 42.7 | 2.2 | -0.94 | -1.2 |  |  | no edge shown yet |
| pin_move | both | 90-84 | 51.7 | 49.7 | 2.0 | -1.7 | -1.0 |  |  | no edge shown yet |
| money_delta | both | 30-41 | 42.3 | 44.4 | -2.1 | -7.88 | -11.1 |  |  | DROP: below break-even |
| pin_rlm | both | 14-23 | 37.8 | 41.0 | -3.2 | -6.96 | -18.8 |  |  | DROP: below break-even |
| pre_move | both | 2-3 | 40.0 | 39.0 | 1.0 | -1.11 | -22.2 |  |  | keep collecting (5/30) |
| follow_move | both | 138-125-2 | 52.5 | 50.3 | 2.2 | -2.24 | -0.8 |  |  | no edge shown yet |
| rlm | both | 37-46-1 | 44.6 | 43.0 | 1.6 | -2.2 | -2.6 |  |  | no edge shown yet |
| rlm_ratio | both | 13-21 | 38.2 | 41.5 | -3.2 | -5.96 | -17.5 |  |  | DROP: below break-even |
| money_level | both | 118-92-2 | 56.2 | 55.8 | 0.3 | -6.27 | -3.0 |  |  | no edge shown yet |
| sharp_gap | both | 96-96-2 | 50.0 | 48.6 | 1.4 | -3.24 | -1.7 |  |  | no edge shown yet |
| money_moving | both | 91-107-2 | 46.0 | 50.7 | -4.8 | -23.73 | -11.9 |  |  | DROP: below break-even |
| pin_value | both | 83-95 | 46.6 | 48.4 | -1.8 | -14.06 | -7.9 |  |  | DROP: below break-even |
| book_lag | both | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 31-56-2 | 35.6 | 37.4 | -1.8 | -4.77 | -5.4 |  |  | DROP: below break-even |
| follow_move+money_level | both | 50-30-1 | 62.5 | 57.3 | 5.2 | +3.44 | 4.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 40-46-2 | 46.5 | 51.2 | -4.6 | -11.58 | -13.2 |  |  | no edge shown yet |
| money_level+money_moving | both | 51-48-1 | 51.5 | 56.5 | -5.0 | -9.49 | -9.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 11-22 | 33.3 | 44.7 | -11.4 | -12.2 | -37.0 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 40-44 | 47.6 | 50.1 | -2.5 | -9.57 | -11.4 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 62-67-1 | 48.1 | 49.7 | -1.6 | -7.29 | -5.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 48-45 | 51.6 | 48.7 | 2.9 | -1.69 | -1.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 35.3 | 3.4 | +1.52 | 4.9 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 10-18 | 35.7 | 34.3 | 1.4 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 34.3 | 2.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 34.3 | -7.6 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 13-34-1 | 27.7 | 35.7 | -8.0 | -12.3 | -25.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 37-46-1 | 44.6 | 43.0 | 1.6 | -2.2 | -2.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 35-43-1 | 44.9 | 42.7 | 2.2 | -0.94 | -1.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-21 | 38.2 | 41.5 | -3.2 | -5.96 | -17.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 47-43-1 | 52.2 | 49.1 | 3.2 | -0.16 | -0.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 35-42-1 | 45.5 | 42.6 | 2.8 | +0.06 | 0.1 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 13-21 | 38.2 | 41.5 | -3.2 | -5.96 | -17.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 21-27 | 43.8 | 43.6 | 0.2 | -4.39 | -9.1 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 11-18 | 37.9 | 40.7 | -2.7 | -4.7 | -16.2 |  |  | keep collecting (29/30) |
| rlm_quiet+sharp_gap | both | 19-23 | 45.2 | 43.1 | 2.2 | -2.13 | -5.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 13-21 | 38.2 | 41.5 | -3.2 | -5.96 | -17.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 75-64 | 54.0 | 50.0 | 4.0 | +3.85 | 2.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 13-17 | 43.3 | 41.6 | 1.7 | -1.96 | -6.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 13-16 | 44.8 | 42.6 | 2.3 | -1.28 | -4.4 |  |  | keep collecting (29/30) |
| money_moving+rlm | both | 18-24-1 | 42.9 | 44.5 | -1.7 | -4.78 | -11.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 16-21-1 | 43.2 | 44.2 | -1.0 | -3.52 | -9.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 12-16 | 42.9 | 42.7 | 0.2 | -2.28 | -8.2 |  |  | keep collecting (28/30) |
| pin_move+pin_rlm | both | 13-22 | 37.1 | 41.4 | -4.3 | -8.41 | -24.0 |  |  | DROP: below break-even |
| pin_move+rlm | both | 31-37 | 45.6 | 43.3 | 2.2 | -1.23 | -1.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 29-34 | 46.0 | 43.1 | 3.0 | +0.03 | 0.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 12-17 | 41.4 | 41.9 | -0.5 | -4.41 | -15.2 |  |  | keep collecting (29/30) |
| pin_rlm+rlm | both | 13-17 | 43.3 | 41.6 | 1.7 | -1.96 | -6.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 11-14 | 44.0 | 40.7 | 3.3 | -0.7 | -2.8 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_ratio | both | 13-17 | 43.3 | 41.6 | 1.7 | -1.96 | -6.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 14-23 | 37.8 | 41.0 | -3.2 | -6.96 | -18.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 45-31 | 59.2 | 55.9 | 3.3 | +1.83 | 2.4 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 52-43-2 | 54.7 | 54.5 | 0.2 | +1.17 | 1.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 35.8 | -5.5 | -5.25 | -15.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 18-25 | 41.9 | 45.7 | -3.8 | -4.93 | -11.5 |  |  | no edge shown yet |
| follow_move+money_delta | both | 11-20 | 35.5 | 44.8 | -9.4 | -8.68 | -28.0 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 14-20 | 41.2 | 44.6 | -3.4 | -5.91 | -17.4 |  |  | no edge shown yet |
| money_delta+rlm | both | 11-18 | 37.9 | 44.5 | -6.6 | -6.68 | -23.0 |  |  | keep collecting (29/30) |
| money_delta+rlm_quiet | both | 9-16 | 36.0 | 44.0 | -8.0 | -6.42 | -25.7 |  |  | keep collecting (25/30) |
| money_delta+sharp_gap | both | 24-27 | 47.1 | 43.7 | 3.4 | +0.65 | 1.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 6-11 | 35.3 | 34.3 | 1.0 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | both | 8-26 | 23.5 | 37.0 | -13.4 | -8.68 | -25.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 4-14 | 22.2 | 34.3 | -12.1 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | both | 9-20 | 31.0 | 38.2 | -7.2 | -3.26 | -11.3 |  |  | keep collecting (29/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 34.3 | -34.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 27-33 | 45.0 | 44.6 | 0.4 | -2.56 | -4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 9-11 | 45.0 | 42.0 | 3.0 | -1.4 | -7.0 |  |  | keep collecting (20/30) |
| money_delta+pin_value | both | 2-8 | 20.0 | 42.1 | -22.1 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+pre_move | both | 1-2 | 33.3 | 37.4 | -4.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_moving+pin_value | both | 10-23 | 30.3 | 46.6 | -16.3 | -11.3 | -34.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pre_move | both | 1-2 | 33.3 | 37.4 | -4.1 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-8 | 11.1 | 36.9 | -25.8 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 2-3 | 40.0 | 39.0 | 1.0 | -1.11 | -22.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 20-22 | 47.6 | 51.6 | -4.0 | -4.22 | -10.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 10-13-1 | 43.5 | 44.3 | -0.9 | -1.6 | -6.7 |  |  | keep collecting (23/30) |
| follow_move+pin_value | both | 14-14 | 50.0 | 46.4 | 3.6 | +1.06 | 3.8 |  |  | keep collecting (28/30) |
| pin_value+rlm | both | 4-7 | 36.4 | 37.7 | -1.3 | -0.74 | -6.8 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | both | 4-7 | 36.4 | 37.7 | -1.3 | -0.74 | -6.8 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | both | 8-11 | 42.1 | 42.9 | -0.8 | -2.4 | -12.7 |  |  | keep collecting (19/30) |
| pin_value+rlm_ratio | both | 1-4 | 20.0 | 36.2 | -16.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | both | 4-3 | 57.1 | 40.1 | 17.0 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.0 | 11.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.0 | 11.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.0 | 11.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 10-18 | 35.7 | 35.4 | 0.3 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| rlm_quiet | spread | 10-16-1 | 38.5 | 49.2 | -10.8 | -6.38 | -23.6 |  |  | keep collecting (26/30) |
| rlm_quiet | total | 15-9 | 62.5 | 44.2 | 18.3 | +4.67 | 19.5 |  |  | keep collecting (24/30) |
| pin_move | moneyline | 25-31 | 44.6 | 48.9 | -4.2 | -8.08 | -14.4 |  |  | no edge shown yet |
| pin_move | spread | 22-34 | 39.3 | 50.1 | -10.8 | -13.54 | -24.2 |  |  | DROP: below break-even |
| pin_move | total | 42-17 | 71.2 | 50.1 | 21.1 | +21.05 | 35.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 47.2 | 52.8 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 6-13 | 31.6 | 37.6 | -6.0 | -1.93 | -10.2 |  |  | keep collecting (19/30) |
| money_delta | spread | 13-13 | 50.0 | 49.1 | 0.9 | -1.0 | -3.8 |  |  | keep collecting (26/30) |
| money_delta | total | 11-15 | 42.3 | 44.6 | -2.3 | -4.95 | -19.0 |  |  | keep collecting (26/30) |
| pin_rlm | moneyline | 4-15 | 21.1 | 35.9 | -14.9 | -8.13 | -42.8 |  |  | keep collecting (19/30) |
| pin_rlm | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.19 | -21.9 |  |  | keep collecting (10/30) |
| pin_rlm | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pre_move | moneyline | 0-3 | 0.0 | 34.3 | -34.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 48.6 | 51.4 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| pre_move | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 34-33-1 | 50.7 | 52.1 | -1.4 | -4.92 | -7.2 |  |  | no edge shown yet |
| follow_move | spread | 26-32-1 | 44.8 | 50.1 | -5.3 | -7.78 | -13.2 |  |  | no edge shown yet |
| follow_move | total | 35-16 | 68.6 | 49.1 | 19.5 | +15.84 | 31.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 22-19 | 53.7 | 49.7 | 4.0 | +0.73 | 1.8 |  |  | no edge shown yet |
| follow_move | tt_home | 21-25 | 45.7 | 49.8 | -4.1 | -6.11 | -13.3 |  |  | no edge shown yet |
| rlm | moneyline | 10-20 | 33.3 | 36.4 | -3.0 | -1.23 | -4.1 |  |  | DROP: below break-even |
| rlm | spread | 10-16-1 | 38.5 | 49.3 | -10.9 | -6.38 | -23.6 |  |  | keep collecting (26/30) |
| rlm | total | 17-10 | 63.0 | 44.1 | 18.8 | +5.41 | 20.0 |  |  | keep collecting (27/30) |
| rlm_ratio | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| rlm_ratio | total | 6-3 | 66.7 | 43.7 | 23.0 | +2.35 | 26.2 |  |  | keep collecting (9/30) |
| money_level | moneyline | 47-23-1 | 67.1 | 61.7 | 5.5 | -1.39 | -2.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 30-39-1 | 43.5 | 50.7 | -7.2 | -12.15 | -17.4 |  |  | no edge shown yet |
| money_level | total | 41-30 | 57.7 | 55.1 | 2.7 | +7.26 | 10.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 23-42-1 | 35.4 | 44.9 | -9.5 | -16.5 | -25.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 33-28-1 | 54.1 | 50.1 | 4.0 | +2.66 | 4.3 |  |  | no edge shown yet |
| sharp_gap | total | 40-26 | 60.6 | 51.0 | 9.6 | +10.6 | 16.1 |  |  | no edge shown yet |
| money_moving | moneyline | 29-36-1 | 44.6 | 52.2 | -7.6 | -9.39 | -14.2 |  |  | no edge shown yet |
| money_moving | spread | 26-39-1 | 40.0 | 49.7 | -9.7 | -14.96 | -22.7 |  |  | DROP: below break-even |
| money_moving | total | 36-32 | 52.9 | 50.4 | 2.6 | +0.62 | 0.9 |  |  | no edge shown yet |
| pin_value | moneyline | 5-17 | 22.7 | 34.3 | -11.6 | -3.73 | -17.0 |  |  | keep collecting (22/30) |
| pin_value | spread | 14-17 | 45.2 | 50.4 | -5.3 | -4.64 | -15.0 |  |  | no edge shown yet |
| pin_value | total | 14-14 | 50.0 | 50.9 | -0.9 | -1.67 | -6.0 |  |  | keep collecting (28/30) |
| pin_value | tt_away | 24-24 | 50.0 | 50.1 | -0.1 | -2.99 | -6.2 |  |  | no edge shown yet |
| pin_value | tt_home | 26-23 | 53.1 | 50.5 | 2.5 | -1.03 | -2.1 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 24-46-1 | 34.3 | 34.3 | 0.0 | -0.88 | -1.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 7-10-1 | 41.2 | 50.4 | -9.2 | -3.89 | -21.6 |  |  | keep collecting (17/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 34.3 | 0.2 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 34.3 | 1.4 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 34.3 | 2.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 34.3 | -7.6 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 12-31 | 27.9 | 34.3 | -6.4 | -10.19 | -23.7 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 10-20 | 33.3 | 36.4 | -3.0 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-18 | 35.7 | 35.4 | 0.3 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 11-17-1 | 39.3 | 47.8 | -8.5 | -7.2 | -24.8 |  |  | keep collecting (28/30) |
| money_level+money_moving | moneyline | 22-16-1 | 57.9 | 61.6 | -3.7 | -3.72 | -9.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-18 | 35.7 | 35.4 | 0.3 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-13 | 23.5 | 38.0 | -14.5 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-10 | 28.6 | 34.3 | -5.7 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 4-11 | 26.7 | 36.4 | -9.7 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 34.3 | -4.3 | -4.14 | -13.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 23-24 | 48.9 | 50.3 | -1.4 | -3.79 | -8.1 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 14-13-1 | 51.9 | 57.6 | -5.7 | -3.44 | -12.3 |  |  | keep collecting (27/30) |
| money_moving+sharp_gap | moneyline | 16-29-1 | 35.6 | 48.3 | -12.7 | -11.31 | -24.6 |  |  | DROP: below break-even |
| pin_move+rlm | moneyline | 8-16 | 33.3 | 36.9 | -3.6 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 8-14 | 36.4 | 35.7 | 0.6 | +0.56 | 2.5 |  |  | keep collecting (22/30) |
| consensus_gap+money_delta | moneyline | 6-11 | 35.3 | 34.3 | 1.0 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | moneyline | 8-20 | 28.6 | 34.3 | -5.7 | -2.68 | -9.6 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 4-14 | 22.2 | 34.3 | -12.1 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| consensus_gap+pin_value | moneyline | 5-17 | 22.7 | 34.3 | -11.6 | -3.73 | -17.0 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 34.3 | -34.3 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 6-11 | 35.3 | 38.0 | -2.7 | +0.07 | 0.4 |  |  | keep collecting (17/30) |
| money_delta+pin_move | moneyline | 2-9 | 18.2 | 40.0 | -21.8 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | moneyline | 2-8 | 20.0 | 37.4 | -17.4 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 34.3 | -34.3 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 6-12 | 33.3 | 37.8 | -4.4 | -0.93 | -5.2 |  |  | keep collecting (18/30) |
| money_moving+pin_move | moneyline | 9-16 | 36.0 | 50.6 | -14.6 | -9.85 | -39.4 |  |  | keep collecting (25/30) |
| money_moving+pin_rlm | moneyline | 3-9 | 25.0 | 36.9 | -11.9 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| money_moving+pin_value | moneyline | 1-8 | 11.1 | 34.3 | -23.2 | -4.2 | -46.7 |  |  | keep collecting (9/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-14 | 17.6 | 36.1 | -18.5 | -9.58 | -56.4 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 34.3 | -18.9 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-18 | 28.0 | 44.3 | -16.3 | -12.2 | -48.8 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 0-7 | 0.0 | 34.3 | -34.3 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 34.3 | -34.3 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 4-15 | 21.1 | 35.9 | -14.9 | -8.13 | -42.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-12 | 0.0 | 34.3 | -34.3 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 34.3 | -34.3 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 22-11-1 | 66.7 | 63.8 | 2.9 | -3.04 | -8.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | moneyline | 14-18-1 | 43.8 | 53.9 | -10.2 | -7.33 | -22.2 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 62.9 | 0.8 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 5-4 | 55.6 | 34.3 | 21.3 | +3.02 | 33.6 |  |  | keep collecting (9/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 34.3 | -21.8 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 34.3 | 15.7 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 34.3 | -20.0 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 34.3 | -20.0 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-10 | 28.6 | 36.5 | -8.0 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_move+rlm_ratio | moneyline | 3-10 | 23.1 | 36.7 | -13.6 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm | moneyline | 4-10 | 28.6 | 36.5 | -8.0 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | moneyline | 4-8 | 33.3 | 34.3 | -1.0 | -1.13 | -9.4 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 4-10 | 28.6 | 36.5 | -8.0 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| money_moving+rlm | moneyline | 3-10 | 23.1 | 39.1 | -16.0 | -4.45 | -34.2 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | moneyline | 3-8 | 27.3 | 37.1 | -9.9 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | moneyline | 3-8 | 27.3 | 37.1 | -9.9 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 34.3 | -34.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-8 | 20.0 | 40.6 | -20.6 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm | moneyline | 2-8 | 20.0 | 40.6 | -20.6 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | moneyline | 2-6 | 25.0 | 38.2 | -13.2 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 2-2 | 50.0 | 34.3 | 15.7 | +1.76 | 44.0 |  |  | keep collecting (4/30) |
| money_delta+rlm_quiet | moneyline | 2-6 | 25.0 | 38.2 | -13.2 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 34.3 | -34.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-13 | 40.9 | 51.0 | -10.1 | -4.82 | -21.9 |  |  | keep collecting (22/30) |
| follow_move+money_moving | spread | 10-21-1 | 32.3 | 49.8 | -17.5 | -11.71 | -36.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 8-19 | 29.6 | 50.5 | -20.8 | -11.8 | -43.7 |  |  | keep collecting (27/30) |
| pin_value+sharp_gap | spread | 6-4 | 60.0 | 50.9 | 9.1 | +1.33 | 13.3 |  |  | keep collecting (10/30) |
| follow_move+pin_move | spread | 19-26 | 42.2 | 50.2 | -7.9 | -8.4 | -18.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-5 | 37.5 | 48.6 | -11.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| follow_move+rlm | spread | 10-16-1 | 38.5 | 49.3 | -10.9 | -6.38 | -23.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-16-1 | 38.5 | 49.2 | -10.8 | -6.38 | -23.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-17 | 46.9 | 50.1 | -3.2 | -3.01 | -9.4 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 11-21 | 34.4 | 49.6 | -15.3 | -10.69 | -33.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_rlm | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-12-1 | 29.4 | 49.2 | -19.8 | -7.28 | -40.5 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | spread | 5-12-1 | 29.4 | 49.1 | -19.7 | -7.28 | -40.5 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 20-23 | 46.5 | 49.8 | -3.3 | -4.61 | -10.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 8-14 | 36.4 | 49.5 | -13.1 | -6.42 | -29.2 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | spread | 8-14 | 36.4 | 49.4 | -13.0 | -6.42 | -29.2 |  |  | keep collecting (22/30) |
| pin_move+rlm_ratio | spread | 3-5 | 37.5 | 48.6 | -11.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_move+sharp_gap | spread | 16-17 | 48.5 | 50.0 | -1.5 | -2.07 | -6.3 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-5 | 37.5 | 48.6 | -11.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | spread | 3-5 | 37.5 | 48.6 | -11.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | spread | 3-5 | 37.5 | 48.6 | -11.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+sharp_gap | spread | 4-6 | 40.0 | 48.6 | -8.6 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 10-15-1 | 40.0 | 49.3 | -9.3 | -5.38 | -20.7 |  |  | keep collecting (25/30) |
| rlm+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-9 | 43.8 | 49.5 | -5.7 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_quiet+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-8 | 46.7 | 49.3 | -2.7 | -1.28 | -8.6 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | spread | 3-6 | 33.3 | 48.6 | -15.2 | -3.19 | -35.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 12-16-1 | 42.9 | 50.8 | -8.0 | -5.12 | -17.6 |  |  | keep collecting (28/30) |
| pin_move+pin_value | spread | 4-9 | 30.8 | 50.3 | -19.6 | -5.46 | -42.0 |  |  | keep collecting (13/30) |
| money_level+pin_value | spread | 11-14 | 44.0 | 50.6 | -6.6 | -4.37 | -17.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.4 | -25.4 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 8-15 | 34.8 | 50.8 | -16.0 | -7.71 | -33.5 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 50.8 | -15.1 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 49.5 | -49.5 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 48.6 | 51.4 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 50.6 | 6.5 | +0.47 | 6.7 |  |  | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.7 | -25.7 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 11-12 | 47.8 | 49.2 | -1.4 | -1.78 | -7.7 |  |  | keep collecting (23/30) |
| money_delta+sharp_gap | spread | 9-7 | 56.2 | 49.5 | 6.8 | +1.3 | 8.1 |  |  | keep collecting (16/30) |
| follow_move+money_delta | spread | 2-10 | 16.7 | 49.3 | -32.6 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 4-9 | 30.8 | 49.2 | -18.5 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| money_delta+rlm | spread | 2-8 | 20.0 | 49.1 | -29.1 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | spread | 2-8 | 20.0 | 48.9 | -28.9 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_delta+pin_rlm | spread | 3-3 | 50.0 | 48.6 | 1.4 | -0.1 | -1.6 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | spread | 2-4 | 33.3 | 48.6 | -15.2 | -2.1 | -34.9 |  |  | keep collecting (6/30) |
| follow_move+pin_value | spread | 4-3 | 57.1 | 51.4 | 5.7 | +0.54 | 7.8 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.5 | -17.1 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 48.6 | -48.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 51.4 | -51.4 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_moving+pin_move | total | 20-7 | 74.1 | 50.2 | 23.8 | +10.97 | 40.6 |  |  | keep collecting (27/30) |
| money_moving+sharp_gap | total | 26-15 | 63.4 | 51.1 | 12.3 | +8.64 | 21.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 25-10 | 71.4 | 50.5 | 20.9 | +12.58 | 35.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 19-6 | 76.0 | 54.3 | 21.7 | +11.3 | 45.2 |  |  | keep collecting (25/30) |
| follow_move+pin_move | total | 32-13 | 71.1 | 49.6 | 21.5 | +16.15 | 35.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 21-9 | 70.0 | 49.2 | 20.8 | +10.05 | 33.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 23-8 | 74.2 | 54.7 | 19.5 | +12.83 | 41.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-14 | 65.0 | 55.1 | 9.9 | +9.72 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_delta | total | 7-2 | 77.8 | 43.7 | 34.1 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| follow_move+rlm | total | 17-10 | 63.0 | 44.1 | 18.8 | +5.41 | 20.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 15-9 | 62.5 | 44.2 | 18.3 | +4.67 | 19.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 8-2 | 80.0 | 43.7 | 36.3 | +5.18 | 51.8 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 7-2 | 77.8 | 43.7 | 34.1 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 43.7 | 27.8 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 9-8 | 52.9 | 44.4 | 8.5 | +0.28 | 1.6 |  |  | keep collecting (17/30) |
| money_level+money_moving | total | 21-13 | 61.8 | 55.6 | 6.2 | +6.03 | 17.7 |  |  | no edge shown yet |
| pin_move+rlm | total | 15-7 | 68.2 | 44.2 | 23.9 | +6.63 | 30.1 |  |  | keep collecting (22/30) |
| pin_move+rlm_quiet | total | 13-6 | 68.4 | 44.3 | 24.1 | +5.89 | 31.0 |  |  | keep collecting (19/30) |
| rlm+rlm_quiet | total | 15-9 | 62.5 | 44.2 | 18.3 | +4.67 | 19.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 10-5 | 66.7 | 43.7 | 23.0 | +4.02 | 26.8 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | total | 8-4 | 66.7 | 43.7 | 23.0 | +3.28 | 27.4 |  |  | keep collecting (12/30) |
| money_level+pin_value | total | 8-7 | 53.3 | 55.5 | -2.2 | +0.03 | 0.2 |  |  | keep collecting (15/30) |
| money_moving+pin_value | total | 7-9 | 43.8 | 51.6 | -7.8 | -2.8 | -17.5 |  |  | keep collecting (16/30) |
| pin_move+pin_value | total | 12-4 | 75.0 | 50.8 | 24.2 | +6.63 | 41.4 |  |  | keep collecting (16/30) |
| pin_value+sharp_gap | total | 5-6 | 45.5 | 50.6 | -5.1 | -1.53 | -13.9 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 16-7 | 69.6 | 49.2 | 20.4 | +7.45 | 32.4 |  |  | keep collecting (23/30) |
| money_delta+money_moving | total | 10-10 | 50.0 | 44.9 | 5.1 | -0.86 | -4.3 |  |  | keep collecting (20/30) |
| money_moving+rlm | total | 10-2 | 83.3 | 43.7 | 39.7 | +6.95 | 57.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | total | 8-1 | 88.9 | 43.7 | 45.2 | +6.21 | 69.0 |  |  | keep collecting (9/30) |
| follow_move+pin_value | total | 8-4 | 66.7 | 51.1 | 15.6 | +3.11 | 26.0 |  |  | keep collecting (12/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 43.7 | 31.3 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 43.7 | 31.3 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 45.5 | -16.9 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-3 | 66.7 | 43.7 | 23.0 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 6-1 | 85.7 | 43.7 | 42.1 | +4.35 | 62.2 |  |  | keep collecting (7/30) |
| money_moving+rlm_ratio | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 4-1 | 80.0 | 43.7 | 36.3 | +2.62 | 52.3 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 6-2 | 75.0 | 43.7 | 31.3 | +3.35 | 41.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 6-3 | 66.7 | 43.7 | 23.0 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 4-2 | 66.7 | 43.7 | 23.0 | +1.61 | 26.9 |  |  | keep collecting (6/30) |
| rlm_ratio+sharp_gap | total | 6-3 | 66.7 | 43.7 | 23.0 | +2.35 | 26.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 4-0 | 100.0 | 43.7 | 56.3 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 43.7 | 36.3 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 43.7 | 56.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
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
| rlm_quiet | both | 9-15 | 37.5 | 46.6 | -9.1 | -6.85 | -28.5 | 0.31 | 37.5 | keep collecting (24/30) |
| pin_move | both | 59-55 | 51.8 | 53.4 | -1.6 | -2.26 | -2.0 | 0.67 | 48.2 | no edge shown yet |
| pin_rlm | both | 7-12 | 36.8 | 30.0 | 6.8 | +1.95 | 10.3 | 0.1 | 57.9 | keep collecting (19/30) |
| pre_move | both | 28-54-1 | 34.1 | 34.9 | -0.7 | -13.93 | -16.8 | -0.17 | 43.4 | DROP: below break-even |
| follow_move | both | 38-38-1 | 50.0 | 50.9 | -0.9 | -3.42 | -4.4 | -0.14 | 27.3 | no edge shown yet |
| rlm | both | 9-15 | 37.5 | 45.5 | -8.0 | -6.75 | -28.1 | 0.27 | 37.5 | keep collecting (24/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 192-121-2 | 61.3 | 58.2 | 3.2 | +17.02 | 5.4 | -0.27 | 33.7 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 161-134-1 | 54.6 | 48.2 | 6.4 | +17.56 | 5.9 | 0.01 | 38.9 | no edge shown yet |
| money_moving | both | 37-30 | 55.2 | 50.4 | 4.8 | +3.57 | 5.3 | -0.47 | 31.3 | no edge shown yet |
| pin_value | both | 89-94 | 48.6 | 48.1 | 0.6 | -9.04 | -4.9 | 0.23 | 36.6 | no edge shown yet |
| book_lag | both | 14-9 | 60.9 | 47.8 | 13.1 | +7.14 | 31.1 | -1.05 | 43.5 | keep collecting (23/30) |
| consensus_gap | both | 48-86-2 | 35.8 | 34.8 | 1.0 | -18.22 | -13.4 | 0.32 | 49.3 | DROP: below break-even |
| follow_move+rlm | both | 9-15 | 37.5 | 45.5 | -8.0 | -6.75 | -28.1 | 0.27 | 37.5 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-15 | 37.5 | 46.6 | -9.1 | -6.85 | -28.5 | 0.31 | 37.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-14 | 58.8 | 52.7 | 6.1 | +4.36 | 12.8 | -0.03 | 32.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-14 | 36.4 | 45.7 | -9.4 | -6.68 | -30.4 | 0.32 | 36.4 | keep collecting (22/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 24-19 | 55.8 | 53.2 | 2.6 | +2.13 | 5.0 | -0.13 | 30.2 | no edge shown yet |
| money_level+sharp_gap | both | 110-63 | 63.6 | 55.3 | 8.3 | +26.88 | 15.5 | -0.19 | 33.5 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-28 | 50.9 | 46.5 | 4.4 | +0.96 | 1.7 | 0.36 | 42.1 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.7 | -4.3 | -3.96 | -12.4 | 1.13 | 53.1 | DROP: below break-even |
| money_level+pre_move | both | 4-6 | 40.0 | 40.5 | -0.5 | -2.11 | -21.1 | -1.1 | 20.0 | keep collecting (10/30) |
| pre_move+sharp_gap | both | 28-54-1 | 34.1 | 34.9 | -0.7 | -13.93 | -16.8 | -0.17 | 43.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-3 | 72.7 | 54.2 | 18.5 | +3.96 | 36.0 | 0.36 | 36.4 | keep collecting (11/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 51.2 | -11.2 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 17-9-1 | 65.4 | 48.3 | 17.1 | +5.48 | 20.3 | 0.14 | 48.1 | keep collecting (26/30) |
| consensus_gap+sharp_gap | both | 33-51-1 | 39.3 | 34.5 | 4.8 | -6.53 | -7.7 | 0.28 | 51.8 | DROP: below break-even |
| follow_move+money_level | both | 23-17-1 | 57.5 | 54.6 | 2.9 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 15-38-1 | 28.3 | 29.2 | -0.9 | -10.06 | -18.6 | -0.12 | 46.3 | DROP: below break-even |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.6 | 7.9 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-14 | 61.1 | 56.3 | 4.8 | +3.86 | 10.7 | -0.9 | 30.6 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.7 | 3.7 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-12 | 63.6 | 48.7 | 14.9 | +8.58 | 26.0 | -0.44 | 39.4 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-13 | 50.0 | 48.8 | 1.2 | +3.2 | 12.3 | 0.77 | 53.8 | keep collecting (26/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.4 | 6.4 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 32-20 | 61.5 | 51.7 | 9.8 | +12.99 | 25.0 | 0.29 | 50.0 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.5 | 28.2 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-26 | 61.2 | 60.3 | 0.9 | +2.15 | 3.2 | 0.39 | 44.8 | no edge shown yet |
| money_moving+pin_move | both | 5-6 | 45.5 | 55.6 | -10.1 | -2.19 | -19.9 | -0.51 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 29.2 | 4.1 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 7-12 | 36.8 | 30.0 | 6.8 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-12 | 36.8 | 30.0 | 6.8 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-4 | 63.6 | 56.7 | 6.9 | +1.97 | 17.9 | -0.17 | 36.4 | keep collecting (11/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.2 | 28.8 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-3 | 76.9 | 46.1 | 30.8 | +7.45 | 57.3 | -1.13 | 30.8 | keep collecting (13/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.7 | 28.3 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 56.6 | 43.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.2 | -12.9 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 34.8 | 15.2 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.1 | 8.3 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.2 | -9.2 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.2 | 70.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.8 | 66.2 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.2 | 70.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-14 | 44.0 | 54.0 | -10.0 | -3.81 | -15.2 | -0.16 | 24.0 | keep collecting (25/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.4 | 23.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 0.5 | 33.3 | keep collecting (6/30) |
| pin_move+rlm_quiet | both | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 0.5 | 33.3 | keep collecting (6/30) |
| pin_move+pin_rlm | both | 5-4 | 55.6 | 30.9 | 24.6 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 5-4 | 55.6 | 30.9 | 24.6 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.0 | 46.0 | +4.19 | 83.7 | -0.38 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.2 | 48.8 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-14 | 39.1 | 47.4 | -8.3 | -5.85 | -25.4 | 0.3 | 34.8 | keep collecting (23/30) |
| pin_move | moneyline | 26-20 | 56.5 | 56.3 | 0.2 | +2.64 | 5.7 | 1.35 | 60.9 | no edge shown yet |
| pin_move | spread | 17-17 | 50.0 | 52.7 | -2.7 | -1.47 | -4.3 | 0.04 | 32.4 | no edge shown yet |
| pin_move | total | 16-18 | 47.1 | 50.0 | -2.9 | -3.43 | -10.1 | 0.38 | 47.1 | no edge shown yet |
| pin_rlm | moneyline | 6-12 | 33.3 | 29.2 | 4.1 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| pin_rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 16-38-1 | 29.6 | 29.2 | 0.4 | -8.86 | -16.1 | -0.35 | 45.5 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 10-13 | 43.5 | 45.2 | -1.7 | -3.85 | -16.7 | 0.35 | 43.5 | keep collecting (23/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-36-1 | 50.7 | 50.8 | -0.1 | -1.98 | -2.7 | -0.07 | 27.0 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-14 | 39.1 | 46.2 | -7.1 | -5.75 | -25.0 | 0.26 | 34.8 | keep collecting (23/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 74-30-1 | 71.2 | 67.6 | 3.6 | +0.31 | 0.3 | -0.38 | 42.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 60-43-1 | 58.3 | 53.0 | 5.2 | +11.47 | 11.0 | -0.12 | 26.0 | no edge shown yet |
| money_level | total | 58-48 | 54.7 | 53.9 | 0.8 | +5.24 | 4.9 | -0.3 | 32.1 | no edge shown yet |
| sharp_gap | moneyline | 43-54-1 | 44.3 | 42.1 | 2.3 | -9.3 | -9.5 | -0.11 | 44.9 | DROP: below break-even |
| sharp_gap | spread | 57-40 | 58.8 | 51.7 | 7.1 | +11.21 | 11.6 | -0.04 | 32.0 | no edge shown yet |
| sharp_gap | total | 61-40 | 60.4 | 50.6 | 9.8 | +15.65 | 15.5 | 0.17 | 39.6 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 8-7 | 53.3 | 48.6 | 4.7 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 17-12 | 58.6 | 51.1 | 7.5 | +3.61 | 12.4 | -0.09 | 31.0 | keep collecting (29/30) |
| money_moving | total | 12-11 | 52.2 | 50.7 | 1.5 | +0.12 | 0.5 | -0.74 | 21.7 | keep collecting (23/30) |
| pin_value | moneyline | 4-17 | 19.0 | 31.2 | -12.1 | -6.02 | -28.6 | 1.51 | 61.9 | keep collecting (21/30) |
| pin_value | spread | 25-12 | 67.6 | 52.7 | 14.9 | +9.9 | 26.8 | 0.12 | 32.4 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 17-26 | 39.5 | 48.7 | -9.1 | -10.93 | -25.4 | 0.07 | 34.9 | DROP: below break-even |
| pin_value | tt_away | 21-16 | 56.8 | 50.0 | 6.8 | +2.0 | 5.4 | -0.08 | 27.0 | no edge shown yet |
| pin_value | tt_home | 22-23 | 48.9 | 50.0 | -1.1 | -4.0 | -8.9 | 0.11 | 37.8 | no edge shown yet |
| book_lag | moneyline | 8-5 | 61.5 | 42.0 | 19.5 | +5.89 | 45.3 | -1.85 | 46.2 | keep collecting (13/30) |
| book_lag | spread | 6-4 | 60.0 | 55.3 | 4.7 | +1.25 | 12.5 | 0.0 | 40.0 | keep collecting (10/30) |
| consensus_gap | moneyline | 32-73-1 | 30.5 | 30.4 | 0.1 | -18.83 | -17.8 | 0.34 | 50.0 | DROP: below break-even |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.7 | 4.5 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 26-12 | 68.4 | 62.0 | 6.4 | +1.48 | 3.9 | -0.61 | 39.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 15-38-1 | 28.3 | 29.2 | -0.9 | -10.06 | -18.6 | -0.12 | 46.3 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 22-46-1 | 32.4 | 30.4 | 1.9 | -10.86 | -15.7 | 0.17 | 47.8 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 16-38-1 | 29.6 | 29.2 | 0.4 | -8.86 | -16.1 | -0.35 | 45.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 31.7 | 9.5 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.9 | 20.9 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-10 | 54.5 | 50.0 | 4.5 | +4.82 | 21.9 | 0.25 | 50.0 | keep collecting (22/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.8 | 29.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.8 | 29.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 6-5 | 54.5 | 40.5 | 14.0 | +0.12 | 1.1 | -0.12 | 45.5 | keep collecting (11/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 29.2 | -13.4 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 29.2 | 4.1 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-3 | 25.0 | 29.2 | -4.2 | -1.76 | -44.0 | -3.0 | 25.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 6-12 | 33.3 | 29.2 | 4.1 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-12 | 33.3 | 29.2 | 4.1 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 35.1 | 22.0 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 29.2 | -20.1 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 29.2 | -20.9 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 29.2 | 13.7 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 29.2 | 10.8 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.2 | -9.2 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 69.3 | -2.6 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.2 | 33.3 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.2 | 70.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.2 | 70.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.2 | 70.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.2 | 70.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.2 | 70.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 29.2 | 20.8 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 29.2 | 20.8 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.9 | 9.7 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.2 | 70.8 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 36.1 | 13.9 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 70.8 | -20.8 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 29.2 | -29.2 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-14 | 39.1 | 46.2 | -7.1 | -5.75 | -25.0 | 0.26 | 34.8 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-14 | 39.1 | 47.4 | -8.3 | -5.85 | -25.4 | 0.3 | 34.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-14 | 58.8 | 52.7 | 6.1 | +4.36 | 12.8 | -0.03 | 32.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-13 | 38.1 | 46.5 | -8.4 | -5.68 | -27.1 | 0.31 | 33.3 | keep collecting (21/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.6 | 9.0 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-27 | 62.0 | 53.3 | 8.7 | +12.82 | 18.1 | -0.06 | 29.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-3 | 72.7 | 54.2 | 18.5 | +3.96 | 36.0 | 0.36 | 36.4 | keep collecting (11/30) |
| pin_value+sharp_gap | spread | 17-7 | 70.8 | 52.8 | 18.1 | +7.94 | 33.1 | 0.06 | 33.3 | keep collecting (24/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 56.6 | -6.6 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 54.0 | 19.4 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.7 | 17.1 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 54.2 | 3.7 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 54.1 | 15.1 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 52.2 | 6.1 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-7 | 53.3 | 54.0 | -0.6 | +0.35 | 2.3 | -0.27 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.3 | 21.7 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-4 | 69.2 | 53.6 | 15.7 | +4.15 | 31.9 | -0.15 | 38.5 | keep collecting (13/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.8 | 18.9 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 54.4 | -4.4 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.8 | 4.3 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-3 | 62.5 | 56.6 | 5.9 | +1.34 | 16.8 | 0.0 | 37.5 | keep collecting (8/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.6 | 18.4 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-3 | 62.5 | 56.6 | 5.9 | +1.39 | 17.4 | -0.31 | 25.0 | keep collecting (8/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.7 | 28.3 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 56.6 | 43.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 11-14 | 44.0 | 54.0 | -10.0 | -3.81 | -15.2 | -0.16 | 24.0 | keep collecting (25/30) |
| pin_move+pin_value | spread | 5-4 | 55.6 | 55.2 | 0.4 | +0.38 | 4.2 | 0.89 | 66.7 | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 9-6 | 60.0 | 54.9 | 5.1 | +2.2 | 14.7 | -0.17 | 40.0 | keep collecting (15/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.4 | 23.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 0.5 | 33.3 | keep collecting (6/30) |
| pin_move+rlm_quiet | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 0.5 | 33.3 | keep collecting (6/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.6 | 43.4 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.6 | 43.4 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 56.6 | -6.6 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.8 | 18.9 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.6 | 43.4 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 6-10 | 37.5 | 53.3 | -15.8 | -4.68 | -29.2 | -0.5 | 25.0 | keep collecting (16/30) |
| money_level+sharp_gap | total | 40-24 | 62.5 | 53.6 | 8.9 | +12.57 | 19.6 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.2 | 3.1 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.2 | -14.9 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 10-13 | 43.5 | 45.2 | -1.7 | -3.85 | -16.7 | 0.35 | 43.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-6 | 45.5 | 50.5 | -5.0 | -1.56 | -14.2 | 0.36 | 36.4 | keep collecting (11/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.3 | -55.3 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-6 | 57.1 | 54.5 | 2.6 | +1.35 | 9.6 | -0.93 | 21.4 | keep collecting (14/30) |
| money_moving+sharp_gap | total | 8-5 | 61.5 | 51.2 | 10.3 | +2.34 | 18.0 | -0.46 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.2 | -14.9 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-5 | 68.8 | 53.9 | 14.8 | +5.06 | 31.6 | -0.06 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 11-4 | 73.3 | 51.1 | 22.3 | +5.97 | 39.8 | 0.8 | 60.0 | keep collecting (15/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.7 | 5.3 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.7 | 5.3 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-71-1 | 36.6 | 39.9 | -3.3 | -22.52 | -19.9 |  |  | DROP: below break-even |
| pin_move | both | 129-118 | 52.2 | 50.0 | 2.2 | -5.1 | -2.1 |  |  | no edge shown yet |
| money_delta | both | 41-67 | 38.0 | 42.1 | -4.1 | -21.89 | -20.3 |  |  | DROP: below break-even |
| pin_rlm | both | 19-33 | 36.5 | 37.1 | -0.6 | -12.03 | -23.1 |  |  | DROP: below break-even |
| pre_move | both | 5-11 | 31.2 | 40.1 | -8.9 | -4.5 | -28.1 |  |  | keep collecting (16/30) |
| follow_move | both | 199-190-2 | 51.2 | 50.4 | 0.8 | -16.62 | -4.3 |  |  | no edge shown yet |
| rlm | both | 46-78-1 | 37.1 | 40.2 | -3.1 | -23.97 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 19-35 | 35.2 | 38.1 | -3.0 | -13.13 | -24.3 |  |  | DROP: below break-even |
| money_level | both | 201-135-2 | 59.8 | 58.0 | 1.9 | +10.88 | 3.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 155-162-2 | 48.9 | 48.7 | 0.2 | -18.92 | -5.9 |  |  | no edge shown yet |
| money_moving | both | 130-165-2 | 44.1 | 49.2 | -5.1 | -48.35 | -16.3 |  |  | DROP: below break-even |
| pin_value | both | 144-140 | 50.7 | 48.4 | 2.3 | -6.58 | -2.3 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.8 | 12.6 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 49-89-2 | 35.5 | 34.4 | 1.1 | -17.43 | -12.5 |  |  | DROP: below break-even |
| follow_move+rlm | both | 46-78-1 | 37.1 | 40.2 | -3.1 | -23.97 | -19.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-71-1 | 36.6 | 39.9 | -3.3 | -22.52 | -19.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 19-35 | 35.2 | 38.1 | -3.0 | -13.13 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 72-72-1 | 50.0 | 48.9 | 1.1 | -7.51 | -5.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 36-28 | 56.2 | 53.4 | 2.8 | +3.65 | 5.7 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-69-1 | 37.3 | 39.7 | -2.5 | -20.52 | -18.5 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 19-35 | 35.2 | 38.1 | -3.0 | -13.13 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 28-46 | 37.8 | 41.0 | -3.1 | -15.69 | -21.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 14-28 | 33.3 | 36.9 | -3.6 | -11.68 | -27.8 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 23-37 | 38.3 | 40.4 | -2.0 | -12.24 | -20.4 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-35 | 35.2 | 38.1 | -3.0 | -13.13 | -24.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 94-69-2 | 57.7 | 56.3 | 1.3 | +6.85 | 4.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 17-14-1 | 54.8 | 46.6 | 8.3 | +3.26 | 10.2 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 5-11 | 31.2 | 40.1 | -8.9 | -4.5 | -28.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 81-45-1 | 64.3 | 59.7 | 4.6 | +10.11 | 8.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-2 | 50.0 | 63.7 | -13.7 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.2 | -12.5 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 22-49-1 | 31.0 | 32.7 | -1.7 | -16.14 | -22.4 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 26-21 | 55.3 | 47.5 | 7.8 | +4.33 | 9.2 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-13 | 31.6 | 37.7 | -6.2 | -5.0 | -26.3 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | both | 6-13 | 31.6 | 37.7 | -6.2 | -5.0 | -26.3 |  |  | keep collecting (19/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.4 | -1.0 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 28-34 | 45.2 | 45.8 | -0.6 | -9.84 | -15.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 32.1 | 2.5 | -6.14 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 14-33 | 29.8 | 29.8 | -0.0 | -8.43 | -17.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 29.8 | -1.9 | -9.33 | -21.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 12-27 | 30.8 | 34.2 | -3.4 | -7.69 | -19.7 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.2 | 14.5 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 15-41 | 26.8 | 32.2 | -5.4 | -15.41 | -27.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-33 | 38.9 | 45.9 | -7.1 | -12.05 | -22.3 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 2-5 | 28.6 | 39.7 | -11.1 | -3.2 | -45.8 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | both | 89-106-1 | 45.6 | 48.3 | -2.6 | -21.86 | -11.2 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 57-75-2 | 43.2 | 49.6 | -6.5 | -25.55 | -19.1 |  |  | DROP: below break-even |
| money_moving+rlm | both | 24-46-1 | 34.3 | 40.8 | -6.5 | -19.95 | -28.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 19-38-1 | 33.3 | 40.1 | -6.7 | -17.5 | -30.2 |  |  | DROP: below break-even |
| money_level+money_moving | both | 77-63-1 | 55.0 | 57.6 | -2.6 | -4.23 | -3.0 |  |  | no edge shown yet |
| money_level+pin_move | both | 71-41 | 63.4 | 58.6 | 4.8 | +9.57 | 8.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 60-67 | 47.2 | 49.1 | -1.8 | -15.94 | -12.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 30-35 | 46.2 | 45.7 | 0.4 | -4.66 | -7.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-66 | 51.1 | 48.3 | 2.8 | -4.94 | -3.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 32.2 | 0.4 | -7.77 | -16.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 10-16 | 38.5 | 29.2 | 9.3 | +0.67 | 2.6 |  |  | keep collecting (26/30) |
| consensus_gap+pin_rlm | both | 6-20 | 23.1 | 29.2 | -6.1 | -10.89 | -41.9 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 29.2 | -0.0 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 17-33 | 34.0 | 41.4 | -7.4 | -14.72 | -29.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 18-27 | 40.0 | 37.7 | 2.3 | -7.03 | -15.6 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-8 | 46.7 | 40.4 | 6.3 | +0.74 | 4.9 |  |  | keep collecting (15/30) |
| money_delta+money_moving | both | 38-56 | 40.4 | 42.1 | -1.6 | -13.58 | -14.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 13-19 | 40.6 | 37.9 | 2.8 | -5.35 | -16.7 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-29 | 35.6 | 40.8 | -5.3 | -11.72 | -26.0 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 13-20 | 39.4 | 38.5 | 0.9 | -5.45 | -16.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 34-49 | 41.0 | 41.5 | -0.5 | -10.32 | -12.4 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.6 | -20.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 18-26 | 40.9 | 38.2 | 2.7 | -6.35 | -14.4 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 18-28 | 39.1 | 38.5 | 0.7 | -7.45 | -16.2 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 18-27 | 40.0 | 37.7 | 2.3 | -7.03 | -15.6 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 18-27 | 40.0 | 37.7 | 2.3 | -7.03 | -15.6 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 19-33 | 36.5 | 37.1 | -0.6 | -12.03 | -23.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 107-92 | 53.8 | 50.5 | 3.3 | +0.19 | 0.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-52 | 39.5 | 40.6 | -1.1 | -12.42 | -14.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 20-31 | 39.2 | 42.3 | -3.0 | -11.01 | -21.6 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-13 | 18.8 | 41.1 | -22.4 | -10.4 | -65.0 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 11-22 | 33.3 | 39.8 | -6.5 | -10.27 | -31.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 18-30 | 37.5 | 37.8 | -0.3 | -11.48 | -23.9 |  |  | DROP: below break-even |
| pin_move+rlm | both | 38-57 | 40.0 | 41.1 | -1.1 | -13.77 | -14.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 17-25 | 40.5 | 38.3 | 2.2 | -7.48 | -17.8 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-11 | 15.4 | 33.9 | -18.5 | -9.26 | -71.2 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | both | 14-21 | 40.0 | 36.0 | 4.0 | -4.68 | -13.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 34.4 | -12.2 | -5.26 | -58.4 |  |  | keep collecting (9/30) |
| money_delta+pre_move | both | 2-4 | 33.3 | 38.9 | -5.5 | -2.2 | -36.7 |  |  | keep collecting (6/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-33 | 26.7 | 30.1 | -3.5 | -11.33 | -25.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 11-25-1 | 30.6 | 47.4 | -16.9 | -14.51 | -39.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 18-13 | 58.1 | 45.4 | 12.6 | +3.32 | 10.7 |  |  | no edge shown yet |
| pin_move | moneyline | 40-42 | 48.8 | 49.0 | -0.2 | -10.16 | -12.4 |  |  | no edge shown yet |
| pin_move | spread | 30-44 | 40.5 | 50.7 | -10.2 | -16.3 | -22.0 |  |  | DROP: below break-even |
| pin_move | total | 56-30 | 65.1 | 50.4 | 14.7 | +20.74 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 49.6 | -16.2 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 10-18 | 35.7 | 32.2 | 3.5 | -1.33 | -4.7 |  |  | keep collecting (28/30) |
| money_delta | spread | 16-27 | 37.2 | 45.2 | -8.0 | -12.29 | -28.6 |  |  | DROP: below break-even |
| money_delta | total | 15-22 | 40.5 | 45.9 | -5.3 | -8.27 | -22.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 6-22 | 21.4 | 30.7 | -9.3 | -12.89 | -46.0 |  |  | keep collecting (28/30) |
| pin_rlm | spread | 4-8 | 33.3 | 44.5 | -11.1 | -4.19 | -34.9 |  |  | keep collecting (12/30) |
| pin_rlm | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.1 | -20.9 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 43.4 | -3.4 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 2-2 | 50.0 | 44.7 | 5.3 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 51-51-1 | 50.0 | 50.8 | -0.8 | -12.05 | -11.7 |  |  | no edge shown yet |
| follow_move | spread | 42-53-1 | 44.2 | 51.2 | -7.0 | -14.1 | -14.7 |  |  | DROP: below break-even |
| follow_move | total | 45-25 | 64.3 | 49.5 | 14.7 | +15.99 | 22.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 31-26 | 54.4 | 49.8 | 4.6 | +1.69 | 3.0 |  |  | no edge shown yet |
| follow_move | tt_home | 30-35 | 46.2 | 49.8 | -3.7 | -8.15 | -12.5 |  |  | no edge shown yet |
| rlm | moneyline | 14-36 | 28.0 | 30.9 | -2.9 | -11.43 | -22.9 |  |  | DROP: below break-even |
| rlm | spread | 11-27-1 | 28.9 | 47.6 | -18.6 | -16.51 | -42.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 21-15 | 58.3 | 45.3 | 13.0 | +3.97 | 11.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-19 | 26.9 | 30.8 | -3.9 | -7.99 | -30.7 |  |  | keep collecting (26/30) |
| rlm_ratio | spread | 3-12 | 20.0 | 45.1 | -25.1 | -9.19 | -61.2 |  |  | keep collecting (15/30) |
| rlm_ratio | total | 9-4 | 69.2 | 44.7 | 24.5 | +4.04 | 31.1 |  |  | keep collecting (13/30) |
| money_level | moneyline | 82-30-1 | 73.2 | 66.3 | 6.9 | +7.98 | 7.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 55-56-1 | 49.5 | 53.2 | -3.6 | -6.52 | -5.8 |  |  | no edge shown yet |
| money_level | total | 64-49 | 56.6 | 54.3 | 2.3 | +9.42 | 8.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 44-61-1 | 41.9 | 45.8 | -3.9 | -19.3 | -18.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 50-53-1 | 48.5 | 49.3 | -0.7 | -7.25 | -7.0 |  |  | no edge shown yet |
| sharp_gap | total | 61-48 | 56.0 | 50.8 | 5.1 | +7.63 | 7.0 |  |  | no edge shown yet |
| money_moving | moneyline | 43-55-1 | 43.9 | 49.2 | -5.3 | -17.6 | -17.8 |  |  | DROP: below break-even |
| money_moving | spread | 36-60-1 | 37.5 | 48.1 | -10.6 | -27.05 | -27.9 |  |  | DROP: below break-even |
| money_moving | total | 51-50 | 50.5 | 50.4 | 0.1 | -3.7 | -3.7 |  |  | no edge shown yet |
| pin_value | moneyline | 7-24 | 22.6 | 30.5 | -8.0 | -9.32 | -30.1 |  |  | DROP: below break-even |
| pin_value | spread | 30-20 | 60.0 | 52.1 | 7.9 | +6.31 | 12.6 |  |  | no edge shown yet |
| pin_value | total | 26-25 | 51.0 | 50.5 | 0.5 | -2.18 | -4.3 |  |  | no edge shown yet |
| pin_value | tt_away | 38-36 | 51.4 | 50.1 | 1.3 | -2.84 | -3.8 |  |  | no edge shown yet |
| pin_value | tt_home | 43-35 | 55.1 | 50.1 | 5.1 | +1.46 | 1.9 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.8 | -20.8 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 54.0 | 26.0 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 37-76-1 | 32.7 | 30.7 | 2.1 | -14.67 | -12.9 |  |  | DROP: below break-even |
| consensus_gap | spread | 12-13-1 | 48.0 | 51.3 | -3.3 | -2.76 | -10.6 |  |  | keep collecting (25/30) |
| consensus_gap+money_level | moneyline | 11-5 | 68.8 | 39.6 | 29.1 | +7.04 | 44.0 |  |  | keep collecting (16/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.1 | -20.9 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.8 | -20.8 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.2 | -12.5 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 20-45 | 30.8 | 31.1 | -0.4 | -13.87 | -21.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 31-17-1 | 64.6 | 63.0 | 1.6 | +1.73 | 3.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 30.9 | 1.8 | -6.89 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 29.2 | 1.2 | -7.43 | -16.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 29.2 | -0.6 | -8.33 | -19.8 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 14-36 | 28.0 | 30.9 | -2.9 | -11.43 | -22.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-33 | 26.7 | 30.1 | -3.5 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-33 | 26.7 | 30.1 | -3.5 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 6-24 | 20.0 | 29.2 | -9.2 | -9.77 | -32.6 |  |  | DROP: below break-even |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-17 | 5.6 | 31.5 | -26.0 | -16.56 | -92.0 |  |  | keep collecting (18/30) |
| follow_move+money_level | moneyline | 35-13-1 | 72.9 | 68.2 | 4.7 | +0.04 | 0.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 20-25-1 | 44.4 | 46.8 | -2.3 | -8.09 | -17.6 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-30-1 | 42.3 | 50.0 | -7.7 | -12.66 | -23.9 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-21 | 22.2 | 32.3 | -10.1 | -11.31 | -41.9 |  |  | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 4-18 | 18.2 | 31.1 | -12.9 | -11.21 | -51.0 |  |  | keep collecting (22/30) |
| consensus_gap+money_moving | moneyline | 14-35 | 28.6 | 30.1 | -1.5 | -10.19 | -20.8 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 30.2 | 3.1 | -5.67 | -13.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 16-22 | 42.1 | 47.8 | -5.7 | -11.05 | -29.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-12 | 20.0 | 32.0 | -12.0 | -6.79 | -45.3 |  |  | keep collecting (15/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 31.5 | -9.3 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 10-16 | 38.5 | 29.2 | 9.3 | +0.67 | 2.6 |  |  | keep collecting (26/30) |
| consensus_gap+pin_rlm | moneyline | 6-20 | 23.1 | 29.2 | -6.1 | -10.89 | -41.9 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 29.2 | -0.0 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-13 | 27.8 | 33.8 | -6.0 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | moneyline | 6-17 | 26.1 | 31.0 | -4.9 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| follow_move+rlm_ratio | moneyline | 7-19 | 26.9 | 30.8 | -3.9 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-3 | 50.0 | 29.2 | 20.8 | +2.22 | 37.0 |  |  | keep collecting (6/30) |
| money_delta+money_moving | moneyline | 10-16 | 38.5 | 32.4 | 6.1 | +0.67 | 2.6 |  |  | keep collecting (26/30) |
| money_delta+pin_rlm | moneyline | 4-13 | 23.5 | 31.7 | -8.1 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm | moneyline | 5-13 | 27.8 | 33.8 | -6.0 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_ratio | moneyline | 5-11 | 31.2 | 31.8 | -0.6 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | moneyline | 10-17 | 37.0 | 32.3 | 4.8 | -0.33 | -1.2 |  |  | keep collecting (27/30) |
| money_level+money_moving | moneyline | 32-18-1 | 64.0 | 65.0 | -1.0 | -0.03 | -0.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 5-16 | 23.8 | 31.2 | -7.4 | -8.21 | -39.1 |  |  | keep collecting (21/30) |
| money_moving+rlm_ratio | moneyline | 6-15 | 28.6 | 31.2 | -2.6 | -5.31 | -25.3 |  |  | keep collecting (21/30) |
| money_moving+sharp_gap | moneyline | 26-41-1 | 38.8 | 46.0 | -7.2 | -14.28 | -21.0 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 6-17 | 26.1 | 31.0 | -4.9 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | moneyline | 6-17 | 26.1 | 31.0 | -4.9 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+sharp_gap | moneyline | 6-22 | 21.4 | 30.7 | -9.3 | -12.89 | -46.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-19 | 26.9 | 30.8 | -3.9 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-20 | 25.9 | 32.3 | -6.4 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio+sharp_gap | moneyline | 7-19 | 26.9 | 30.8 | -3.9 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-33 | 52.9 | 50.6 | 2.3 | -4.83 | -6.9 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 32.7 | -16.0 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-12 | 25.0 | 34.4 | -9.4 | -6.66 | -41.6 |  |  | keep collecting (16/30) |
| money_delta+pin_value | moneyline | 0-5 | 0.0 | 29.2 | -29.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 3-10 | 23.1 | 32.4 | -9.3 | -5.66 | -43.5 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | moneyline | 5-19 | 20.8 | 30.9 | -10.1 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| pin_move+rlm | moneyline | 11-24 | 31.4 | 31.6 | -0.2 | -5.54 | -15.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-22 | 31.2 | 30.5 | 0.7 | -4.54 | -14.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 5-15 | 25.0 | 31.3 | -6.3 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | moneyline | 13-23 | 36.1 | 43.1 | -7.0 | -13.01 | -36.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-9 | 0.0 | 29.2 | -29.2 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | moneyline | 5-14 | 26.3 | 29.2 | -2.9 | -5.89 | -31.0 |  |  | keep collecting (19/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 29.2 | -19.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 29.2 | -19.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 29.2 | -29.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-16 | 23.8 | 29.2 | -5.4 | -7.89 | -37.6 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 5-17 | 22.7 | 31.1 | -8.4 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 68.3 | 5.2 | -0.23 | -0.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.1 | 23.6 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.2 | -29.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 11-27-1 | 28.9 | 47.6 | -18.6 | -16.51 | -42.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-25-1 | 30.6 | 47.4 | -16.9 | -14.51 | -39.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-12 | 20.0 | 45.1 | -25.1 | -9.19 | -61.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-31 | 43.6 | 50.4 | -6.7 | -8.84 | -16.1 |  |  | no edge shown yet |
| money_level+pin_value | spread | 20-16 | 55.6 | 53.3 | 2.2 | +1.73 | 4.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 11-23-1 | 32.4 | 47.3 | -14.9 | -12.51 | -35.7 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-12 | 20.0 | 45.1 | -25.1 | -9.19 | -61.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-18 | 28.0 | 47.1 | -19.1 | -11.28 | -45.1 |  |  | keep collecting (25/30) |
| rlm_quiet+rlm_ratio | spread | 3-9 | 25.0 | 44.5 | -19.5 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | spread | 7-14 | 33.3 | 46.5 | -13.2 | -7.28 | -34.7 |  |  | keep collecting (21/30) |
| rlm_ratio+sharp_gap | spread | 3-12 | 20.0 | 45.1 | -25.1 | -9.19 | -61.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-23 | 47.7 | 54.8 | -7.1 | -3.82 | -8.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-4 | 73.3 | 55.8 | 17.6 | +5.74 | 38.2 |  |  | keep collecting (15/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 56.6 | 43.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 56.6 | 43.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 23-26-1 | 46.9 | 52.6 | -5.6 | -5.35 | -10.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 14-5 | 73.7 | 52.4 | 21.2 | +7.25 | 38.1 |  |  | keep collecting (19/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.2 | -32.9 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 6-3 | 66.7 | 50.7 | 15.9 | +2.08 | 23.1 |  |  | keep collecting (9/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.5 | 2.3 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 25-36 | 41.0 | 51.2 | -10.2 | -12.89 | -21.1 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-25 | 37.5 | 52.0 | -14.5 | -11.5 | -28.7 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 27-38 | 41.5 | 48.3 | -6.7 | -13.26 | -20.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 8-20 | 28.6 | 47.6 | -19.1 | -12.42 | -44.4 |  |  | keep collecting (28/30) |
| money_delta+money_moving | spread | 14-24 | 36.8 | 45.5 | -8.6 | -11.07 | -29.1 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 12-19 | 38.7 | 45.9 | -7.2 | -8.0 | -25.8 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 2-5 | 28.6 | 47.2 | -18.6 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 43.4 | -10.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 43.4 | -10.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 43.4 | -3.4 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-31-1 | 29.5 | 49.4 | -19.9 | -18.89 | -42.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 14-28 | 33.3 | 48.7 | -15.4 | -14.95 | -35.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 5-19-1 | 20.8 | 46.7 | -25.8 | -14.28 | -57.1 |  |  | keep collecting (24/30) |
| money_moving+rlm_quiet | spread | 5-16-1 | 23.8 | 45.9 | -22.1 | -11.28 | -51.3 |  |  | keep collecting (21/30) |
| pin_move+rlm | spread | 8-21 | 27.6 | 47.9 | -20.4 | -13.42 | -46.3 |  |  | keep collecting (29/30) |
| pin_move+sharp_gap | spread | 21-24 | 46.7 | 49.9 | -3.2 | -4.55 | -10.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-15 | 16.7 | 46.3 | -29.6 | -12.1 | -67.2 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | spread | 3-7 | 30.0 | 44.7 | -14.7 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| money_delta+pin_move | spread | 6-12 | 33.3 | 46.3 | -13.0 | -6.35 | -35.3 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | spread | 3-5 | 37.5 | 45.0 | -7.5 | -2.1 | -26.2 |  |  | keep collecting (8/30) |
| money_delta+rlm | spread | 2-12 | 14.3 | 46.2 | -31.9 | -10.1 | -72.1 |  |  | keep collecting (14/30) |
| money_delta+rlm_ratio | spread | 2-7 | 22.2 | 44.8 | -22.6 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| money_level+pin_move | spread | 14-19 | 42.4 | 54.2 | -11.8 | -6.3 | -19.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-8 | 33.3 | 44.5 | -11.1 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-10 | 23.1 | 44.4 | -21.3 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | spread | 4-8 | 33.3 | 44.5 | -11.1 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-7 | 30.0 | 44.7 | -14.7 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm | spread | 3-7 | 30.0 | 44.7 | -14.7 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_ratio | spread | 3-7 | 30.0 | 44.7 | -14.7 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | spread | 4-8 | 33.3 | 44.5 | -11.1 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 44.6 | -26.4 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.3 | -28.3 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 8-9 | 47.1 | 52.0 | -4.9 | -1.94 | -11.4 |  |  | keep collecting (17/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 56.6 | -6.6 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 54.0 | -14.0 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-5 | 37.5 | 43.4 | -5.9 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-26 | 60.6 | 54.3 | 6.3 | +10.47 | 15.9 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-12 | 52.0 | 51.1 | 0.9 | -0.53 | -2.1 |  |  | keep collecting (25/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 44.7 | 5.3 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 14-11 | 56.0 | 54.8 | 1.2 | +1.36 | 5.4 |  |  | keep collecting (25/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 44.7 | 5.3 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 36-27 | 57.1 | 50.8 | 6.4 | +5.67 | 9.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 30-20 | 60.0 | 54.8 | 5.2 | +7.29 | 14.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 32-13 | 71.1 | 54.3 | 16.8 | +16.09 | 35.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 30-17 | 63.8 | 50.3 | 13.5 | +10.06 | 21.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 11-15 | 42.3 | 51.2 | -8.9 | -5.3 | -20.4 |  |  | keep collecting (26/30) |
| pin_move+pin_value | total | 17-11 | 60.7 | 50.8 | 10.0 | +4.08 | 14.6 |  |  | keep collecting (28/30) |
| pin_move+sharp_gap | total | 35-19 | 64.8 | 50.6 | 14.2 | +12.62 | 23.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 14-16 | 46.7 | 46.1 | 0.5 | -3.18 | -10.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 12-13 | 48.0 | 46.0 | 2.0 | -1.99 | -8.0 |  |  | keep collecting (25/30) |
| follow_move+money_delta | total | 9-5 | 64.3 | 44.7 | 19.5 | +3.14 | 22.4 |  |  | keep collecting (14/30) |
| follow_move+money_moving | total | 22-14 | 61.1 | 49.4 | 11.7 | +6.0 | 16.7 |  |  | no edge shown yet |
| follow_move+pin_move | total | 42-22 | 65.6 | 49.8 | 15.8 | +16.3 | 25.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 10-7 | 58.8 | 50.3 | 8.5 | +1.94 | 11.4 |  |  | keep collecting (17/30) |
| follow_move+rlm | total | 21-15 | 58.3 | 45.3 | 13.0 | +3.97 | 11.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 18-13 | 58.1 | 45.4 | 12.6 | +3.32 | 10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-4 | 69.2 | 44.7 | 24.5 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 28-16 | 63.6 | 49.3 | 14.4 | +9.42 | 21.4 |  |  | no edge shown yet |
| money_delta+pin_move | total | 10-7 | 58.8 | 45.4 | 13.5 | +2.0 | 11.8 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | total | 6-1 | 85.7 | 44.7 | 41.0 | +4.41 | 63.0 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 46.8 | -26.8 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 9-4 | 69.2 | 44.7 | 24.5 | +4.14 | 31.8 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 44.7 | 21.9 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 6-2 | 75.0 | 44.7 | 30.3 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 9-2 | 81.8 | 44.7 | 37.1 | +6.04 | 54.9 |  |  | keep collecting (11/30) |
| money_moving+rlm | total | 13-6 | 68.4 | 45.3 | 23.1 | +5.64 | 29.7 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | total | 10-4 | 71.4 | 45.5 | 25.9 | +4.99 | 35.6 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 19-12 | 61.3 | 45.4 | 15.9 | +5.19 | 16.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 16-10 | 61.5 | 45.5 | 16.0 | +4.54 | 17.5 |  |  | keep collecting (26/30) |
| pin_move+rlm_ratio | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 44.7 | 21.9 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 6-2 | 75.0 | 44.7 | 30.3 | +3.39 | 42.4 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-3 | 75.0 | 44.7 | 30.3 | +5.04 | 42.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 46.1 | 3.9 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 46.1 | 3.9 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 44.7 | 21.9 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 18-13 | 58.1 | 45.4 | 12.6 | +3.32 | 10.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 9-4 | 69.2 | 44.7 | 24.5 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 14-8 | 63.6 | 44.7 | 18.9 | +4.58 | 20.8 |  |  | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | total | 6-3 | 66.7 | 44.7 | 21.9 | +2.39 | 26.6 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 11-6 | 64.7 | 44.7 | 20.0 | +3.93 | 23.1 |  |  | keep collecting (17/30) |
| rlm_ratio+sharp_gap | total | 9-4 | 69.2 | 44.7 | 24.5 | +4.04 | 31.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 25-9 | 73.5 | 54.0 | 19.5 | +13.89 | 40.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 48.7 | 1.3 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.6 | 50.4 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 41-71-1 | 36.6 | -3.3 | -19.9 |  |
| rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 4.8 | -7.9 |  |
| rlm_quiet | close | pin $50k+ | 26-55-1 | 32.1 | -6.4 | -24.5 |  |
| pin_move | close | 40k+ bets | 129-118 | 52.2 | 2.2 | -2.1 |  |
| pin_move | close | pin $10-50k | 49-30 | 62.0 | 11.3 | 16.0 |  |
| pin_move | close | pin $50k+ | 77-86 | 47.2 | -2.4 | -11.2 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 10.8 | 12.3 |  |
| money_delta | close | 40k+ bets | 41-67 | 38.0 | -4.1 | -20.3 |  |
| money_delta | close | pin $10-50k | 12-21 | 36.4 | -9.2 | -30.4 |  |
| money_delta | close | pin $50k+ | 29-46 | 38.7 | -1.9 | -15.8 |  |
| pin_rlm | close | 40k+ bets | 19-33 | 36.5 | -0.6 | -23.1 |  |
| pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_rlm | close | pin $50k+ | 11-29 | 27.5 | -7.7 | -37.9 |  |
| pre_move | close | 40k+ bets | 5-11 | 31.2 | -8.9 | -28.1 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -1.6 | -24.5 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -12.1 | -29.7 |  |
| follow_move | close | 40k+ bets | 199-190-2 | 51.2 | 0.8 | -4.3 |  |
| follow_move | close | pin $10-50k | 42-27 | 60.9 | 11.2 | 12.5 |  |
| follow_move | close | pin $50k+ | 96-102-2 | 48.5 | -2.5 | -9.4 |  |
| follow_move | close | pin limit <$10k | 61-61 | 50.0 | 0.2 | -5.3 |  |
| rlm | close | 40k+ bets | 46-78-1 | 37.1 | -3.1 | -19.2 |  |
| rlm | close | pin $10-50k | 18-18 | 50.0 | 6.3 | -5.0 |  |
| rlm | close | pin $50k+ | 28-60-1 | 31.8 | -6.9 | -24.9 |  |
| rlm_ratio | close | 40k+ bets | 19-35 | 35.2 | -3.0 | -24.3 |  |
| rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.0 | 16.4 |  |
| rlm_ratio | close | pin $50k+ | 11-30 | 26.8 | -9.6 | -37.2 |  |
| money_level | close | 40k+ bets | 201-135-2 | 59.8 | 1.9 | 3.2 |  |
| money_level | close | pin $10-50k | 65-44 | 59.6 | 4.0 | 9.1 |  |
| money_level | close | pin $50k+ | 136-91-2 | 59.9 | 0.8 | 0.4 |  |
| sharp_gap | close | 40k+ bets | 155-162-2 | 48.9 | 0.2 | -5.9 |  |
| sharp_gap | close | pin $10-50k | 56-48 | 53.8 | 2.9 | 1.1 |  |
| sharp_gap | close | pin $50k+ | 99-114-2 | 46.5 | -1.1 | -9.4 |  |
| money_moving | close | 40k+ bets | 130-165-2 | 44.1 | -5.1 | -16.3 |  |
| money_moving | close | pin $10-50k | 46-51 | 47.4 | -2.8 | -11.4 |  |
| money_moving | close | pin $50k+ | 84-114-2 | 42.4 | -6.3 | -18.6 |  |
| pin_value | close | 40k+ bets | 144-140 | 50.7 | 2.3 | -2.3 |  |
| pin_value | close | pin $10-50k | 25-25 | 50.0 | 0.7 | -6.1 |  |
| pin_value | close | pin $50k+ | 38-44 | 46.3 | 1.6 | -2.6 |  |
| pin_value | close | pin limit <$10k | 81-71 | 53.3 | 3.2 | -0.9 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 12.6 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 12.6 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 49-89-2 | 35.5 | 1.1 | -12.5 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.9 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 48-82-2 | 36.9 | 2.5 | -8.1 |  |
| follow_move+rlm | close | 40k+ bets | 46-78-1 | 37.1 | -3.1 | -19.2 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 41-71-1 | 36.6 | -3.3 | -19.9 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 19-35 | 35.2 | -3.0 | -24.3 |  |
| follow_move+sharp_gap | close | 40k+ bets | 72-72-1 | 50.0 | 1.1 | -5.2 |  |
| money_level+pin_value | close | 40k+ bets | 36-28 | 56.2 | 2.8 | 5.7 |  |
| rlm+rlm_quiet | close | 40k+ bets | 41-69-1 | 37.3 | -2.5 | -18.5 |  |
| rlm+rlm_ratio | close | 40k+ bets | 19-35 | 35.2 | -3.0 | -24.3 |  |
| rlm+sharp_gap | close | 40k+ bets | 28-46 | 37.8 | -3.1 | -21.2 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 14-28 | 33.3 | -3.6 | -27.8 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 23-37 | 38.3 | -2.0 | -20.4 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 19-35 | 35.2 | -3.0 | -24.3 |  |
| money_level+sharp_gap | close | 40k+ bets | 94-69-2 | 57.7 | 1.3 | 4.2 |  |
| consensus_gap+money_level | close | 40k+ bets | 17-14-1 | 54.8 | 8.3 | 10.2 |  |
| pre_move+sharp_gap | close | 40k+ bets | 5-11 | 31.2 | -8.9 | -28.1 |  |
| follow_move+money_level | close | 40k+ bets | 81-45-1 | 64.3 | 4.6 | 8.0 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -13.7 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.5 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 22-49-1 | 31.0 | -1.7 | -22.4 |  |
| follow_move+pin_value | close | 40k+ bets | 26-21 | 55.3 | 7.8 | 9.2 |  |
| pin_value+rlm | close | 40k+ bets | 6-13 | 31.6 | -6.2 | -26.3 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-13 | 31.6 | -6.2 | -26.3 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.0 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 28-34 | 45.2 | -0.6 | -15.9 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 2.5 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -0.0 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -1.9 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 12-27 | 30.8 | -3.4 | -19.7 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.6 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.5 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 15-41 | 26.8 | -5.4 | -27.5 |  |
| money_moving+pin_value | close | 40k+ bets | 21-33 | 38.9 | -7.1 | -22.3 |  |
| money_moving+pre_move | close | 40k+ bets | 2-5 | 28.6 | -11.1 | -45.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 89-106-1 | 45.6 | -2.6 | -11.2 |  |
| follow_move+money_moving | close | 40k+ bets | 57-75-2 | 43.2 | -6.5 | -19.1 |  |
| money_moving+rlm | close | 40k+ bets | 24-46-1 | 34.3 | -6.5 | -28.1 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 19-38-1 | 33.3 | -6.7 | -30.2 |  |
| money_level+money_moving | close | 40k+ bets | 77-63-1 | 55.0 | -2.6 | -3.0 |  |
| money_level+pin_move | close | 40k+ bets | 71-41 | 63.4 | 4.8 | 8.5 |  |
| money_moving+pin_move | close | 40k+ bets | 60-67 | 47.2 | -1.8 | -12.5 |  |
| pin_move+pin_value | close | 40k+ bets | 30-35 | 46.2 | 0.4 | -7.2 |  |
| pin_move+sharp_gap | close | 40k+ bets | 69-66 | 51.1 | 2.8 | -3.7 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 0.4 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 10-16 | 38.5 | 9.3 | 2.6 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 6-20 | 23.1 | -6.1 | -41.9 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -0.0 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 17-33 | 34.0 | -7.4 | -29.4 |  |
| follow_move+pin_rlm | close | 40k+ bets | 18-27 | 40.0 | 2.3 | -15.6 |  |
| money_delta+money_level | close | 40k+ bets | 7-8 | 46.7 | 6.3 | 4.9 |  |
| money_delta+money_moving | close | 40k+ bets | 38-56 | 40.4 | -1.6 | -14.4 |  |
| money_delta+pin_rlm | close | 40k+ bets | 13-19 | 40.6 | 2.8 | -16.7 |  |
| money_delta+rlm | close | 40k+ bets | 16-29 | 35.6 | -5.3 | -26.0 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 13-20 | 39.4 | 0.9 | -16.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 34-49 | 41.0 | -0.5 | -12.4 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.6 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 18-26 | 40.9 | 2.7 | -14.4 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 18-28 | 39.1 | 0.7 | -16.2 |  |
| pin_rlm+rlm | close | 40k+ bets | 18-27 | 40.0 | 2.3 | -15.6 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 18-27 | 40.0 | 2.3 | -15.6 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 19-33 | 36.5 | -0.6 | -23.1 |  |
| follow_move+pin_move | close | 40k+ bets | 107-92 | 53.8 | 3.3 | 0.1 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 34-52 | 39.5 | -1.1 | -14.4 |  |
| money_delta+pin_move | close | 40k+ bets | 20-31 | 39.2 | -3.0 | -21.6 |  |
| money_delta+pin_value | close | 40k+ bets | 3-13 | 18.8 | -22.4 | -65.0 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-22 | 33.3 | -6.5 | -31.1 |  |
| pin_move+pin_rlm | close | 40k+ bets | 18-30 | 37.5 | -0.3 | -23.9 |  |
| pin_move+rlm | close | 40k+ bets | 38-57 | 40.0 | -1.1 | -14.5 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 17-25 | 40.5 | 2.2 | -17.8 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-11 | 15.4 | -18.5 | -71.2 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 14-21 | 40.0 | 4.0 | -13.4 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-7 | 22.2 | -12.2 | -58.4 |  |
| money_delta+pre_move | close | 40k+ bets | 2-4 | 33.3 | -5.5 | -36.7 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 6.6 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.2 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.2 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -56.6 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 6.0 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.3 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-14 | 48.1 | -1.3 | -9.4 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -1.6 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 14-9 | 60.9 | 6.1 | 14.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.2 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 19.6 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 25-17 | 59.5 | 9.7 | 10.8 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -6.2 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 31-29 | 51.7 | 1.2 | -2.1 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.2 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.6 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 20-16 | 55.6 | 6.1 | 3.0 |  |
| follow_move+rlm | close | pin $10-50k | 18-18 | 50.0 | 6.3 | -5.0 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 4.8 | -7.9 |  |
| money_moving+rlm | close | pin $10-50k | 12-8 | 60.0 | 16.3 | 13.7 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 9-6 | 60.0 | 16.6 | 13.9 |  |
| rlm+rlm_quiet | close | pin $10-50k | 15-16 | 48.4 | 4.8 | -7.9 |  |
| money_level+money_moving | close | pin $10-50k | 28-19 | 59.6 | 3.5 | 10.0 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 15.1 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 26-18 | 59.1 | 8.3 | 9.9 |  |
| money_moving+pin_value | close | pin $10-50k | 10-14 | 41.7 | -9.0 | -21.5 |  |
| pin_move+pin_value | close | pin $10-50k | 16-11 | 59.3 | 9.2 | 11.9 |  |
| pin_move+sharp_gap | close | pin $10-50k | 29-20 | 59.2 | 8.6 | 11.8 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 11-17 | 39.3 | -6.4 | -24.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 10-13 | 43.5 | -2.0 | -17.0 |  |
| follow_move+money_delta | close | pin $10-50k | 8-6 | 57.1 | 13.5 | 8.8 |  |
| follow_move+pin_move | close | pin $10-50k | 38-22 | 63.3 | 13.0 | 18.1 |  |
| follow_move+pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| follow_move+pin_value | close | pin $10-50k | 10-7 | 58.8 | 10.0 | 11.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.0 | 16.4 |  |
| money_delta+pin_move | close | pin $10-50k | 8-8 | 50.0 | 5.6 | -4.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 5-2 | 71.4 | 28.9 | 35.7 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -35.3 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 8-5 | 61.5 | 18.0 | 17.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 12.5 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 5-3 | 62.5 | 19.7 | 18.8 |  |
| money_moving+pin_rlm | close | pin $10-50k | 8-3 | 72.7 | 29.4 | 37.6 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_move+pin_rlm | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_move+rlm | close | pin $10-50k | 16-13 | 55.2 | 10.6 | 4.9 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 13-11 | 54.2 | 9.6 | 3.2 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 5-3 | 62.5 | 19.7 | 18.6 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 8-4 | 66.7 | 23.2 | 26.1 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.3 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.3 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.0 | 16.4 |  |
| rlm+sharp_gap | close | pin $10-50k | 12-9 | 57.1 | 13.1 | 8.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 5-4 | 55.6 | 12.5 | 5.4 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 9-7 | 56.2 | 12.5 | 6.8 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 8-5 | 61.5 | 18.0 | 16.4 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.3 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.3 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.3 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.3 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 28-60-1 | 31.8 | -6.9 | -24.9 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 26-55-1 | 32.1 | -6.4 | -24.5 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-30 | 26.8 | -9.6 | -37.2 |  |
| follow_move+sharp_gap | close | pin $50k+ | 47-55-1 | 46.1 | -2.4 | -11.7 |  |
| money_level+pin_value | close | pin $50k+ | 22-19 | 53.7 | 1.0 | 0.7 |  |
| rlm+rlm_quiet | close | pin $50k+ | 26-53-1 | 32.9 | -5.3 | -22.6 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-30 | 26.8 | -9.6 | -37.2 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-37 | 30.2 | -9.6 | -32.9 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-24 | 27.3 | -8.0 | -36.9 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-30 | 31.8 | -7.3 | -30.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-30 | 26.8 | -9.6 | -37.2 |  |
| consensus_gap+money_level | close | pin $50k+ | 16-14-1 | 53.3 | 7.6 | 9.6 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -12.1 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 56-37-1 | 60.2 | -0.7 | -2.4 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -13.7 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.2 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 21-46-1 | 31.3 | -1.0 | -19.7 |  |
| follow_move+pin_value | close | pin $50k+ | 13-14 | 48.1 | 1.7 | -0.8 |  |
| pin_value+rlm | close | pin $50k+ | 2-8 | 20.0 | -11.9 | -35.3 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-8 | 20.0 | -11.9 | -35.3 |  |
| money_level+sharp_gap | close | pin $50k+ | 56-45-2 | 55.4 | -1.5 | -2.0 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 3.8 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 1.3 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -0.6 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 12-24 | 33.3 | -1.3 | -13.0 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.2 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 15-20 | 42.9 | -0.2 | -20.9 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.6 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.5 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 15-38 | 28.3 | -4.1 | -23.4 |  |
| money_moving+pin_value | close | pin $50k+ | 11-19 | 36.7 | -5.5 | -23.0 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 1.1 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 34-49 | 41.0 | -7.1 | -24.5 |  |
| pin_move+pin_value | close | pin $50k+ | 13-23 | 36.1 | -6.1 | -21.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 10-15 | 40.0 | 10.8 | 6.7 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 6-19 | 24.0 | -5.2 | -39.6 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 1.2 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-27 | 25.0 | -15.5 | -44.3 |  |
| follow_move+money_moving | close | pin $50k+ | 37-59-2 | 38.5 | -11.2 | -27.2 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-23 | 30.3 | -5.3 | -30.8 |  |
| money_delta+money_level | close | pin $50k+ | 5-8 | 38.5 | -0.4 | -8.0 |  |
| money_delta+money_moving | close | pin $50k+ | 27-39 | 40.9 | 0.4 | -10.0 |  |
| money_delta+pin_rlm | close | pin $50k+ | 8-17 | 32.0 | -4.6 | -31.4 |  |
| money_delta+rlm | close | pin $50k+ | 8-24 | 25.0 | -14.7 | -43.6 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-17 | 32.0 | -5.1 | -27.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 24-36 | 40.0 | -0.0 | -10.7 |  |
| money_level+money_moving | close | pin $50k+ | 49-44-1 | 52.7 | -5.8 | -9.5 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.6 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.6 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.6 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 10-23 | 30.3 | -6.2 | -31.8 |  |
| money_moving+rlm | close | pin $50k+ | 12-38-1 | 24.0 | -15.6 | -44.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-24 | 29.4 | -7.3 | -31.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 58-77-1 | 43.0 | -4.4 | -15.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-23 | 30.3 | -5.3 | -30.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-23 | 30.3 | -5.3 | -30.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 11-29 | 27.5 | -7.7 | -37.9 |  |
| follow_move+pin_move | close | pin $50k+ | 66-69 | 48.9 | -1.7 | -9.1 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 21-41 | 33.9 | -5.2 | -21.3 |  |
| money_delta+pin_move | close | pin $50k+ | 12-23 | 34.3 | -7.0 | -29.3 |  |
| money_delta+pin_value | close | pin $50k+ | 2-4 | 33.3 | -0.8 | -38.4 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-18 | 25.0 | -13.6 | -45.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-32-1 | 23.8 | -15.1 | -45.5 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-26 | 27.8 | -8.1 | -40.6 |  |
| pin_move+rlm | close | pin $50k+ | 22-44 | 33.3 | -6.2 | -23.0 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-21 | 30.0 | -6.3 | -35.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 40-46 | 46.5 | -0.6 | -12.5 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-9 | 0.0 | -30.8 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-18 | 33.3 | -0.6 | -22.8 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-5 | 0.0 | -29.2 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -17.7 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 6.6 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.8 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 42-29 | 59.2 | -1.1 | -4.3 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.2 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.2 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -56.6 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 26.3 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.4 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-14 | 39.1 | -7.7 | -25.4 | 0.33 |
| rlm_quiet | early | pin $10-50k | 7-7 | 50.0 | 2.8 | -4.9 | 0.43 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.6 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 59-55 | 51.8 | -1.6 | -2.0 | 0.67 |
| pin_move | early | pin $10-50k | 19-20 | 48.7 | -4.6 | -13.7 | 0.17 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.8 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 40-34 | 54.1 | 0.9 | 5.5 | 0.87 |
| pin_rlm | early | <10k bets | 7-12 | 36.8 | 6.8 | 10.3 | 0.1 |
| pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -0.6 | -24.6 | 0.64 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.8 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.7 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 27-52-1 | 34.2 | -0.7 | -16.7 | -0.19 |
| pre_move | early | pin $10-50k | 8-16 | 33.3 | 0.0 | -17.7 | -0.5 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.2 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 18-30-1 | 37.5 | 2.0 | -8.1 | 0.14 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.6 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-37-1 | 49.3 | -1.7 | -5.5 | -0.14 |
| follow_move | early | pin $10-50k | 21-21 | 50.0 | -1.3 | -4.4 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.9 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.1 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-14 | 39.1 | -6.5 | -25.0 | 0.28 |
| rlm | early | pin $10-50k | 6-6 | 50.0 | 4.4 | -4.3 | 0.46 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -15.9 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.9 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.1 | -19.9 | -0.06 |
| money_level | early | <10k bets | 185-114-2 | 61.9 | 3.7 | 6.5 | -0.27 |
| money_level | early | pin $10-50k | 52-49 | 51.5 | -5.2 | -9.7 | -0.1 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.4 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 111-61-2 | 64.5 | 5.8 | 10.0 | -0.52 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.0 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.3 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 154-126-1 | 55.0 | 7.1 | 7.1 | 0.01 |
| sharp_gap | early | pin $10-50k | 48-49 | 49.5 | 1.4 | -3.8 | -0.37 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.0 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 91-67-1 | 57.6 | 9.9 | 12.9 | 0.15 |
| money_moving | early | <10k bets | 37-30 | 55.2 | 4.8 | 5.3 | -0.47 |
| money_moving | early | pin $10-50k | 17-12 | 58.6 | 8.4 | 16.3 | -0.03 |
| money_moving | early | pin limit <$10k | 16-15 | 51.6 | 0.2 | -5.8 | -0.85 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.9 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.8 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 84-90 | 48.3 | 0.3 | -5.3 | 0.24 |
| pin_value | early | pin $10-50k | 18-14 | 56.2 | 5.6 | 14.2 | 0.11 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.2 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 68-80 | 45.9 | -1.6 | -10.8 | 0.25 |
| book_lag | early | <10k bets | 14-9 | 60.9 | 13.1 | 31.1 | -1.05 |
| book_lag | early | pin $10-50k | 9-4 | 69.2 | 21.0 | 57.5 | -0.45 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.1 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.3 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 44-82-2 | 34.9 | 0.3 | -14.2 | 0.32 |
| consensus_gap | early | pin $10-50k | 18-30 | 37.5 | -0.4 | -11.6 | 0.6 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.1 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 21-44-2 | 32.3 | -0.1 | -15.3 | 0.0 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -6.0 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.8 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.8 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 6.6 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.8 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.7 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.6 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.7 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.7 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.6 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 1.8 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 7.9 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-3 | 66.7 | 11.5 | 25.6 | 0.44 |
| follow_move+sharp_gap | early | <10k bets | 18-13 | 58.1 | 4.9 | 11.9 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-14 | 61.1 | 4.8 | 10.7 | -0.9 |
| money_level+pin_value | early | <10k bets | 23-18 | 56.1 | 3.0 | 5.6 | -0.13 |
| money_level+sharp_gap | early | <10k bets | 106-58 | 64.6 | 9.5 | 18.0 | -0.2 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.7 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-12 | 63.6 | 14.9 | 26.0 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 27-27 | 50.0 | 3.8 | 0.6 | 0.39 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.8 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.2 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-14 | 39.1 | -6.5 | -25.0 | 0.28 |
| follow_move+rlm_quiet | early | <10k bets | 9-14 | 39.1 | -7.7 | -25.4 | 0.33 |
| rlm+rlm_quiet | early | <10k bets | 8-13 | 38.1 | -7.8 | -27.1 | 0.33 |
| pin_move+pin_value | early | <10k bets | 13-13 | 50.0 | 1.2 | 12.3 | 0.77 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.4 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 31-49-1 | 38.8 | 4.7 | -8.4 | 0.27 |
| pin_move+sharp_gap | early | <10k bets | 32-20 | 61.5 | 9.8 | 25.0 | 0.29 |
| consensus_gap+money_level | early | <10k bets | 16-9-1 | 64.0 | 16.0 | 17.9 | 0.14 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.2 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 4-5 | 44.4 | 4.4 | -12.3 | -1.22 |
| pre_move+sharp_gap | early | <10k bets | 27-52-1 | 34.2 | -0.7 | -16.7 | -0.19 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -7.9 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-26 | 61.2 | 0.9 | 3.2 | 0.39 |
| money_moving+pin_move | early | <10k bets | 5-6 | 45.5 | -10.1 | -19.9 | -0.51 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 4.1 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 14-37-1 | 27.5 | -1.8 | -20.2 | -0.15 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 7-12 | 36.8 | 6.8 | 10.3 | 0.1 |
| pin_rlm+sharp_gap | early | <10k bets | 7-12 | 36.8 | 6.8 | 10.3 | 0.1 |
| book_lag+money_level | early | <10k bets | 7-4 | 63.6 | 6.9 | 17.9 | -0.17 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.8 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-3 | 76.9 | 30.8 | 57.3 | -1.13 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.3 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 43.4 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -12.9 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 15.2 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 8.3 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.2 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.8 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.2 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.8 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-14 | 44.0 | -10.0 | -15.2 | -0.16 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 23.3 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-3 | 50.0 | 0.0 | -4.5 | 0.5 |
| pin_move+rlm_quiet | early | <10k bets | 3-3 | 50.0 | 0.0 | -4.5 | 0.5 |
| pin_move+pin_rlm | early | <10k bets | 5-4 | 55.6 | 24.6 | 74.1 | 0.64 |
| pin_move+pre_move | early | <10k bets | 5-4 | 55.6 | 24.6 | 74.1 | 0.64 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 46.0 | 83.7 | -0.38 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.8 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.6 | 83.3 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 4.2 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 32-30 | 51.6 | -2.0 | -5.0 | -0.39 |
| pin_value+sharp_gap | early | pin $10-50k | 9-10 | 47.4 | -2.8 | -10.2 | 0.09 |
| money_level+pre_move | early | pin $10-50k | 2-4 | 33.3 | -5.4 | -31.5 | -0.23 |
| pre_move+sharp_gap | early | pin $10-50k | 8-16 | 33.3 | 0.0 | -17.7 | -0.5 |
| consensus_gap+pre_move | early | pin $10-50k | 6-12 | 33.3 | 4.1 | -12.9 | 0.07 |
| consensus_gap+sharp_gap | early | pin $10-50k | 12-18 | 40.0 | 4.3 | -10.7 | -0.05 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -4.8 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.5 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-1 | 85.7 | 31.0 | 61.5 | 0.43 |
| follow_move+sharp_gap | early | pin $10-50k | 11-8 | 57.9 | 4.1 | 10.4 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-7 | 46.2 | -10.6 | -17.0 | -0.32 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.7 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-5 | 61.5 | 15.4 | 31.9 | 0.17 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.5 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.8 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.3 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-6 | 50.0 | 4.4 | -4.3 | 0.46 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-7 | 50.0 | 2.8 | -4.9 | 0.43 |
| rlm+rlm_quiet | early | pin $10-50k | 6-6 | 50.0 | 4.4 | -4.3 | 0.46 |
| book_lag+money_level | early | pin $10-50k | 4-3 | 57.1 | 4.4 | 12.0 | 0.49 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.2 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-3 | 66.7 | 19.2 | 35.2 | -1.1 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.2 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 43.4 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-7 | 53.3 | 4.8 | 1.4 | 0.97 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.4 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.8 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.9 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 25.3 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -0.6 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.8 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 20.8 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-5 | 28.6 | -0.6 | -24.6 | 0.64 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-5 | 28.6 | -0.6 | -24.6 | 0.64 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-9 | 47.1 | -6.5 | -9.6 | -0.18 |
| pin_move+pin_value | early | pin $10-50k | 5-4 | 55.6 | 4.9 | 2.2 | 0.49 |
| pin_move+sharp_gap | early | pin $10-50k | 8-8 | 50.0 | -1.6 | -9.1 | -1.05 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -6.6 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 43.4 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.2 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.8 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -29.2 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -29.2 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -33.9 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.6 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.2 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.6 | 90.9 | 1.0 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 56.6 | 90.9 | 1.0 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.6 | 83.3 | 0.5 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.9 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.1 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.2 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.2 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.2 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.8 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.8 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 12-11 | 52.2 | -0.5 | -2.0 | -0.28 |
| money_level+sharp_gap | early | pin limit <$10k | 62-27 | 69.7 | 13.9 | 26.9 | -0.29 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.6 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.9 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.2 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -15.9 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.6 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.6 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-9 | 47.1 | -0.8 | 17.7 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.1 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 15-27-1 | 35.7 | 2.9 | -9.2 | 0.09 |
| money_level+money_moving | early | pin limit <$10k | 13-7 | 65.0 | 9.0 | 16.9 | -1.49 |
| pin_move+sharp_gap | early | pin limit <$10k | 24-11 | 68.6 | 17.4 | 44.1 | 0.75 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.3 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.7 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.8 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.9 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 18-30-1 | 37.5 | 2.0 | -8.1 | 0.14 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.6 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-7 | 56.2 | 6.6 | 5.0 | -1.02 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.2 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21-1 | 27.6 | -1.6 | -13.6 | -0.11 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.8 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -8.8 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 32.7 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -15.9 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.3 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.2 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-11 | 71.1 | 9.2 | 17.8 | 0.47 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.3 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -17.5 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.6 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -28.3 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -28.3 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 40.0 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 40.0 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.6 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.8 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.4 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.1 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.8 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.8 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
