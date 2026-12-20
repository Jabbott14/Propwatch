# NFL scorecard

Generated 2026-12-20 05:34 UTC. 102 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 59 on or after it (forward).**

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
this sample ran **57.4% favourites** (n=101)
**55.9% overs** (n=102) and **71.6% moneyline favourites** (n=102) and **52.9% team-total overs** (n=204).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=59 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-7 | 50.0 | 48.8 | 1.2 | -0.51 | -3.7 | 0.29 | 42.9 | keep collecting (14/30) |
| pin_move | both | 36-27 | 57.1 | 50.5 | 6.7 | +9.12 | 14.5 | 0.26 | 42.9 | no edge shown yet |
| pin_rlm | both | 5-8 | 38.5 | 34.6 | 3.9 | +2.67 | 20.6 | 0.52 | 53.8 | keep collecting (13/30) |
| pre_move | both | 17-34 | 33.3 | 37.0 | -3.7 | -9.08 | -17.8 | 0.05 | 47.1 | DROP: below break-even |
| follow_move | both | 23-21-1 | 52.3 | 50.0 | 2.3 | +0.21 | 0.5 | -0.29 | 28.9 | no edge shown yet |
| rlm | both | 8-7 | 53.3 | 48.5 | 4.8 | +0.41 | 2.7 | 0.2 | 40.0 | keep collecting (15/30) |
| rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 106-69-1 | 60.6 | 57.4 | 3.1 | +5.76 | 3.3 | -0.19 | 39.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 82-79 | 50.9 | 47.9 | 3.0 | +0.48 | 0.3 | 0.17 | 46.6 | no edge shown yet |
| money_moving | both | 14-16 | 46.7 | 51.5 | -4.9 | -4.13 | -13.8 | -0.59 | 36.7 | no edge shown yet |
| pin_value | both | 41-52 | 44.1 | 47.7 | -3.6 | -8.71 | -9.4 | 0.44 | 45.2 | DROP: below break-even |
| book_lag | both | 11-5 | 68.8 | 46.6 | 22.1 | +8.35 | 52.2 | -1.89 | 31.2 | keep collecting (16/30) |
| consensus_gap | both | 27-48-1 | 36.0 | 37.9 | -1.9 | -6.13 | -8.1 | 0.86 | 52.6 | DROP: below break-even |
| consensus_gap+money_level | both | 9-5-1 | 64.3 | 49.7 | 14.6 | +3.14 | 20.9 | 2.13 | 60.0 | keep collecting (14/30) |
| consensus_gap+pin_value | both | 7-12 | 36.8 | 40.3 | -3.4 | +1.7 | 8.9 | 1.41 | 47.4 | keep collecting (19/30) |
| consensus_gap+sharp_gap | both | 18-30 | 37.5 | 37.6 | -0.1 | -4.27 | -8.9 | 0.86 | 54.2 | DROP: below break-even |
| follow_move+rlm | both | 8-7 | 53.3 | 48.5 | 4.8 | +0.41 | 2.7 | 0.2 | 40.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-7 | 50.0 | 48.8 | 1.2 | -0.51 | -3.7 | 0.29 | 42.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 11-11 | 50.0 | 52.3 | -2.3 | -1.47 | -6.7 | 0.11 | 40.9 | keep collecting (22/30) |
| money_level+sharp_gap | both | 53-34 | 60.9 | 55.0 | 5.9 | +9.61 | 11.0 | 0.06 | 46.0 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 13-20 | 39.4 | 45.4 | -6.0 | -5.25 | -15.9 | 0.47 | 51.5 | no edge shown yet |
| rlm+rlm_quiet | both | 7-6 | 53.8 | 48.5 | 5.3 | +0.49 | 3.7 | 0.27 | 38.5 | keep collecting (13/30) |
| money_level+pin_move | both | 21-16 | 56.8 | 57.4 | -0.7 | -2.01 | -5.4 | -0.12 | 40.5 | no edge shown yet |
| pre_move+sharp_gap | both | 17-34 | 33.3 | 37.0 | -3.7 | -9.08 | -17.8 | 0.05 | 47.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 9-24 | 27.3 | 33.9 | -6.6 | -6.62 | -20.1 | 0.16 | 45.5 | DROP: below break-even |
| pin_value+pre_move | both | 3-11 | 21.4 | 38.0 | -16.5 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 12-10-1 | 54.5 | 50.9 | 3.6 | +1.08 | 4.7 | -0.52 | 26.1 | keep collecting (22/30) |
| follow_move+pin_move | both | 8-8 | 50.0 | 50.9 | -0.9 | -0.67 | -4.2 | -0.5 | 18.8 | keep collecting (16/30) |
| follow_move+sharp_gap | both | 8-8 | 50.0 | 50.6 | -0.6 | -0.7 | -4.4 | -0.38 | 37.5 | keep collecting (16/30) |
| pin_move+sharp_gap | both | 18-13 | 58.1 | 49.9 | 8.1 | +8.09 | 26.1 | 0.08 | 51.6 | no edge shown yet |
| book_lag+money_level | both | 6-2 | 75.0 | 53.1 | 21.9 | +3.1 | 38.7 | -0.11 | 37.5 | keep collecting (8/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.9 | 49.1 | +3.32 | 82.9 | -0.72 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 51.7 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-2 | 60.0 | 51.0 | 9.0 | +0.58 | 11.6 | 0.6 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 35.0 | 27.5 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 35.0 | 27.5 | +7.67 | 95.9 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_rlm+pre_move | both | 5-8 | 38.5 | 34.6 | 3.9 | +2.67 | 20.6 | 0.52 | 53.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-8 | 38.5 | 34.6 | 3.9 | +2.67 | 20.6 | 0.52 | 53.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 4-8 | 33.3 | 33.9 | -0.6 | +1.72 | 14.3 | 0.48 | 50.0 | keep collecting (12/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 33.9 | -8.9 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 36.4 | 35.0 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 37.5 | 62.5 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-1 | 88.9 | 43.8 | 45.1 | +7.5 | 83.3 | -1.73 | 22.2 | keep collecting (9/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.3 | 52.7 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 8-6 | 57.1 | 47.2 | 10.0 | +5.99 | 42.8 | 1.19 | 57.1 | keep collecting (14/30) |
| consensus_gap+pin_move | both | 8-8 | 50.0 | 39.3 | 10.7 | +7.74 | 48.4 | 2.06 | 68.8 | keep collecting (16/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 8-9 | 47.1 | 56.2 | -9.1 | -2.64 | -15.5 | -0.74 | 35.3 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 9-8 | 52.9 | 50.9 | 2.0 | -0.02 | -0.1 | -0.21 | 47.1 | keep collecting (17/30) |
| follow_move+money_moving | both | 4-2 | 66.7 | 50.6 | 16.1 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| money_moving+pin_move | both | 3-4 | 42.9 | 55.3 | -12.5 | -2.14 | -30.6 | -0.66 | 28.6 | keep collecting (7/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.7 | -12.2 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 1-3 | 25.0 | 41.9 | -16.9 | -2.14 | -53.4 | 0.15 | 50.0 | keep collecting (4/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 2-0 | 100.0 | 42.8 | 57.2 | +2.11 | 105.5 | 1.7 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 3-0 | 100.0 | 48.3 | 51.7 | +2.73 | 90.9 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 3-0 | 100.0 | 48.3 | 51.7 | +2.73 | 90.9 | 0.33 | 33.3 | keep collecting (3/30) |
| money_moving+pre_move | both | 1-3 | 25.0 | 40.3 | -15.3 | -2.13 | -53.2 | 0.85 | 75.0 | keep collecting (4/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 33.9 | 66.1 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-7 | 50.0 | 48.8 | 1.2 | -0.51 | -3.7 | 0.29 | 42.9 | keep collecting (14/30) |
| pin_move | moneyline | 16-10 | 61.5 | 51.2 | 10.3 | +7.99 | 30.7 | 0.81 | 53.8 | keep collecting (26/30) |
| pin_move | spread | 12-9 | 57.1 | 50.6 | 6.6 | +1.84 | 8.8 | -0.07 | 33.3 | keep collecting (21/30) |
| pin_move | total | 8-8 | 50.0 | 49.0 | 1.0 | -0.72 | -4.5 | -0.19 | 37.5 | keep collecting (16/30) |
| pin_rlm | moneyline | 4-8 | 33.3 | 33.9 | -0.6 | +1.72 | 14.3 | 0.48 | 50.0 | keep collecting (12/30) |
| pin_rlm | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 10-24 | 29.4 | 33.9 | -4.5 | -5.42 | -15.9 | -0.22 | 44.1 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 6-9 | 40.0 | 42.4 | -2.4 | -3.53 | -23.5 | 0.73 | 60.0 | keep collecting (15/30) |
| follow_move | spread | 23-21-1 | 52.3 | 50.0 | 2.3 | +0.21 | 0.5 | -0.29 | 28.9 | no edge shown yet |
| rlm | spread | 8-7 | 53.3 | 48.5 | 4.8 | +0.41 | 2.7 | 0.2 | 40.0 | keep collecting (15/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 42-17 | 71.2 | 65.0 | 6.2 | -0.37 | -0.6 | -0.09 | 45.8 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 32-25-1 | 56.1 | 51.0 | 5.1 | +3.63 | 6.3 | -0.09 | 34.5 | no edge shown yet |
| money_level | total | 32-27 | 54.2 | 56.1 | -1.8 | +2.5 | 4.2 | -0.39 | 37.3 | no edge shown yet |
| sharp_gap | moneyline | 22-32 | 40.7 | 43.4 | -2.7 | -6.53 | -12.1 | 0.14 | 48.1 | DROP: below break-even |
| sharp_gap | spread | 28-23 | 54.9 | 50.4 | 4.5 | +1.81 | 3.5 | -0.1 | 39.2 | no edge shown yet |
| sharp_gap | total | 32-24 | 57.1 | 50.0 | 7.1 | +5.2 | 9.3 | 0.45 | 51.8 | no edge shown yet |
| money_moving | moneyline | 1-4 | 20.0 | 53.2 | -33.2 | -3.88 | -77.5 | -0.42 | 40.0 | keep collecting (5/30) |
| money_moving | spread | 8-4 | 66.7 | 50.6 | 16.1 | +3.24 | 27.0 | -0.21 | 41.7 | keep collecting (12/30) |
| money_moving | total | 5-8 | 38.5 | 51.8 | -13.3 | -3.49 | -26.8 | -1.0 | 30.8 | keep collecting (13/30) |
| pin_value | moneyline | 3-9 | 25.0 | 33.9 | -8.9 | +1.3 | 10.8 | 1.94 | 50.0 | keep collecting (12/30) |
| pin_value | spread | 11-6 | 64.7 | 51.1 | 13.6 | +3.57 | 21.0 | 0.35 | 41.2 | keep collecting (17/30) |
| pin_value | total | 8-15 | 34.8 | 47.0 | -12.2 | -7.96 | -34.6 | 0.17 | 47.8 | keep collecting (23/30) |
| pin_value | tt_away | 8-8 | 50.0 | 50.7 | -0.7 | -1.35 | -8.5 | 0.25 | 37.5 | keep collecting (16/30) |
| pin_value | tt_home | 11-14 | 44.0 | 50.7 | -6.7 | -4.27 | -17.1 | 0.16 | 48.0 | keep collecting (25/30) |
| book_lag | moneyline | 6-4 | 60.0 | 43.6 | 16.4 | +4.97 | 49.7 | -3.08 | 30.0 | keep collecting (10/30) |
| book_lag | spread | 5-1 | 83.3 | 51.7 | 31.6 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 18-41 | 30.5 | 34.4 | -3.9 | -6.73 | -11.4 | 1.04 | 52.5 | DROP: below break-even |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.4 | 5.8 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-9 | 25.0 | 33.9 | -8.9 | +1.3 | 10.8 | 1.94 | 50.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 9-24 | 27.3 | 33.9 | -6.6 | -6.62 | -20.1 | 0.16 | 45.5 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 11-26 | 29.7 | 33.9 | -4.2 | -6.18 | -16.7 | 0.85 | 48.6 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 33.9 | -21.4 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-7 | 12.5 | 33.9 | -21.4 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pre_move+sharp_gap | moneyline | 10-24 | 29.4 | 33.9 | -4.5 | -5.42 | -15.9 | -0.22 | 44.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.4 | 11.3 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 9-5 | 64.3 | 66.1 | -1.8 | -1.89 | -13.5 | 0.35 | 50.0 | keep collecting (14/30) |
| consensus_gap+pin_rlm | moneyline | 4-8 | 33.3 | 33.9 | -0.6 | +1.72 | 14.3 | 0.48 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 33.9 | -8.9 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 4-8 | 33.3 | 33.9 | -0.6 | +1.72 | 14.3 | 0.48 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 4-8 | 33.3 | 33.9 | -0.6 | +1.72 | 14.3 | 0.48 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 33.9 | 32.8 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 33.9 | 66.1 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 33.9 | 66.1 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 12-6 | 66.7 | 62.5 | 4.1 | +0.65 | 3.6 | 0.28 | 55.6 | keep collecting (18/30) |
| pin_move+sharp_gap | moneyline | 9-6 | 60.0 | 48.9 | 11.1 | +7.04 | 46.9 | 0.19 | 53.3 | keep collecting (15/30) |
| consensus_gap+pin_move | moneyline | 7-6 | 53.8 | 36.4 | 17.5 | +8.88 | 68.3 | 2.22 | 61.5 | keep collecting (13/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 33.9 | 23.2 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 33.9 | 23.2 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 33.9 | 66.1 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 2-1 | 66.7 | 44.6 | 22.0 | +1.2 | 40.1 | 9.67 | 100.0 | keep collecting (3/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 33.9 | 32.8 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 | 0.55 | 50.0 | keep collecting (2/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 33.9 | 66.1 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 1-1 | 50.0 | 66.1 | -16.1 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 66.1 | -16.1 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 1-0 | 100.0 | 33.9 | 66.1 | +1.24 | 124.0 | 3.4 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 | 2.4 | 100.0 | keep collecting (1/30) |
| money_moving+sharp_gap | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 | 2.4 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 51.1 | 12.5 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 51.2 | 5.9 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.2 | 13.5 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-7 | 53.3 | 48.5 | 4.8 | +0.41 | 2.7 | 0.2 | 40.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-7 | 50.0 | 48.8 | 1.2 | -0.51 | -3.7 | 0.29 | 42.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-5 | 64.3 | 51.5 | 12.8 | +2.79 | 19.9 | 0.46 | 42.9 | keep collecting (14/30) |
| money_level+sharp_gap | spread | 21-15 | 58.3 | 51.1 | 7.3 | +3.69 | 10.3 | -0.06 | 38.9 | no edge shown yet |
| pin_value+sharp_gap | spread | 7-5 | 58.3 | 51.1 | 7.2 | +1.09 | 9.1 | 0.25 | 41.7 | keep collecting (12/30) |
| rlm+rlm_quiet | spread | 7-6 | 53.8 | 48.5 | 5.3 | +0.49 | 3.7 | 0.27 | 38.5 | keep collecting (13/30) |
| follow_move+money_level | spread | 12-10-1 | 54.5 | 50.9 | 3.6 | +1.08 | 4.7 | -0.52 | 26.1 | keep collecting (22/30) |
| follow_move+pin_move | spread | 8-8 | 50.0 | 50.9 | -0.9 | -0.67 | -4.2 | -0.5 | 18.8 | keep collecting (16/30) |
| follow_move+sharp_gap | spread | 8-8 | 50.0 | 50.6 | -0.6 | -0.7 | -4.4 | -0.38 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | spread | 7-8 | 46.7 | 51.3 | -4.6 | -1.67 | -11.1 | -0.37 | 26.7 | keep collecting (15/30) |
| pin_move+sharp_gap | spread | 5-5 | 50.0 | 51.4 | -1.4 | -0.53 | -5.3 | -0.55 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 51.7 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-2 | 60.0 | 51.0 | 9.0 | +0.58 | 11.6 | 0.6 | 60.0 | keep collecting (5/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 51.7 | 28.3 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 51.7 | 28.3 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-2 | 60.0 | 51.7 | 8.3 | +0.6 | 12.0 | 1.2 | 80.0 | keep collecting (5/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 4-3 | 57.1 | 51.7 | 5.4 | +0.54 | 7.8 | -0.14 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 5-2 | 71.4 | 51.2 | 20.2 | +2.42 | 34.6 | -0.29 | 42.9 | keep collecting (7/30) |
| follow_move+money_moving | spread | 4-2 | 66.7 | 50.6 | 16.1 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.73 | 24.4 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-0 | 100.0 | 48.3 | 51.7 | +2.73 | 90.9 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_move+rlm_quiet | spread | 3-0 | 100.0 | 48.3 | 51.7 | +2.73 | 90.9 | 0.33 | 33.3 | keep collecting (3/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 5-3 | 62.5 | 53.8 | 8.7 | +1.55 | 19.4 | -0.5 | 50.0 | keep collecting (8/30) |
| pre_move+sharp_gap | total | 6-9 | 40.0 | 42.4 | -2.4 | -3.53 | -23.5 | 0.73 | 60.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 20-13 | 60.6 | 55.3 | 5.3 | +5.27 | 16.0 | 0.06 | 48.5 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 42.4 | -2.4 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 5-8 | 38.5 | 47.1 | -8.6 | -3.65 | -28.0 | 0.31 | 61.5 | keep collecting (13/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.59 | 26.4 | 0.83 | 83.3 | keep collecting (6/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 3-3 | 50.0 | 50.0 | 0.0 | -0.31 | -5.2 | 0.17 | 33.3 | keep collecting (6/30) |
| money_level+pin_value | total | 2-6 | 25.0 | 53.8 | -28.8 | -4.26 | -53.2 | -0.5 | 37.5 | keep collecting (8/30) |
| money_level+money_moving | total | 3-5 | 37.5 | 57.6 | -20.1 | -2.31 | -28.9 | -1.5 | 25.0 | keep collecting (8/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.5 | -28.5 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 4-5 | 44.4 | 52.5 | -8.1 | -1.44 | -16.0 | -0.44 | 44.4 | keep collecting (9/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 42.4 | -9.0 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-40-1 | 43.7 | 42.2 | 1.5 | -3.11 | -4.3 |  |  | no edge shown yet |
| pin_move | both | 76-66 | 53.5 | 48.9 | 4.6 | +3.79 | 2.7 |  |  | no edge shown yet |
| money_delta | both | 24-37 | 39.3 | 43.8 | -4.4 | -10.18 | -16.7 |  |  | DROP: below break-even |
| pin_rlm | both | 12-22 | 35.3 | 40.8 | -5.5 | -9.3 | -27.4 |  |  | DROP: below break-even |
| pre_move | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 121-105-1 | 53.5 | 49.6 | 4.0 | +3.35 | 1.5 |  |  | no edge shown yet |
| rlm | both | 33-43-1 | 43.4 | 42.4 | 1.0 | -4.37 | -5.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 11-20 | 35.5 | 40.8 | -5.4 | -8.3 | -26.8 |  |  | DROP: below break-even |
| money_level | both | 105-70-1 | 60.0 | 56.4 | 3.6 | +6.44 | 3.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 76-83-1 | 47.8 | 48.2 | -0.4 | -9.86 | -6.2 |  |  | no edge shown yet |
| money_moving | both | 74-90-1 | 45.1 | 50.7 | -5.6 | -23.32 | -14.1 |  |  | DROP: below break-even |
| pin_value | both | 67-82 | 45.0 | 48.9 | -3.9 | -16.52 | -11.1 |  |  | DROP: below break-even |
| consensus_gap | both | 26-47-1 | 35.6 | 37.2 | -1.6 | -4.87 | -6.6 |  |  | DROP: below break-even |
| follow_move+money_level | both | 45-21 | 68.2 | 57.4 | 10.8 | +9.99 | 15.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 34-38-1 | 47.2 | 50.4 | -3.2 | -9.62 | -13.2 |  |  | no edge shown yet |
| money_level+money_moving | both | 45-37 | 54.9 | 57.1 | -2.2 | -2.84 | -3.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 10-21 | 32.3 | 44.0 | -11.8 | -12.11 | -39.1 |  |  | DROP: below break-even |
| money_moving+pin_move | both | 35-37 | 48.6 | 49.1 | -0.5 | -6.41 | -8.9 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 48-57 | 45.7 | 49.3 | -3.6 | -11.36 | -10.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 39-38 | 50.6 | 47.6 | 3.1 | -2.4 | -3.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 11-18 | 37.9 | 35.0 | 2.9 | +0.07 | 0.3 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | both | 9-17 | 34.6 | 33.9 | 0.7 | -0.68 | -2.6 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | both | 9-16 | 36.0 | 33.9 | 2.1 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | both | 3-11 | 21.4 | 33.9 | -12.5 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | both | 11-30-1 | 26.8 | 35.6 | -8.7 | -12.51 | -29.8 |  |  | DROP: below break-even |
| follow_move+rlm | both | 33-43-1 | 43.4 | 42.4 | 1.0 | -4.37 | -5.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 31-40-1 | 43.7 | 42.2 | 1.5 | -3.11 | -4.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 11-20 | 35.5 | 40.8 | -5.4 | -8.3 | -26.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 41-36 | 53.2 | 48.1 | 5.2 | +0.48 | 0.6 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 31-39-1 | 44.3 | 42.1 | 2.2 | -2.11 | -3.0 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 11-20 | 35.5 | 40.8 | -5.4 | -8.3 | -26.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 18-26 | 40.9 | 42.9 | -2.0 | -7.73 | -17.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 9-17 | 34.6 | 40.0 | -5.3 | -7.05 | -27.1 |  |  | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 16-22 | 42.1 | 42.4 | -0.3 | -5.47 | -14.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 11-20 | 35.5 | 40.8 | -5.4 | -8.3 | -26.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 67-54 | 55.4 | 49.2 | 6.2 | +8.11 | 6.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 11-17 | 39.3 | 41.3 | -2.0 | -5.3 | -18.9 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | both | 11-16 | 40.7 | 42.3 | -1.6 | -4.62 | -17.1 |  |  | keep collecting (27/30) |
| money_moving+rlm | both | 15-23-1 | 39.5 | 44.2 | -4.8 | -7.95 | -20.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 13-20-1 | 39.4 | 44.0 | -4.6 | -6.69 | -19.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 10-15 | 40.0 | 42.2 | -2.2 | -4.62 | -18.5 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | both | 12-21 | 36.4 | 41.0 | -4.7 | -8.3 | -25.2 |  |  | DROP: below break-even |
| pin_move+rlm | both | 29-35 | 45.3 | 42.8 | 2.5 | -1.08 | -1.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 27-32 | 45.8 | 42.6 | 3.2 | +0.18 | 0.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 11-17 | 39.3 | 41.3 | -2.0 | -5.3 | -18.9 |  |  | keep collecting (28/30) |
| pin_rlm+rlm | both | 11-17 | 39.3 | 41.3 | -2.0 | -5.3 | -18.9 |  |  | keep collecting (28/30) |
| pin_rlm+rlm_quiet | both | 9-14 | 39.1 | 40.4 | -1.2 | -4.04 | -17.6 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | both | 11-17 | 39.3 | 41.3 | -2.0 | -5.3 | -18.9 |  |  | keep collecting (28/30) |
| pin_rlm+sharp_gap | both | 12-22 | 35.3 | 40.8 | -5.5 | -9.3 | -27.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 38-18 | 67.9 | 56.2 | 11.6 | +9.59 | 17.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 42-33-1 | 56.0 | 54.8 | 1.2 | +3.22 | 4.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 9-21 | 30.0 | 35.6 | -5.6 | -5.55 | -18.5 |  |  | DROP: below break-even |
| pin_move+pin_value | both | 16-19 | 45.7 | 45.2 | 0.5 | -2.14 | -6.1 |  |  | no edge shown yet |
| follow_move+money_delta | both | 11-17 | 39.3 | 44.3 | -5.0 | -5.68 | -20.3 |  |  | keep collecting (28/30) |
| money_delta+pin_move | both | 13-18 | 41.9 | 44.0 | -2.1 | -4.82 | -15.5 |  |  | no edge shown yet |
| money_delta+rlm | both | 11-16 | 40.7 | 44.2 | -3.4 | -4.68 | -17.3 |  |  | keep collecting (27/30) |
| money_delta+rlm_quiet | both | 9-14 | 39.1 | 43.7 | -4.5 | -4.42 | -19.2 |  |  | keep collecting (23/30) |
| money_delta+sharp_gap | both | 19-24 | 44.2 | 42.7 | 1.4 | -1.73 | -4.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 5-9 | 35.7 | 33.9 | 1.8 | +0.31 | 2.2 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | both | 6-22 | 21.4 | 36.2 | -14.8 | -8.89 | -31.8 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 3-13 | 18.8 | 33.9 | -15.1 | -8.58 | -53.6 |  |  | keep collecting (16/30) |
| consensus_gap+pin_value | both | 7-19 | 26.9 | 37.9 | -11.0 | -5.43 | -20.9 |  |  | keep collecting (26/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 33.9 | -33.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 21-30 | 41.2 | 43.8 | -2.7 | -5.87 | -11.5 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 9-11 | 45.0 | 41.5 | 3.5 | -1.4 | -7.0 |  |  | keep collecting (20/30) |
| money_delta+pin_value | both | 2-9 | 18.2 | 40.7 | -22.5 | -7.23 | -65.7 |  |  | keep collecting (11/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 10-22 | 31.2 | 46.0 | -14.8 | -10.3 | -32.2 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-8 | 11.1 | 36.4 | -25.3 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 37.5 | -12.5 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 19-18 | 51.4 | 52.0 | -0.7 | -1.12 | -3.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 10-10-1 | 50.0 | 45.1 | 4.9 | +1.4 | 6.7 |  |  | keep collecting (20/30) |
| follow_move+pin_value | both | 13-12 | 52.0 | 45.7 | 6.3 | +2.15 | 8.6 |  |  | keep collecting (25/30) |
| pin_value+rlm | both | 4-7 | 36.4 | 37.0 | -0.6 | -0.74 | -6.8 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | both | 4-7 | 36.4 | 37.0 | -0.6 | -0.74 | -6.8 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | both | 8-10 | 44.4 | 42.0 | 2.4 | -1.4 | -7.8 |  |  | keep collecting (18/30) |
| pin_value+rlm_ratio | both | 1-4 | 20.0 | 35.6 | -15.6 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+money_level | both | 4-1 | 80.0 | 38.5 | 41.5 | +4.5 | 90.0 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 38.1 | 11.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 38.1 | 11.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 38.1 | 11.9 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 9-17 | 34.6 | 35.1 | -0.5 | -0.68 | -2.6 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 9-15-1 | 37.5 | 49.0 | -11.5 | -6.33 | -25.3 |  |  | keep collecting (24/30) |
| rlm_quiet | total | 13-8 | 61.9 | 43.1 | 18.8 | +3.91 | 18.6 |  |  | keep collecting (21/30) |
| pin_move | moneyline | 20-27 | 42.6 | 47.6 | -5.0 | -8.49 | -18.1 |  |  | no edge shown yet |
| pin_move | spread | 19-28 | 40.4 | 50.0 | -9.5 | -10.31 | -21.9 |  |  | DROP: below break-even |
| pin_move | total | 37-10 | 78.7 | 49.2 | 29.5 | +23.59 | 50.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 44.1 | -44.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 5-11 | 31.2 | 37.9 | -6.7 | -1.69 | -10.6 |  |  | keep collecting (16/30) |
| money_delta | spread | 9-11 | 45.0 | 48.6 | -3.6 | -2.58 | -12.9 |  |  | keep collecting (20/30) |
| money_delta | total | 10-15 | 40.0 | 43.6 | -3.6 | -5.91 | -23.6 |  |  | keep collecting (25/30) |
| pin_rlm | moneyline | 3-14 | 17.6 | 35.8 | -18.1 | -9.58 | -56.4 |  |  | keep collecting (17/30) |
| pin_rlm | spread | 4-6 | 40.0 | 48.3 | -8.3 | -2.19 | -21.9 |  |  | keep collecting (10/30) |
| pin_rlm | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pre_move | moneyline | 0-3 | 0.0 | 33.9 | -33.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 27-29 | 48.2 | 50.6 | -2.4 | -6.26 | -11.2 |  |  | no edge shown yet |
| follow_move | spread | 23-28-1 | 45.1 | 50.1 | -5.0 | -6.59 | -12.7 |  |  | no edge shown yet |
| follow_move | total | 33-12 | 73.3 | 48.8 | 24.5 | +18.08 | 40.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 19-15 | 55.9 | 48.6 | 7.3 | +2.05 | 6.0 |  |  | no edge shown yet |
| follow_move | tt_home | 19-21 | 47.5 | 49.1 | -1.6 | -3.92 | -9.8 |  |  | no edge shown yet |
| rlm | moneyline | 9-19 | 32.1 | 36.2 | -4.1 | -2.68 | -9.6 |  |  | keep collecting (28/30) |
| rlm | spread | 9-15-1 | 37.5 | 49.1 | -11.6 | -6.33 | -25.3 |  |  | keep collecting (24/30) |
| rlm | total | 15-9 | 62.5 | 43.0 | 19.5 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| rlm_ratio | moneyline | 3-12 | 20.0 | 36.0 | -16.0 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| rlm_ratio | total | 5-3 | 62.5 | 42.4 | 20.1 | +1.46 | 18.3 |  |  | keep collecting (8/30) |
| money_level | moneyline | 42-17 | 71.2 | 62.3 | 8.9 | +2.6 | 4.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 28-29-1 | 49.1 | 50.9 | -1.8 | -3.97 | -6.8 |  |  | no edge shown yet |
| money_level | total | 35-24 | 59.3 | 55.8 | 3.5 | +7.81 | 13.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 18-36 | 33.3 | 44.0 | -10.7 | -16.3 | -30.2 |  |  | DROP: below break-even |
| sharp_gap | spread | 27-24-1 | 52.9 | 50.0 | 2.9 | +1.09 | 2.1 |  |  | no edge shown yet |
| sharp_gap | total | 31-23 | 57.4 | 50.6 | 6.8 | +5.34 | 9.9 |  |  | no edge shown yet |
| money_moving | moneyline | 23-32 | 41.8 | 52.0 | -10.2 | -11.96 | -21.7 |  |  | DROP: below break-even |
| money_moving | spread | 21-32-1 | 39.6 | 49.6 | -10.0 | -12.5 | -23.1 |  |  | DROP: below break-even |
| money_moving | total | 30-26 | 53.6 | 50.5 | 3.0 | +1.14 | 2.0 |  |  | no edge shown yet |
| pin_value | moneyline | 4-16 | 20.0 | 33.9 | -13.9 | -5.03 | -25.1 |  |  | keep collecting (20/30) |
| pin_value | spread | 12-14 | 46.2 | 50.5 | -4.4 | -3.42 | -13.1 |  |  | keep collecting (26/30) |
| pin_value | total | 14-12 | 53.8 | 51.2 | 2.7 | +0.33 | 1.3 |  |  | keep collecting (26/30) |
| pin_value | tt_away | 16-22 | 42.1 | 51.2 | -9.1 | -8.17 | -21.5 |  |  | no edge shown yet |
| pin_value | tt_home | 21-18 | 53.8 | 51.7 | 2.2 | -0.23 | -0.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 20-39 | 33.9 | 33.9 | 0.0 | -2.11 | -3.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 6-8-1 | 42.9 | 51.0 | -8.1 | -2.76 | -18.4 |  |  | keep collecting (14/30) |
| consensus_gap+follow_move | moneyline | 9-18 | 33.3 | 33.9 | -0.6 | -1.68 | -6.2 |  |  | keep collecting (27/30) |
| consensus_gap+rlm | moneyline | 9-17 | 34.6 | 33.9 | 0.7 | -0.68 | -2.6 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | moneyline | 9-16 | 36.0 | 33.9 | 2.1 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| consensus_gap+rlm_ratio | moneyline | 3-11 | 21.4 | 33.9 | -12.5 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 10-27 | 27.0 | 33.9 | -6.9 | -10.4 | -28.1 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 9-19 | 32.1 | 36.2 | -4.1 | -2.68 | -9.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 9-17 | 34.6 | 35.1 | -0.5 | -0.68 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 3-12 | 20.0 | 36.0 | -16.0 | -7.58 | -50.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 8-15 | 34.8 | 45.1 | -10.3 | -8.76 | -38.1 |  |  | keep collecting (23/30) |
| money_level+money_moving | moneyline | 19-13 | 59.4 | 62.1 | -2.7 | -2.31 | -7.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 9-17 | 34.6 | 35.1 | -0.5 | -0.68 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-12 | 20.0 | 36.0 | -16.0 | -7.58 | -50.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-13 | 18.8 | 37.9 | -19.2 | -8.58 | -53.6 |  |  | keep collecting (16/30) |
| rlm_quiet+rlm_ratio | moneyline | 3-10 | 23.1 | 33.9 | -10.8 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | moneyline | 3-11 | 21.4 | 36.2 | -14.8 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| rlm_ratio+sharp_gap | moneyline | 3-12 | 20.0 | 36.0 | -16.0 | -7.58 | -50.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 8-19 | 29.6 | 33.9 | -4.3 | -4.44 | -16.4 |  |  | keep collecting (27/30) |
| follow_move+pin_move | moneyline | 19-21 | 47.5 | 48.4 | -0.9 | -2.89 | -7.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 11-9 | 55.0 | 58.1 | -3.1 | -1.02 | -5.1 |  |  | keep collecting (20/30) |
| money_moving+sharp_gap | moneyline | 11-25 | 30.6 | 47.3 | -16.8 | -13.11 | -36.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+rlm | moneyline | 8-15 | 34.8 | 36.7 | -1.9 | -0.44 | -1.9 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | moneyline | 8-13 | 38.1 | 35.4 | 2.7 | +1.56 | 7.4 |  |  | keep collecting (21/30) |
| consensus_gap+money_delta | moneyline | 5-9 | 35.7 | 33.9 | 1.8 | +0.31 | 2.2 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | moneyline | 6-18 | 25.0 | 33.9 | -8.9 | -4.89 | -20.4 |  |  | keep collecting (24/30) |
| consensus_gap+pin_rlm | moneyline | 3-13 | 18.8 | 33.9 | -15.1 | -8.58 | -53.6 |  |  | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 4-16 | 20.0 | 33.9 | -13.9 | -5.03 | -25.1 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 33.9 | -33.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 5-10 | 33.3 | 38.2 | -4.9 | -0.69 | -4.6 |  |  | keep collecting (15/30) |
| money_delta+pin_move | moneyline | 2-8 | 20.0 | 40.3 | -20.3 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+pin_rlm | moneyline | 2-8 | 20.0 | 37.1 | -17.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_delta+pin_value | moneyline | 0-4 | 0.0 | 33.9 | -33.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 5-11 | 31.2 | 37.9 | -6.7 | -1.69 | -10.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 7-15 | 31.8 | 48.5 | -16.7 | -10.06 | -45.7 |  |  | keep collecting (22/30) |
| money_moving+pin_rlm | moneyline | 2-9 | 18.2 | 36.8 | -18.6 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_moving+pin_value | moneyline | 1-9 | 10.0 | 33.9 | -23.9 | -5.2 | -52.0 |  |  | keep collecting (10/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-13 | 18.8 | 35.9 | -17.2 | -8.58 | -53.6 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 1-10 | 9.1 | 33.9 | -24.8 | -6.4 | -58.2 |  |  | keep collecting (11/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 6-16 | 27.3 | 42.7 | -15.4 | -10.63 | -48.3 |  |  | keep collecting (22/30) |
| pin_rlm+pin_value | moneyline | 0-7 | 0.0 | 33.9 | -33.9 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 33.9 | -33.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 3-14 | 17.6 | 35.8 | -18.1 | -9.58 | -56.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-12 | 0.0 | 33.9 | -33.9 | -12.0 | -100.0 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 33.9 | -33.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 18-8 | 69.2 | 63.6 | 5.6 | -1.58 | -6.1 |  |  | keep collecting (26/30) |
| follow_move+money_moving | moneyline | 10-16 | 38.5 | 52.5 | -14.0 | -9.66 | -37.1 |  |  | keep collecting (26/30) |
| money_level+pin_move | moneyline | 12-6 | 66.7 | 62.5 | 4.1 | -2.05 | -11.4 |  |  | keep collecting (18/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 33.9 | 37.5 | +5.02 | 71.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 33.9 | -21.4 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 33.9 | 16.1 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 33.9 | -19.6 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 33.9 | -19.6 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 3-10 | 23.1 | 36.4 | -13.3 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_move+rlm_ratio | moneyline | 3-10 | 23.1 | 36.4 | -13.3 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm | moneyline | 3-10 | 23.1 | 36.4 | -13.3 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | moneyline | 3-8 | 27.3 | 33.9 | -6.6 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 3-10 | 23.1 | 36.4 | -13.3 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| money_moving+rlm | moneyline | 2-10 | 16.7 | 39.3 | -22.6 | -6.9 | -57.5 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | moneyline | 2-8 | 20.0 | 37.1 | -17.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | moneyline | 2-8 | 20.0 | 37.1 | -17.1 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 33.9 | -33.9 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-7 | 22.2 | 41.1 | -18.8 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+rlm | moneyline | 2-7 | 22.2 | 41.1 | -18.8 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | moneyline | 2-6 | 25.0 | 37.9 | -12.9 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 33.9 | 32.8 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-5 | 28.6 | 38.5 | -9.9 | -1.9 | -27.1 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 33.9 | -33.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 8-10 | 44.4 | 51.3 | -6.9 | -2.73 | -15.2 |  |  | keep collecting (18/30) |
| follow_move+money_moving | spread | 10-18-1 | 35.7 | 49.8 | -14.0 | -8.66 | -29.9 |  |  | keep collecting (28/30) |
| money_level+money_moving | spread | 8-14 | 36.4 | 50.6 | -14.3 | -6.8 | -30.9 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 5-4 | 55.6 | 51.0 | 4.6 | +0.43 | 4.7 |  |  | keep collecting (9/30) |
| follow_move+pin_move | spread | 17-23 | 42.5 | 50.1 | -7.6 | -7.26 | -18.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| follow_move+rlm | spread | 9-15-1 | 37.5 | 49.1 | -11.6 | -6.33 | -25.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15-1 | 37.5 | 49.0 | -11.5 | -6.33 | -25.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-14 | 48.1 | 50.1 | -1.9 | -1.92 | -7.1 |  |  | keep collecting (27/30) |
| money_moving+pin_move | spread | 10-18 | 35.7 | 49.5 | -13.8 | -8.55 | -30.5 |  |  | keep collecting (28/30) |
| money_moving+pin_rlm | spread | 4-6 | 40.0 | 48.3 | -8.3 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-11-1 | 31.2 | 49.1 | -17.9 | -6.24 | -36.7 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | spread | 5-11-1 | 31.2 | 48.9 | -17.7 | -6.24 | -36.7 |  |  | keep collecting (16/30) |
| money_moving+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 16-19 | 45.7 | 49.8 | -4.0 | -4.27 | -12.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-6 | 40.0 | 48.3 | -8.3 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 7-14 | 33.3 | 49.3 | -15.9 | -7.37 | -35.1 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | spread | 7-14 | 33.3 | 49.1 | -15.8 | -7.37 | -35.1 |  |  | keep collecting (21/30) |
| pin_move+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 13-15 | 46.4 | 49.9 | -3.4 | -2.89 | -10.3 |  |  | keep collecting (28/30) |
| pin_rlm+rlm | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 4-6 | 40.0 | 48.3 | -8.3 | -2.19 | -21.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 9-14-1 | 39.1 | 49.0 | -9.9 | -5.33 | -22.2 |  |  | keep collecting (23/30) |
| rlm+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-8 | 42.9 | 49.3 | -6.4 | -2.28 | -16.3 |  |  | keep collecting (14/30) |
| rlm_quiet+rlm_ratio | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 6-7 | 46.2 | 49.1 | -2.9 | -1.28 | -9.9 |  |  | keep collecting (13/30) |
| rlm_ratio+sharp_gap | spread | 3-5 | 37.5 | 48.3 | -10.8 | -2.19 | -27.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 11-13-1 | 45.8 | 51.0 | -5.2 | -3.03 | -12.1 |  |  | keep collecting (24/30) |
| pin_move+pin_value | spread | 3-6 | 33.3 | 50.2 | -16.9 | -3.37 | -37.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 10-11 | 47.6 | 50.7 | -3.1 | -2.28 | -10.8 |  |  | keep collecting (21/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.4 | -25.4 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 7-9 | 43.8 | 51.1 | -7.3 | -2.62 | -16.4 |  |  | keep collecting (16/30) |
| consensus_gap+money_level | spread | 5-8-1 | 38.5 | 51.2 | -12.7 | -3.62 | -25.8 |  |  | keep collecting (13/30) |
| consensus_gap+money_moving | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-3 | 50.0 | 51.1 | -1.1 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.9 | -25.9 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 7-10 | 41.2 | 48.7 | -7.5 | -3.36 | -19.7 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | spread | 6-5 | 54.5 | 48.9 | 5.6 | +0.64 | 5.8 |  |  | keep collecting (11/30) |
| follow_move+money_delta | spread | 2-8 | 20.0 | 49.0 | -29.0 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_delta+pin_move | spread | 3-8 | 27.3 | 48.9 | -21.6 | -5.1 | -46.3 |  |  | keep collecting (11/30) |
| money_delta+rlm | spread | 2-7 | 22.2 | 49.0 | -26.8 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | spread | 2-7 | 22.2 | 48.7 | -26.4 | -5.1 | -56.6 |  |  | keep collecting (9/30) |
| money_delta+pin_rlm | spread | 3-3 | 50.0 | 48.3 | 1.7 | -0.1 | -1.6 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | spread | 2-3 | 40.0 | 48.3 | -8.3 | -1.1 | -21.9 |  |  | keep collecting (5/30) |
| follow_move+pin_value | spread | 3-2 | 60.0 | 51.7 | 8.3 | +0.64 | 12.7 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.6 | -17.2 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 18-4 | 81.8 | 49.3 | 32.5 | +12.2 | 55.5 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | total | 21-13 | 61.8 | 50.9 | 10.9 | +6.02 | 17.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 20-7 | 74.1 | 49.2 | 24.9 | +11.12 | 41.2 |  |  | keep collecting (27/30) |
| follow_move+money_level | total | 19-3 | 86.4 | 54.9 | 31.5 | +14.3 | 65.0 |  |  | keep collecting (22/30) |
| follow_move+pin_move | total | 31-9 | 77.5 | 49.2 | 28.3 | +19.26 | 48.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 20-7 | 74.1 | 48.6 | 25.5 | +11.16 | 41.3 |  |  | keep collecting (27/30) |
| money_level+pin_move | total | 19-3 | 86.4 | 54.9 | 31.5 | +14.26 | 64.8 |  |  | keep collecting (22/30) |
| money_level+sharp_gap | total | 20-11 | 64.5 | 55.7 | 8.9 | +7.26 | 23.4 |  |  | no edge shown yet |
| follow_move+money_delta | total | 7-2 | 77.8 | 42.4 | 35.4 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| follow_move+rlm | total | 15-9 | 62.5 | 43.0 | 19.5 | +4.65 | 19.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-8 | 61.9 | 43.1 | 18.8 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 8-2 | 80.0 | 42.4 | 37.6 | +5.18 | 51.8 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 7-2 | 77.8 | 42.4 | 35.4 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 8-8 | 50.0 | 43.3 | 6.7 | -0.68 | -4.3 |  |  | keep collecting (16/30) |
| money_level+money_moving | total | 18-10 | 64.3 | 56.5 | 7.7 | +6.27 | 22.4 |  |  | keep collecting (28/30) |
| pin_move+rlm | total | 14-6 | 70.0 | 43.1 | 26.9 | +6.74 | 33.7 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | total | 12-5 | 70.6 | 43.3 | 27.3 | +6.0 | 35.3 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | total | 13-8 | 61.9 | 43.1 | 18.8 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 9-5 | 64.3 | 42.4 | 21.9 | +3.13 | 22.4 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | total | 7-4 | 63.6 | 42.4 | 21.3 | +2.39 | 21.7 |  |  | keep collecting (11/30) |
| money_level+pin_value | total | 8-6 | 57.1 | 56.5 | 0.6 | +1.03 | 7.4 |  |  | keep collecting (14/30) |
| money_moving+pin_value | total | 7-7 | 50.0 | 52.2 | -2.2 | -0.8 | -5.7 |  |  | keep collecting (14/30) |
| pin_move+pin_value | total | 12-3 | 80.0 | 50.5 | 29.5 | +7.63 | 50.8 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.53 | -5.3 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 14-4 | 77.8 | 48.3 | 29.5 | +8.69 | 48.3 |  |  | keep collecting (18/30) |
| money_delta+money_moving | total | 9-10 | 47.4 | 44.0 | 3.4 | -1.82 | -9.6 |  |  | keep collecting (19/30) |
| money_moving+rlm | total | 8-2 | 80.0 | 42.4 | 37.6 | +5.19 | 51.9 |  |  | keep collecting (10/30) |
| money_moving+rlm_quiet | total | 6-1 | 85.7 | 42.4 | 43.3 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+pin_value | total | 8-3 | 72.7 | 50.7 | 22.0 | +4.11 | 37.4 |  |  | keep collecting (11/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 42.4 | 32.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 42.4 | 32.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 44.6 | -16.0 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 5-3 | 62.5 | 42.4 | 20.1 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 5-1 | 83.3 | 42.4 | 41.0 | +3.46 | 57.7 |  |  | keep collecting (6/30) |
| money_moving+rlm_ratio | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 42.4 | 32.6 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 5-2 | 71.4 | 42.4 | 29.1 | +2.46 | 35.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 5-3 | 62.5 | 42.4 | 20.1 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-2 | 60.0 | 42.4 | 17.6 | +0.72 | 14.4 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 5-3 | 62.5 | 42.4 | 20.1 | +1.46 | 18.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 4-0 | 100.0 | 42.4 | 57.6 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 42.4 | 37.6 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 42.4 | 57.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 44.1 | -44.1 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 55.9 | 44.1 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-13 | 40.9 | 46.0 | -5.1 | -4.85 | -22.0 | 0.2 | 36.4 | keep collecting (22/30) |
| pin_move | both | 50-42 | 54.3 | 53.4 | 1.0 | +3.55 | 3.9 | 0.51 | 46.7 | no edge shown yet |
| pin_rlm | both | 6-12 | 33.3 | 29.3 | 4.0 | -0.25 | -1.4 | 0.16 | 61.1 | keep collecting (18/30) |
| pre_move | both | 25-50 | 33.3 | 34.5 | -1.2 | -15.68 | -20.9 | -0.05 | 46.7 | DROP: below break-even |
| follow_move | both | 36-34-1 | 51.4 | 51.0 | 0.4 | -1.35 | -1.9 | -0.21 | 26.8 | no edge shown yet |
| rlm | both | 9-13 | 40.9 | 44.6 | -3.7 | -4.75 | -21.6 | 0.16 | 36.4 | keep collecting (22/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 176-102-1 | 63.3 | 59.1 | 4.2 | +23.27 | 8.3 | -0.24 | 34.4 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 142-120 | 54.2 | 48.5 | 5.7 | +11.46 | 4.4 | 0.12 | 42.0 | no edge shown yet |
| money_moving | both | 29-25 | 53.7 | 51.8 | 1.9 | -0.74 | -1.4 | -0.34 | 35.2 | no edge shown yet |
| pin_value | both | 75-77 | 49.3 | 47.9 | 1.4 | -4.19 | -2.8 | 0.34 | 39.5 | no edge shown yet |
| book_lag | both | 13-8 | 61.9 | 46.3 | 15.6 | +7.3 | 34.7 | -1.26 | 42.9 | keep collecting (21/30) |
| consensus_gap | both | 44-79-1 | 35.8 | 34.7 | 1.0 | -18.72 | -15.1 | 0.57 | 52.4 | DROP: below break-even |
| follow_move+rlm | both | 9-13 | 40.9 | 44.6 | -3.7 | -4.75 | -21.6 | 0.16 | 36.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-13 | 40.9 | 46.0 | -5.1 | -4.85 | -22.0 | 0.2 | 36.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 19-14 | 57.6 | 52.9 | 4.7 | +3.36 | 10.2 | -0.06 | 30.3 | no edge shown yet |
| rlm+rlm_quiet | both | 8-12 | 40.0 | 44.8 | -4.8 | -4.68 | -23.4 | 0.2 | 35.0 | keep collecting (20/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.3 | 3.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-2 | 50.0 | 46.3 | 3.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 22-14 | 61.1 | 54.7 | 6.5 | +5.34 | 14.8 | 0.06 | 33.3 | no edge shown yet |
| money_level+sharp_gap | both | 99-54 | 64.7 | 56.5 | 8.2 | +26.0 | 17.0 | -0.06 | 37.3 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 27-25 | 51.9 | 46.6 | 5.4 | +2.17 | 4.2 | 0.5 | 46.2 | no edge shown yet |
| consensus_gap+pin_value | both | 11-19 | 36.7 | 39.0 | -2.3 | -1.96 | -6.5 | 1.27 | 53.3 | DROP: below break-even |
| money_level+pre_move | both | 4-4 | 50.0 | 42.9 | 7.1 | -0.11 | -1.4 | -0.77 | 25.0 | keep collecting (8/30) |
| pre_move+sharp_gap | both | 25-50 | 33.3 | 34.5 | -1.2 | -15.68 | -20.9 | -0.05 | 46.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-3 | 72.7 | 54.7 | 18.0 | +3.96 | 36.0 | 0.36 | 36.4 | keep collecting (11/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 51.6 | -11.6 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 16-6-1 | 72.7 | 52.1 | 20.7 | +7.46 | 32.4 | 1.03 | 56.5 | keep collecting (22/30) |
| consensus_gap+sharp_gap | both | 30-45 | 40.0 | 34.6 | 5.4 | -6.35 | -8.5 | 0.67 | 57.3 | DROP: below break-even |
| follow_move+money_level | both | 22-16-1 | 57.9 | 55.0 | 2.9 | +4.03 | 10.3 | -0.36 | 25.6 | no edge shown yet |
| consensus_gap+pre_move | both | 13-34 | 27.7 | 28.4 | -0.8 | -10.86 | -23.1 | 0.02 | 51.1 | DROP: below break-even |
| follow_move+money_moving | both | 7-4 | 63.6 | 54.7 | 9.0 | +2.02 | 18.4 | -0.37 | 27.3 | keep collecting (11/30) |
| money_level+money_moving | both | 18-12 | 60.0 | 58.3 | 1.7 | +1.92 | 6.4 | -0.62 | 33.3 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.8 | 3.6 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 16-11 | 59.3 | 50.8 | 8.5 | +3.13 | 11.6 | -0.12 | 40.7 | keep collecting (27/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 11-9 | 55.0 | 50.0 | 5.0 | +5.64 | 28.2 | 1.08 | 60.0 | keep collecting (20/30) |
| consensus_gap+pin_move | both | 9-10 | 47.4 | 36.8 | 10.6 | +6.61 | 34.8 | 1.71 | 68.4 | keep collecting (19/30) |
| pin_move+sharp_gap | both | 27-16 | 62.8 | 52.5 | 10.3 | +12.3 | 28.6 | 0.29 | 53.5 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.0 | 28.6 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 34-19 | 64.2 | 62.0 | 2.2 | +3.56 | 6.7 | 0.34 | 45.3 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 4-4 | 50.0 | 57.2 | -7.2 | -1.19 | -14.9 | -0.82 | 25.0 | keep collecting (8/30) |
| consensus_gap+pin_rlm | both | 5-12 | 29.4 | 28.4 | 1.0 | -1.2 | -7.1 | 0.11 | 58.8 | keep collecting (17/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 6-12 | 33.3 | 29.3 | 4.0 | -0.25 | -1.4 | 0.16 | 61.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-12 | 33.3 | 29.3 | 4.0 | -0.25 | -1.4 | 0.16 | 61.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-3 | 70.0 | 57.4 | 12.6 | +2.97 | 29.7 | -0.19 | 40.0 | keep collecting (10/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.6 | 28.4 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-2 | 83.3 | 45.3 | 38.0 | +8.45 | 70.4 | -1.22 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.3 | 28.7 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 57.4 | 42.6 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 34.4 | -12.2 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 36.6 | 6.2 | -1.19 | -17.0 | 1.21 | 71.4 | keep collecting (7/30) |
| money_moving+pre_move | both | 3-4 | 42.9 | 37.4 | 5.5 | -1.1 | -15.7 | 1.19 | 71.4 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 28.4 | -8.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 28.4 | 71.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.3 | 66.7 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 28.4 | 71.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 10-11 | 47.6 | 54.6 | -7.0 | -1.81 | -8.6 | -0.38 | 19.0 | keep collecting (21/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 42.6 | 24.1 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 48.5 | 11.5 | +0.73 | 14.5 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 48.5 | 11.5 | +0.73 | 14.5 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_move+pin_rlm | both | 5-4 | 55.6 | 30.2 | 25.4 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 5-4 | 55.6 | 30.2 | 25.4 | +6.67 | 74.1 | 0.64 | 66.7 | keep collecting (9/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.5 | 45.5 | +4.19 | 83.7 | -0.38 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.6 | 48.4 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 42.6 | 57.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 42.6 | 57.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 42.6 | 57.4 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-12 | 42.9 | 46.8 | -4.0 | -3.85 | -18.3 | 0.19 | 33.3 | keep collecting (21/30) |
| pin_move | moneyline | 23-16 | 59.0 | 56.1 | 2.9 | +5.05 | 13.0 | 1.11 | 56.4 | no edge shown yet |
| pin_move | spread | 16-12 | 57.1 | 53.2 | 4.0 | +2.53 | 9.0 | -0.09 | 32.1 | keep collecting (28/30) |
| pin_move | total | 11-14 | 44.0 | 49.3 | -5.3 | -4.03 | -16.1 | 0.24 | 48.0 | keep collecting (25/30) |
| pin_rlm | moneyline | 5-12 | 29.4 | 28.4 | 1.0 | -1.2 | -7.1 | 0.11 | 58.8 | keep collecting (17/30) |
| pin_rlm | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 14-34 | 29.2 | 28.4 | 0.7 | -9.66 | -20.1 | -0.24 | 50.0 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 9-13 | 40.9 | 44.7 | -3.7 | -4.8 | -21.8 | 0.45 | 45.5 | keep collecting (22/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 35-32-1 | 52.2 | 51.0 | 1.2 | +0.09 | 0.1 | -0.13 | 26.5 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.9 | -55.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-12 | 42.9 | 45.4 | -2.5 | -3.75 | -17.9 | 0.14 | 33.3 | keep collecting (21/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 69-24 | 74.2 | 69.7 | 4.5 | +3.82 | 4.1 | -0.3 | 41.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 56-35-1 | 61.5 | 53.5 | 8.0 | +15.77 | 17.1 | -0.1 | 28.3 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 51-43 | 54.3 | 54.1 | 0.1 | +3.68 | 3.9 | -0.33 | 33.0 | no edge shown yet |
| sharp_gap | moneyline | 39-48 | 44.8 | 42.8 | 2.0 | -9.58 | -11.0 | 0.19 | 49.4 | no edge shown yet |
| sharp_gap | spread | 50-36 | 58.1 | 52.1 | 6.1 | +8.86 | 10.3 | -0.03 | 33.7 | no edge shown yet |
| sharp_gap | total | 53-36 | 59.6 | 50.6 | 9.0 | +12.19 | 13.7 | 0.2 | 42.7 | no edge shown yet |
| money_moving | moneyline | 6-6 | 50.0 | 53.6 | -3.6 | -2.78 | -23.2 | 0.02 | 50.0 | keep collecting (12/30) |
| money_moving | spread | 13-9 | 59.1 | 52.0 | 7.1 | +2.83 | 12.8 | -0.11 | 36.4 | keep collecting (22/30) |
| money_moving | total | 10-10 | 50.0 | 50.6 | -0.6 | -0.79 | -3.9 | -0.8 | 25.0 | keep collecting (20/30) |
| pin_value | moneyline | 3-15 | 16.7 | 28.4 | -11.8 | -4.7 | -26.1 | 1.86 | 61.1 | keep collecting (18/30) |
| pin_value | spread | 24-10 | 70.6 | 53.5 | 17.1 | +10.99 | 32.3 | 0.22 | 35.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 14-21 | 40.0 | 48.5 | -8.5 | -8.56 | -24.5 | 0.11 | 37.1 | no edge shown yet |
| pin_value | tt_away | 16-12 | 57.1 | 50.2 | 6.9 | +1.53 | 5.5 | 0.14 | 32.1 | keep collecting (28/30) |
| pin_value | tt_home | 18-19 | 48.6 | 50.1 | -1.4 | -3.44 | -9.3 | 0.08 | 40.5 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 39.2 | 19.1 | +5.05 | 42.0 | -2.21 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 6-3 | 66.7 | 55.8 | 10.9 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 28-66 | 29.8 | 29.8 | -0.0 | -19.33 | -20.6 | 0.67 | 54.3 | DROP: below break-even |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.8 | 4.4 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 24-9 | 72.7 | 66.3 | 6.4 | +3.0 | 9.1 | -0.09 | 45.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 13-34 | 27.7 | 28.4 | -0.8 | -10.86 | -23.1 | 0.02 | 51.1 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 19-40 | 32.2 | 29.9 | 2.3 | -10.68 | -18.1 | 0.65 | 54.2 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 14-34 | 29.2 | 28.4 | 0.7 | -9.66 | -20.1 | -0.24 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 31.3 | 15.4 | +6.88 | 45.9 | 1.83 | 60.0 | keep collecting (15/30) |
| money_level+money_moving | moneyline | 5-1 | 83.3 | 71.6 | 11.8 | +1.14 | 19.0 | -0.45 | 50.0 | keep collecting (6/30) |
| pin_move+sharp_gap | moneyline | 12-9 | 57.1 | 51.0 | 6.1 | +5.82 | 27.7 | 0.38 | 52.4 | keep collecting (21/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 71.6 | 28.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 71.6 | 28.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 46.9 | 24.5 | +2.1 | 30.0 | 2.66 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 3-14 | 17.6 | 28.4 | -10.8 | -3.7 | -21.8 | 1.85 | 58.8 | keep collecting (17/30) |
| consensus_gap+pin_rlm | moneyline | 5-12 | 29.4 | 28.4 | 1.0 | -1.2 | -7.1 | 0.11 | 58.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-1 | 50.0 | 28.4 | 21.6 | +0.24 | 12.0 | -3.6 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 5-12 | 29.4 | 28.4 | 1.0 | -1.2 | -7.1 | 0.11 | 58.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-12 | 29.4 | 28.4 | 1.0 | -1.2 | -7.1 | 0.11 | 58.8 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 39.2 | 10.8 | -0.53 | -13.2 | 1.42 | 75.0 | keep collecting (4/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 28.4 | -19.3 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-10 | 9.1 | 28.4 | -19.3 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| consensus_gap+money_moving | moneyline | 1-3 | 25.0 | 28.4 | -3.4 | -1.92 | -48.0 | 2.0 | 75.0 | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 28.4 | -28.4 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 28.4 | 4.9 | -0.92 | -30.7 | 3.1 | 100.0 | keep collecting (3/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 28.4 | -8.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 16-7 | 69.6 | 71.6 | -2.0 | -0.83 | -3.6 | 1.14 | 56.5 | keep collecting (23/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 28.4 | 34.1 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 28.4 | 71.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 28.4 | 71.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 28.4 | 71.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 28.4 | 71.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 28.4 | 71.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 28.4 | 21.6 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 28.4 | 21.6 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.2 | 9.5 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 28.4 | 71.6 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 28.4 | 38.2 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 71.6 | -21.6 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| follow_move+rlm | spread | 9-12 | 42.9 | 45.4 | -2.5 | -3.75 | -17.9 | 0.14 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-12 | 42.9 | 46.8 | -4.0 | -3.85 | -18.3 | 0.19 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-14 | 57.6 | 52.9 | 4.7 | +3.36 | 10.2 | -0.06 | 30.3 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-11 | 42.1 | 45.7 | -3.6 | -3.68 | -19.4 | 0.18 | 31.6 | keep collecting (19/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.3 | 3.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-2 | 50.0 | 46.3 | 3.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.0 | 5.0 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.9 | 8.7 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 40-23 | 63.5 | 53.9 | 9.6 | +13.12 | 20.8 | -0.04 | 31.7 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-3 | 72.7 | 54.7 | 18.0 | +3.96 | 36.0 | 0.36 | 36.4 | keep collecting (11/30) |
| pin_value+sharp_gap | spread | 16-5 | 76.2 | 53.9 | 22.3 | +9.04 | 43.0 | 0.21 | 38.1 | keep collecting (21/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 57.4 | -7.4 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 54.5 | 18.9 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.9 | 16.9 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 21-15-1 | 58.3 | 54.5 | 3.8 | +4.46 | 12.1 | -0.22 | 27.0 | no edge shown yet |
| money_level+pin_value | spread | 17-6 | 73.9 | 55.5 | 18.4 | +8.9 | 38.7 | 0.35 | 39.1 | keep collecting (23/30) |
| follow_move+money_moving | spread | 6-4 | 60.0 | 53.0 | 7.0 | +1.46 | 14.6 | -0.1 | 30.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 7-5 | 58.3 | 55.0 | 3.4 | +1.35 | 11.2 | -0.33 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.7 | 21.3 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 7-4 | 63.6 | 54.7 | 8.9 | +2.28 | 20.7 | -0.27 | 36.4 | keep collecting (11/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.5 | 14.2 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.5 | 19.1 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 11-9 | 55.0 | 55.2 | -0.2 | +1.02 | 5.1 | -0.28 | 30.0 | keep collecting (20/30) |
| money_moving+pin_move | spread | 3-1 | 75.0 | 53.7 | 21.3 | +1.68 | 42.1 | -0.5 | 25.0 | keep collecting (4/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 57.4 | 14.0 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 57.4 | 17.6 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 57.4 | 14.0 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.3 | 28.7 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.4 | 42.6 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 10-11 | 47.6 | 54.6 | -7.0 | -1.81 | -8.6 | -0.38 | 19.0 | keep collecting (21/30) |
| pin_move+pin_value | spread | 5-3 | 62.5 | 57.4 | 5.1 | +1.38 | 17.3 | 1.0 | 75.0 | keep collecting (8/30) |
| pin_move+sharp_gap | spread | 8-5 | 61.5 | 56.3 | 5.3 | +2.2 | 16.9 | -0.27 | 38.5 | keep collecting (13/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 42.6 | 24.1 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 48.5 | 11.5 | +0.73 | 14.5 | 0.0 | 20.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 48.5 | 11.5 | +0.73 | 14.5 | 0.0 | 20.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 57.4 | 42.6 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 57.4 | 42.6 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 57.4 | -7.4 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.5 | 19.1 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 42.6 | -42.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 57.4 | 42.6 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 42.6 | 57.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 42.6 | 57.4 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 42.6 | 57.4 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 5-8 | 38.5 | 53.2 | -14.7 | -3.55 | -27.3 | -0.46 | 23.1 | keep collecting (13/30) |
| money_level+sharp_gap | total | 35-22 | 61.4 | 53.8 | 7.6 | +9.88 | 17.3 | -0.07 | 38.6 | no edge shown yet |
| pin_value+sharp_gap | total | 10-10 | 50.0 | 48.8 | 1.2 | -1.16 | -5.8 | 0.2 | 45.0 | keep collecting (20/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.0 | -14.7 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 9-13 | 40.9 | 44.7 | -3.7 | -4.8 | -21.8 | 0.45 | 45.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.7 | -6.2 | -1.44 | -16.0 | 0.44 | 44.4 | keep collecting (9/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.9 | -55.9 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 6-6 | 50.0 | 54.9 | -4.9 | -0.56 | -4.7 | -1.0 | 25.0 | keep collecting (12/30) |
| money_moving+sharp_gap | total | 7-5 | 58.3 | 51.0 | 7.4 | +1.39 | 11.6 | -0.5 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.0 | -14.7 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 7-3 | 70.0 | 53.5 | 16.5 | +3.37 | 33.7 | -0.3 | 50.0 | keep collecting (10/30) |
| pin_move+sharp_gap | total | 7-2 | 77.8 | 50.7 | 27.1 | +4.27 | 47.5 | 0.89 | 77.8 | keep collecting (9/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.1 | 5.9 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.1 | 5.9 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-68-1 | 35.2 | 39.2 | -4.0 | -24.69 | -23.3 |  |  | DROP: below break-even |
| pin_move | both | 115-100 | 53.5 | 49.4 | 4.1 | +0.38 | 0.2 |  |  | no edge shown yet |
| money_delta | both | 35-63 | 35.7 | 41.3 | -5.6 | -24.2 | -24.7 |  |  | DROP: below break-even |
| pin_rlm | both | 17-32 | 34.7 | 36.6 | -1.9 | -14.38 | -29.3 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 39.2 | -12.5 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 182-170-1 | 51.7 | 49.9 | 1.8 | -11.03 | -3.1 |  |  | no edge shown yet |
| rlm | both | 42-75-1 | 35.9 | 39.5 | -3.6 | -26.14 | -22.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 17-34 | 33.3 | 37.4 | -4.1 | -15.48 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 188-113-1 | 62.5 | 58.6 | 3.9 | +23.59 | 7.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 135-149-1 | 47.5 | 48.4 | -0.8 | -25.54 | -9.0 |  |  | DROP: below break-even |
| money_moving | both | 113-148-1 | 43.3 | 48.9 | -5.6 | -47.93 | -18.3 |  |  | DROP: below break-even |
| pin_value | both | 128-127 | 50.2 | 48.5 | 1.7 | -9.04 | -3.5 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 59.7 | 23.7 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 44-80-1 | 35.5 | 34.1 | 1.4 | -17.53 | -14.0 |  |  | DROP: below break-even |
| follow_move+rlm | both | 42-75-1 | 35.9 | 39.5 | -3.6 | -26.14 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 37-68-1 | 35.2 | 39.2 | -4.0 | -24.69 | -23.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 17-34 | 33.3 | 37.4 | -4.1 | -15.48 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 66-65 | 50.4 | 48.2 | 2.2 | -6.87 | -5.2 |  |  | no edge shown yet |
| money_level+pin_value | both | 35-24 | 59.3 | 53.8 | 5.5 | +6.74 | 11.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 37-66-1 | 35.9 | 39.0 | -3.1 | -22.69 | -21.8 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 17-34 | 33.3 | 37.4 | -4.1 | -15.48 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 25-45 | 35.7 | 40.3 | -4.6 | -19.03 | -27.2 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 12-27 | 30.8 | 36.0 | -5.2 | -14.03 | -36.0 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 20-36 | 35.7 | 39.5 | -3.8 | -15.58 | -27.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 17-34 | 33.3 | 37.4 | -4.1 | -15.48 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 84-59-1 | 58.7 | 56.8 | 1.9 | +8.9 | 6.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+money_level | both | 17-11-1 | 60.7 | 48.0 | 12.7 | +6.26 | 21.6 |  |  | keep collecting (28/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 39.2 | -12.5 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 76-36 | 67.9 | 59.9 | 7.9 | +16.66 | 14.9 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 66.9 | -0.2 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 28.4 | -11.8 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 20-45-1 | 30.8 | 32.4 | -1.6 | -16.35 | -24.8 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 25-19 | 56.8 | 46.9 | 9.9 | +5.42 | 12.3 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-13 | 31.6 | 37.2 | -5.6 | -5.0 | -26.3 |  |  | keep collecting (19/30) |
| pin_value+rlm_quiet | both | 6-13 | 31.6 | 37.2 | -5.6 | -5.0 | -26.3 |  |  | keep collecting (19/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 33.7 | -0.3 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 27-33 | 45.0 | 45.4 | -0.4 | -9.75 | -16.2 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 17-33 | 34.0 | 31.6 | 2.4 | -7.59 | -15.2 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 13-32 | 28.9 | 29.1 | -0.2 | -9.88 | -22.0 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 11-30 | 26.8 | 29.1 | -2.3 | -10.78 | -26.3 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-26 | 27.8 | 33.6 | -5.9 | -9.86 | -27.4 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 42.6 | 57.4 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 13-37 | 26.0 | 31.3 | -5.3 | -15.62 | -31.2 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-32 | 39.6 | 45.4 | -5.8 | -11.05 | -20.8 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 1-5 | 16.7 | 38.1 | -21.5 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 75-96 | 43.9 | 47.7 | -3.8 | -25.93 | -15.2 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 51-67-1 | 43.2 | 48.8 | -5.6 | -23.59 | -19.8 |  |  | DROP: below break-even |
| money_moving+rlm | both | 21-45-1 | 31.8 | 40.2 | -8.4 | -23.12 | -34.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 16-37-1 | 30.2 | 39.5 | -9.3 | -20.67 | -38.3 |  |  | DROP: below break-even |
| money_level+money_moving | both | 71-52 | 57.7 | 58.2 | -0.5 | +2.41 | 2.0 |  |  | no edge shown yet |
| money_level+pin_move | both | 64-28 | 69.6 | 59.3 | 10.2 | +17.33 | 18.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 55-60 | 47.8 | 48.2 | -0.3 | -12.77 | -11.1 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-29 | 49.1 | 45.4 | 3.8 | -1.87 | -3.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 60-59 | 50.4 | 47.5 | 2.9 | -5.65 | -4.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 14-29 | 32.6 | 31.8 | 0.8 | -8.07 | -18.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 9-14 | 39.1 | 28.4 | 10.7 | +0.91 | 4.0 |  |  | keep collecting (23/30) |
| consensus_gap+pin_rlm | both | 5-19 | 20.8 | 28.4 | -7.6 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_ratio | both | 6-17 | 26.1 | 28.4 | -2.3 | -8.44 | -36.7 |  |  | keep collecting (23/30) |
| follow_move+money_delta | both | 17-30 | 36.2 | 40.7 | -4.5 | -11.72 | -24.9 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 16-27 | 37.2 | 37.1 | 0.1 | -10.38 | -24.1 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-6 | 53.8 | 39.4 | 14.4 | +2.74 | 21.1 |  |  | keep collecting (13/30) |
| money_delta+money_moving | both | 32-53 | 37.6 | 41.2 | -3.6 | -16.88 | -19.9 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 13-19 | 40.6 | 37.2 | 3.4 | -5.35 | -16.7 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-27 | 37.2 | 40.5 | -3.3 | -9.72 | -22.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 13-19 | 40.6 | 37.7 | 2.9 | -4.45 | -13.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 29-46 | 38.7 | 40.6 | -1.9 | -12.7 | -16.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.2 | -20.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.2 | -20.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.2 | -20.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 16-26 | 38.1 | 37.6 | 0.5 | -9.7 | -23.1 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 16-27 | 37.2 | 37.7 | -0.5 | -9.8 | -22.8 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 16-27 | 37.2 | 37.1 | 0.1 | -10.38 | -24.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 16-27 | 37.2 | 37.1 | 0.1 | -10.38 | -24.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 17-32 | 34.7 | 36.6 | -1.9 | -14.38 | -29.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 99-82 | 54.7 | 49.8 | 4.9 | +4.45 | 2.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 32-50 | 39.0 | 39.9 | -0.9 | -12.27 | -15.0 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 19-29 | 39.6 | 41.7 | -2.1 | -9.92 | -20.7 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-14 | 17.6 | 39.9 | -22.2 | -11.4 | -67.0 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | both | 11-20 | 35.5 | 39.4 | -3.9 | -8.27 | -26.7 |  |  | DROP: below break-even |
| pin_move+pin_rlm | both | 17-29 | 37.0 | 37.1 | -0.2 | -11.38 | -24.7 |  |  | DROP: below break-even |
| pin_move+rlm | both | 36-55 | 39.6 | 40.5 | -0.9 | -13.62 | -15.0 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 16-25 | 39.0 | 37.5 | 1.5 | -8.38 | -20.4 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-11 | 15.4 | 33.1 | -17.8 | -9.26 | -71.2 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | both | 12-21 | 36.4 | 35.2 | 1.2 | -8.03 | -24.3 |  |  | DROP: below break-even |
| pin_value+rlm_ratio | both | 2-7 | 22.2 | 33.7 | -11.4 | -5.26 | -58.4 |  |  | keep collecting (9/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 36.9 | -16.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 42.6 | 7.4 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 11-32 | 25.6 | 29.4 | -3.9 | -12.78 | -29.7 |  |  | DROP: below break-even |
| rlm_quiet | spread | 10-24-1 | 29.4 | 46.9 | -17.5 | -14.46 | -41.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 16-12 | 57.1 | 45.0 | 12.2 | +2.56 | 9.1 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 35-38 | 47.9 | 47.9 | 0.0 | -10.57 | -14.5 |  |  | no edge shown yet |
| pin_move | spread | 27-38 | 41.5 | 50.6 | -9.0 | -13.07 | -20.1 |  |  | DROP: below break-even |
| pin_move | total | 51-23 | 68.9 | 50.0 | 18.9 | +23.28 | 31.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 47.1 | 2.9 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 9-16 | 36.0 | 31.9 | 4.1 | -1.09 | -4.4 |  |  | keep collecting (25/30) |
| money_delta | spread | 12-25 | 32.4 | 43.8 | -11.3 | -13.88 | -37.5 |  |  | DROP: below break-even |
| money_delta | total | 14-22 | 38.9 | 45.4 | -6.5 | -9.23 | -25.6 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 5-21 | 19.2 | 30.1 | -10.9 | -14.34 | -55.2 |  |  | keep collecting (26/30) |
| pin_rlm | spread | 4-8 | 33.3 | 43.8 | -10.5 | -4.19 | -34.9 |  |  | keep collecting (12/30) |
| pin_rlm | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pre_move | moneyline | 1-6 | 14.3 | 34.6 | -20.3 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 42.6 | -2.6 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 44.1 | -10.8 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 44-47 | 48.4 | 49.3 | -0.9 | -13.38 | -14.7 |  |  | no edge shown yet |
| follow_move | spread | 39-49-1 | 44.3 | 51.4 | -7.0 | -12.92 | -14.5 |  |  | DROP: below break-even |
| follow_move | total | 43-21 | 67.2 | 49.4 | 17.7 | +18.23 | 28.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 28-22 | 56.0 | 49.3 | 6.7 | +3.0 | 6.0 |  |  | no edge shown yet |
| follow_move | tt_home | 28-31 | 47.5 | 49.5 | -2.0 | -5.96 | -10.1 |  |  | no edge shown yet |
| rlm | moneyline | 13-35 | 27.1 | 30.2 | -3.1 | -12.88 | -26.8 |  |  | DROP: below break-even |
| rlm | spread | 10-26-1 | 27.8 | 47.1 | -19.3 | -16.46 | -44.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 19-14 | 57.6 | 44.8 | 12.7 | +3.21 | 9.7 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 6-19 | 24.0 | 30.2 | -6.2 | -10.44 | -41.8 |  |  | keep collecting (25/30) |
| rlm_ratio | spread | 3-11 | 21.4 | 44.7 | -23.3 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| rlm_ratio | total | 8-4 | 66.7 | 44.1 | 22.5 | +3.15 | 26.3 |  |  | keep collecting (12/30) |
| money_level | moneyline | 77-24 | 76.2 | 67.3 | 8.9 | +11.96 | 11.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 53-46-1 | 53.5 | 53.7 | -0.1 | +1.66 | 1.7 |  |  | no edge shown yet |
| money_level | total | 58-43 | 57.4 | 54.7 | 2.7 | +9.97 | 9.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 39-55 | 41.5 | 45.4 | -3.9 | -19.09 | -20.3 |  |  | DROP: below break-even |
| sharp_gap | spread | 44-49-1 | 47.3 | 49.0 | -1.7 | -8.81 | -9.4 |  |  | no edge shown yet |
| sharp_gap | total | 52-45 | 53.6 | 50.7 | 2.9 | +2.37 | 2.4 |  |  | no edge shown yet |
| money_moving | moneyline | 37-51 | 42.0 | 48.5 | -6.5 | -20.16 | -22.9 |  |  | DROP: below break-even |
| money_moving | spread | 31-53-1 | 36.9 | 47.7 | -10.8 | -24.58 | -28.9 |  |  | DROP: below break-even |
| money_moving | total | 45-44 | 50.6 | 50.5 | 0.1 | -3.19 | -3.6 |  |  | no edge shown yet |
| pin_value | moneyline | 6-23 | 20.7 | 29.9 | -9.2 | -10.62 | -36.6 |  |  | keep collecting (29/30) |
| pin_value | spread | 28-17 | 62.2 | 52.5 | 9.7 | +7.53 | 16.7 |  |  | no edge shown yet |
| pin_value | total | 26-23 | 53.1 | 50.6 | 2.5 | -0.18 | -0.4 |  |  | no edge shown yet |
| pin_value | tt_away | 30-34 | 46.9 | 50.5 | -3.6 | -8.03 | -12.5 |  |  | no edge shown yet |
| pin_value | tt_home | 38-30 | 55.9 | 50.3 | 5.6 | +2.27 | 3.3 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 71.6 | -21.6 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 53.7 | 46.3 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 33-69 | 32.4 | 30.1 | 2.2 | -15.91 | -15.6 |  |  | DROP: below break-even |
| consensus_gap | spread | 11-11-1 | 50.0 | 52.7 | -2.7 | -1.63 | -7.1 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 11-3 | 78.6 | 40.8 | 37.8 | +9.04 | 64.6 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 34.6 | -20.3 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 71.6 | -21.6 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 28.4 | -11.8 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 18-41 | 30.5 | 30.6 | -0.1 | -14.08 | -23.9 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 28-13 | 68.3 | 64.2 | 4.1 | +4.15 | 10.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 15-32 | 31.9 | 30.3 | 1.6 | -8.34 | -17.8 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 13-31 | 29.5 | 28.4 | 1.1 | -8.88 | -20.2 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 11-29 | 27.5 | 28.4 | -0.9 | -9.78 | -24.4 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 13-35 | 27.1 | 30.2 | -3.1 | -12.88 | -26.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 11-32 | 25.6 | 29.4 | -3.9 | -12.78 | -29.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 11-32 | 25.6 | 29.4 | -3.9 | -12.78 | -29.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-23 | 17.9 | 28.4 | -10.6 | -11.07 | -39.5 |  |  | keep collecting (28/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-17 | 5.6 | 30.8 | -25.3 | -16.56 | -92.0 |  |  | keep collecting (18/30) |
| follow_move+money_level | moneyline | 31-10 | 75.6 | 68.4 | 7.2 | +1.5 | 3.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 17-23 | 42.5 | 44.6 | -2.1 | -9.65 | -24.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-28 | 39.1 | 48.1 | -9.0 | -14.99 | -32.6 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 5-21 | 19.2 | 31.7 | -12.5 | -13.76 | -52.9 |  |  | keep collecting (26/30) |
| money_moving+rlm_quiet | moneyline | 3-18 | 14.3 | 30.5 | -16.2 | -13.66 | -65.0 |  |  | keep collecting (21/30) |
| consensus_gap+money_moving | moneyline | 12-33 | 26.7 | 29.4 | -2.7 | -12.4 | -27.6 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 13-26 | 33.3 | 29.5 | 3.8 | -5.97 | -15.3 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 14-21 | 40.0 | 45.7 | -5.7 | -11.25 | -32.2 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-13 | 18.8 | 31.1 | -12.4 | -7.79 | -48.7 |  |  | keep collecting (16/30) |
| pin_move+pin_value | moneyline | 3-13 | 18.8 | 31.1 | -12.4 | -7.99 | -50.0 |  |  | keep collecting (16/30) |
| consensus_gap+money_delta | moneyline | 9-14 | 39.1 | 28.4 | 10.7 | +0.91 | 4.0 |  |  | keep collecting (23/30) |
| consensus_gap+pin_rlm | moneyline | 5-19 | 20.8 | 28.4 | -7.6 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_ratio | moneyline | 6-17 | 26.1 | 28.4 | -2.3 | -8.44 | -36.7 |  |  | keep collecting (23/30) |
| follow_move+money_delta | moneyline | 5-12 | 29.4 | 33.5 | -4.1 | -4.76 | -28.0 |  |  | keep collecting (17/30) |
| follow_move+pin_rlm | moneyline | 5-17 | 22.7 | 30.4 | -7.7 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| follow_move+rlm_ratio | moneyline | 6-19 | 24.0 | 30.2 | -6.2 | -10.44 | -41.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 28.4 | 31.6 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 9-15 | 37.5 | 32.0 | 5.5 | -0.09 | -0.4 |  |  | keep collecting (24/30) |
| money_delta+pin_rlm | moneyline | 4-13 | 23.5 | 31.0 | -7.4 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm | moneyline | 5-12 | 29.4 | 33.5 | -4.1 | -4.76 | -28.0 |  |  | keep collecting (17/30) |
| money_delta+rlm_ratio | moneyline | 5-11 | 31.2 | 31.1 | 0.1 | -3.76 | -23.5 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | moneyline | 9-16 | 36.0 | 31.9 | 4.1 | -1.09 | -4.4 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 29-15 | 65.9 | 65.7 | 0.2 | +1.38 | 3.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 4-16 | 20.0 | 30.6 | -10.6 | -10.66 | -53.3 |  |  | keep collecting (20/30) |
| money_moving+rlm_ratio | moneyline | 5-15 | 25.0 | 30.6 | -5.6 | -7.76 | -38.8 |  |  | keep collecting (20/30) |
| money_moving+sharp_gap | moneyline | 21-37 | 36.2 | 44.8 | -8.6 | -16.07 | -27.7 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 5-17 | 22.7 | 30.4 | -7.7 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| pin_rlm+rlm_ratio | moneyline | 5-17 | 22.7 | 30.4 | -7.7 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| pin_rlm+sharp_gap | moneyline | 5-21 | 19.2 | 30.1 | -10.9 | -14.34 | -55.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 6-19 | 24.0 | 30.2 | -6.2 | -10.44 | -41.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 6-20 | 23.1 | 31.7 | -8.7 | -11.44 | -44.0 |  |  | keep collecting (26/30) |
| rlm_ratio+sharp_gap | moneyline | 6-19 | 24.0 | 30.2 | -6.2 | -10.44 | -41.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 33-30 | 52.4 | 49.0 | 3.4 | -3.94 | -6.2 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 32.0 | -15.4 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-11 | 26.7 | 34.2 | -7.5 | -5.66 | -37.7 |  |  | keep collecting (15/30) |
| money_delta+pin_value | moneyline | 0-6 | 0.0 | 28.4 | -28.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 3-9 | 25.0 | 32.0 | -7.0 | -4.66 | -38.8 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | moneyline | 5-18 | 21.7 | 30.3 | -8.6 | -11.34 | -49.3 |  |  | keep collecting (23/30) |
| pin_move+rlm | moneyline | 11-23 | 32.4 | 31.0 | 1.4 | -4.54 | -13.4 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-21 | 32.3 | 29.8 | 2.4 | -3.54 | -11.4 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | moneyline | 5-15 | 25.0 | 30.6 | -5.6 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | moneyline | 12-21 | 36.4 | 41.5 | -5.1 | -11.44 | -34.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-9 | 0.0 | 28.4 | -28.4 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | moneyline | 4-14 | 22.2 | 28.4 | -6.2 | -8.34 | -46.3 |  |  | keep collecting (18/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 28.4 | -18.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 28.4 | -18.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 28.4 | -28.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-16 | 20.0 | 28.4 | -8.4 | -10.34 | -51.7 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | moneyline | 4-17 | 19.0 | 30.5 | -11.4 | -11.34 | -54.0 |  |  | keep collecting (21/30) |
| money_level+pin_move | moneyline | 23-7 | 76.7 | 68.7 | 8.0 | +1.01 | 3.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.8 | 23.9 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 28.4 | -28.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 10-26-1 | 27.8 | 47.1 | -19.3 | -16.46 | -44.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-24-1 | 29.4 | 46.9 | -17.5 | -14.46 | -41.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-11 | 21.4 | 44.7 | -23.3 | -8.19 | -58.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 22-28 | 44.0 | 50.3 | -6.3 | -7.75 | -15.5 |  |  | no edge shown yet |
| money_level+pin_value | spread | 19-13 | 59.4 | 53.7 | 5.7 | +3.82 | 11.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 10-22-1 | 31.2 | 46.8 | -15.5 | -12.46 | -37.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm+rlm_ratio | spread | 3-11 | 21.4 | 44.7 | -23.3 | -8.19 | -58.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-17 | 26.1 | 46.4 | -20.4 | -11.28 | -49.1 |  |  | keep collecting (23/30) |
| rlm_quiet+rlm_ratio | spread | 3-8 | 27.3 | 43.9 | -16.7 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | spread | 6-13 | 31.6 | 45.7 | -14.1 | -7.28 | -38.3 |  |  | keep collecting (19/30) |
| rlm_ratio+sharp_gap | spread | 3-11 | 21.4 | 44.7 | -23.3 | -8.19 | -58.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 20-20 | 50.0 | 55.6 | -5.6 | -1.73 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-3 | 76.9 | 56.3 | 20.6 | +5.83 | 44.8 |  |  | keep collecting (13/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 57.4 | 42.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.4 | 42.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 22-23-1 | 48.9 | 52.8 | -3.9 | -3.26 | -7.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 13-5 | 72.2 | 52.5 | 19.7 | +6.34 | 35.2 |  |  | keep collecting (18/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 42.6 | 57.4 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-4 | 20.0 | 48.5 | -28.5 | -3.22 | -64.4 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 51.9 | 10.6 | +1.21 | 15.1 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.7 | 2.1 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 23-33 | 41.1 | 51.1 | -10.0 | -11.75 | -21.0 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-20 | 42.9 | 52.3 | -9.5 | -6.5 | -18.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 23-34 | 40.4 | 47.8 | -7.4 | -12.91 | -22.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 7-20 | 25.9 | 47.0 | -21.0 | -13.37 | -49.5 |  |  | keep collecting (27/30) |
| money_delta+money_moving | spread | 10-22 | 31.2 | 44.0 | -12.7 | -12.65 | -39.5 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 9-17 | 34.6 | 44.3 | -9.7 | -8.65 | -33.3 |  |  | keep collecting (26/30) |
| money_delta+money_level | spread | 2-4 | 33.3 | 45.0 | -11.7 | -2.26 | -37.7 |  |  | keep collecting (6/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 42.6 | -9.2 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 42.6 | 7.4 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 42.6 | -9.2 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 42.6 | -2.6 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-28-1 | 31.7 | 49.5 | -17.7 | -15.84 | -37.7 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 13-25 | 34.2 | 48.4 | -14.2 | -12.81 | -33.7 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-18-1 | 21.7 | 46.4 | -24.7 | -13.23 | -55.1 |  |  | keep collecting (23/30) |
| money_moving+rlm_quiet | spread | 5-15-1 | 25.0 | 45.5 | -20.5 | -10.23 | -48.7 |  |  | keep collecting (20/30) |
| pin_move+rlm | spread | 7-21 | 25.0 | 47.3 | -22.3 | -14.37 | -51.3 |  |  | keep collecting (28/30) |
| pin_move+sharp_gap | spread | 18-22 | 45.0 | 49.6 | -4.6 | -5.37 | -13.4 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-13 | 18.8 | 45.4 | -26.6 | -10.1 | -63.1 |  |  | keep collecting (16/30) |
| follow_move+pin_rlm | spread | 3-7 | 30.0 | 44.1 | -14.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| money_delta+pin_move | spread | 5-11 | 31.2 | 45.4 | -14.1 | -6.26 | -39.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | spread | 3-5 | 37.5 | 44.4 | -6.9 | -2.1 | -26.2 |  |  | keep collecting (8/30) |
| money_delta+rlm | spread | 2-11 | 15.4 | 46.0 | -30.6 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | spread | 2-6 | 25.0 | 44.4 | -19.4 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 13-13 | 50.0 | 55.1 | -5.1 | -1.21 | -4.6 |  |  | keep collecting (26/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-8 | 33.3 | 43.8 | -10.5 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-9 | 25.0 | 43.8 | -18.8 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | spread | 4-8 | 33.3 | 43.8 | -10.5 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-7 | 30.0 | 44.1 | -14.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm | spread | 3-7 | 30.0 | 44.1 | -14.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_ratio | spread | 3-7 | 30.0 | 44.1 | -14.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | spread | 4-8 | 33.3 | 43.8 | -10.5 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-8 | 20.0 | 44.1 | -24.1 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.5 | 14.2 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.7 | -28.7 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 57.4 | -57.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 57.4 | -57.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 42.6 | 57.4 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 7-6 | 53.8 | 51.7 | 2.1 | +0.16 | 1.2 |  |  | keep collecting (13/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 57.4 | 42.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 6-8-1 | 42.9 | 55.3 | -12.4 | -2.79 | -18.6 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_quiet | spread | 3-5 | 37.5 | 42.6 | -5.1 | -2.19 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 42.6 | -42.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 34-23 | 59.6 | 54.6 | 5.0 | +8.01 | 14.1 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-11 | 54.2 | 51.0 | 3.2 | +0.47 | 2.0 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 44.1 | -10.8 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 14-10 | 58.3 | 55.4 | 2.9 | +2.36 | 9.8 |  |  | keep collecting (24/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 44.1 | -44.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 31-25 | 55.4 | 50.6 | 4.7 | +3.06 | 5.5 |  |  | no edge shown yet |
| money_level+money_moving | total | 27-17 | 61.4 | 55.3 | 6.0 | +7.53 | 17.1 |  |  | no edge shown yet |
| money_level+pin_move | total | 28-8 | 77.8 | 54.6 | 23.2 | +17.53 | 48.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 28-14 | 66.7 | 50.0 | 16.7 | +11.29 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 11-13 | 45.8 | 51.5 | -5.6 | -3.3 | -13.7 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 17-10 | 63.0 | 50.7 | 12.3 | +5.08 | 18.8 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | total | 30-16 | 65.2 | 50.0 | 15.2 | +11.16 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 13-16 | 44.8 | 45.7 | -0.9 | -4.14 | -14.3 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | total | 11-13 | 45.8 | 45.6 | 0.2 | -2.95 | -12.3 |  |  | keep collecting (24/30) |
| follow_move+money_delta | total | 9-5 | 64.3 | 44.1 | 20.2 | +3.14 | 22.4 |  |  | keep collecting (14/30) |
| follow_move+money_moving | total | 20-11 | 64.5 | 49.1 | 15.5 | +7.24 | 23.4 |  |  | no edge shown yet |
| follow_move+pin_move | total | 41-18 | 69.5 | 49.7 | 19.8 | +19.41 | 32.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 10-6 | 62.5 | 50.0 | 12.5 | +2.94 | 18.4 |  |  | keep collecting (16/30) |
| follow_move+rlm | total | 19-14 | 57.6 | 44.8 | 12.7 | +3.21 | 9.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 16-12 | 57.1 | 45.0 | 12.2 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-4 | 66.7 | 44.1 | 22.5 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 27-14 | 65.9 | 49.0 | 16.9 | +10.53 | 25.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_move | total | 10-7 | 58.8 | 44.8 | 14.0 | +2.0 | 11.8 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | total | 6-1 | 85.7 | 44.1 | 41.6 | +4.41 | 63.0 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 46.5 | -26.5 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 9-4 | 69.2 | 44.1 | 25.1 | +4.14 | 31.8 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 44.1 | 22.5 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 6-2 | 75.0 | 44.1 | 30.9 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | total | 8-2 | 80.0 | 44.1 | 35.9 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| money_moving+rlm | total | 11-6 | 64.7 | 44.8 | 19.9 | +3.88 | 22.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | total | 8-4 | 66.7 | 45.1 | 21.6 | +3.23 | 26.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 18-11 | 62.1 | 44.9 | 17.1 | +5.3 | 18.3 |  |  | keep collecting (29/30) |
| pin_move+rlm_quiet | total | 15-9 | 62.5 | 45.1 | 17.4 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 44.1 | 22.5 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 44.1 | 27.3 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 8-3 | 72.7 | 44.1 | 28.6 | +4.15 | 37.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 45.6 | 4.4 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 45.6 | 4.4 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 44.1 | 22.5 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 16-12 | 57.1 | 45.0 | 12.2 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 8-4 | 66.7 | 44.1 | 22.5 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 13-8 | 61.9 | 44.1 | 17.8 | +3.69 | 17.6 |  |  | keep collecting (21/30) |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 44.1 | 18.4 | +1.5 | 18.8 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 10-6 | 62.5 | 44.1 | 18.4 | +3.04 | 19.0 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | total | 8-4 | 66.7 | 44.1 | 22.5 | +3.15 | 26.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 25-6 | 80.6 | 54.4 | 26.3 | +16.89 | 54.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.1 | 55.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 47.1 | 52.9 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 47.1 | 2.9 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.0 | 51.0 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 47.1 | 52.9 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 37-68-1 | 35.2 | -4.0 | -23.3 |  |
| rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 3.6 | -11.5 |  |
| rlm_quiet | close | pin $50k+ | 24-53-1 | 31.2 | -6.8 | -27.5 |  |
| pin_move | close | 40k+ bets | 115-100 | 53.5 | 4.1 | 0.2 |  |
| pin_move | close | pin $10-50k | 45-23 | 66.2 | 15.7 | 23.6 |  |
| pin_move | close | pin $50k+ | 68-76 | 47.2 | -1.8 | -11.4 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 19.6 | 24.4 |  |
| money_delta | close | 40k+ bets | 35-63 | 35.7 | -5.6 | -24.7 |  |
| money_delta | close | pin $10-50k | 11-21 | 34.4 | -10.7 | -34.4 |  |
| money_delta | close | pin $50k+ | 24-42 | 36.4 | -3.2 | -20.0 |  |
| pin_rlm | close | 40k+ bets | 17-32 | 34.7 | -1.9 | -29.3 |  |
| pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_rlm | close | pin $50k+ | 10-28 | 26.3 | -8.5 | -43.7 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -12.5 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -15.2 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -11.5 | -29.7 |  |
| follow_move | close | 40k+ bets | 182-170-1 | 51.7 | 1.8 | -3.1 |  |
| follow_move | close | pin $10-50k | 40-23 | 63.5 | 13.9 | 17.3 |  |
| follow_move | close | pin $50k+ | 86-94-1 | 47.8 | -2.5 | -10.5 |  |
| follow_move | close | pin limit <$10k | 56-53 | 51.4 | 2.0 | -2.7 |  |
| rlm | close | 40k+ bets | 42-75-1 | 35.9 | -3.6 | -22.2 |  |
| rlm | close | pin $10-50k | 16-17 | 48.5 | 5.4 | -7.8 |  |
| rlm | close | pin $50k+ | 26-58-1 | 31.0 | -7.2 | -27.7 |  |
| rlm_ratio | close | 40k+ bets | 17-34 | 33.3 | -4.1 | -30.3 |  |
| rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 15.5 | 10.3 |  |
| rlm_ratio | close | pin $50k+ | 10-29 | 25.6 | -10.1 | -42.9 |  |
| money_level | close | 40k+ bets | 188-113-1 | 62.5 | 3.9 | 7.8 |  |
| money_level | close | pin $10-50k | 60-38 | 61.2 | 5.0 | 11.6 |  |
| money_level | close | pin $50k+ | 128-75-1 | 63.1 | 3.3 | 6.0 |  |
| sharp_gap | close | 40k+ bets | 135-149-1 | 47.5 | -0.8 | -9.0 |  |
| sharp_gap | close | pin $10-50k | 48-45 | 51.6 | 0.8 | -3.4 |  |
| sharp_gap | close | pin $50k+ | 87-104-1 | 45.5 | -1.6 | -11.7 |  |
| money_moving | close | 40k+ bets | 113-148-1 | 43.3 | -5.6 | -18.3 |  |
| money_moving | close | pin $10-50k | 40-46 | 46.5 | -3.7 | -13.4 |  |
| money_moving | close | pin $50k+ | 73-102-1 | 41.7 | -6.6 | -20.7 |  |
| pin_value | close | 40k+ bets | 128-127 | 50.2 | 1.7 | -3.5 |  |
| pin_value | close | pin $10-50k | 25-24 | 51.0 | 1.9 | -4.2 |  |
| pin_value | close | pin $50k+ | 35-39 | 47.3 | 2.7 | -1.7 |  |
| pin_value | close | pin limit <$10k | 68-64 | 51.5 | 1.2 | -4.4 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 23.7 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 23.7 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 44-80-1 | 35.5 | 1.4 | -14.0 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.3 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 43-73-1 | 37.1 | 2.9 | -9.2 |  |
| follow_move+rlm | close | 40k+ bets | 42-75-1 | 35.9 | -3.6 | -22.2 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 37-68-1 | 35.2 | -4.0 | -23.3 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 17-34 | 33.3 | -4.1 | -30.3 |  |
| follow_move+sharp_gap | close | 40k+ bets | 66-65 | 50.4 | 2.2 | -5.2 |  |
| money_level+pin_value | close | 40k+ bets | 35-24 | 59.3 | 5.5 | 11.4 |  |
| rlm+rlm_quiet | close | 40k+ bets | 37-66-1 | 35.9 | -3.1 | -21.8 |  |
| rlm+rlm_ratio | close | 40k+ bets | 17-34 | 33.3 | -4.1 | -30.3 |  |
| rlm+sharp_gap | close | 40k+ bets | 25-45 | 35.7 | -4.6 | -27.2 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 12-27 | 30.8 | -5.2 | -36.0 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 20-36 | 35.7 | -3.8 | -27.8 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 17-34 | 33.3 | -4.1 | -30.3 |  |
| money_level+sharp_gap | close | 40k+ bets | 84-59-1 | 58.7 | 1.9 | 6.2 |  |
| consensus_gap+money_level | close | 40k+ bets | 17-11-1 | 60.7 | 12.7 | 21.6 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -12.5 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 76-36 | 67.9 | 7.9 | 14.9 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -0.2 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -11.8 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 20-45-1 | 30.8 | -1.6 | -24.8 |  |
| follow_move+pin_value | close | 40k+ bets | 25-19 | 56.8 | 9.9 | 12.3 |  |
| pin_value+rlm | close | 40k+ bets | 6-13 | 31.6 | -5.6 | -26.3 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-13 | 31.6 | -5.6 | -26.3 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -0.3 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 27-33 | 45.0 | -0.4 | -16.2 |  |
| consensus_gap+follow_move | close | 40k+ bets | 17-33 | 34.0 | 2.4 | -15.2 |  |
| consensus_gap+rlm | close | 40k+ bets | 13-32 | 28.9 | -0.2 | -22.0 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 11-30 | 26.8 | -2.3 | -26.3 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-26 | 27.8 | -5.9 | -27.4 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 57.4 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 13-37 | 26.0 | -5.3 | -31.2 |  |
| money_moving+pin_value | close | 40k+ bets | 21-32 | 39.6 | -5.8 | -20.8 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -21.5 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 75-96 | 43.9 | -3.8 | -15.2 |  |
| follow_move+money_moving | close | 40k+ bets | 51-67-1 | 43.2 | -5.6 | -19.8 |  |
| money_moving+rlm | close | 40k+ bets | 21-45-1 | 31.8 | -8.4 | -34.5 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 16-37-1 | 30.2 | -9.3 | -38.3 |  |
| money_level+money_moving | close | 40k+ bets | 71-52 | 57.7 | -0.5 | 2.0 |  |
| money_level+pin_move | close | 40k+ bets | 64-28 | 69.6 | 10.2 | 18.8 |  |
| money_moving+pin_move | close | 40k+ bets | 55-60 | 47.8 | -0.3 | -11.1 |  |
| pin_move+pin_value | close | 40k+ bets | 28-29 | 49.1 | 3.8 | -3.3 |  |
| pin_move+sharp_gap | close | 40k+ bets | 60-59 | 50.4 | 2.9 | -4.7 |  |
| consensus_gap+pin_move | close | 40k+ bets | 14-29 | 32.6 | 0.8 | -18.8 |  |
| consensus_gap+money_delta | close | 40k+ bets | 9-14 | 39.1 | 10.7 | 4.0 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 5-19 | 20.8 | -7.6 | -51.4 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 6-17 | 26.1 | -2.3 | -36.7 |  |
| follow_move+money_delta | close | 40k+ bets | 17-30 | 36.2 | -4.5 | -24.9 |  |
| follow_move+pin_rlm | close | 40k+ bets | 16-27 | 37.2 | 0.1 | -24.1 |  |
| money_delta+money_level | close | 40k+ bets | 7-6 | 53.8 | 14.4 | 21.1 |  |
| money_delta+money_moving | close | 40k+ bets | 32-53 | 37.6 | -3.6 | -19.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 13-19 | 40.6 | 3.4 | -16.7 |  |
| money_delta+rlm | close | 40k+ bets | 16-27 | 37.2 | -3.3 | -22.6 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 13-19 | 40.6 | 2.9 | -13.9 |  |
| money_delta+sharp_gap | close | 40k+ bets | 29-46 | 38.7 | -1.9 | -16.9 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.2 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.2 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.2 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 16-26 | 38.1 | 0.5 | -23.1 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 16-27 | 37.2 | -0.5 | -22.8 |  |
| pin_rlm+rlm | close | 40k+ bets | 16-27 | 37.2 | 0.1 | -24.1 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 16-27 | 37.2 | 0.1 | -24.1 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 17-32 | 34.7 | -1.9 | -29.3 |  |
| follow_move+pin_move | close | 40k+ bets | 99-82 | 54.7 | 4.9 | 2.5 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 32-50 | 39.0 | -0.9 | -15.0 |  |
| money_delta+pin_move | close | 40k+ bets | 19-29 | 39.6 | -2.1 | -20.7 |  |
| money_delta+pin_value | close | 40k+ bets | 3-14 | 17.6 | -22.2 | -67.0 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-20 | 35.5 | -3.9 | -26.7 |  |
| pin_move+pin_rlm | close | 40k+ bets | 17-29 | 37.0 | -0.2 | -24.7 |  |
| pin_move+rlm | close | 40k+ bets | 36-55 | 39.6 | -0.9 | -15.0 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 16-25 | 39.0 | 1.5 | -20.4 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-11 | 15.4 | -17.8 | -71.2 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 12-21 | 36.4 | 1.2 | -24.3 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-7 | 22.2 | -11.4 | -58.4 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -16.9 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 7.4 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -28.4 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -28.4 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 33-21 | 61.1 | 5.2 | 13.6 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.9 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-13 | 50.0 | 0.8 | -5.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -15.2 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 14-8 | 63.6 | 8.3 | 19.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -28.4 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-5 | 83.3 | 26.5 | 51.1 |  |
| follow_move+sharp_gap | close | pin $10-50k | 24-15 | 61.5 | 11.9 | 14.5 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -36.3 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 26-27 | 49.1 | -1.2 | -7.3 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 28.4 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.2 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 18-13 | 58.1 | 9.0 | 7.5 |  |
| follow_move+rlm | close | pin $10-50k | 16-17 | 48.5 | 5.4 | -7.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 3.6 | -11.5 |  |
| money_moving+rlm | close | pin $10-50k | 10-8 | 55.6 | 12.5 | 5.4 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-6 | 53.8 | 11.2 | 2.5 |  |
| rlm+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 3.6 | -11.5 |  |
| money_level+money_moving | close | pin $10-50k | 25-16 | 61.0 | 4.2 | 12.0 |  |
| money_level+pin_move | close | pin $10-50k | 26-7 | 78.8 | 22.5 | 45.3 |  |
| money_moving+pin_move | close | pin $10-50k | 24-15 | 61.5 | 11.0 | 14.4 |  |
| money_moving+pin_value | close | pin $10-50k | 10-13 | 43.5 | -7.1 | -18.1 |  |
| pin_move+pin_value | close | pin $10-50k | 16-10 | 61.5 | 11.7 | 16.2 |  |
| pin_move+sharp_gap | close | pin $10-50k | 25-17 | 59.5 | 9.5 | 12.6 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 10-17 | 37.0 | -8.2 | -29.3 |  |
| money_delta+sharp_gap | close | pin $10-50k | 9-13 | 40.9 | -4.1 | -22.1 |  |
| follow_move+money_delta | close | pin $10-50k | 8-6 | 57.1 | 14.1 | 8.8 |  |
| follow_move+pin_move | close | pin $10-50k | 37-18 | 67.3 | 17.0 | 25.4 |  |
| follow_move+pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| follow_move+pin_value | close | pin $10-50k | 10-6 | 62.5 | 14.2 | 18.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 15.5 | 10.3 |  |
| money_delta+pin_move | close | pin $10-50k | 8-8 | 50.0 | 6.1 | -4.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 5-2 | 71.4 | 29.6 | 35.7 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -34.9 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 8-5 | 61.5 | 18.6 | 17.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 13.2 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 5-3 | 62.5 | 20.3 | 18.8 |  |
| money_moving+pin_rlm | close | pin $10-50k | 7-3 | 70.0 | 27.5 | 32.4 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_move+pin_rlm | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_move+rlm | close | pin $10-50k | 15-12 | 55.6 | 11.6 | 5.6 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 10.6 | 4.0 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 9.8 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 15.3 | 8.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 7-4 | 63.6 | 20.9 | 20.4 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.8 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.8 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.8 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 15.5 | 10.3 |  |
| rlm+sharp_gap | close | pin $10-50k | 11-9 | 55.0 | 11.7 | 4.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-4 | 50.0 | 7.8 | -5.1 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 8-7 | 53.3 | 10.3 | 1.3 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 7-5 | 58.3 | 15.5 | 10.3 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.9 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.9 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.9 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 26-58-1 | 31.0 | -7.2 | -27.7 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 24-53-1 | 31.2 | -6.8 | -27.5 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 10-29 | 25.6 | -10.1 | -42.9 |  |
| follow_move+sharp_gap | close | pin $50k+ | 42-50 | 45.7 | -1.9 | -13.6 |  |
| money_level+pin_value | close | pin $50k+ | 21-16 | 56.8 | 3.8 | 6.4 |  |
| rlm+rlm_quiet | close | pin $50k+ | 24-51-1 | 32.0 | -5.6 | -25.6 |  |
| rlm+rlm_ratio | close | pin $50k+ | 10-29 | 25.6 | -10.1 | -42.9 |  |
| rlm+sharp_gap | close | pin $50k+ | 14-36 | 28.0 | -11.1 | -39.7 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 8-23 | 25.8 | -8.6 | -43.9 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 12-29 | 29.3 | -9.0 | -38.5 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 10-29 | 25.6 | -10.1 | -42.9 |  |
| consensus_gap+money_level | close | pin $50k+ | 16-11-1 | 59.3 | 12.1 | 21.3 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -11.5 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 51-31 | 62.2 | 1.1 | 1.6 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -0.2 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -8.4 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 19-42-1 | 31.1 | -0.8 | -22.0 |  |
| follow_move+pin_value | close | pin $50k+ | 12-13 | 48.0 | 2.3 | -0.5 |  |
| pin_value+rlm | close | pin $50k+ | 2-8 | 20.0 | -11.3 | -35.3 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-8 | 20.0 | -11.3 | -35.3 |  |
| money_level+sharp_gap | close | pin $50k+ | 51-38-1 | 57.3 | -0.1 | 1.7 |  |
| consensus_gap+follow_move | close | pin $50k+ | 17-31 | 35.4 | 3.7 | -11.6 |  |
| consensus_gap+rlm | close | pin $50k+ | 13-30 | 30.2 | 1.1 | -18.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 11-28 | 28.2 | -1.0 | -22.5 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-23 | 30.3 | -3.8 | -20.8 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.4 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 14-20 | 41.2 | -1.3 | -24.2 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 57.4 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 13-34 | 27.7 | -3.8 | -26.9 |  |
| money_moving+pin_value | close | pin $50k+ | 11-19 | 36.7 | -4.7 | -23.0 |  |
| consensus_gap+pin_move | close | pin $50k+ | 14-28 | 33.3 | 1.5 | -16.8 |  |
| money_moving+pin_move | close | pin $50k+ | 31-45 | 40.8 | -6.2 | -24.2 |  |
| pin_move+pin_value | close | pin $50k+ | 11-19 | 36.7 | -4.7 | -23.3 |  |
| consensus_gap+money_delta | close | pin $50k+ | 9-13 | 40.9 | 12.5 | 8.7 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 5-18 | 21.7 | -6.7 | -49.3 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 6-16 | 27.3 | -1.2 | -33.8 |  |
| follow_move+money_delta | close | pin $50k+ | 9-24 | 27.3 | -12.5 | -39.2 |  |
| follow_move+money_moving | close | pin $50k+ | 33-54-1 | 37.9 | -10.8 | -29.4 |  |
| follow_move+pin_rlm | close | pin $50k+ | 9-23 | 28.1 | -7.0 | -39.4 |  |
| money_delta+money_level | close | pin $50k+ | 5-6 | 45.5 | 8.0 | 8.7 |  |
| money_delta+money_moving | close | pin $50k+ | 22-36 | 37.9 | -1.4 | -15.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 8-17 | 32.0 | -3.9 | -31.4 |  |
| money_delta+rlm | close | pin $50k+ | 8-22 | 26.7 | -12.8 | -39.8 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-16 | 33.3 | -2.9 | -24.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 20-33 | 37.7 | -1.0 | -14.8 |  |
| money_level+money_moving | close | pin $50k+ | 46-36 | 56.1 | -2.8 | -3.1 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.2 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.2 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.2 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 9-23 | 28.1 | -7.9 | -40.4 |  |
| money_moving+rlm | close | pin $50k+ | 11-37-1 | 22.9 | -16.3 | -49.2 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 9-23 | 28.1 | -7.9 | -37.6 |  |
| money_moving+sharp_gap | close | pin $50k+ | 49-69 | 41.5 | -5.0 | -18.7 |  |
| pin_rlm+rlm | close | pin $50k+ | 9-23 | 28.1 | -7.0 | -39.4 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 9-23 | 28.1 | -7.0 | -39.4 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 10-28 | 26.3 | -8.5 | -43.7 |  |
| follow_move+pin_move | close | pin $50k+ | 60-63 | 48.8 | -0.9 | -8.3 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 20-40 | 33.3 | -5.1 | -21.9 |  |
| money_delta+pin_move | close | pin $50k+ | 11-21 | 34.4 | -6.2 | -28.6 |  |
| money_delta+pin_value | close | pin $50k+ | 2-5 | 28.6 | -4.1 | -47.2 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-16 | 27.3 | -10.9 | -40.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 9-31-1 | 22.5 | -16.0 | -51.2 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-25 | 28.6 | -6.8 | -38.9 |  |
| pin_move+rlm | close | pin $50k+ | 21-43 | 32.8 | -6.2 | -23.7 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-21 | 30.0 | -5.6 | -35.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 35-42 | 45.5 | -0.7 | -14.2 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-9 | 0.0 | -30.0 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 8-18 | 30.8 | -2.6 | -33.1 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-5 | 0.0 | -28.4 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -16.9 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 7.4 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.0 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 38-21 | 64.4 | 3.3 | 4.0 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.4 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.4 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 19.6 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 51.0 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 52.9 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-12 | 42.9 | -3.3 | -18.3 | 0.21 |
| rlm_quiet | early | pin $10-50k | 7-6 | 53.8 | 6.7 | 2.4 | 0.46 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.2 | -45.2 | -0.21 |
| pin_move | early | <10k bets | 50-42 | 54.3 | 1.0 | 3.9 | 0.51 |
| pin_move | early | pin $10-50k | 15-13 | 53.6 | 0.4 | -3.3 | -0.02 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.6 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 35-28 | 55.6 | 2.4 | 8.7 | 0.67 |
| pin_rlm | early | <10k bets | 6-12 | 33.3 | 4.0 | -1.4 | 0.16 |
| pin_rlm | early | pin $10-50k | 1-5 | 16.7 | -11.8 | -65.3 | 0.9 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 11.9 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.6 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.1 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 24-48 | 33.3 | -1.2 | -21.0 | -0.07 |
| pre_move | early | pin $10-50k | 6-12 | 33.3 | -0.8 | -28.1 | -0.28 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.4 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 17-30 | 36.2 | 1.5 | -10.5 | 0.2 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 7.4 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 34-33-1 | 50.7 | -0.4 | -2.9 | -0.21 |
| follow_move | early | pin $10-50k | 20-18 | 52.6 | 1.1 | 0.4 | 0.03 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 19.1 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 9-11-1 | 45.0 | -5.7 | -13.7 | -0.65 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-12 | 42.9 | -1.9 | -17.9 | 0.17 |
| rlm | early | pin $10-50k | 6-5 | 54.5 | 9.3 | 4.4 | 0.5 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.4 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.2 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.7 | -19.9 | -0.06 |
| money_level | early | <10k bets | 169-95-1 | 64.0 | 4.9 | 9.7 | -0.25 |
| money_level | early | pin $10-50k | 45-36 | 55.6 | -1.8 | -1.4 | -0.13 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -0.1 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 102-55-1 | 65.0 | 5.2 | 9.4 | -0.48 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.8 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.6 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 135-112 | 54.7 | 6.4 | 5.6 | 0.13 |
| sharp_gap | early | pin $10-50k | 39-39 | 50.0 | 0.6 | -5.7 | -0.31 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.3 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 81-63 | 56.2 | 8.7 | 10.5 | 0.29 |
| money_moving | early | <10k bets | 29-25 | 53.7 | 1.9 | -1.4 | -0.34 |
| money_moving | early | pin $10-50k | 12-8 | 60.0 | 7.1 | 11.7 | -0.07 |
| money_moving | early | pin limit <$10k | 13-14 | 48.1 | -4.2 | -13.8 | -0.47 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -19.1 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.7 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 70-73 | 49.0 | 1.2 | -3.0 | 0.36 |
| pin_value | early | pin $10-50k | 17-10 | 63.0 | 11.0 | 29.1 | 0.19 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.5 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 55-67 | 45.1 | -2.0 | -11.9 | 0.38 |
| book_lag | early | <10k bets | 13-8 | 61.9 | 15.6 | 34.7 | -1.26 |
| book_lag | early | pin $10-50k | 8-3 | 72.7 | 27.2 | 69.4 | -0.75 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.0 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 18.0 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 40-75-1 | 34.8 | 0.2 | -16.2 | 0.59 |
| consensus_gap | early | pin $10-50k | 15-23 | 39.5 | -0.3 | -13.3 | 1.13 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.4 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 20-44-1 | 31.2 | -0.6 | -17.4 | 0.21 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -6.7 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.6 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 21.6 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 7.4 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -18.3 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.8 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.4 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.1 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.1 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.4 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 21-16-1 | 56.8 | 1.8 | 8.4 | -0.37 |
| follow_move+money_moving | early | <10k bets | 7-4 | 63.6 | 9.0 | 18.4 | -0.37 |
| follow_move+pin_value | early | <10k bets | 6-3 | 66.7 | 10.9 | 25.6 | 0.44 |
| follow_move+sharp_gap | early | <10k bets | 17-13 | 56.7 | 3.2 | 9.0 | -0.07 |
| money_level+money_moving | early | <10k bets | 18-12 | 60.0 | 1.7 | 6.4 | -0.62 |
| money_level+pin_value | early | <10k bets | 21-13 | 61.8 | 7.2 | 16.2 | 0.06 |
| money_level+sharp_gap | early | <10k bets | 95-49 | 66.0 | 9.6 | 19.9 | -0.06 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.6 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 16-11 | 59.3 | 8.5 | 11.6 | -0.12 |
| pin_value+sharp_gap | early | <10k bets | 25-24 | 51.0 | 4.8 | 3.1 | 0.53 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -25.2 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -28.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -28.4 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-12 | 42.9 | -1.9 | -17.9 | 0.17 |
| follow_move+rlm_quiet | early | <10k bets | 9-12 | 42.9 | -3.3 | -18.3 | 0.21 |
| rlm+rlm_quiet | early | <10k bets | 8-11 | 42.1 | -2.9 | -19.4 | 0.21 |
| pin_move+pin_value | early | <10k bets | 11-9 | 55.0 | 5.0 | 28.2 | 1.08 |
| consensus_gap+pin_move | early | <10k bets | 9-10 | 47.4 | 10.6 | 34.8 | 1.71 |
| consensus_gap+sharp_gap | early | <10k bets | 28-43 | 39.4 | 5.3 | -9.3 | 0.68 |
| pin_move+sharp_gap | early | <10k bets | 27-16 | 62.8 | 10.3 | 28.6 | 0.29 |
| consensus_gap+money_level | early | <10k bets | 15-6-1 | 71.4 | 19.6 | 30.2 | 1.07 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.6 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 4-3 | 57.1 | 14.4 | 12.7 | -0.89 |
| pre_move+sharp_gap | early | <10k bets | 24-48 | 33.3 | -1.2 | -21.0 | -0.07 |
| consensus_gap+pin_value | early | <10k bets | 9-19 | 32.1 | -6.1 | -12.7 | 1.36 |
| money_level+pin_move | early | <10k bets | 34-19 | 64.2 | 2.2 | 6.7 | 0.34 |
| money_moving+pin_move | early | <10k bets | 4-4 | 50.0 | -7.2 | -14.9 | -0.82 |
| consensus_gap+pin_rlm | early | <10k bets | 5-12 | 29.4 | 1.0 | -7.1 | 0.11 |
| consensus_gap+pre_move | early | <10k bets | 12-33 | 26.7 | -1.8 | -25.2 | 0.0 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -28.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 6-12 | 33.3 | 4.0 | -1.4 | 0.16 |
| pin_rlm+sharp_gap | early | <10k bets | 6-12 | 33.3 | 4.0 | -1.4 | 0.16 |
| book_lag+money_level | early | <10k bets | 7-3 | 70.0 | 12.6 | 29.7 | -0.19 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.4 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-2 | 83.3 | 38.0 | 70.4 | -1.22 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.7 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 42.6 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -12.2 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 3-4 | 42.9 | 6.2 | -17.0 | 1.21 |
| money_moving+pre_move | early | <10k bets | 3-4 | 42.9 | 5.5 | -15.7 | 1.19 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -8.4 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 71.6 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.7 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 71.6 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.5 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 10-11 | 47.6 | -7.0 | -8.6 | -0.38 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 24.1 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-2 | 60.0 | 11.5 | 14.5 | 0.0 |
| pin_move+rlm_quiet | early | <10k bets | 3-2 | 60.0 | 11.5 | 14.5 | 0.0 |
| pin_move+pin_rlm | early | <10k bets | 5-4 | 55.6 | 25.4 | 74.1 | 0.64 |
| pin_move+pre_move | early | <10k bets | 5-4 | 55.6 | 25.4 | 74.1 | 0.64 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 45.5 | 83.7 | -0.38 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.4 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 57.4 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.4 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.4 | 83.3 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-5 | 68.8 | 12.3 | 29.8 | 0.22 |
| money_level+sharp_gap | early | pin $10-50k | 28-23 | 54.9 | -0.3 | 1.2 | -0.34 |
| pin_value+sharp_gap | early | pin $10-50k | 9-7 | 56.2 | 4.4 | 6.7 | 0.26 |
| money_level+pre_move | early | pin $10-50k | 2-2 | 50.0 | 6.9 | 2.8 | 0.85 |
| pre_move+sharp_gap | early | pin $10-50k | 6-12 | 33.3 | -0.8 | -28.1 | -0.28 |
| consensus_gap+pre_move | early | pin $10-50k | 4-8 | 33.3 | 4.9 | -26.0 | 0.68 |
| consensus_gap+sharp_gap | early | pin $10-50k | 10-12 | 45.5 | 7.9 | -9.1 | 0.54 |
| follow_move+money_level | early | pin $10-50k | 10-10 | 50.0 | -5.2 | -4.3 | -0.15 |
| follow_move+money_moving | early | pin $10-50k | 5-2 | 71.4 | 18.2 | 35.9 | -0.21 |
| follow_move+pin_value | early | pin $10-50k | 6-1 | 85.7 | 30.4 | 61.5 | 0.43 |
| follow_move+sharp_gap | early | pin $10-50k | 10-8 | 55.6 | 1.4 | 5.4 | -0.03 |
| money_level+money_moving | early | pin $10-50k | 5-5 | 50.0 | -8.8 | -12.1 | -0.41 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.1 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 5-4 | 55.6 | 6.2 | 7.5 | 0.09 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.9 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 11-9 | 55.0 | -3.7 | -2.6 | -0.17 |
| money_moving+pin_move | early | pin $10-50k | 4-2 | 66.7 | 7.0 | 13.5 | -0.27 |
| follow_move+rlm | early | pin $10-50k | 6-5 | 54.5 | 9.3 | 4.4 | 0.5 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-6 | 53.8 | 6.7 | 2.4 | 0.46 |
| rlm+rlm_quiet | early | pin $10-50k | 6-5 | 54.5 | 9.3 | 4.4 | 0.5 |
| book_lag+money_level | early | pin $10-50k | 4-2 | 66.7 | 14.1 | 30.7 | 0.57 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 24.8 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-2 | 75.0 | 28.4 | 52.1 | -1.24 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.5 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 42.6 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-4 | 66.7 | 13.0 | 26.8 | 1.81 |
| consensus_gap+pin_value | early | pin $10-50k | 5-5 | 50.0 | 2.8 | 20.0 | 0.57 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.6 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.3 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 2-1 | 66.7 | 28.6 | 31.4 | 2.1 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-5 | 16.7 | -11.8 | -65.3 | 0.9 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.6 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-1 | 50.0 | 21.6 | 4.0 | 2.15 |
| pin_rlm+pre_move | early | pin $10-50k | 1-5 | 16.7 | -11.8 | -65.3 | 0.9 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-5 | 16.7 | -11.8 | -65.3 | 0.9 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 19.1 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 7-7 | 50.0 | -4.2 | -4.5 | -0.29 |
| pin_move+pin_value | early | pin $10-50k | 4-1 | 80.0 | 22.6 | 50.2 | 1.2 |
| pin_move+sharp_gap | early | pin $10-50k | 7-6 | 53.8 | -0.2 | -3.5 | -1.18 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -7.4 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 42.6 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 49.8 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-5 | 16.7 | -28.6 | -69.0 | 2.27 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -28.4 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -28.4 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -33.1 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 57.4 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -28.4 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-0 | 100.0 | 57.4 | 90.9 | 1.0 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 57.4 | 90.9 | 1.0 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 57.4 | 83.3 | 0.5 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 19.1 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -42.6 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.9 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.4 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 42.6 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.4 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -28.4 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.6 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -71.6 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 10-9 | 52.6 | -0.4 | -1.3 | -0.08 |
| money_level+sharp_gap | early | pin limit <$10k | 55-25 | 68.8 | 12.0 | 24.1 | -0.11 |
| pin_value+sharp_gap | early | pin limit <$10k | 16-18 | 47.1 | 3.2 | -1.6 | 0.65 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.9 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -28.4 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.2 | -45.2 | -0.21 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.2 | -45.2 | -0.21 |
| pin_move+pin_value | early | pin limit <$10k | 7-8 | 46.7 | -0.9 | 20.9 | 1.05 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.6 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 14-27 | 34.1 | 1.9 | -12.1 | 0.42 |
| money_level+money_moving | early | pin limit <$10k | 10-7 | 58.8 | 0.6 | 2.7 | -0.95 |
| pin_move+sharp_gap | early | pin limit <$10k | 20-9 | 69.0 | 17.7 | 47.4 | 0.77 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 7.8 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -14.5 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.4 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 7.2 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 17-30 | 36.2 | 1.5 | -10.5 | 0.2 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.0 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 7-7 | 50.0 | -0.8 | -8.4 | -0.26 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.9 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21 | 27.6 | -0.8 | -14.1 | -0.08 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 11.9 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 11.9 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.4 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -8.0 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 14.5 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -15.2 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.1 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -3.4 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 23-9 | 71.9 | 8.2 | 15.9 | 0.49 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.8 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-4 | 42.9 | -12.4 | -17.0 | -0.57 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -57.4 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-2 | 33.3 | -19.1 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-2 | 33.3 | -19.1 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 40.8 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 40.8 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | -0.2 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.5 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 42.6 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.1 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 71.6 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 71.6 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.4 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.4 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 7.4 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 7.4 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 57.4 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 57.4 | 92.6 | 0.5 |
