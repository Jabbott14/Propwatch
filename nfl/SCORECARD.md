# NFL scorecard

Generated 2026-12-22 07:04 UTC. 116 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 73 on or after it (forward).**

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
this sample ran **55.7% favourites** (n=115)
**56.0% overs** (n=116) and **69.6% moneyline favourites** (n=115) and **51.3% team-total overs** (n=232).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=73 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | both | 45-42 | 51.7 | 51.0 | 0.7 | +1.31 | 1.5 | 0.54 | 46.0 | no edge shown yet |
| pin_rlm | both | 6-8 | 42.9 | 36.6 | 6.3 | +4.87 | 34.8 | 0.42 | 50.0 | keep collecting (14/30) |
| pre_move | both | 22-40-1 | 35.5 | 38.4 | -2.9 | -3.29 | -5.2 | -0.16 | 41.3 | DROP: below break-even |
| follow_move | both | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 126-90-2 | 58.3 | 55.9 | 2.5 | +1.93 | 0.9 | -0.22 | 37.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 103-97-1 | 51.5 | 47.8 | 3.7 | +8.62 | 4.3 | -0.02 | 40.8 | no edge shown yet |
| money_moving | both | 23-21 | 52.3 | 50.1 | 2.2 | +1.1 | 2.5 | -0.72 | 29.5 | no edge shown yet |
| pin_value | both | 58-70 | 45.3 | 48.1 | -2.8 | -11.77 | -9.2 | 0.24 | 39.8 | DROP: below break-even |
| book_lag | both | 12-8 | 60.0 | 48.6 | 11.4 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 39.0 | -1.5 | +0.41 | 0.5 | 0.38 | 46.7 | DROP: below break-even |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.6 | 12.3 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 40.7 | -7.4 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 38.7 | 0.3 | +1.59 | 2.6 | 0.18 | 45.0 | DROP: below break-even |
| follow_move+rlm | both | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 15-16 | 48.4 | 51.7 | -3.4 | -2.78 | -9.0 | -0.19 | 35.5 | no edge shown yet |
| money_level+sharp_gap | both | 65-44 | 59.6 | 53.3 | 6.3 | +11.13 | 10.2 | -0.17 | 38.5 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 46.0 | -7.6 | -7.47 | -19.1 | 0.26 | 43.6 | DROP: below break-even |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 50.0 | -6.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 28-23 | 54.9 | 55.8 | -0.9 | -3.41 | -6.7 | 0.07 | 41.2 | no edge shown yet |
| pre_move+sharp_gap | both | 22-40-1 | 35.5 | 38.4 | -2.9 | -3.29 | -5.2 | -0.16 | 41.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 36.1 | -4.4 | +0.22 | 0.5 | -0.15 | 38.1 | DROP: below break-even |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.4 | -17.9 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 50.0 | 4.2 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 50.0 | -7.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 9-9 | 50.0 | 50.0 | 0.0 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 23-18 | 56.1 | 49.7 | 6.4 | +7.79 | 19.0 | 0.12 | 46.3 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 51.4 | 8.6 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 52.8 | 27.2 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 50.0 | -16.7 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 50.0 | 0.0 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 50.0 | -10.0 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 50.0 | -16.7 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 36.9 | 25.6 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 36.9 | 25.6 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_rlm+pre_move | both | 6-8 | 42.9 | 36.6 | 6.3 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-8 | 42.9 | 36.6 | 6.3 | +4.87 | 34.8 | 0.42 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 36.1 | 2.4 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 36.1 | -11.1 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 38.1 | 33.3 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 38.9 | 61.1 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.9 | 27.8 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.5 | 53.5 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-11 | 47.6 | 47.4 | 0.3 | +2.55 | 12.2 | 0.72 | 47.6 | keep collecting (21/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 40.0 | 4.5 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-11 | 52.2 | 53.9 | -1.7 | -0.71 | -3.1 | -1.14 | 30.4 | keep collecting (23/30) |
| money_moving+sharp_gap | both | 14-9 | 60.9 | 48.9 | 12.0 | +5.42 | 23.6 | -0.65 | 43.5 | keep collecting (23/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.0 | 12.5 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-6 | 40.0 | 52.8 | -12.8 | -3.14 | -31.4 | -0.36 | 30.0 | keep collecting (10/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.1 | -11.6 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 40.1 | 2.8 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-2 | 60.0 | 38.9 | 21.1 | +1.75 | 35.0 | -0.5 | 20.0 | keep collecting (5/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.3 | -6.0 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 36.1 | 63.9 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | moneyline | 19-15 | 55.9 | 52.5 | 3.4 | +4.58 | 13.5 | 1.2 | 61.8 | no edge shown yet |
| pin_move | spread | 13-15 | 46.4 | 50.0 | -3.6 | -3.16 | -11.3 | 0.09 | 32.1 | keep collecting (28/30) |
| pin_move | total | 13-12 | 52.0 | 50.3 | 1.7 | -0.12 | -0.5 | 0.16 | 40.0 | keep collecting (25/30) |
| pin_rlm | moneyline | 5-8 | 38.5 | 36.1 | 2.4 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 14-28-1 | 33.3 | 36.1 | -2.8 | +1.42 | 3.3 | -0.44 | 37.2 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 7-11 | 38.9 | 42.5 | -3.6 | -4.58 | -25.4 | 0.56 | 55.6 | keep collecting (18/30) |
| follow_move | spread | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | spread | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 48-24-1 | 66.7 | 61.2 | 5.5 | -3.24 | -4.4 | -0.21 | 46.6 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 37-34-1 | 52.1 | 50.0 | 2.1 | -0.8 | -1.1 | -0.1 | 30.6 | no edge shown yet |
| money_level | total | 41-32 | 56.2 | 56.3 | -0.1 | +5.97 | 8.2 | -0.34 | 35.6 | no edge shown yet |
| sharp_gap | moneyline | 28-38-1 | 42.4 | 43.3 | -0.8 | -0.2 | -0.3 | -0.35 | 40.3 | DROP: below break-even |
| sharp_gap | spread | 35-29 | 54.7 | 50.0 | 4.7 | +2.16 | 3.4 | -0.08 | 35.9 | no edge shown yet |
| sharp_gap | total | 40-30 | 57.1 | 50.0 | 7.1 | +6.66 | 9.5 | 0.36 | 45.7 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.5 | -9.0 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 13-7 | 65.0 | 50.0 | 15.0 | +4.93 | 24.7 | -0.17 | 30.0 | keep collecting (20/30) |
| money_moving | total | 7-9 | 43.8 | 51.9 | -8.1 | -2.58 | -16.1 | -0.88 | 25.0 | keep collecting (16/30) |
| pin_value | moneyline | 4-11 | 26.7 | 38.0 | -11.3 | -0.02 | -0.1 | 1.45 | 53.3 | keep collecting (15/30) |
| pin_value | spread | 12-9 | 57.1 | 50.0 | 7.1 | +1.48 | 7.1 | 0.14 | 33.3 | keep collecting (21/30) |
| pin_value | total | 13-20 | 39.4 | 47.9 | -8.6 | -8.41 | -25.5 | 0.06 | 42.4 | no edge shown yet |
| pin_value | tt_away | 14-12 | 53.8 | 50.0 | 3.8 | +0.0 | 0.0 | -0.08 | 30.8 | keep collecting (26/30) |
| pin_value | tt_home | 15-18 | 45.5 | 50.2 | -4.8 | -4.83 | -14.6 | 0.18 | 42.4 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 47.7 | 10.6 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 36.5 | -3.2 | -0.19 | -0.3 | 0.42 | 45.2 | DROP: below break-even |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.0 | 6.2 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 36.1 | -14.7 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 36.1 | -4.4 | +0.22 | 0.5 | -0.15 | 38.1 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 36.1 | -2.8 | -0.32 | -0.6 | 0.02 | 38.8 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 36.1 | -23.6 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 36.1 | -25.0 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 14-28-1 | 33.3 | 36.1 | -2.8 | +1.42 | 3.3 | -0.44 | 37.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.6 | 12.0 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 54.6 | 12.0 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 62.3 | -1.2 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 36.1 | 2.4 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 36.1 | -11.1 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-8 | 38.5 | 36.1 | 2.4 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-8 | 38.5 | 36.1 | 2.4 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 36.1 | 30.6 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 36.1 | 63.9 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 36.1 | 63.9 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 15-9 | 62.5 | 55.8 | 6.7 | +0.78 | 3.2 | -0.68 | 41.7 | keep collecting (24/30) |
| pin_move+sharp_gap | moneyline | 9-7 | 56.2 | 48.3 | 8.0 | +6.04 | 37.7 | 0.03 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 38.0 | 8.7 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 36.1 | 21.0 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 36.1 | 21.0 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 36.1 | 63.9 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 39.6 | 10.4 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 40.7 | 9.3 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 36.1 | 3.9 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 36.1 | 63.9 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 54.6 | 12.0 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 63.9 | -13.9 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 2-2 | 50.0 | 36.1 | 13.9 | +0.88 | 22.0 | -0.63 | 25.0 | keep collecting (4/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 36.1 | -2.8 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 36.1 | 13.9 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 50.0 | 13.6 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.0 | 13.6 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 50.0 | 8.8 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-20 | 55.6 | 50.0 | 5.6 | +2.4 | 5.3 | -0.07 | 35.6 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-8 | 50.0 | 50.0 | 0.0 | -1.0 | -6.2 | 0.0 | 31.2 | keep collecting (16/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 50.0 | -6.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 50.0 | 4.2 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 50.0 | -7.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 9-9 | 50.0 | 50.0 | 0.0 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 50.0 | -7.9 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 6-7 | 46.2 | 50.0 | -3.8 | -1.53 | -11.8 | -0.35 | 30.8 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 50.0 | -16.7 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 50.0 | -10.0 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.47 | 6.7 | 0.29 | 42.9 | keep collecting (7/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.52 | 7.4 | -0.07 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.4 | -20.0 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 5-5 | 50.0 | 50.0 | 0.0 | -0.46 | -4.6 | -0.1 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 7-2 | 77.8 | 50.0 | 27.8 | +4.29 | 47.7 | -0.11 | 44.4 | keep collecting (9/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-5 | 64.3 | 55.4 | 8.9 | +3.24 | 23.2 | -0.14 | 42.9 | keep collecting (14/30) |
| pre_move+sharp_gap | total | 7-11 | 38.9 | 42.5 | -3.6 | -4.58 | -25.4 | 0.56 | 55.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-15 | 62.5 | 55.7 | 6.8 | +7.96 | 19.9 | 0.03 | 40.0 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 42.5 | -2.5 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 47.8 | -5.0 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 8-4 | 66.7 | 51.3 | 15.4 | +3.28 | 27.3 | 0.75 | 58.3 | keep collecting (12/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.4 | 0.12 | 25.0 | keep collecting (8/30) |
| money_level+pin_value | total | 5-8 | 38.5 | 55.2 | -16.8 | -3.48 | -26.7 | -0.54 | 38.5 | keep collecting (13/30) |
| money_level+money_moving | total | 5-5 | 50.0 | 57.5 | -7.5 | -0.4 | -4.0 | -1.3 | 20.0 | keep collecting (10/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.5 | -28.5 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-5 | 50.0 | 53.0 | -3.0 | -0.49 | -4.9 | -0.4 | 40.0 | keep collecting (10/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 42.5 | -9.1 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 35-45-1 | 43.8 | 43.3 | 0.4 | -2.94 | -3.6 |  |  | DROP: below break-even |
| pin_move | both | 91-87 | 51.1 | 49.8 | 1.3 | -3.82 | -2.1 |  |  | no edge shown yet |
| money_delta | both | 32-42 | 43.2 | 44.6 | -1.3 | -1.86 | -2.5 |  |  | DROP: below break-even |
| pin_rlm | both | 15-25 | 37.5 | 42.1 | -4.6 | -3.66 | -9.2 |  |  | DROP: below break-even |
| pre_move | both | 2-3 | 40.0 | 40.2 | -0.2 | -1.11 | -22.2 |  |  | keep collecting (5/30) |
| follow_move | both | 140-132-2 | 51.5 | 50.3 | 1.2 | -7.4 | -2.7 |  |  | no edge shown yet |
| rlm | both | 37-48-1 | 43.5 | 43.4 | 0.1 | -4.2 | -4.9 |  |  | DROP: below break-even |
| rlm_ratio | both | 13-23 | 36.1 | 42.5 | -6.4 | -7.96 | -22.1 |  |  | DROP: below break-even |
| money_level | both | 122-94-2 | 56.5 | 55.4 | 1.1 | -3.85 | -1.8 |  |  | no edge shown yet |
| sharp_gap | both | 98-100-2 | 49.5 | 48.7 | 0.8 | -0.22 | -0.1 |  |  | no edge shown yet |
| money_moving | both | 95-109-2 | 46.6 | 50.7 | -4.1 | -16.97 | -8.2 |  |  | DROP: below break-even |
| pin_value | both | 89-96 | 48.1 | 48.7 | -0.6 | -5.26 | -2.8 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 38.9 | -1.1 | +3.16 | 3.4 |  |  | DROP: below break-even |
| follow_move+money_level | both | 51-32-1 | 61.4 | 56.7 | 4.8 | +2.32 | 2.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+money_moving | both | 41-48-2 | 46.1 | 51.1 | -5.0 | -12.7 | -14.0 |  |  | no edge shown yet |
| money_level+money_moving | both | 54-49-1 | 52.4 | 56.0 | -3.6 | -7.02 | -6.7 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 12-23 | 34.3 | 45.1 | -10.8 | -7.9 | -22.6 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 41-45 | 47.7 | 50.3 | -2.7 | -9.69 | -11.3 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 64-69-1 | 48.1 | 49.7 | -1.5 | -2.27 | -1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 48-47 | 50.5 | 48.8 | 1.7 | -3.69 | -3.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 37.0 | 1.7 | +1.52 | 4.9 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 10-18 | 35.7 | 36.1 | -0.4 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 36.1 | 0.9 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 36.1 | -9.4 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 37.2 | -6.6 | -5.28 | -10.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 37-48-1 | 43.5 | 43.4 | 0.1 | -4.2 | -4.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 35-45-1 | 43.8 | 43.3 | 0.4 | -2.94 | -3.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-23 | 36.1 | 42.5 | -6.4 | -7.96 | -22.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 47-46-1 | 50.5 | 49.0 | 1.5 | -3.16 | -3.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 35-44-1 | 44.3 | 43.2 | 1.1 | -1.94 | -2.4 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 13-23 | 36.1 | 42.5 | -6.4 | -7.96 | -22.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 21-29 | 42.0 | 44.0 | -2.0 | -6.39 | -12.8 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 11-20 | 35.5 | 42.0 | -6.5 | -6.7 | -21.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 19-25 | 43.2 | 43.7 | -0.5 | -4.13 | -9.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 13-23 | 36.1 | 42.5 | -6.4 | -7.96 | -22.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 76-67 | 53.1 | 50.0 | 3.1 | +1.72 | 1.2 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 13-19 | 40.6 | 42.7 | -2.0 | -3.96 | -12.4 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 14-17 | 45.2 | 43.4 | 1.8 | +3.02 | 9.7 |  |  | no edge shown yet |
| money_moving+rlm | both | 18-25-1 | 41.9 | 45.0 | -3.1 | -5.78 | -13.1 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 16-22-1 | 42.1 | 44.9 | -2.8 | -4.52 | -11.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 12-17 | 41.4 | 43.6 | -2.2 | -3.28 | -11.3 |  |  | keep collecting (29/30) |
| pin_move+pin_rlm | both | 13-24 | 35.1 | 42.5 | -7.4 | -10.41 | -28.1 |  |  | DROP: below break-even |
| pin_move+rlm | both | 31-39 | 44.3 | 43.8 | 0.5 | -3.23 | -4.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 29-36 | 44.6 | 43.6 | 1.0 | -1.97 | -3.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 12-19 | 38.7 | 42.9 | -4.2 | -6.41 | -20.7 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 13-19 | 40.6 | 42.7 | -2.0 | -3.96 | -12.4 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 11-16 | 40.7 | 42.2 | -1.4 | -2.7 | -10.0 |  |  | keep collecting (27/30) |
| pin_rlm+rlm_ratio | both | 13-19 | 40.6 | 42.7 | -2.0 | -3.96 | -12.4 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 15-25 | 37.5 | 42.1 | -4.6 | -3.66 | -9.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 46-31 | 59.7 | 55.6 | 4.1 | +2.7 | 3.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 53-44-2 | 54.6 | 54.2 | 0.4 | +1.89 | 1.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 37.4 | -7.1 | -5.25 | -15.9 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 19-26 | 42.2 | 46.6 | -4.3 | -5.05 | -11.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 11-21 | 34.4 | 45.3 | -10.9 | -9.68 | -30.2 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 14-21 | 40.0 | 45.1 | -5.1 | -6.91 | -19.7 |  |  | no edge shown yet |
| money_delta+rlm | both | 11-19 | 36.7 | 45.0 | -8.3 | -7.68 | -25.6 |  |  | DROP: below break-even |
| money_delta+rlm_quiet | both | 9-17 | 34.6 | 44.8 | -10.2 | -7.42 | -28.5 |  |  | keep collecting (26/30) |
| money_delta+sharp_gap | both | 26-28 | 48.1 | 43.8 | 4.4 | +6.67 | 12.3 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 36.1 | 6.0 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 38.4 | -10.6 | -1.66 | -4.6 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 36.1 | -9.8 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-20 | 35.5 | 39.7 | -4.2 | +2.95 | 9.5 |  |  | DROP: below break-even |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 36.1 | -36.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 29-34 | 46.0 | 44.8 | 1.3 | +3.46 | 5.5 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 10-12 | 45.5 | 42.9 | 2.5 | +2.9 | 13.2 |  |  | keep collecting (22/30) |
| money_delta+pin_value | both | 3-9 | 25.0 | 42.2 | -17.2 | -1.93 | -16.1 |  |  | keep collecting (12/30) |
| money_delta+pre_move | both | 1-2 | 33.3 | 38.2 | -4.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_moving+pin_value | both | 13-24 | 35.1 | 47.5 | -12.3 | -5.25 | -14.2 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 1-2 | 33.3 | 38.2 | -4.9 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 2-9 | 18.2 | 39.2 | -21.0 | -2.83 | -25.7 |  |  | keep collecting (11/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 2-3 | 40.0 | 40.2 | -0.2 | -1.11 | -22.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 22-22 | 50.0 | 51.9 | -1.9 | -2.47 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 44.2 | 1.6 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 15-15 | 50.0 | 47.1 | 2.9 | +0.94 | 3.1 |  |  | no edge shown yet |
| pin_value+rlm | both | 4-8 | 33.3 | 39.4 | -6.1 | -1.74 | -14.5 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | both | 4-8 | 33.3 | 39.4 | -6.1 | -1.74 | -14.5 |  |  | keep collecting (12/30) |
| money_delta+rlm_ratio | both | 8-12 | 40.0 | 43.9 | -3.9 | -3.4 | -17.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_ratio | both | 1-5 | 16.7 | 39.5 | -22.8 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_delta+money_level | both | 5-3 | 62.5 | 40.4 | 22.1 | +4.22 | 52.8 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 10-18 | 35.7 | 37.1 | -1.4 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| rlm_quiet | spread | 10-17-1 | 37.0 | 50.0 | -13.0 | -7.38 | -26.4 |  |  | keep collecting (27/30) |
| rlm_quiet | total | 15-10 | 60.0 | 43.1 | 16.9 | +3.67 | 14.7 |  |  | keep collecting (25/30) |
| pin_move | moneyline | 25-32 | 43.9 | 49.3 | -5.4 | -9.08 | -15.9 |  |  | no edge shown yet |
| pin_move | spread | 22-35 | 38.6 | 50.0 | -11.4 | -14.54 | -25.5 |  |  | DROP: below break-even |
| pin_move | total | 43-18 | 70.5 | 50.1 | 20.4 | +20.92 | 34.3 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 47.3 | 52.7 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-13 | 38.1 | 38.8 | -0.7 | +5.09 | 24.2 |  |  | keep collecting (21/30) |
| money_delta | spread | 13-14 | 48.1 | 50.0 | -1.9 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| money_delta | total | 11-15 | 42.3 | 43.6 | -1.3 | -4.95 | -19.0 |  |  | keep collecting (26/30) |
| pin_rlm | moneyline | 5-15 | 25.0 | 37.5 | -12.5 | -2.83 | -14.2 |  |  | keep collecting (20/30) |
| pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | keep collecting (9/30) |
| pre_move | moneyline | 0-3 | 0.0 | 36.1 | -36.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| pre_move | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 34-35-1 | 49.3 | 52.2 | -2.9 | -6.92 | -9.9 |  |  | no edge shown yet |
| follow_move | spread | 26-34-1 | 43.3 | 50.0 | -6.7 | -9.78 | -16.0 |  |  | no edge shown yet |
| follow_move | total | 36-17 | 67.9 | 49.0 | 18.9 | +15.72 | 29.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 23-20 | 53.5 | 49.7 | 3.8 | +0.69 | 1.6 |  |  | no edge shown yet |
| follow_move | tt_home | 21-26 | 44.7 | 49.8 | -5.1 | -7.11 | -15.1 |  |  | no edge shown yet |
| rlm | moneyline | 10-20 | 33.3 | 38.0 | -4.6 | -1.23 | -4.1 |  |  | DROP: below break-even |
| rlm | spread | 10-17-1 | 37.0 | 50.0 | -13.0 | -7.38 | -26.4 |  |  | keep collecting (27/30) |
| rlm | total | 17-11 | 60.7 | 43.0 | 17.7 | +4.41 | 15.8 |  |  | keep collecting (28/30) |
| rlm_ratio | moneyline | 4-12 | 25.0 | 37.8 | -12.8 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 6-4 | 60.0 | 42.5 | 17.5 | +1.35 | 13.5 |  |  | keep collecting (10/30) |
| money_level | moneyline | 48-24-1 | 66.7 | 60.0 | 6.6 | -0.67 | -0.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 31-40-1 | 43.7 | 50.0 | -6.3 | -12.19 | -16.9 |  |  | no edge shown yet |
| money_level | total | 43-30 | 58.9 | 56.1 | 2.8 | +9.01 | 12.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 25-42-1 | 37.3 | 45.2 | -7.9 | -9.48 | -13.9 |  |  | DROP: below break-even |
| sharp_gap | spread | 33-30-1 | 52.4 | 50.0 | 2.4 | +0.66 | 1.0 |  |  | no edge shown yet |
| sharp_gap | total | 40-28 | 58.8 | 50.9 | 7.9 | +8.6 | 12.7 |  |  | no edge shown yet |
| money_moving | moneyline | 31-36-1 | 46.3 | 51.5 | -5.2 | -2.37 | -3.5 |  |  | no edge shown yet |
| money_moving | spread | 26-41-1 | 38.8 | 50.0 | -11.2 | -16.96 | -24.9 |  |  | DROP: below break-even |
| money_moving | total | 38-32 | 54.3 | 50.6 | 3.6 | +2.37 | 3.4 |  |  | no edge shown yet |
| pin_value | moneyline | 6-17 | 26.1 | 36.1 | -10.0 | +1.57 | 6.8 |  |  | keep collecting (23/30) |
| pin_value | spread | 15-18 | 45.5 | 50.0 | -4.5 | -4.73 | -14.3 |  |  | no edge shown yet |
| pin_value | total | 16-14 | 53.3 | 51.5 | 1.8 | +0.08 | 0.3 |  |  | no edge shown yet |
| pin_value | tt_away | 25-24 | 51.0 | 50.2 | 0.9 | -2.1 | -4.3 |  |  | no edge shown yet |
| pin_value | tt_home | 27-23 | 54.0 | 50.4 | 3.6 | -0.07 | -0.1 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 36.1 | 0.0 | +6.14 | 8.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 8-10-1 | 44.4 | 50.0 | -5.6 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 36.1 | -1.6 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 36.1 | -0.4 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 36.1 | 0.9 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 36.1 | -9.4 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 36.1 | -5.0 | -3.17 | -7.0 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 10-20 | 33.3 | 38.0 | -4.6 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-18 | 35.7 | 37.1 | -1.4 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-12 | 25.0 | 37.8 | -12.8 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 11-17-1 | 39.3 | 48.0 | -8.7 | -7.2 | -24.8 |  |  | keep collecting (28/30) |
| money_level+money_moving | moneyline | 23-16-1 | 59.0 | 59.6 | -0.6 | -2.0 | -5.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-18 | 35.7 | 37.1 | -1.4 | +0.77 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-12 | 25.0 | 37.8 | -12.8 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-13 | 23.5 | 39.4 | -15.8 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-10 | 28.6 | 36.1 | -7.5 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | moneyline | 4-11 | 26.7 | 38.0 | -11.3 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 4-12 | 25.0 | 37.8 | -12.8 | -5.13 | -32.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 36.1 | -6.1 | -4.14 | -13.8 |  |  | DROP: below break-even |
| follow_move+pin_move | moneyline | 23-25 | 47.9 | 50.6 | -2.7 | -4.79 | -10.0 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-13-1 | 53.6 | 56.0 | -2.4 | -1.72 | -5.9 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 18-29-1 | 38.3 | 47.9 | -9.6 | -4.29 | -8.9 |  |  | DROP: below break-even |
| pin_move+rlm | moneyline | 8-16 | 33.3 | 38.4 | -5.1 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | moneyline | 8-14 | 36.4 | 37.4 | -1.0 | +0.56 | 2.5 |  |  | keep collecting (22/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 36.1 | 6.0 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 36.1 | -2.8 | +4.34 | 14.5 |  |  | DROP: below break-even |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 36.1 | -9.8 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-17 | 26.1 | 36.1 | -10.0 | +1.57 | 6.8 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 36.1 | -36.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 8-11 | 42.1 | 39.0 | 3.1 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| money_delta+pin_move | moneyline | 2-9 | 18.2 | 41.2 | -23.0 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | moneyline | 3-8 | 27.3 | 38.6 | -11.4 | +0.4 | 3.6 |  |  | keep collecting (11/30) |
| money_delta+pin_value | moneyline | 1-3 | 25.0 | 36.1 | -11.1 | +2.3 | 57.5 |  |  | keep collecting (4/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 8-12 | 40.0 | 38.9 | 1.1 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| money_moving+pin_move | moneyline | 9-16 | 36.0 | 50.6 | -14.6 | -9.85 | -39.4 |  |  | keep collecting (25/30) |
| money_moving+pin_rlm | moneyline | 4-9 | 30.8 | 38.2 | -7.5 | +1.85 | 14.2 |  |  | keep collecting (13/30) |
| money_moving+pin_value | moneyline | 2-8 | 20.0 | 36.1 | -16.1 | +1.1 | 11.0 |  |  | keep collecting (10/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-14 | 17.6 | 37.7 | -20.1 | -9.58 | -56.4 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 36.1 | -20.7 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-18 | 28.0 | 45.0 | -17.0 | -12.2 | -48.8 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 1-7 | 12.5 | 36.1 | -23.6 | -1.7 | -21.3 |  |  | keep collecting (8/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 36.1 | -36.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 5-15 | 25.0 | 37.5 | -12.5 | -2.83 | -14.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 1-12 | 7.7 | 36.1 | -28.4 | -6.7 | -51.5 |  |  | keep collecting (13/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 36.1 | -36.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 22-12-1 | 64.7 | 62.3 | 2.5 | -4.04 | -11.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-18-1 | 43.8 | 53.5 | -9.7 | -7.33 | -22.2 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 61.4 | 2.3 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 36.1 | 23.9 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 36.1 | -23.6 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 36.1 | 13.9 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 36.1 | -21.8 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 36.1 | -21.8 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-10 | 28.6 | 38.1 | -9.5 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_move+rlm_ratio | moneyline | 3-10 | 23.1 | 38.2 | -15.2 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm | moneyline | 4-10 | 28.6 | 38.1 | -9.5 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | moneyline | 4-8 | 33.3 | 36.1 | -2.8 | -1.13 | -9.4 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | moneyline | 4-10 | 28.6 | 38.1 | -9.5 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| money_moving+rlm | moneyline | 3-10 | 23.1 | 40.4 | -17.3 | -4.45 | -34.2 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | moneyline | 3-8 | 27.3 | 38.6 | -11.4 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | moneyline | 3-8 | 27.3 | 38.6 | -11.4 | -2.45 | -22.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 36.1 | -36.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-8 | 20.0 | 41.7 | -21.7 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm | moneyline | 2-8 | 20.0 | 41.7 | -21.7 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | moneyline | 2-6 | 25.0 | 39.6 | -14.6 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 36.1 | 23.9 | +3.48 | 69.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-6 | 25.0 | 39.6 | -14.6 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 36.1 | -36.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-14 | 39.1 | 50.0 | -10.9 | -5.82 | -25.3 |  |  | keep collecting (23/30) |
| follow_move+money_moving | spread | 10-23-1 | 30.3 | 50.0 | -19.7 | -13.71 | -40.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 8-20 | 28.6 | 50.0 | -21.4 | -12.8 | -45.7 |  |  | keep collecting (28/30) |
| pin_value+sharp_gap | spread | 6-5 | 54.5 | 50.0 | 4.5 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| follow_move+pin_move | spread | 19-27 | 41.3 | 50.0 | -8.7 | -9.4 | -20.4 |  |  | DROP: below break-even |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 10-17-1 | 37.0 | 50.0 | -13.0 | -7.38 | -26.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-17-1 | 37.0 | 50.0 | -13.0 | -7.38 | -26.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-19 | 44.1 | 50.0 | -5.9 | -5.01 | -14.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 11-22 | 33.3 | 50.0 | -16.7 | -11.69 | -35.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-1 | 27.8 | 50.0 | -22.2 | -8.28 | -43.6 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 50.0 | -22.2 | -8.28 | -43.6 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 20-25 | 44.4 | 50.0 | -5.6 | -6.61 | -14.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 8-15 | 34.8 | 50.0 | -15.2 | -7.42 | -32.3 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | spread | 8-15 | 34.8 | 50.0 | -15.2 | -7.42 | -32.3 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 16-18 | 47.1 | 50.0 | -2.9 | -3.07 | -9.0 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 10-16-1 | 38.5 | 50.0 | -11.5 | -6.38 | -23.6 |  |  | keep collecting (26/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.28 | -19.3 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9 | 43.8 | 50.0 | -6.2 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 12-17-1 | 41.4 | 50.0 | -8.6 | -6.12 | -20.4 |  |  | keep collecting (29/30) |
| pin_move+pin_value | spread | 4-10 | 28.6 | 50.0 | -21.4 | -6.46 | -46.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | spread | 11-14 | 44.0 | 50.0 | -6.0 | -4.37 | -17.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | spread | 2-7 | 22.2 | 50.0 | -27.8 | -5.3 | -58.9 |  |  | keep collecting (9/30) |
| money_level+pin_move | spread | 8-15 | 34.8 | 50.0 | -15.2 | -7.71 | -33.5 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 50.0 | -14.3 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 50.0 | -50.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.0 | -25.0 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 11-13 | 45.8 | 50.0 | -4.2 | -2.78 | -11.6 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | spread | 9-8 | 52.9 | 50.0 | 2.9 | +0.3 | 1.8 |  |  | keep collecting (17/30) |
| follow_move+money_delta | spread | 2-11 | 15.4 | 50.0 | -34.6 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 4-10 | 28.6 | 50.0 | -21.4 | -6.19 | -44.2 |  |  | keep collecting (14/30) |
| money_delta+rlm | spread | 2-9 | 18.2 | 50.0 | -31.8 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 50.0 | -31.8 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.46 | -5.7 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 21-7 | 75.0 | 50.5 | 24.5 | +11.85 | 42.3 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | total | 26-15 | 63.4 | 51.3 | 12.1 | +8.64 | 21.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 25-11 | 69.4 | 50.4 | 19.0 | +11.58 | 32.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 20-6 | 76.9 | 55.2 | 21.7 | +12.18 | 46.8 |  |  | keep collecting (26/30) |
| follow_move+pin_move | total | 33-14 | 70.2 | 49.5 | 20.7 | +16.03 | 34.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 21-10 | 67.7 | 48.8 | 19.0 | +9.05 | 29.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 24-8 | 75.0 | 55.7 | 19.3 | +13.7 | 42.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-14 | 65.0 | 56.0 | 9.0 | +9.72 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_delta | total | 7-2 | 77.8 | 42.5 | 35.3 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| follow_move+rlm | total | 17-11 | 60.7 | 43.0 | 17.7 | +4.41 | 15.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 15-10 | 60.0 | 43.1 | 16.9 | +3.67 | 14.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 8-2 | 80.0 | 42.5 | 37.5 | +5.18 | 51.8 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 7-2 | 77.8 | 42.5 | 35.3 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 42.5 | 29.0 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 9-8 | 52.9 | 43.4 | 9.6 | +0.28 | 1.6 |  |  | keep collecting (17/30) |
| money_level+money_moving | total | 23-13 | 63.9 | 56.7 | 7.2 | +7.78 | 21.6 |  |  | no edge shown yet |
| pin_move+rlm | total | 15-8 | 65.2 | 43.1 | 22.1 | +5.63 | 24.5 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | total | 13-7 | 65.0 | 43.2 | 21.8 | +4.89 | 24.5 |  |  | keep collecting (20/30) |
| rlm+rlm_quiet | total | 15-10 | 60.0 | 43.1 | 16.9 | +3.67 | 14.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 10-6 | 62.5 | 42.5 | 20.0 | +3.02 | 18.9 |  |  | keep collecting (16/30) |
| rlm_quiet+sharp_gap | total | 8-5 | 61.5 | 42.5 | 19.1 | +2.28 | 17.6 |  |  | keep collecting (13/30) |
| money_level+pin_value | total | 10-7 | 58.8 | 56.6 | 2.2 | +1.78 | 10.5 |  |  | keep collecting (17/30) |
| money_moving+pin_value | total | 9-9 | 50.0 | 52.5 | -2.5 | -1.05 | -5.9 |  |  | keep collecting (18/30) |
| pin_move+pin_value | total | 13-4 | 76.5 | 51.3 | 25.1 | +7.5 | 44.1 |  |  | keep collecting (17/30) |
| pin_value+sharp_gap | total | 5-6 | 45.5 | 50.7 | -5.2 | -1.53 | -13.9 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 17-7 | 70.8 | 49.4 | 21.5 | +8.33 | 34.7 |  |  | keep collecting (24/30) |
| money_delta+money_moving | total | 10-10 | 50.0 | 44.0 | 6.0 | -0.86 | -4.3 |  |  | keep collecting (20/30) |
| money_moving+rlm | total | 10-2 | 83.3 | 42.5 | 40.9 | +6.95 | 57.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | total | 8-1 | 88.9 | 42.5 | 46.4 | +6.21 | 69.0 |  |  | keep collecting (9/30) |
| follow_move+pin_value | total | 9-4 | 69.2 | 51.7 | 17.5 | +3.99 | 30.7 |  |  | keep collecting (13/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 42.5 | 32.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 42.5 | 32.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 44.6 | -16.0 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 6-4 | 60.0 | 42.5 | 17.5 | +1.35 | 13.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 6-1 | 85.7 | 42.5 | 43.2 | +4.35 | 62.2 |  |  | keep collecting (7/30) |
| money_moving+rlm_ratio | total | 6-2 | 75.0 | 42.5 | 32.5 | +3.35 | 41.9 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 4-2 | 66.7 | 42.5 | 24.2 | +1.62 | 26.9 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_ratio | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 6-3 | 66.7 | 42.5 | 24.2 | +2.35 | 26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 6-4 | 60.0 | 42.5 | 17.5 | +1.35 | 13.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 4-3 | 57.1 | 42.5 | 14.7 | +0.61 | 8.8 |  |  | keep collecting (7/30) |
| rlm_ratio+sharp_gap | total | 6-4 | 60.0 | 42.5 | 17.5 | +1.35 | 13.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 4-0 | 100.0 | 42.5 | 57.5 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 42.5 | 37.5 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 42.5 | 57.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 47.3 | 52.7 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 47.3 | -47.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 52.7 | 47.3 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 52.7 | -52.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-16 | 36.0 | 47.4 | -11.4 | -7.85 | -31.4 | 0.3 | 36.0 | keep collecting (25/30) |
| pin_move | both | 59-57 | 50.9 | 53.3 | -2.4 | -4.26 | -3.7 | 0.67 | 48.3 | no edge shown yet |
| pin_rlm | both | 7-12 | 36.8 | 31.1 | 5.7 | +1.95 | 10.3 | 0.1 | 57.9 | keep collecting (19/30) |
| pre_move | both | 30-56-1 | 34.9 | 35.6 | -0.7 | -9.89 | -11.4 | -0.19 | 42.5 | DROP: below break-even |
| follow_move | both | 38-39-1 | 49.4 | 50.8 | -1.5 | -4.42 | -5.7 | -0.14 | 26.9 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.5 | -10.5 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 196-123-2 | 61.4 | 57.7 | 3.7 | +19.44 | 6.1 | -0.26 | 34.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 163-138-1 | 54.2 | 48.2 | 6.0 | +19.6 | 6.5 | 0.0 | 38.7 | no edge shown yet |
| money_moving | both | 38-30 | 55.9 | 50.3 | 5.6 | +4.48 | 6.6 | -0.48 | 30.9 | no edge shown yet |
| pin_value | both | 92-95 | 49.2 | 48.2 | 1.0 | -7.25 | -3.9 | 0.22 | 36.9 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.9 | 7.1 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 35.6 | 1.2 | -12.18 | -8.8 | 0.29 | 48.6 | DROP: below break-even |
| follow_move+rlm | both | 9-16 | 36.0 | 46.5 | -10.5 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-16 | 36.0 | 47.4 | -11.4 | -7.85 | -31.4 | 0.3 | 36.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-15 | 57.1 | 52.4 | 4.7 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.7 | -11.9 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.6 | -4.7 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 47.2 | 2.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.9 | -8.9 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 26-19 | 57.8 | 53.2 | 4.6 | +4.03 | 9.0 | -0.14 | 31.1 | no edge shown yet |
| money_level+sharp_gap | both | 111-64 | 63.4 | 55.0 | 8.4 | +27.52 | 15.7 | -0.19 | 33.7 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-29 | 50.0 | 46.7 | 3.3 | -0.04 | -0.1 | 0.36 | 41.4 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 39.3 | -4.9 | -3.96 | -12.4 | 1.13 | 53.1 | DROP: below break-even |
| money_level+pre_move | both | 5-6 | 45.5 | 40.0 | 5.4 | -0.47 | -4.3 | -1.1 | 18.2 | keep collecting (11/30) |
| pre_move+sharp_gap | both | 30-56-1 | 34.9 | 35.6 | -0.7 | -9.89 | -11.4 | -0.19 | 42.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 53.8 | 12.9 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.6 | -10.6 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.5 | 19.1 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 35.2 | 5.4 | -0.49 | -0.6 | 0.23 | 50.6 | DROP: below break-even |
| follow_move+money_level | both | 23-17-1 | 57.5 | 54.0 | 3.5 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 30.4 | 0.5 | -4.02 | -7.2 | -0.19 | 44.6 | DROP: below break-even |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.2 | 8.3 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-14 | 61.1 | 56.1 | 5.0 | +3.86 | 10.7 | -0.9 | 30.6 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.4 | 3.9 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-12 | 63.6 | 48.8 | 14.9 | +8.58 | 26.0 | -0.44 | 39.4 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-14 | 48.1 | 49.0 | -0.9 | +2.2 | 8.2 | 0.74 | 51.9 | keep collecting (27/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 37.1 | 5.8 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 32-21 | 60.4 | 51.6 | 8.8 | +11.99 | 22.6 | 0.28 | 49.1 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 36.3 | 27.4 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-26 | 61.2 | 59.7 | 1.5 | +2.15 | 3.2 | 0.39 | 44.8 | no edge shown yet |
| money_moving+pin_move | both | 5-6 | 45.5 | 55.1 | -9.6 | -2.19 | -19.9 | -0.51 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 30.4 | 2.9 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 7-12 | 36.8 | 31.1 | 5.7 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-12 | 36.8 | 31.1 | 5.7 | +1.95 | 10.3 | 0.1 | 57.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 55.9 | 2.5 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.6 | 29.4 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.6 | 24.8 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 47.2 | 27.8 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 55.7 | -5.7 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.7 | -13.5 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 35.7 | 14.3 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.4 | 8.0 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 30.4 | -10.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 30.4 | 69.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 34.6 | 65.4 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 30.4 | 69.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.5 | -11.2 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 44.3 | 22.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.8 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.8 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 5-4 | 55.6 | 31.9 | 23.6 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 5-4 | 55.6 | 31.9 | 23.6 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.1 | 27.2 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.6 | 49.4 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 44.3 | 55.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 44.3 | 55.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 44.3 | 55.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 48.1 | -10.6 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| pin_move | moneyline | 26-21 | 55.3 | 56.2 | -0.9 | +1.64 | 3.5 | 1.34 | 61.7 | no edge shown yet |
| pin_move | spread | 17-18 | 48.6 | 52.4 | -3.9 | -2.47 | -7.1 | 0.04 | 31.4 | no edge shown yet |
| pin_move | total | 16-18 | 47.1 | 50.0 | -2.9 | -3.43 | -10.1 | 0.38 | 47.1 | no edge shown yet |
| pin_rlm | moneyline | 6-12 | 33.3 | 30.4 | 2.9 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| pin_rlm | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 18-38-1 | 32.1 | 30.4 | 1.7 | -2.82 | -4.9 | -0.41 | 43.9 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 10-15 | 40.0 | 44.4 | -4.4 | -5.85 | -23.4 | 0.36 | 44.0 | keep collecting (25/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-37-1 | 50.0 | 50.8 | -0.8 | -2.98 | -4.0 | -0.07 | 26.7 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 56.0 | -56.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 47.2 | -9.7 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 75-31-1 | 70.8 | 66.2 | 4.5 | +0.95 | 0.9 | -0.36 | 43.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 61-44-1 | 58.1 | 52.5 | 5.6 | +11.34 | 10.7 | -0.1 | 26.4 | no edge shown yet |
| money_level | total | 60-48 | 55.6 | 54.5 | 1.1 | +7.14 | 6.6 | -0.31 | 32.4 | no edge shown yet |
| sharp_gap | moneyline | 45-54-1 | 45.5 | 42.3 | 3.2 | -3.26 | -3.3 | -0.14 | 44.0 | no edge shown yet |
| sharp_gap | spread | 57-42 | 57.6 | 51.5 | 6.0 | +9.21 | 9.3 | -0.03 | 32.3 | no edge shown yet |
| sharp_gap | total | 61-42 | 59.2 | 50.5 | 8.7 | +13.65 | 13.3 | 0.17 | 39.8 | no edge shown yet |
| money_moving | moneyline | 8-7 | 53.3 | 48.7 | 4.6 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 18-12 | 60.0 | 50.8 | 9.2 | +4.52 | 15.1 | -0.12 | 30.0 | no edge shown yet |
| money_moving | total | 12-11 | 52.2 | 50.8 | 1.4 | +0.12 | 0.5 | -0.74 | 21.7 | keep collecting (23/30) |
| pin_value | moneyline | 4-17 | 19.0 | 32.3 | -13.3 | -6.02 | -28.6 | 1.51 | 61.9 | keep collecting (21/30) |
| pin_value | spread | 25-13 | 65.8 | 52.4 | 13.4 | +8.9 | 23.4 | 0.12 | 31.6 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 19-26 | 42.2 | 48.8 | -6.6 | -9.02 | -20.0 | 0.04 | 35.6 | no edge shown yet |
| pin_value | tt_away | 22-16 | 57.9 | 50.0 | 7.9 | +2.88 | 7.6 | -0.05 | 28.9 | no edge shown yet |
| pin_value | tt_home | 22-23 | 48.9 | 50.0 | -1.1 | -4.0 | -8.9 | 0.11 | 37.8 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 44.4 | 12.7 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 54.6 | -0.1 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 31.5 | 0.2 | -12.79 | -11.8 | 0.3 | 49.1 | DROP: below break-even |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.6 | 4.6 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 27-12 | 69.2 | 60.5 | 8.7 | +3.12 | 8.0 | -0.63 | 38.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 30.4 | 0.5 | -4.02 | -7.2 | -0.19 | 44.6 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 31.6 | 2.7 | -4.82 | -6.8 | 0.11 | 46.5 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 18-38-1 | 32.1 | 30.4 | 1.7 | -2.82 | -4.9 | -0.41 | 43.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 32.7 | 8.4 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.0 | 21.7 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-10 | 54.5 | 50.0 | 4.5 | +4.82 | 21.9 | 0.25 | 50.0 | keep collecting (22/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 69.6 | 30.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 69.6 | 30.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 40.2 | 18.1 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 30.4 | -14.6 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 30.4 | 2.9 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 30.4 | 9.6 | -0.12 | -2.4 | -2.62 | 20.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-12 | 33.3 | 30.4 | 2.9 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-12 | 33.3 | 30.4 | 2.9 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 36.0 | 21.1 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 30.4 | -21.3 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 30.4 | -22.1 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 30.4 | 12.4 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 30.4 | 9.6 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 30.4 | -10.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 68.1 | -1.4 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 30.4 | 32.1 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 30.4 | 69.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 30.4 | 69.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 30.4 | 69.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 30.4 | 69.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 30.4 | 69.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 30.4 | 19.6 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 30.4 | 19.6 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.5 | 10.1 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.5 | 10.1 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 30.4 | 69.6 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-3 | 50.0 | 37.0 | 13.0 | +4.38 | 73.1 | 1.35 | 66.7 | keep collecting (6/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 69.6 | -19.6 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 30.4 | -30.4 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 47.2 | -9.7 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 48.1 | -10.6 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-15 | 57.1 | 52.4 | 4.7 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.4 | -11.1 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.6 | -4.7 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 47.2 | 2.8 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 46.2 | 3.8 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.2 | 9.4 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-28 | 61.1 | 52.8 | 8.3 | +11.82 | 16.4 | -0.05 | 30.6 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 53.8 | 12.9 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-8 | 68.0 | 52.5 | 15.5 | +6.94 | 27.8 | 0.06 | 32.0 | keep collecting (25/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 55.7 | -5.7 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.4 | 19.9 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.4 | 17.3 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 53.6 | 4.3 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 53.5 | 15.8 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 51.9 | 6.4 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-7 | 53.3 | 53.4 | -0.1 | +0.35 | 2.3 | -0.27 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.8 | 22.2 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-4 | 69.2 | 53.0 | 16.2 | +4.15 | 31.9 | -0.15 | 38.5 | keep collecting (13/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 51.9 | 14.8 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 48.1 | 18.6 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 53.8 | -3.8 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.4 | 4.7 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 55.7 | -0.1 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 55.7 | 19.3 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 55.7 | -0.1 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 47.2 | 27.8 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.7 | -5.7 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.5 | -11.2 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 54.5 | -4.5 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 9-7 | 56.2 | 54.2 | 2.0 | +1.2 | 7.5 | -0.16 | 37.5 | keep collecting (16/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 44.3 | 22.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.8 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.8 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 55.7 | 44.3 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 55.7 | 44.3 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 55.7 | -5.7 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 48.1 | 18.6 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 44.3 | -44.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 55.7 | 44.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 44.3 | 55.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 44.3 | 55.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 44.3 | 55.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-10 | 44.4 | 54.0 | -9.6 | -2.77 | -15.4 | -0.5 | 27.8 | keep collecting (18/30) |
| money_level+sharp_gap | total | 40-24 | 62.5 | 54.1 | 8.4 | +12.57 | 19.6 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.1 | 3.2 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.0 | -14.7 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 10-15 | 40.0 | 44.4 | -4.4 | -5.85 | -23.4 | 0.36 | 44.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-6 | 45.5 | 50.5 | -5.1 | -1.56 | -14.2 | 0.36 | 36.4 | keep collecting (11/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 56.0 | -56.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-6 | 57.1 | 55.2 | 2.0 | +1.35 | 9.6 | -0.93 | 21.4 | keep collecting (14/30) |
| money_moving+sharp_gap | total | 8-5 | 61.5 | 51.4 | 10.1 | +2.34 | 18.0 | -0.46 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.0 | -14.7 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-5 | 68.8 | 54.5 | 14.2 | +5.06 | 31.6 | -0.06 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 11-4 | 73.3 | 51.2 | 22.1 | +5.97 | 39.8 | 0.8 | 60.0 | keep collecting (15/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.0 | 6.0 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.0 | 6.0 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-73-1 | 36.0 | 40.5 | -4.5 | -24.52 | -21.3 |  |  | DROP: below break-even |
| pin_move | both | 130-121 | 51.8 | 50.1 | 1.7 | -7.23 | -2.9 |  |  | no edge shown yet |
| money_delta | both | 43-68 | 38.7 | 42.3 | -3.6 | -15.87 | -14.3 |  |  | DROP: below break-even |
| pin_rlm | both | 20-35 | 36.4 | 38.0 | -1.7 | -8.73 | -15.9 |  |  | DROP: below break-even |
| pre_move | both | 5-11 | 31.2 | 40.6 | -9.4 | -4.5 | -28.1 |  |  | keep collecting (16/30) |
| follow_move | both | 201-197-2 | 50.5 | 50.4 | 0.1 | -21.78 | -5.4 |  |  | no edge shown yet |
| rlm | both | 46-80-1 | 36.5 | 40.7 | -4.2 | -25.97 | -20.5 |  |  | DROP: below break-even |
| rlm_ratio | both | 19-37 | 33.9 | 39.1 | -5.2 | -15.13 | -27.0 |  |  | DROP: below break-even |
| money_level | both | 205-137-2 | 59.9 | 57.6 | 2.4 | +13.31 | 3.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 157-166-2 | 48.6 | 48.7 | -0.1 | -15.9 | -4.9 |  |  | no edge shown yet |
| money_moving | both | 134-167-2 | 44.5 | 49.3 | -4.8 | -41.58 | -13.7 |  |  | DROP: below break-even |
| pin_value | both | 150-141 | 51.5 | 48.5 | 3.1 | +2.23 | 0.8 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.0 | 13.4 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 35.3 | 1.6 | -9.5 | -6.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 46-80-1 | 36.5 | 40.7 | -4.2 | -25.97 | -20.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-73-1 | 36.0 | 40.5 | -4.5 | -24.52 | -21.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 19-37 | 33.9 | 39.1 | -5.2 | -15.13 | -27.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 72-75-1 | 49.0 | 49.0 | 0.0 | -10.51 | -7.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 38-28 | 57.6 | 53.5 | 4.0 | +5.4 | 8.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-71-1 | 36.6 | 40.3 | -3.7 | -22.52 | -19.9 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 19-37 | 33.9 | 39.1 | -5.2 | -15.13 | -27.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 28-48 | 36.8 | 41.5 | -4.7 | -17.69 | -23.3 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 14-30 | 31.8 | 38.1 | -6.3 | -13.68 | -31.1 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 23-39 | 37.1 | 41.0 | -3.9 | -14.24 | -23.0 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 19-37 | 33.9 | 39.1 | -5.2 | -15.13 | -27.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 95-70-2 | 57.6 | 56.1 | 1.5 | +7.57 | 4.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 46.1 | 10.2 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 5-11 | 31.2 | 40.6 | -9.4 | -4.5 | -28.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 82-47-1 | 63.6 | 59.2 | 4.3 | +8.98 | 6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-2 | 50.0 | 62.6 | -12.6 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 30.4 | -13.8 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 33.7 | -0.8 | -9.12 | -12.3 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 27-22 | 55.1 | 47.8 | 7.3 | +4.21 | 8.6 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-14 | 30.0 | 39.0 | -9.0 | -6.0 | -30.0 |  |  | keep collecting (20/30) |
| pin_value+rlm_quiet | both | 6-14 | 30.0 | 39.0 | -9.0 | -6.0 | -30.0 |  |  | keep collecting (20/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.9 | -1.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 29-35 | 45.3 | 46.0 | -0.7 | -5.54 | -8.7 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 33.2 | 1.4 | -6.14 | -11.8 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 14-33 | 29.8 | 31.0 | -1.2 | -8.43 | -17.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 31.0 | -3.1 | -9.33 | -21.7 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 14-27 | 34.1 | 35.2 | -1.1 | -1.48 | -3.6 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 51.9 | 48.1 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 44.3 | 55.7 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 51.9 | 14.8 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 33.2 | -3.9 | -8.39 | -14.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 24-34 | 41.4 | 46.5 | -5.1 | -6.0 | -10.3 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 2-5 | 28.6 | 40.3 | -11.7 | -3.2 | -45.8 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | both | 91-108-1 | 45.7 | 48.4 | -2.6 | -16.84 | -8.4 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 58-77-2 | 43.0 | 49.8 | -6.8 | -26.67 | -19.5 |  |  | DROP: below break-even |
| money_moving+rlm | both | 24-47-1 | 33.8 | 41.3 | -7.5 | -20.95 | -29.1 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 19-39-1 | 32.8 | 40.8 | -8.1 | -18.5 | -31.4 |  |  | DROP: below break-even |
| money_level+money_moving | both | 80-64-1 | 55.6 | 57.3 | -1.7 | -1.77 | -1.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 72-41 | 63.7 | 58.3 | 5.4 | +10.44 | 9.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 61-68 | 47.3 | 49.3 | -2.0 | -16.06 | -12.4 |  |  | no edge shown yet |
| pin_move+pin_value | both | 31-36 | 46.3 | 46.3 | -0.0 | -4.79 | -7.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 69-68 | 50.4 | 48.5 | 1.9 | -6.94 | -5.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 33.2 | -0.6 | -7.77 | -16.9 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 30.4 | 12.4 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 30.4 | -4.5 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 30.4 | -1.3 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 17-34 | 33.3 | 42.0 | -8.6 | -15.72 | -30.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 18-29 | 38.3 | 38.7 | -0.4 | -9.03 | -19.2 |  |  | DROP: below break-even |
| money_delta+money_level | both | 8-8 | 50.0 | 40.4 | 9.6 | +2.46 | 15.4 |  |  | keep collecting (16/30) |
| money_delta+money_moving | both | 40-57 | 41.2 | 42.3 | -1.1 | -7.56 | -7.8 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 14-20 | 41.2 | 38.7 | 2.5 | -1.05 | -3.1 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-30 | 34.8 | 41.5 | -6.7 | -12.72 | -27.7 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 13-21 | 38.2 | 39.5 | -1.3 | -6.45 | -19.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | both | 36-50 | 41.9 | 41.8 | 0.1 | -4.3 | -5.0 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 19-27 | 41.3 | 38.9 | 2.4 | -2.05 | -4.5 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 18-29 | 38.3 | 39.3 | -1.0 | -8.45 | -18.0 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 18-29 | 38.3 | 38.7 | -0.4 | -9.03 | -19.2 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 18-29 | 38.3 | 38.7 | -0.4 | -9.03 | -19.2 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 20-35 | 36.4 | 38.0 | -1.7 | -8.73 | -15.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 108-95 | 53.2 | 50.5 | 2.7 | -1.93 | -0.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-54 | 38.6 | 41.2 | -2.5 | -14.42 | -16.4 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 20-32 | 38.5 | 42.8 | -4.3 | -12.01 | -23.1 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 4-14 | 22.2 | 41.5 | -19.2 | -6.1 | -33.9 |  |  | keep collecting (18/30) |
| money_delta+rlm_quiet | both | 11-23 | 32.4 | 40.7 | -8.4 | -11.27 | -33.1 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 18-32 | 36.0 | 38.8 | -2.8 | -13.48 | -27.0 |  |  | DROP: below break-even |
| pin_move+rlm | both | 38-59 | 39.2 | 41.5 | -2.4 | -15.77 | -16.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 17-27 | 38.6 | 39.3 | -0.7 | -9.48 | -21.6 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 3-12 | 20.0 | 35.7 | -15.7 | -4.96 | -33.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | both | 14-23 | 37.8 | 37.4 | 0.4 | -6.68 | -18.1 |  |  | DROP: below break-even |
| pin_value+rlm_ratio | both | 2-8 | 20.0 | 37.0 | -17.0 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+pre_move | both | 2-4 | 33.3 | 39.6 | -6.3 | -2.2 | -36.7 |  |  | keep collecting (6/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 44.3 | 5.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-33 | 26.7 | 31.3 | -4.6 | -11.33 | -25.2 |  |  | DROP: below break-even |
| rlm_quiet | spread | 11-26-1 | 29.7 | 48.0 | -18.3 | -15.51 | -40.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 18-14 | 56.2 | 44.7 | 11.5 | +2.32 | 7.2 |  |  | no edge shown yet |
| pin_move | moneyline | 40-43 | 48.2 | 49.3 | -1.1 | -11.16 | -13.5 |  |  | no edge shown yet |
| pin_move | spread | 30-45 | 40.0 | 50.7 | -10.7 | -17.3 | -23.1 |  |  | DROP: below break-even |
| pin_move | total | 57-31 | 64.8 | 50.4 | 14.4 | +20.62 | 23.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 49.6 | -16.2 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 12-18 | 40.0 | 33.0 | 7.0 | +5.69 | 19.0 |  |  | no edge shown yet |
| money_delta | spread | 16-28 | 36.4 | 46.1 | -9.8 | -13.29 | -30.2 |  |  | DROP: below break-even |
| money_delta | total | 15-22 | 40.5 | 45.3 | -4.7 | -8.27 | -22.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 7-22 | 24.1 | 31.8 | -7.6 | -7.59 | -26.2 |  |  | keep collecting (29/30) |
| pin_rlm | spread | 4-9 | 30.8 | 46.1 | -15.3 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | keep collecting (13/30) |
| pre_move | moneyline | 1-6 | 14.3 | 36.0 | -21.7 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 44.3 | -4.3 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 2-2 | 50.0 | 44.0 | 6.0 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 51-53-1 | 49.0 | 51.1 | -2.1 | -14.05 | -13.4 |  |  | no edge shown yet |
| follow_move | spread | 42-55-1 | 43.3 | 51.1 | -7.8 | -16.1 | -16.4 |  |  | DROP: below break-even |
| follow_move | total | 46-26 | 63.9 | 49.5 | 14.4 | +15.87 | 22.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 32-27 | 54.2 | 49.8 | 4.4 | +1.65 | 2.8 |  |  | no edge shown yet |
| follow_move | tt_home | 30-36 | 45.5 | 49.8 | -4.4 | -9.15 | -13.9 |  |  | no edge shown yet |
| rlm | moneyline | 14-36 | 28.0 | 32.0 | -4.0 | -11.43 | -22.9 |  |  | DROP: below break-even |
| rlm | spread | 11-28-1 | 28.2 | 48.1 | -19.9 | -17.51 | -43.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 21-16 | 56.8 | 44.6 | 12.1 | +2.97 | 8.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-19 | 26.9 | 31.9 | -5.0 | -7.99 | -30.7 |  |  | keep collecting (26/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.5 | -27.7 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 9-5 | 64.3 | 44.0 | 20.3 | +3.04 | 21.7 |  |  | keep collecting (14/30) |
| money_level | moneyline | 83-31-1 | 72.8 | 65.1 | 7.7 | +8.7 | 7.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 56-57-1 | 49.6 | 52.7 | -3.1 | -6.56 | -5.8 |  |  | no edge shown yet |
| money_level | total | 66-49 | 57.4 | 55.0 | 2.4 | +11.17 | 9.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 46-61-1 | 43.0 | 45.8 | -2.8 | -12.28 | -11.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 50-55-1 | 47.6 | 49.5 | -1.9 | -9.25 | -8.7 |  |  | no edge shown yet |
| sharp_gap | total | 61-50 | 55.0 | 50.8 | 4.1 | +5.63 | 5.1 |  |  | no edge shown yet |
| money_moving | moneyline | 45-55-1 | 45.0 | 48.8 | -3.8 | -10.58 | -10.5 |  |  | no edge shown yet |
| money_moving | spread | 36-62-1 | 36.7 | 48.5 | -11.8 | -29.05 | -29.3 |  |  | DROP: below break-even |
| money_moving | total | 53-50 | 51.5 | 50.5 | 0.9 | -1.95 | -1.9 |  |  | no edge shown yet |
| pin_value | moneyline | 8-24 | 25.0 | 31.7 | -6.7 | -4.02 | -12.6 |  |  | DROP: below break-even |
| pin_value | spread | 31-21 | 59.6 | 51.7 | 7.9 | +6.22 | 12.0 |  |  | no edge shown yet |
| pin_value | total | 28-25 | 52.8 | 50.8 | 2.0 | -0.44 | -0.8 |  |  | no edge shown yet |
| pin_value | tt_away | 39-36 | 52.0 | 50.1 | 1.9 | -1.96 | -2.6 |  |  | no edge shown yet |
| pin_value | tt_home | 44-35 | 55.7 | 50.0 | 5.6 | +2.43 | 3.1 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 69.6 | -19.6 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.4 | 26.6 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 31.8 | 2.1 | -7.65 | -6.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 13-13-1 | 50.0 | 50.9 | -0.9 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 39.6 | 30.9 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 36.0 | -21.7 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 69.6 | -19.6 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 30.4 | -13.8 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 32.2 | 0.6 | -6.85 | -10.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 32-17-1 | 65.3 | 61.6 | 3.7 | +3.45 | 6.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 32.0 | 0.6 | -6.89 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 30.4 | -0.0 | -7.43 | -16.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 30.4 | -1.9 | -8.33 | -19.8 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 14-36 | 28.0 | 32.0 | -4.0 | -11.43 | -22.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-33 | 26.7 | 31.3 | -4.6 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-33 | 26.7 | 31.3 | -4.6 | -11.33 | -25.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-24 | 22.6 | 30.4 | -7.9 | -4.47 | -14.4 |  |  | DROP: below break-even |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 2-17 | 10.5 | 32.5 | -22.0 | -11.26 | -59.2 |  |  | keep collecting (19/30) |
| follow_move+money_level | moneyline | 35-14-1 | 71.4 | 67.2 | 4.3 | -0.96 | -1.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| follow_move+sharp_gap | moneyline | 20-25-1 | 44.4 | 47.0 | -2.5 | -8.09 | -17.6 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-30-1 | 42.3 | 50.0 | -7.7 | -12.66 | -23.9 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-21 | 22.2 | 33.3 | -11.1 | -11.31 | -41.9 |  |  | keep collecting (27/30) |
| money_moving+rlm_quiet | moneyline | 4-18 | 18.2 | 32.2 | -14.0 | -11.21 | -51.0 |  |  | keep collecting (22/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 31.2 | 0.2 | -3.17 | -6.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 31.4 | 2.0 | -5.67 | -13.5 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 16-22 | 42.1 | 47.9 | -5.8 | -11.05 | -29.1 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 4-12 | 25.0 | 32.9 | -7.9 | -1.49 | -9.3 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 32.6 | -10.4 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 30.4 | 12.4 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.4 | -4.5 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 30.4 | -1.3 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-13 | 27.8 | 34.8 | -7.0 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | moneyline | 6-17 | 26.1 | 32.1 | -6.0 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| follow_move+rlm_ratio | moneyline | 7-19 | 26.9 | 31.9 | -5.0 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 4-3 | 57.1 | 30.4 | 26.7 | +3.94 | 56.3 |  |  | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 12-16 | 42.9 | 33.2 | 9.6 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| money_delta+pin_rlm | moneyline | 5-13 | 27.8 | 32.6 | -4.8 | -2.36 | -13.1 |  |  | keep collecting (18/30) |
| money_delta+rlm | moneyline | 5-13 | 27.8 | 34.8 | -7.0 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| money_delta+rlm_ratio | moneyline | 5-11 | 31.2 | 32.9 | -1.6 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | moneyline | 12-17 | 41.4 | 33.1 | 8.2 | +6.69 | 23.1 |  |  | keep collecting (29/30) |
| money_level+money_moving | moneyline | 33-18-1 | 64.7 | 63.4 | 1.3 | +1.69 | 3.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 6-16 | 27.3 | 32.2 | -4.9 | -2.91 | -13.2 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | moneyline | 6-15 | 28.6 | 32.3 | -3.7 | -5.31 | -25.3 |  |  | keep collecting (21/30) |
| money_moving+sharp_gap | moneyline | 28-41-1 | 40.6 | 45.7 | -5.2 | -7.26 | -10.4 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 6-17 | 26.1 | 32.1 | -6.0 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | moneyline | 6-17 | 26.1 | 32.1 | -6.0 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| pin_rlm+sharp_gap | moneyline | 7-22 | 24.1 | 31.8 | -7.6 | -7.59 | -26.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-19 | 26.9 | 31.9 | -5.0 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-20 | 25.9 | 33.3 | -7.4 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio+sharp_gap | moneyline | 7-19 | 26.9 | 31.9 | -5.0 | -7.99 | -30.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-34 | 52.1 | 50.8 | 1.3 | -5.83 | -8.2 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 33.7 | -17.0 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-12 | 25.0 | 35.3 | -10.3 | -6.66 | -41.6 |  |  | keep collecting (16/30) |
| money_delta+pin_value | moneyline | 1-5 | 16.7 | 30.4 | -13.8 | +0.3 | 5.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-10 | 23.1 | 33.4 | -10.4 | -5.66 | -43.5 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | moneyline | 5-19 | 20.8 | 32.1 | -11.2 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| pin_move+rlm | moneyline | 11-24 | 31.4 | 32.7 | -1.2 | -5.54 | -15.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-22 | 31.2 | 31.7 | -0.4 | -4.54 | -14.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 5-15 | 25.0 | 32.4 | -7.4 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | moneyline | 13-23 | 36.1 | 43.5 | -7.4 | -13.01 | -36.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 1-9 | 10.0 | 30.4 | -20.4 | -3.7 | -37.0 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | moneyline | 5-14 | 26.3 | 30.4 | -4.1 | -5.89 | -31.0 |  |  | keep collecting (19/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 30.4 | -20.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 30.4 | -20.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 30.4 | -30.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-16 | 23.8 | 30.4 | -6.6 | -7.89 | -37.6 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | moneyline | 5-17 | 22.7 | 32.2 | -9.5 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 67.3 | 6.3 | -0.23 | -0.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.5 | 23.2 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 30.4 | -30.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 11-28-1 | 28.2 | 48.1 | -19.9 | -17.51 | -43.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-26-1 | 29.7 | 48.0 | -18.3 | -15.51 | -40.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.5 | -27.7 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-33 | 42.1 | 50.5 | -8.4 | -10.84 | -19.0 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 20-16 | 55.6 | 52.8 | 2.7 | +1.73 | 4.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 11-24-1 | 31.4 | 47.9 | -16.5 | -13.51 | -37.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.5 | -27.7 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19 | 26.9 | 47.8 | -20.9 | -12.28 | -47.2 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 46.1 | -23.0 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15 | 31.8 | 47.4 | -15.6 | -8.28 | -37.7 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.5 | -27.7 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-24 | 46.7 | 54.1 | -7.5 | -4.82 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-5 | 68.8 | 54.9 | 13.8 | +4.74 | 29.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 55.7 | -5.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.7 | -5.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 23-27-1 | 46.0 | 52.3 | -6.3 | -6.35 | -12.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 51.9 | 48.1 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 14-6 | 70.0 | 52.3 | 17.7 | +6.25 | 31.2 |  |  | keep collecting (20/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 44.3 | 55.7 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 51.9 | 14.8 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.6 | -33.3 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 7-7 | 50.0 | 51.6 | -1.6 | -0.96 | -6.8 |  |  | keep collecting (14/30) |
| follow_move+pin_move | spread | 25-37 | 40.3 | 51.1 | -10.8 | -13.89 | -22.4 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-26 | 36.6 | 51.8 | -15.2 | -12.5 | -30.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+sharp_gap | spread | 27-40 | 40.3 | 48.7 | -8.4 | -15.26 | -22.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 8-21 | 27.6 | 48.2 | -20.7 | -13.42 | -46.3 |  |  | keep collecting (29/30) |
| money_delta+money_moving | spread | 14-25 | 35.9 | 46.4 | -10.5 | -12.07 | -31.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 12-20 | 37.5 | 46.8 | -9.3 | -9.0 | -28.1 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 2-5 | 28.6 | 47.6 | -19.0 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 44.3 | -11.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 44.3 | 5.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 44.3 | -11.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 44.3 | -4.3 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-33-1 | 28.3 | 49.8 | -21.5 | -20.89 | -44.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 14-29 | 32.6 | 49.1 | -16.5 | -15.95 | -37.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 5-20-1 | 20.0 | 47.5 | -27.5 | -15.28 | -58.8 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-1 | 22.7 | 46.9 | -24.2 | -12.28 | -53.4 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 8-22 | 26.7 | 48.5 | -21.8 | -14.42 | -48.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 21-25 | 45.7 | 50.0 | -4.3 | -5.55 | -12.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-16 | 15.8 | 47.3 | -31.5 | -13.1 | -68.9 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.4 | -19.1 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 6-13 | 31.6 | 47.3 | -15.7 | -7.35 | -38.7 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 46.9 | -13.5 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13 | 13.3 | 47.4 | -34.0 | -11.1 | -74.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.6 | -26.6 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-19 | 42.4 | 53.6 | -11.2 | -6.3 | -19.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 46.1 | -15.3 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 46.0 | -24.5 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 46.1 | -15.3 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.4 | -19.1 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.4 | -19.1 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.4 | -19.1 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 46.1 | -15.3 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10 | 16.7 | 46.2 | -29.6 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 51.9 | 14.8 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 52.8 | -27.8 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 8-10 | 44.4 | 51.9 | -7.4 | -2.94 | -16.3 |  |  | keep collecting (18/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 55.7 | -5.7 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.4 | -13.4 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 45.6 | -12.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 55.7 | -55.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-26 | 60.6 | 54.9 | 5.7 | +10.47 | 15.9 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-12 | 52.0 | 51.2 | 0.8 | -0.53 | -2.1 |  |  | keep collecting (25/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 44.0 | 6.0 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-11 | 59.3 | 55.6 | 3.7 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 44.0 | 6.0 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 36-27 | 57.1 | 50.9 | 6.3 | +5.67 | 9.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 32-20 | 61.5 | 55.6 | 6.0 | +9.04 | 17.4 |  |  | no edge shown yet |
| money_level+pin_move | total | 33-13 | 71.7 | 55.0 | 16.8 | +16.97 | 36.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 31-17 | 64.6 | 50.5 | 14.1 | +10.94 | 22.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 13-15 | 46.4 | 51.7 | -5.3 | -3.55 | -12.7 |  |  | keep collecting (28/30) |
| pin_move+pin_value | total | 18-11 | 62.1 | 51.0 | 11.0 | +4.96 | 17.1 |  |  | keep collecting (29/30) |
| pin_move+sharp_gap | total | 35-20 | 63.6 | 50.5 | 13.1 | +11.62 | 21.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 14-16 | 46.7 | 45.6 | 1.1 | -3.18 | -10.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 12-13 | 48.0 | 45.4 | 2.6 | -1.99 | -8.0 |  |  | keep collecting (25/30) |
| follow_move+money_delta | total | 9-5 | 64.3 | 44.0 | 20.3 | +3.14 | 22.4 |  |  | keep collecting (14/30) |
| follow_move+money_moving | total | 23-14 | 62.2 | 49.5 | 12.7 | +6.88 | 18.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 43-23 | 65.2 | 49.8 | 15.3 | +16.18 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 11-7 | 61.1 | 50.7 | 10.4 | +2.81 | 15.6 |  |  | keep collecting (18/30) |
| follow_move+rlm | total | 21-16 | 56.8 | 44.6 | 12.1 | +2.97 | 8.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 18-14 | 56.2 | 44.7 | 11.5 | +2.32 | 7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 9-5 | 64.3 | 44.0 | 20.3 | +3.04 | 21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 28-17 | 62.2 | 49.1 | 13.2 | +8.42 | 18.7 |  |  | no edge shown yet |
| money_delta+pin_move | total | 10-7 | 58.8 | 44.7 | 14.1 | +2.0 | 11.8 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | total | 6-1 | 85.7 | 44.0 | 41.7 | +4.41 | 63.0 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 46.4 | -26.4 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.14 | 31.8 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 44.0 | 22.7 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 6-2 | 75.0 | 44.0 | 31.0 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 9-2 | 81.8 | 44.0 | 37.9 | +6.04 | 54.9 |  |  | keep collecting (11/30) |
| money_moving+rlm | total | 13-6 | 68.4 | 44.6 | 23.8 | +5.64 | 29.7 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | total | 10-4 | 71.4 | 44.8 | 26.6 | +4.99 | 35.6 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | total | 9-3 | 75.0 | 44.0 | 31.0 | +5.04 | 42.0 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 19-13 | 59.4 | 44.7 | 14.7 | +4.19 | 13.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 16-11 | 59.3 | 44.9 | 14.4 | +3.54 | 13.1 |  |  | keep collecting (27/30) |
| pin_move+rlm_ratio | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | keep collecting (13/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 44.0 | 22.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 6-3 | 66.7 | 44.0 | 22.7 | +2.39 | 26.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-4 | 69.2 | 44.0 | 25.3 | +4.04 | 31.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 45.5 | 4.5 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 45.5 | 4.5 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 44.0 | 22.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 18-14 | 56.2 | 44.7 | 11.5 | +2.32 | 7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 9-5 | 64.3 | 44.0 | 20.3 | +3.04 | 21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 14-9 | 60.9 | 44.0 | 16.9 | +3.58 | 15.6 |  |  | keep collecting (23/30) |
| rlm_quiet+rlm_ratio | total | 6-4 | 60.0 | 44.0 | 16.0 | +1.39 | 13.9 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | total | 11-7 | 61.1 | 44.0 | 17.1 | +2.93 | 16.3 |  |  | keep collecting (18/30) |
| rlm_ratio+sharp_gap | total | 9-5 | 64.3 | 44.0 | 20.3 | +3.04 | 21.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 26-9 | 74.3 | 54.7 | 19.6 | +14.77 | 42.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 44.0 | 56.0 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 48.7 | 51.3 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 48.7 | 1.3 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.6 | 50.4 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 41-73-1 | 36.0 | -4.5 | -21.3 |  |
| rlm_quiet | close | pin $10-50k | 15-17 | 46.9 | 3.8 | -10.8 |  |
| rlm_quiet | close | pin $50k+ | 26-56-1 | 31.7 | -7.8 | -25.4 |  |
| pin_move | close | 40k+ bets | 130-121 | 51.8 | 1.7 | -2.9 |  |
| pin_move | close | pin $10-50k | 49-31 | 61.3 | 10.6 | 14.5 |  |
| pin_move | close | pin $50k+ | 78-88 | 47.0 | -2.9 | -11.7 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 10.8 | 12.3 |  |
| money_delta | close | 40k+ bets | 43-68 | 38.7 | -3.6 | -14.3 |  |
| money_delta | close | pin $10-50k | 12-21 | 36.4 | -8.7 | -30.4 |  |
| money_delta | close | pin $50k+ | 31-47 | 39.7 | -1.4 | -7.5 |  |
| pin_rlm | close | 40k+ bets | 20-35 | 36.4 | -1.7 | -15.9 |  |
| pin_rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_rlm | close | pin $50k+ | 12-30 | 28.6 | -8.0 | -25.9 |  |
| pre_move | close | 40k+ bets | 5-11 | 31.2 | -9.4 | -28.1 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -1.3 | -24.5 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -13.0 | -29.7 |  |
| follow_move | close | 40k+ bets | 201-197-2 | 50.5 | 0.1 | -5.4 |  |
| follow_move | close | pin $10-50k | 42-28 | 60.0 | 10.5 | 10.9 |  |
| follow_move | close | pin $50k+ | 97-106-2 | 47.8 | -3.3 | -10.7 |  |
| follow_move | close | pin limit <$10k | 62-63 | 49.6 | -0.2 | -6.0 |  |
| rlm | close | 40k+ bets | 46-80-1 | 36.5 | -4.2 | -20.5 |  |
| rlm | close | pin $10-50k | 18-19 | 48.6 | 5.5 | -7.6 |  |
| rlm | close | pin $50k+ | 28-61-1 | 31.5 | -8.2 | -25.7 |  |
| rlm_ratio | close | 40k+ bets | 19-37 | 33.9 | -5.2 | -27.0 |  |
| rlm_ratio | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.1 |  |
| rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.6 | -38.7 |  |
| money_level | close | 40k+ bets | 205-137-2 | 59.9 | 2.4 | 3.9 |  |
| money_level | close | pin $10-50k | 66-44 | 60.0 | 3.9 | 9.8 |  |
| money_level | close | pin $50k+ | 139-93-2 | 59.9 | 1.6 | 1.1 |  |
| sharp_gap | close | 40k+ bets | 157-166-2 | 48.6 | -0.1 | -4.9 |  |
| sharp_gap | close | pin $10-50k | 56-49 | 53.3 | 2.4 | 0.2 |  |
| sharp_gap | close | pin $50k+ | 101-117-2 | 46.3 | -1.3 | -7.3 |  |
| money_moving | close | 40k+ bets | 134-167-2 | 44.5 | -4.8 | -13.7 |  |
| money_moving | close | pin $10-50k | 47-51 | 48.0 | -2.4 | -10.4 |  |
| money_moving | close | pin $50k+ | 87-116-2 | 42.9 | -5.9 | -15.3 |  |
| pin_value | close | 40k+ bets | 150-141 | 51.5 | 3.1 | 0.8 |  |
| pin_value | close | pin $10-50k | 26-25 | 51.0 | 1.4 | -4.3 |  |
| pin_value | close | pin $50k+ | 41-45 | 47.7 | 2.7 | 4.6 |  |
| pin_value | close | pin limit <$10k | 83-71 | 53.9 | 3.8 | 0.3 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 13.4 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 13.4 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 1.6 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.8 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 3.0 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 46-80-1 | 36.5 | -4.2 | -20.5 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 41-73-1 | 36.0 | -4.5 | -21.3 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 19-37 | 33.9 | -5.2 | -27.0 |  |
| follow_move+sharp_gap | close | 40k+ bets | 72-75-1 | 49.0 | 0.0 | -7.1 |  |
| money_level+pin_value | close | 40k+ bets | 38-28 | 57.6 | 4.0 | 8.2 |  |
| rlm+rlm_quiet | close | 40k+ bets | 41-71-1 | 36.6 | -3.7 | -19.9 |  |
| rlm+rlm_ratio | close | 40k+ bets | 19-37 | 33.9 | -5.2 | -27.0 |  |
| rlm+sharp_gap | close | 40k+ bets | 28-48 | 36.8 | -4.7 | -23.3 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 14-30 | 31.8 | -6.3 | -31.1 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 23-39 | 37.1 | -3.9 | -23.0 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 19-37 | 33.9 | -5.2 | -27.0 |  |
| money_level+sharp_gap | close | 40k+ bets | 95-70-2 | 57.6 | 1.5 | 4.5 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.2 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 5-11 | 31.2 | -9.4 | -28.1 |  |
| follow_move+money_level | close | 40k+ bets | 82-47-1 | 63.6 | 4.3 | 6.9 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -12.6 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -13.8 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | -0.8 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 27-22 | 55.1 | 7.3 | 8.6 |  |
| pin_value+rlm | close | 40k+ bets | 6-14 | 30.0 | -9.0 | -30.0 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-14 | 30.0 | -9.0 | -30.0 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.6 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 29-35 | 45.3 | -0.7 | -8.7 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 1.4 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -1.2 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -3.1 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-27 | 34.1 | -1.1 | -3.6 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 48.1 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 55.7 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.8 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -3.9 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 24-34 | 41.4 | -5.1 | -10.3 |  |
| money_moving+pre_move | close | 40k+ bets | 2-5 | 28.6 | -11.7 | -45.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 91-108-1 | 45.7 | -2.6 | -8.4 |  |
| follow_move+money_moving | close | 40k+ bets | 58-77-2 | 43.0 | -6.8 | -19.5 |  |
| money_moving+rlm | close | 40k+ bets | 24-47-1 | 33.8 | -7.5 | -29.1 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 19-39-1 | 32.8 | -8.1 | -31.4 |  |
| money_level+money_moving | close | 40k+ bets | 80-64-1 | 55.6 | -1.7 | -1.2 |  |
| money_level+pin_move | close | 40k+ bets | 72-41 | 63.7 | 5.4 | 9.2 |  |
| money_moving+pin_move | close | 40k+ bets | 61-68 | 47.3 | -2.0 | -12.4 |  |
| pin_move+pin_value | close | 40k+ bets | 31-36 | 46.3 | -0.0 | -7.1 |  |
| pin_move+sharp_gap | close | 40k+ bets | 69-68 | 50.4 | 1.9 | -5.1 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | -0.6 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 12.4 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -4.5 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -1.3 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 17-34 | 33.3 | -8.6 | -30.8 |  |
| follow_move+pin_rlm | close | 40k+ bets | 18-29 | 38.3 | -0.4 | -19.2 |  |
| money_delta+money_level | close | 40k+ bets | 8-8 | 50.0 | 9.6 | 15.4 |  |
| money_delta+money_moving | close | 40k+ bets | 40-57 | 41.2 | -1.1 | -7.8 |  |
| money_delta+pin_rlm | close | 40k+ bets | 14-20 | 41.2 | 2.5 | -3.1 |  |
| money_delta+rlm | close | 40k+ bets | 16-30 | 34.8 | -6.7 | -27.7 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 13-21 | 38.2 | -1.3 | -19.0 |  |
| money_delta+sharp_gap | close | 40k+ bets | 36-50 | 41.9 | 0.1 | -5.0 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 19-27 | 41.3 | 2.4 | -4.5 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 18-29 | 38.3 | -1.0 | -18.0 |  |
| pin_rlm+rlm | close | 40k+ bets | 18-29 | 38.3 | -0.4 | -19.2 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 18-29 | 38.3 | -0.4 | -19.2 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 20-35 | 36.4 | -1.7 | -15.9 |  |
| follow_move+pin_move | close | 40k+ bets | 108-95 | 53.2 | 2.7 | -0.9 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 34-54 | 38.6 | -2.5 | -16.4 |  |
| money_delta+pin_move | close | 40k+ bets | 20-32 | 38.5 | -4.3 | -23.1 |  |
| money_delta+pin_value | close | 40k+ bets | 4-14 | 22.2 | -19.2 | -33.9 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-23 | 32.4 | -8.4 | -33.1 |  |
| pin_move+pin_rlm | close | 40k+ bets | 18-32 | 36.0 | -2.8 | -27.0 |  |
| pin_move+rlm | close | 40k+ bets | 38-59 | 39.2 | -2.4 | -16.3 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 17-27 | 38.6 | -0.7 | -21.6 |  |
| pin_rlm+pin_value | close | 40k+ bets | 3-12 | 20.0 | -15.7 | -33.1 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 14-23 | 37.8 | 0.4 | -18.1 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-8 | 20.0 | -17.0 | -62.6 |  |
| money_delta+pre_move | close | 40k+ bets | 2-4 | 33.3 | -6.3 | -36.7 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 5.7 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -30.4 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -30.4 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -55.7 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 5.4 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 56.0 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-14 | 48.1 | -1.5 | -9.4 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -1.3 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-9 | 62.5 | 7.0 | 17.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -30.4 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 19.2 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 25-18 | 58.1 | 8.5 | 8.2 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -6.1 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 31-29 | 51.7 | 1.1 | -2.1 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 30.4 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -15.2 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 20-16 | 55.6 | 6.2 | 3.0 |  |
| follow_move+rlm | close | pin $10-50k | 18-19 | 48.6 | 5.5 | -7.6 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 15-17 | 46.9 | 3.8 | -10.8 |  |
| money_moving+rlm | close | pin $10-50k | 12-8 | 60.0 | 16.8 | 13.7 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 9-6 | 60.0 | 17.0 | 13.9 |  |
| rlm+rlm_quiet | close | pin $10-50k | 15-17 | 46.9 | 3.8 | -10.8 |  |
| money_level+money_moving | close | pin $10-50k | 29-19 | 60.4 | 3.8 | 11.6 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 14.6 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 26-18 | 59.1 | 8.2 | 9.9 |  |
| money_moving+pin_value | close | pin $10-50k | 11-14 | 44.0 | -7.1 | -17.2 |  |
| pin_move+pin_value | close | pin $10-50k | 16-11 | 59.3 | 9.1 | 11.9 |  |
| pin_move+sharp_gap | close | pin $10-50k | 29-21 | 58.0 | 7.5 | 9.6 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 11-17 | 39.3 | -5.9 | -24.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 10-13 | 43.5 | -1.5 | -17.0 |  |
| follow_move+money_delta | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.8 |  |
| follow_move+pin_move | close | pin $10-50k | 38-23 | 62.3 | 12.1 | 16.2 |  |
| follow_move+pin_rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| follow_move+pin_value | close | pin $10-50k | 10-7 | 58.8 | 10.0 | 11.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.1 |  |
| money_delta+pin_move | close | pin $10-50k | 8-8 | 50.0 | 6.1 | -4.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 5-2 | 71.4 | 29.4 | 35.7 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -35.0 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 17.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 13.1 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 5-3 | 62.5 | 20.2 | 18.8 |  |
| money_moving+pin_rlm | close | pin $10-50k | 8-3 | 72.7 | 30.0 | 37.6 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 8-4 | 66.7 | 23.8 | 26.1 |  |
| pin_move+pin_rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_move+rlm | close | pin $10-50k | 16-14 | 53.3 | 9.4 | 1.4 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 13-12 | 52.0 | 8.1 | -0.9 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 9.4 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 13.1 | 5.4 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 16.4 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.6 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.6 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.4 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.1 |  |
| rlm+sharp_gap | close | pin $10-50k | 12-10 | 54.5 | 11.2 | 3.3 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 5-5 | 50.0 | 7.4 | -5.1 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 9-8 | 52.9 | 9.8 | 0.5 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.1 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 56.0 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 56.0 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 56.0 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 56.0 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 28-61-1 | 31.5 | -8.2 | -25.7 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 26-56-1 | 31.7 | -7.8 | -25.4 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.6 | -38.7 |  |
| follow_move+sharp_gap | close | pin $50k+ | 47-57-1 | 45.2 | -3.5 | -13.4 |  |
| money_level+pin_value | close | pin $50k+ | 23-19 | 54.8 | 2.4 | 2.8 |  |
| rlm+rlm_quiet | close | pin $50k+ | 26-54-1 | 32.5 | -6.7 | -23.5 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-31 | 26.2 | -11.6 | -38.7 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-38 | 29.6 | -11.1 | -34.1 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-25 | 26.5 | -10.3 | -38.7 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-31 | 31.1 | -9.1 | -31.8 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-31 | 26.2 | -11.6 | -38.7 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.5 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -13.0 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 57-39-1 | 59.4 | -0.8 | -3.4 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -12.6 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -10.4 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 0.1 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 14-15 | 48.3 | 1.2 | -1.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -16.8 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -16.8 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 57-46-2 | 55.3 | -0.9 | -1.3 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 2.7 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 0.1 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -1.8 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-24 | 36.8 | 1.3 | 4.0 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.4 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 16-21 | 43.2 | -0.0 | -8.1 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 48.1 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 55.7 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.8 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -2.4 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 13-20 | 39.4 | -3.6 | -5.2 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 0.0 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 35-50 | 41.2 | -7.3 | -24.0 |  |
| pin_move+pin_value | close | pin $50k+ | 14-24 | 36.8 | -6.5 | -20.8 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 14.0 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -3.5 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | -0.0 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-28 | 24.3 | -17.3 | -45.8 |  |
| follow_move+money_moving | close | pin $50k+ | 38-61-2 | 38.4 | -11.6 | -27.5 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-24 | 29.4 | -7.7 | -32.8 |  |
| money_delta+money_level | close | pin $50k+ | 6-8 | 42.9 | 3.9 | 4.9 |  |
| money_delta+money_moving | close | pin $50k+ | 29-40 | 42.0 | 0.9 | -0.9 |  |
| money_delta+pin_rlm | close | pin $50k+ | 9-18 | 33.3 | -4.5 | -13.1 |  |
| money_delta+rlm | close | pin $50k+ | 8-25 | 24.2 | -16.7 | -45.3 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-18 | 30.8 | -7.9 | -30.6 |  |
| money_delta+sharp_gap | close | pin $50k+ | 26-37 | 41.3 | 0.6 | -0.6 |  |
| money_level+money_moving | close | pin $50k+ | 51-45-1 | 53.1 | -4.5 | -7.5 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -40.2 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -40.2 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -40.2 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 11-24 | 31.4 | -6.3 | -17.7 |  |
| money_moving+rlm | close | pin $50k+ | 12-39-1 | 23.5 | -17.1 | -45.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -9.6 | -33.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 60-79-1 | 43.2 | -4.3 | -11.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-24 | 29.4 | -7.7 | -32.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-24 | 29.4 | -7.7 | -32.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 12-30 | 28.6 | -8.0 | -25.9 |  |
| follow_move+pin_move | close | pin $50k+ | 67-71 | 48.6 | -2.2 | -9.7 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 21-42 | 33.3 | -6.8 | -22.5 |  |
| money_delta+pin_move | close | pin $50k+ | 12-24 | 33.3 | -8.9 | -31.2 |  |
| money_delta+pin_value | close | pin $50k+ | 3-5 | 37.5 | 0.5 | 24.9 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-19 | 24.0 | -16.1 | -47.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-33-1 | 23.3 | -16.8 | -46.8 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-27 | 27.0 | -10.3 | -42.2 |  |
| pin_move+rlm | close | pin $50k+ | 22-45 | 32.8 | -7.6 | -24.2 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-22 | 29.0 | -8.8 | -37.5 |  |
| pin_move+sharp_gap | close | pin $50k+ | 40-47 | 46.0 | -1.4 | -13.5 |  |
| pin_rlm+pin_value | close | pin $50k+ | 1-10 | 9.1 | -24.9 | -42.7 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-19 | 32.1 | -3.7 | -25.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -34.6 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -18.8 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 5.7 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -15.9 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 43-29 | 59.7 | 0.2 | -3.0 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.4 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.4 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -55.7 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 26.3 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.4 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.0 | -28.5 | 0.31 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.4 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 59-57 | 50.9 | -2.4 | -3.7 | 0.67 |
| pin_move | early | pin $10-50k | 19-22 | 46.3 | -7.1 | -17.9 | 0.18 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -69.6 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 40-34 | 54.1 | 1.1 | 5.5 | 0.87 |
| pin_rlm | early | <10k bets | 7-12 | 36.8 | 5.7 | 10.3 | 0.1 |
| pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.9 | -24.6 | 0.64 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 10.1 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 19.6 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.0 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 29-54-1 | 34.9 | -0.7 | -11.1 | -0.21 |
| pre_move | early | pin $10-50k | 9-16 | 36.0 | 1.9 | -10.4 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -30.4 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 19-32-1 | 37.3 | 1.0 | -3.0 | 0.1 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 5.7 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-38-1 | 48.6 | -2.3 | -6.8 | -0.14 |
| follow_move | early | pin $10-50k | 21-22 | 48.8 | -2.3 | -6.6 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.6 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.1 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -9.1 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.8 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.3 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.4 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.7 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.5 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.5 | -19.9 | -0.06 |
| money_level | early | <10k bets | 189-116-2 | 62.0 | 4.2 | 7.1 | -0.26 |
| money_level | early | pin $10-50k | 54-50 | 51.9 | -3.9 | -8.0 | -0.1 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 1.3 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 113-62-2 | 64.6 | 6.0 | 10.3 | -0.51 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.6 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.1 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 156-130-1 | 54.5 | 6.6 | 7.7 | 0.0 |
| sharp_gap | early | pin $10-50k | 49-51 | 49.0 | 0.9 | -4.1 | -0.36 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.6 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 92-69-1 | 57.1 | 9.4 | 14.1 | 0.14 |
| money_moving | early | <10k bets | 38-30 | 55.9 | 5.6 | 6.6 | -0.48 |
| money_moving | early | pin $10-50k | 18-12 | 60.0 | 10.1 | 18.8 | -0.07 |
| money_moving | early | pin limit <$10k | 16-15 | 51.6 | 0.2 | -5.8 | -0.85 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.6 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.3 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 87-91 | 48.9 | 0.8 | -4.2 | 0.23 |
| pin_value | early | pin $10-50k | 18-15 | 54.5 | 4.0 | 10.7 | 0.11 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 51.9 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 71-80 | 47.0 | -0.7 | -8.8 | 0.25 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.1 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 10.0 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.4 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.0 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 16.1 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 0.5 | -9.4 | 0.29 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 0.4 | -8.0 | 0.57 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 17.5 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | -0.1 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.0 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.8 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 19.6 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 19.6 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 5.7 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -56.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.2 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | -0.2 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.7 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.0 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.0 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.7 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 2.4 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.3 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.5 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 18-14 | 56.2 | 3.4 | 8.4 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-14 | 61.1 | 5.0 | 10.7 | -0.9 |
| money_level+pin_value | early | <10k bets | 25-18 | 58.1 | 5.1 | 9.8 | -0.15 |
| money_level+sharp_gap | early | <10k bets | 107-59 | 64.5 | 9.7 | 18.2 | -0.2 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.9 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-12 | 63.6 | 14.9 | 26.0 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 27-28 | 49.1 | 2.7 | -1.3 | 0.38 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.3 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -30.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -30.4 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -9.1 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.0 | -28.5 | 0.31 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.4 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-14 | 48.1 | -0.9 | 8.2 | 0.74 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 5.8 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 5.4 | -0.9 | 0.22 |
| pin_move+sharp_gap | early | <10k bets | 32-21 | 60.4 | 8.8 | 22.6 | 0.28 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.2 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 27.4 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-5 | 50.0 | 10.3 | 5.3 | -1.21 |
| pre_move+sharp_gap | early | <10k bets | 29-54-1 | 34.9 | -0.7 | -11.1 | -0.21 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -8.6 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-26 | 61.2 | 1.5 | 3.2 | 0.39 |
| money_moving+pin_move | early | <10k bets | 5-6 | 45.5 | -9.6 | -19.9 | -0.51 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 2.9 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | -0.2 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -30.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 7-12 | 36.8 | 5.7 | 10.3 | 0.1 |
| pin_rlm+sharp_gap | early | <10k bets | 7-12 | 36.8 | 5.7 | 10.3 | 0.1 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 2.5 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.4 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 24.8 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 27.8 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -5.7 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.5 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 14.3 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 8.0 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -10.4 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 69.6 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 65.4 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 69.6 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.4 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.4 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 1.9 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.4 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -11.2 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 22.3 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 5-4 | 55.6 | 23.6 | 74.1 | 0.64 |
| pin_move+pre_move | early | <10k bets | 5-4 | 55.6 | 23.6 | 74.1 | 0.64 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 27.2 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.4 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 55.7 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.7 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.7 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -55.7 | -100.0 | 0.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 4.7 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 33-31 | 51.6 | -1.4 | -3.9 | -0.38 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -5.2 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 4.9 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-16 | 36.0 | 1.9 | -10.4 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 6.4 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 5.6 | -5.1 | -0.08 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -4.1 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.8 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 20.8 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 11-9 | 55.0 | 1.6 | 4.9 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-7 | 46.2 | -9.9 | -17.0 | -0.32 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.4 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-5 | 61.5 | 15.4 | 31.9 | 0.17 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 41.7 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.1 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -0.7 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.8 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.4 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.8 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -2.5 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.7 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 11.9 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 51.9 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -5.7 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.0 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.5 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 69.6 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.3 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 24.5 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.9 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 69.6 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 19.6 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-5 | 28.6 | -1.9 | -24.6 | 0.64 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-5 | 28.6 | -1.9 | -24.6 | 0.64 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -8.7 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -0.9 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 8-9 | 47.1 | -4.5 | -14.4 | -0.99 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -5.7 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 6.4 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.7 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -29.1 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -30.4 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -30.4 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -35.1 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 55.7 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -30.4 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.6 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 55.7 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -55.7 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.6 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.0 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.9 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 44.3 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -30.4 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -30.4 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -69.6 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -69.6 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 14-11 | 56.0 | 2.9 | 5.8 | -0.3 |
| money_level+sharp_gap | early | pin limit <$10k | 62-27 | 69.7 | 13.8 | 26.9 | -0.29 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.4 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.0 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -30.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -30.4 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.3 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-9 | 47.1 | -0.8 | 17.7 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 27.2 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 3.5 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 13-7 | 65.0 | 8.7 | 16.9 | -1.49 |
| pin_move+sharp_gap | early | pin limit <$10k | 24-11 | 68.6 | 17.4 | 44.1 | 0.75 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.7 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -12.6 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.7 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.3 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 19-32-1 | 37.3 | 1.0 | -3.0 | 0.1 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -12.6 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-7 | 56.2 | 6.3 | 5.0 | -1.02 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 5.9 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | -0.4 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -30.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 10.1 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 10.1 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.8 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.2 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 31.6 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -15.6 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.7 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -5.4 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-11 | 71.1 | 9.7 | 17.8 | 0.47 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 4.5 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -16.7 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -55.7 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -27.8 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -27.8 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 39.1 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 39.1 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 1.7 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 48.1 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 44.3 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.0 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 69.6 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 69.6 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.7 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.7 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.7 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.7 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 55.7 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 55.7 | 92.6 | 0.5 |
