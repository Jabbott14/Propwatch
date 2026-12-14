# NFL scorecard

Generated 2026-12-14 05:53 UTC. 98 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 55 on or after it (forward).**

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
this sample ran **56.7% favourites** (n=97)
**55.1% overs** (n=98) and **70.4% moneyline favourites** (n=98) and **52.0% team-total overs** (n=196).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=55 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 6-6 | 50.0 | 50.0 | 0.0 | -0.42 | -3.5 | 0.08 | 33.3 | keep collecting (12/30) |
| pin_move | both | 33-25 | 56.9 | 50.1 | 6.8 | +9.17 | 15.8 | 0.23 | 41.4 | no edge shown yet |
| pin_rlm | both | 5-6 | 45.5 | 37.0 | 8.4 | +4.67 | 42.5 | 0.26 | 54.5 | keep collecting (11/30) |
| pre_move | both | 16-30 | 34.8 | 39.2 | -4.4 | -6.03 | -13.1 | -0.14 | 45.7 | DROP: below break-even |
| follow_move | both | 22-19-1 | 53.7 | 50.0 | 3.7 | +1.3 | 3.1 | -0.4 | 23.8 | no edge shown yet |
| rlm | both | 7-6 | 53.8 | 50.0 | 3.8 | +0.5 | 3.9 | 0.0 | 30.8 | keep collecting (13/30) |
| rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 97-66-1 | 59.5 | 55.9 | 3.6 | +2.75 | 1.7 | -0.16 | 39.0 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 77-72 | 51.7 | 48.4 | 3.3 | +2.81 | 1.9 | 0.14 | 46.3 | no edge shown yet |
| money_moving | both | 13-14 | 48.1 | 51.0 | -2.8 | -2.25 | -8.3 | -0.63 | 37.0 | keep collecting (27/30) |
| pin_value | both | 37-49 | 43.0 | 47.8 | -4.8 | -9.37 | -10.9 | 0.49 | 46.5 | DROP: below break-even |
| book_lag | both | 11-5 | 68.8 | 46.6 | 22.2 | +8.35 | 52.2 | -1.89 | 31.2 | keep collecting (16/30) |
| consensus_gap | both | 27-43-1 | 38.6 | 39.7 | -1.1 | -1.13 | -1.6 | 0.82 | 52.1 | DROP: below break-even |
| consensus_gap+money_level | both | 9-4-1 | 69.2 | 49.0 | 20.3 | +4.14 | 29.5 | 2.21 | 57.1 | keep collecting (13/30) |
| consensus_gap+pin_value | both | 7-10 | 41.2 | 41.2 | 0.0 | +3.7 | 21.8 | 1.53 | 47.1 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 18-25 | 41.9 | 39.5 | 2.3 | +0.73 | 1.7 | 0.79 | 53.5 | no edge shown yet |
| follow_move+rlm | both | 7-6 | 53.8 | 50.0 | 3.8 | +0.5 | 3.9 | 0.0 | 30.8 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 6-6 | 50.0 | 50.0 | 0.0 | -0.42 | -3.5 | 0.08 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 10-10 | 50.0 | 51.0 | -1.0 | -1.38 | -6.9 | 0.03 | 35.0 | keep collecting (20/30) |
| money_level+sharp_gap | both | 49-32 | 60.5 | 54.0 | 6.5 | +7.9 | 9.8 | 0.06 | 45.7 | no edge shown yet |
| pin_value+sharp_gap | both | 12-18 | 40.0 | 45.5 | -5.5 | -4.16 | -13.9 | 0.46 | 50.0 | no edge shown yet |
| rlm+rlm_quiet | both | 6-5 | 54.5 | 50.0 | 4.5 | +0.58 | 5.2 | 0.05 | 27.3 | keep collecting (11/30) |
| money_level+pin_move | both | 19-15 | 55.9 | 55.8 | 0.1 | -2.04 | -6.0 | -0.19 | 38.2 | no edge shown yet |
| pre_move+sharp_gap | both | 16-30 | 34.8 | 39.2 | -4.4 | -6.03 | -13.1 | -0.14 | 45.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 9-20 | 31.0 | 36.4 | -5.3 | -2.62 | -9.0 | -0.03 | 44.8 | keep collecting (29/30) |
| pin_value+pre_move | both | 3-10 | 23.1 | 40.2 | -17.1 | -4.0 | -30.7 | 0.83 | 61.5 | keep collecting (13/30) |
| follow_move+money_level | both | 12-9-1 | 57.1 | 50.0 | 7.1 | +2.08 | 9.4 | -0.59 | 22.7 | keep collecting (21/30) |
| follow_move+pin_move | both | 7-7 | 50.0 | 50.0 | 0.0 | -0.58 | -4.1 | -0.79 | 7.1 | keep collecting (14/30) |
| follow_move+sharp_gap | both | 8-7 | 53.3 | 50.0 | 3.3 | +0.3 | 2.0 | -0.47 | 33.3 | keep collecting (15/30) |
| pin_move+sharp_gap | both | 17-11 | 60.7 | 49.8 | 10.9 | +9.18 | 32.8 | 0.04 | 50.0 | keep collecting (28/30) |
| book_lag+money_level | both | 6-2 | 75.0 | 51.7 | 23.3 | +3.1 | 38.7 | -0.11 | 37.5 | keep collecting (8/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.0 | 50.0 | +3.32 | 82.9 | -0.72 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 3-1 | 75.0 | 50.0 | 25.0 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-2 | 71.4 | 37.4 | 34.0 | +8.67 | 123.9 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | both | 5-2 | 71.4 | 37.4 | 34.0 | +8.67 | 123.9 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_rlm+pre_move | both | 5-6 | 45.5 | 37.0 | 8.4 | +4.67 | 42.5 | 0.26 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-6 | 45.5 | 37.0 | 8.4 | +4.67 | 42.5 | 0.26 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 4-6 | 40.0 | 36.4 | 3.6 | +3.72 | 37.2 | 0.19 | 50.0 | keep collecting (10/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 36.4 | -11.4 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 38.3 | 33.1 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 39.1 | 60.9 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-1 | 88.9 | 43.9 | 44.9 | +7.5 | 83.3 | -1.73 | 22.2 | keep collecting (9/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.6 | 53.4 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 7-5 | 58.3 | 46.1 | 12.3 | +6.08 | 50.7 | 1.23 | 50.0 | keep collecting (12/30) |
| consensus_gap+pin_move | both | 8-6 | 57.1 | 40.3 | 16.9 | +9.74 | 69.6 | 2.34 | 71.4 | keep collecting (14/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 7-8 | 46.7 | 53.9 | -7.2 | -1.77 | -11.8 | -0.64 | 40.0 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 9-7 | 56.2 | 51.2 | 5.1 | +0.98 | 6.1 | -0.38 | 43.8 | keep collecting (16/30) |
| follow_move+money_moving | both | 4-2 | 66.7 | 50.0 | 16.7 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| money_moving+pin_move | both | 2-4 | 33.3 | 52.3 | -18.9 | -2.27 | -37.8 | -0.77 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.2 | -11.7 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 1-2 | 33.3 | 45.5 | -12.1 | -1.14 | -37.9 | -0.6 | 33.3 | keep collecting (3/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 2-0 | 100.0 | 43.2 | 56.8 | +2.11 | 105.5 | 1.7 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_moving+pre_move | both | 1-2 | 33.3 | 43.6 | -10.3 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 36.4 | 63.6 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 6-6 | 50.0 | 50.0 | 0.0 | -0.42 | -3.5 | 0.08 | 33.3 | keep collecting (12/30) |
| pin_move | moneyline | 15-9 | 62.5 | 51.1 | 11.4 | +8.87 | 36.9 | 0.91 | 58.3 | keep collecting (24/30) |
| pin_move | spread | 11-8 | 57.9 | 50.0 | 7.9 | +1.94 | 10.2 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move | total | 7-8 | 46.7 | 48.7 | -2.1 | -1.63 | -10.9 | -0.27 | 33.3 | keep collecting (15/30) |
| pin_rlm | moneyline | 4-6 | 40.0 | 36.4 | 3.6 | +3.72 | 37.2 | 0.19 | 50.0 | keep collecting (10/30) |
| pin_rlm | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 10-20 | 33.3 | 36.4 | -3.0 | -1.42 | -4.7 | -0.45 | 43.3 | DROP: below break-even |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 5-9 | 35.7 | 43.6 | -7.9 | -4.48 | -32.0 | 0.57 | 57.1 | keep collecting (14/30) |
| follow_move | spread | 22-19-1 | 53.7 | 50.0 | 3.7 | +1.3 | 3.1 | -0.4 | 23.8 | no edge shown yet |
| rlm | spread | 7-6 | 53.8 | 50.0 | 3.8 | +0.5 | 3.9 | 0.0 | 30.8 | keep collecting (13/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 38-17 | 69.1 | 62.6 | 6.4 | -1.67 | -3.0 | 0.02 | 47.3 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 30-23-1 | 56.6 | 50.0 | 6.6 | +3.77 | 7.0 | -0.06 | 35.2 | no edge shown yet |
| money_level | total | 29-26 | 52.7 | 55.0 | -2.2 | +0.64 | 1.2 | -0.44 | 34.5 | no edge shown yet |
| sharp_gap | moneyline | 22-28 | 44.0 | 45.1 | -1.1 | -2.53 | -5.1 | 0.03 | 48.0 | no edge shown yet |
| sharp_gap | spread | 26-21 | 55.3 | 50.0 | 5.3 | +1.96 | 4.2 | -0.06 | 40.4 | no edge shown yet |
| sharp_gap | total | 29-23 | 55.8 | 50.0 | 5.8 | +3.38 | 6.5 | 0.42 | 50.0 | no edge shown yet |
| money_moving | moneyline | 0-3 | 0.0 | 54.5 | -54.5 | -3.0 | -100.0 | -1.5 | 33.3 | keep collecting (3/30) |
| money_moving | spread | 8-4 | 66.7 | 50.0 | 16.7 | +3.24 | 27.0 | -0.21 | 41.7 | keep collecting (12/30) |
| money_moving | total | 5-7 | 41.7 | 51.1 | -9.4 | -2.49 | -20.8 | -0.83 | 33.3 | keep collecting (12/30) |
| pin_value | moneyline | 3-8 | 27.3 | 36.4 | -9.1 | +2.3 | 20.9 | 2.14 | 54.5 | keep collecting (11/30) |
| pin_value | spread | 11-5 | 68.8 | 50.0 | 18.8 | +4.57 | 28.6 | 0.31 | 37.5 | keep collecting (16/30) |
| pin_value | total | 7-15 | 31.8 | 47.1 | -15.3 | -8.87 | -40.3 | 0.14 | 45.5 | keep collecting (22/30) |
| pin_value | tt_away | 6-8 | 42.9 | 50.6 | -7.8 | -3.16 | -22.6 | 0.36 | 42.9 | keep collecting (14/30) |
| pin_value | tt_home | 10-13 | 43.5 | 50.6 | -7.1 | -4.21 | -18.3 | 0.26 | 52.2 | keep collecting (23/30) |
| book_lag | moneyline | 6-4 | 60.0 | 44.5 | 15.5 | +4.97 | 49.7 | -3.08 | 30.0 | keep collecting (10/30) |
| book_lag | spread | 5-1 | 83.3 | 50.0 | 33.3 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 18-37 | 32.7 | 36.9 | -4.1 | -2.73 | -5.0 | 1.01 | 52.7 | DROP: below break-even |
| consensus_gap | spread | 9-6-1 | 60.0 | 50.0 | 10.0 | +1.6 | 10.0 | 0.19 | 50.0 | keep collecting (15/30) |
| consensus_gap+pin_value | moneyline | 3-8 | 27.3 | 36.4 | -9.1 | +2.3 | 20.9 | 2.14 | 54.5 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 9-20 | 31.0 | 36.4 | -5.3 | -2.62 | -9.0 | -0.03 | 44.8 | keep collecting (29/30) |
| consensus_gap+sharp_gap | moneyline | 11-22 | 33.3 | 36.4 | -3.0 | -2.18 | -6.6 | 0.77 | 48.5 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-6 | 14.3 | 36.4 | -22.1 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pin_value+sharp_gap | moneyline | 1-6 | 14.3 | 36.4 | -22.1 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 10-20 | 33.3 | 36.4 | -3.0 | -1.42 | -4.7 | -0.45 | 43.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.5 | 12.1 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 8-5 | 61.5 | 63.6 | -2.1 | -2.01 | -15.5 | 0.38 | 53.8 | keep collecting (13/30) |
| consensus_gap+pin_rlm | moneyline | 4-6 | 40.0 | 36.4 | 3.6 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 36.4 | -11.4 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 4-6 | 40.0 | 36.4 | 3.6 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 4-6 | 40.0 | 36.4 | 3.6 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 36.4 | 30.3 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 36.4 | 63.6 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 36.4 | 63.6 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 12-6 | 66.7 | 60.6 | 6.1 | +0.65 | 3.6 | 0.28 | 55.6 | keep collecting (18/30) |
| pin_move+sharp_gap | moneyline | 9-5 | 64.3 | 50.0 | 14.3 | +8.04 | 57.4 | 0.26 | 57.1 | keep collecting (14/30) |
| consensus_gap+pin_move | moneyline | 7-5 | 58.3 | 38.6 | 19.7 | +9.88 | 82.3 | 2.48 | 66.7 | keep collecting (12/30) |
| pin_move+pin_rlm | moneyline | 4-2 | 66.7 | 36.4 | 30.3 | +7.72 | 128.7 | 0.77 | 66.7 | keep collecting (6/30) |
| pin_move+pre_move | moneyline | 4-2 | 66.7 | 36.4 | 30.3 | +7.72 | 128.7 | 0.77 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 36.4 | 63.6 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 2-1 | 66.7 | 45.5 | 21.2 | +1.2 | 40.1 | 9.67 | 100.0 | keep collecting (3/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 36.4 | 30.3 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 | -1.3 | 0.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 36.4 | 63.6 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 0-1 | 0.0 | 63.6 | -63.6 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 63.6 | -63.6 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-0 | 100.0 | 36.4 | 63.6 | +1.24 | 124.0 | 3.4 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-3-1 | 70.0 | 50.0 | 20.0 | +2.93 | 26.7 | 0.18 | 45.5 | keep collecting (10/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.91 | 29.1 | 0.85 | 70.0 | keep collecting (10/30) |
| follow_move+rlm | spread | 7-6 | 53.8 | 50.0 | 3.8 | +0.5 | 3.9 | 0.0 | 30.8 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-6 | 50.0 | 50.0 | 0.0 | -0.42 | -3.5 | 0.08 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-4 | 69.2 | 50.0 | 19.2 | +3.79 | 29.1 | 0.42 | 38.5 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 19-13 | 59.4 | 50.0 | 9.4 | +3.84 | 12.0 | 0.0 | 40.6 | no edge shown yet |
| pin_value+sharp_gap | spread | 7-4 | 63.6 | 50.0 | 13.6 | +2.09 | 19.0 | 0.18 | 36.4 | keep collecting (11/30) |
| rlm+rlm_quiet | spread | 6-5 | 54.5 | 50.0 | 4.5 | +0.58 | 5.2 | 0.05 | 27.3 | keep collecting (11/30) |
| follow_move+money_level | spread | 12-9-1 | 57.1 | 50.0 | 7.1 | +2.08 | 9.4 | -0.59 | 22.7 | keep collecting (21/30) |
| follow_move+pin_move | spread | 7-7 | 50.0 | 50.0 | 0.0 | -0.58 | -4.1 | -0.79 | 7.1 | keep collecting (14/30) |
| follow_move+sharp_gap | spread | 8-7 | 53.3 | 50.0 | 3.3 | +0.3 | 2.0 | -0.47 | 33.3 | keep collecting (15/30) |
| money_level+pin_move | spread | 7-7 | 50.0 | 50.0 | 0.0 | -0.67 | -4.8 | -0.46 | 21.4 | keep collecting (14/30) |
| pin_move+sharp_gap | spread | 5-4 | 55.6 | 50.0 | 5.6 | +0.47 | 5.2 | -0.72 | 22.2 | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 50.0 | 30.0 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 50.0 | 30.0 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.54 | 7.8 | -0.14 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 5-2 | 71.4 | 50.0 | 21.4 | +2.42 | 34.6 | -0.29 | 42.9 | keep collecting (7/30) |
| follow_move+money_moving | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.65 | 27.4 | -0.17 | 50.0 | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.73 | 24.4 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 50.0 | 16.7 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 90.9 | -0.5 | 0.0 | keep collecting (2/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 4-3 | 57.1 | 52.7 | 4.4 | +0.64 | 9.1 | -0.71 | 42.9 | keep collecting (7/30) |
| pre_move+sharp_gap | total | 5-9 | 35.7 | 43.6 | -7.9 | -4.48 | -32.0 | 0.57 | 57.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 18-13 | 58.1 | 54.3 | 3.8 | +3.41 | 11.0 | 0.0 | 45.2 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 43.6 | -3.6 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 4-8 | 33.3 | 46.8 | -13.5 | -4.55 | -38.0 | 0.25 | 58.3 | keep collecting (12/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 48.7 | 11.3 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 2-3 | 40.0 | 48.7 | -8.7 | -1.22 | -24.4 | 0.0 | 20.0 | keep collecting (5/30) |
| money_level+pin_value | total | 1-6 | 14.3 | 52.7 | -38.4 | -5.17 | -73.8 | -0.71 | 28.6 | keep collecting (7/30) |
| money_level+money_moving | total | 3-4 | 42.9 | 56.4 | -13.5 | -1.31 | -18.7 | -1.29 | 28.6 | keep collecting (7/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.7 | -28.7 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 4-5 | 44.4 | 52.1 | -7.7 | -1.44 | -16.0 | -0.44 | 44.4 | keep collecting (9/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 43.6 | -10.3 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 31-36-1 | 46.3 | 43.7 | 2.6 | +0.89 | 1.3 |  |  | no edge shown yet |
| pin_move | both | 71-61 | 53.8 | 49.0 | 4.8 | +5.1 | 3.9 |  |  | no edge shown yet |
| money_delta | both | 23-32 | 41.8 | 45.2 | -3.4 | -6.05 | -11.0 |  |  | DROP: below break-even |
| pin_rlm | both | 11-19 | 36.7 | 42.8 | -6.2 | -7.17 | -23.9 |  |  | DROP: below break-even |
| pre_move | both | 1-3 | 25.0 | 39.8 | -14.8 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 113-98-1 | 53.6 | 49.6 | 4.0 | +4.0 | 1.9 |  |  | no edge shown yet |
| rlm | both | 32-40-1 | 44.4 | 44.0 | 0.5 | -2.24 | -3.1 |  |  | no edge shown yet |
| rlm_ratio | both | 10-17 | 37.0 | 42.8 | -5.8 | -6.17 | -22.9 |  |  | keep collecting (27/30) |
| money_level | both | 95-68-1 | 58.3 | 55.0 | 3.3 | +1.75 | 1.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 70-79-1 | 47.0 | 48.5 | -1.5 | -11.01 | -7.3 |  |  | no edge shown yet |
| money_moving | both | 69-83-1 | 45.4 | 50.9 | -5.5 | -19.8 | -12.9 |  |  | DROP: below break-even |
| pin_value | both | 62-78 | 44.3 | 49.0 | -4.7 | -16.79 | -12.0 |  |  | DROP: below break-even |
| consensus_gap | both | 25-43-1 | 36.8 | 39.0 | -2.2 | -1.77 | -2.6 |  |  | DROP: below break-even |
| follow_move+money_level | both | 40-20 | 66.7 | 55.7 | 11.0 | +7.49 | 12.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 30-34-1 | 46.9 | 50.5 | -3.6 | -8.21 | -12.6 |  |  | no edge shown yet |
| money_level+money_moving | both | 42-37 | 53.2 | 55.7 | -2.5 | -4.56 | -5.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 9-19 | 32.1 | 45.1 | -13.0 | -10.98 | -39.2 |  |  | keep collecting (28/30) |
| money_moving+pin_move | both | 32-33 | 49.2 | 49.6 | -0.4 | -4.31 | -6.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 44-54 | 44.9 | 49.6 | -4.7 | -11.71 | -12.0 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 36-35 | 50.7 | 48.1 | 2.6 | -2.09 | -2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 11-16 | 40.7 | 37.4 | 3.4 | +2.07 | 7.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm | both | 9-15 | 37.5 | 36.4 | 1.1 | +1.32 | 5.5 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_quiet | both | 9-14 | 39.1 | 36.4 | 2.8 | +2.32 | 10.1 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 36.4 | -11.4 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | both | 11-27-1 | 28.9 | 37.8 | -8.9 | -9.51 | -24.4 |  |  | DROP: below break-even |
| follow_move+rlm | both | 32-40-1 | 44.4 | 44.0 | 0.5 | -2.24 | -3.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 31-36-1 | 46.3 | 43.7 | 2.6 | +0.89 | 1.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 10-17 | 37.0 | 42.8 | -5.8 | -6.17 | -22.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 37-33 | 52.9 | 48.3 | 4.6 | +0.1 | 0.1 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 31-36-1 | 46.3 | 43.7 | 2.6 | +0.89 | 1.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 10-17 | 37.0 | 42.8 | -5.8 | -6.17 | -22.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 17-23 | 42.5 | 44.5 | -2.0 | -5.6 | -14.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 9-14 | 39.1 | 42.1 | -3.0 | -4.05 | -17.6 |  |  | keep collecting (23/30) |
| rlm_quiet+sharp_gap | both | 16-19 | 45.7 | 44.1 | 1.6 | -2.47 | -7.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 10-17 | 37.0 | 42.8 | -5.8 | -6.17 | -22.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 62-49 | 55.9 | 49.2 | 6.6 | +9.42 | 8.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 10-14 | 41.7 | 43.3 | -1.6 | -3.17 | -13.2 |  |  | keep collecting (24/30) |
| money_moving+pin_rlm | both | 10-13 | 43.5 | 44.5 | -1.0 | -2.5 | -10.8 |  |  | keep collecting (23/30) |
| money_moving+rlm | both | 14-20-1 | 41.2 | 45.9 | -4.7 | -5.82 | -16.6 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 13-16-1 | 44.8 | 45.6 | -0.8 | -2.69 | -9.0 |  |  | keep collecting (29/30) |
| money_moving+rlm_ratio | both | 9-12 | 42.9 | 44.3 | -1.4 | -2.5 | -11.9 |  |  | keep collecting (21/30) |
| pin_move+pin_rlm | both | 11-18 | 37.9 | 43.0 | -5.1 | -6.18 | -21.3 |  |  | keep collecting (29/30) |
| pin_move+rlm | both | 28-32 | 46.7 | 44.3 | 2.3 | +1.05 | 1.8 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 27-28 | 49.1 | 44.0 | 5.0 | +4.18 | 7.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 10-14 | 41.7 | 43.3 | -1.6 | -3.17 | -13.2 |  |  | keep collecting (24/30) |
| pin_rlm+rlm | both | 10-14 | 41.7 | 43.3 | -1.6 | -3.17 | -13.2 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_quiet | both | 9-11 | 45.0 | 42.6 | 2.4 | -1.04 | -5.2 |  |  | keep collecting (20/30) |
| pin_rlm+rlm_ratio | both | 10-14 | 41.7 | 43.3 | -1.6 | -3.17 | -13.2 |  |  | keep collecting (24/30) |
| pin_rlm+sharp_gap | both | 11-19 | 36.7 | 42.8 | -6.2 | -7.17 | -23.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 34-17 | 66.7 | 54.8 | 11.8 | +7.78 | 15.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 38-33-1 | 53.5 | 53.6 | -0.1 | -0.16 | -0.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 9-19 | 32.1 | 37.8 | -5.7 | -3.55 | -12.7 |  |  | keep collecting (28/30) |
| pin_move+pin_value | both | 16-18 | 47.1 | 46.2 | 0.9 | -1.14 | -3.4 |  |  | no edge shown yet |
| follow_move+money_delta | both | 10-13 | 43.5 | 46.0 | -2.5 | -2.55 | -11.1 |  |  | keep collecting (23/30) |
| money_delta+pin_move | both | 12-14 | 46.2 | 45.7 | 0.5 | -1.69 | -6.5 |  |  | keep collecting (26/30) |
| money_delta+rlm | both | 10-13 | 43.5 | 46.0 | -2.5 | -2.55 | -11.1 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | both | 9-10 | 47.4 | 45.5 | 1.9 | -0.42 | -2.2 |  |  | keep collecting (19/30) |
| money_delta+sharp_gap | both | 18-21 | 46.2 | 44.4 | 1.8 | +0.4 | 1.0 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 5-7 | 41.7 | 36.4 | 5.3 | +2.31 | 19.3 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | both | 6-20 | 23.1 | 38.5 | -15.4 | -6.89 | -26.5 |  |  | keep collecting (26/30) |
| consensus_gap+pin_rlm | both | 3-11 | 21.4 | 36.4 | -14.9 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | both | 7-17 | 29.2 | 39.8 | -10.6 | -3.43 | -14.3 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 20-25 | 44.4 | 45.3 | -0.8 | -1.74 | -3.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 8-8 | 50.0 | 43.7 | 6.3 | +0.73 | 4.5 |  |  | keep collecting (16/30) |
| money_delta+pin_value | both | 2-8 | 20.0 | 42.7 | -22.7 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 10-21 | 32.3 | 46.9 | -14.6 | -9.3 | -30.0 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-7 | 12.5 | 39.0 | -26.5 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 39.8 | -14.8 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 18-18 | 50.0 | 51.4 | -1.4 | -2.0 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 9-10-1 | 47.4 | 45.0 | 2.4 | +0.49 | 2.5 |  |  | keep collecting (19/30) |
| follow_move+pin_value | both | 13-11 | 54.2 | 46.5 | 7.7 | +3.15 | 13.1 |  |  | keep collecting (24/30) |
| pin_value+rlm | both | 4-6 | 40.0 | 39.3 | 0.7 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | both | 4-6 | 40.0 | 39.3 | 0.7 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 7-7 | 50.0 | 44.3 | 5.7 | +0.73 | 5.2 |  |  | keep collecting (14/30) |
| pin_value+rlm_ratio | both | 1-3 | 25.0 | 38.2 | -13.2 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_delta+money_level | both | 4-1 | 80.0 | 40.5 | 39.5 | +4.5 | 90.0 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 40.0 | 10.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 40.0 | 10.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 40.0 | 10.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 9-15 | 37.5 | 37.5 | 0.0 | +1.32 | 5.5 |  |  | keep collecting (24/30) |
| rlm_quiet | spread | 9-13-1 | 40.9 | 50.0 | -9.1 | -4.33 | -18.8 |  |  | keep collecting (22/30) |
| rlm_quiet | total | 13-8 | 61.9 | 44.2 | 17.7 | +3.91 | 18.6 |  |  | keep collecting (21/30) |
| pin_move | moneyline | 19-25 | 43.2 | 48.1 | -5.0 | -6.61 | -15.0 |  |  | no edge shown yet |
| pin_move | spread | 19-25 | 43.2 | 50.0 | -6.8 | -7.31 | -16.6 |  |  | no edge shown yet |
| pin_move | total | 33-10 | 76.7 | 49.0 | 27.8 | +20.03 | 46.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 45.5 | -45.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 5-9 | 35.7 | 40.3 | -4.5 | +0.31 | 2.2 |  |  | keep collecting (14/30) |
| money_delta | spread | 9-8 | 52.9 | 50.0 | 2.9 | +0.42 | 2.5 |  |  | keep collecting (17/30) |
| money_delta | total | 9-15 | 37.5 | 44.7 | -7.2 | -6.78 | -28.3 |  |  | keep collecting (24/30) |
| pin_rlm | moneyline | 3-12 | 20.0 | 38.2 | -18.2 | -7.58 | -50.5 |  |  | keep collecting (15/30) |
| pin_rlm | spread | 4-5 | 44.4 | 50.0 | -5.6 | -1.19 | -13.2 |  |  | keep collecting (9/30) |
| pin_rlm | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| pre_move | moneyline | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 25-27 | 48.1 | 50.5 | -2.4 | -5.07 | -9.7 |  |  | no edge shown yet |
| follow_move | spread | 23-25-1 | 47.9 | 50.0 | -2.1 | -3.59 | -7.3 |  |  | no edge shown yet |
| follow_move | total | 29-12 | 70.7 | 48.6 | 22.1 | +14.52 | 35.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 18-14 | 56.2 | 48.9 | 7.4 | +2.08 | 6.5 |  |  | no edge shown yet |
| follow_move | tt_home | 18-20 | 47.4 | 49.3 | -1.9 | -3.94 | -10.4 |  |  | no edge shown yet |
| rlm | moneyline | 9-17 | 34.6 | 38.5 | -3.8 | -0.68 | -2.6 |  |  | keep collecting (26/30) |
| rlm | spread | 9-14-1 | 39.1 | 50.0 | -10.9 | -5.33 | -22.2 |  |  | keep collecting (23/30) |
| rlm | total | 14-9 | 60.9 | 44.2 | 16.7 | +3.78 | 16.4 |  |  | keep collecting (23/30) |
| rlm_ratio | moneyline | 3-10 | 23.1 | 38.5 | -15.4 | -5.58 | -42.9 |  |  | keep collecting (13/30) |
| rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| rlm_ratio | total | 4-3 | 57.1 | 43.6 | 13.5 | +0.59 | 8.5 |  |  | keep collecting (7/30) |
| money_level | moneyline | 38-17 | 69.1 | 60.2 | 8.9 | +1.21 | 2.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 25-28-1 | 47.2 | 50.0 | -2.8 | -5.59 | -10.3 |  |  | no edge shown yet |
| money_level | total | 32-23 | 58.2 | 54.7 | 3.4 | +6.12 | 11.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 17-33 | 34.0 | 45.1 | -11.1 | -13.99 | -28.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 25-23-1 | 52.1 | 50.0 | 2.1 | +0.32 | 0.7 |  |  | no edge shown yet |
| sharp_gap | total | 28-23 | 54.9 | 50.4 | 4.5 | +2.66 | 5.2 |  |  | no edge shown yet |
| money_moving | moneyline | 21-30 | 41.2 | 51.9 | -10.7 | -10.77 | -21.1 |  |  | DROP: below break-even |
| money_moving | spread | 20-29-1 | 40.8 | 50.0 | -9.2 | -10.39 | -20.8 |  |  | DROP: below break-even |
| money_moving | total | 28-24 | 53.8 | 50.7 | 3.1 | +1.36 | 2.6 |  |  | no edge shown yet |
| pin_value | moneyline | 4-14 | 22.2 | 36.4 | -14.1 | -3.03 | -16.8 |  |  | keep collecting (18/30) |
| pin_value | spread | 11-14 | 44.0 | 50.0 | -6.0 | -4.29 | -17.2 |  |  | keep collecting (25/30) |
| pin_value | total | 14-12 | 53.8 | 51.0 | 2.9 | +0.33 | 1.3 |  |  | keep collecting (26/30) |
| pin_value | tt_away | 14-21 | 40.0 | 50.9 | -10.9 | -8.85 | -25.3 |  |  | no edge shown yet |
| pin_value | tt_home | 19-17 | 52.8 | 51.3 | 1.5 | -0.95 | -2.6 |  |  | no edge shown yet |
| consensus_gap | moneyline | 20-35 | 36.4 | 36.4 | 0.0 | +1.89 | 3.4 |  |  | DROP: below break-even |
| consensus_gap | spread | 5-8-1 | 38.5 | 50.0 | -11.5 | -3.67 | -26.2 |  |  | keep collecting (13/30) |
| consensus_gap+follow_move | moneyline | 9-16 | 36.0 | 36.4 | -0.4 | +0.32 | 1.3 |  |  | keep collecting (25/30) |
| consensus_gap+rlm | moneyline | 9-15 | 37.5 | 36.4 | 1.1 | +1.32 | 5.5 |  |  | keep collecting (24/30) |
| consensus_gap+rlm_quiet | moneyline | 9-14 | 39.1 | 36.4 | 2.8 | +2.32 | 10.1 |  |  | keep collecting (23/30) |
| consensus_gap+rlm_ratio | moneyline | 3-9 | 25.0 | 36.4 | -11.4 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| consensus_gap+sharp_gap | moneyline | 10-24 | 29.4 | 36.4 | -7.0 | -7.4 | -21.8 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 9-17 | 34.6 | 38.5 | -3.8 | -0.68 | -2.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 9-15 | 37.5 | 37.5 | 0.0 | +1.32 | 5.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 3-10 | 23.1 | 38.5 | -15.4 | -5.58 | -42.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 7-13 | 35.0 | 45.9 | -10.9 | -7.44 | -37.2 |  |  | keep collecting (20/30) |
| money_level+money_moving | moneyline | 17-13 | 56.7 | 60.0 | -3.3 | -3.12 | -10.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 9-15 | 37.5 | 37.5 | 0.0 | +1.32 | 5.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-10 | 23.1 | 38.5 | -15.4 | -5.58 | -42.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-11 | 21.4 | 40.3 | -18.8 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| rlm_quiet+rlm_ratio | moneyline | 3-8 | 27.3 | 36.4 | -9.1 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | moneyline | 3-9 | 25.0 | 38.6 | -13.6 | -4.58 | -38.2 |  |  | keep collecting (12/30) |
| rlm_ratio+sharp_gap | moneyline | 3-10 | 23.1 | 38.5 | -15.4 | -5.58 | -42.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 8-17 | 32.0 | 36.4 | -4.4 | -2.44 | -9.8 |  |  | keep collecting (25/30) |
| follow_move+pin_move | moneyline | 18-19 | 48.6 | 48.9 | -0.2 | -1.02 | -2.8 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 10-9 | 52.6 | 56.5 | -3.8 | -1.71 | -9.0 |  |  | keep collecting (19/30) |
| money_moving+sharp_gap | moneyline | 10-23 | 30.3 | 47.9 | -17.6 | -11.79 | -35.7 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+rlm | moneyline | 8-13 | 38.1 | 39.0 | -0.9 | +1.56 | 7.4 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | moneyline | 8-11 | 42.1 | 37.8 | 4.3 | +3.56 | 18.7 |  |  | keep collecting (19/30) |
| consensus_gap+money_delta | moneyline | 5-7 | 41.7 | 36.4 | 5.3 | +2.31 | 19.3 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 6-16 | 27.3 | 36.4 | -9.1 | -2.89 | -13.1 |  |  | keep collecting (22/30) |
| consensus_gap+pin_rlm | moneyline | 3-11 | 21.4 | 36.4 | -14.9 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| consensus_gap+pin_value | moneyline | 4-14 | 22.2 | 36.4 | -14.1 | -3.03 | -16.8 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 5-8 | 38.5 | 40.6 | -2.1 | +1.31 | 10.1 |  |  | keep collecting (13/30) |
| money_delta+pin_move | moneyline | 2-6 | 25.0 | 43.2 | -18.2 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+pin_rlm | moneyline | 2-6 | 25.0 | 39.8 | -14.8 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 5-9 | 35.7 | 40.3 | -4.5 | +0.31 | 2.2 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 6-13 | 31.6 | 49.3 | -17.7 | -8.18 | -43.1 |  |  | keep collecting (19/30) |
| money_moving+pin_rlm | moneyline | 2-7 | 22.2 | 39.4 | -17.2 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_moving+pin_value | moneyline | 1-8 | 11.1 | 36.4 | -25.3 | -4.2 | -46.7 |  |  | keep collecting (9/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-11 | 21.4 | 38.3 | -16.9 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| pin_move+pin_value | moneyline | 1-9 | 10.0 | 36.4 | -26.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 6-14 | 30.0 | 44.5 | -14.5 | -8.63 | -43.2 |  |  | keep collecting (20/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 36.4 | -36.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 36.4 | -36.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 3-12 | 20.0 | 38.2 | -18.2 | -7.58 | -50.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-10 | 0.0 | 36.4 | -36.4 | -10.0 | -100.0 |  |  | keep collecting (10/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 16-8 | 66.7 | 61.4 | 5.3 | -2.39 | -10.0 |  |  | keep collecting (24/30) |
| follow_move+money_moving | moneyline | 8-14 | 36.4 | 52.5 | -16.1 | -8.47 | -38.5 |  |  | keep collecting (22/30) |
| money_level+pin_move | moneyline | 11-6 | 64.7 | 60.4 | 4.3 | -2.17 | -12.8 |  |  | keep collecting (17/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 36.4 | 35.1 | +5.02 | 71.7 |  |  | keep collecting (7/30) |
| follow_move+pin_value | moneyline | 1-6 | 14.3 | 36.4 | -22.1 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 36.4 | 13.6 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-5 | 16.7 | 36.4 | -19.7 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | moneyline | 1-5 | 16.7 | 36.4 | -19.7 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | moneyline | 3-8 | 27.3 | 38.8 | -11.6 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | moneyline | 3-8 | 27.3 | 38.8 | -11.6 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | moneyline | 3-8 | 27.3 | 38.8 | -11.6 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | moneyline | 3-6 | 33.3 | 36.4 | -3.0 | -1.58 | -17.6 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | moneyline | 3-8 | 27.3 | 38.8 | -11.6 | -3.58 | -32.5 |  |  | keep collecting (11/30) |
| money_moving+rlm | moneyline | 2-8 | 20.0 | 41.8 | -21.8 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_moving+rlm_quiet | moneyline | 2-6 | 25.0 | 39.8 | -14.8 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | moneyline | 2-6 | 25.0 | 39.8 | -14.8 | -2.9 | -36.3 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | moneyline | 0-3 | 0.0 | 36.4 | -36.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 2-5 | 28.6 | 44.2 | -15.6 | -1.9 | -27.1 |  |  | keep collecting (7/30) |
| money_delta+rlm | moneyline | 2-5 | 28.6 | 44.2 | -15.6 | -1.9 | -27.1 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | moneyline | 2-4 | 33.3 | 40.9 | -7.6 | -0.9 | -15.0 |  |  | keep collecting (6/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 36.4 | 30.3 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-3 | 40.0 | 41.8 | -1.8 | +0.1 | 2.0 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 36.4 | -36.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 8-9 | 47.1 | 50.0 | -2.9 | -1.73 | -10.2 |  |  | keep collecting (17/30) |
| follow_move+money_moving | spread | 10-16-1 | 38.5 | 50.0 | -11.5 | -6.66 | -24.7 |  |  | keep collecting (26/30) |
| money_level+money_moving | spread | 8-14 | 36.4 | 50.0 | -13.6 | -6.8 | -30.9 |  |  | keep collecting (22/30) |
| pin_value+sharp_gap | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.45 | -5.6 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 17-20 | 45.9 | 50.0 | -4.1 | -4.26 | -11.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| follow_move+rlm | spread | 9-14-1 | 39.1 | 50.0 | -10.9 | -5.33 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-13-1 | 40.9 | 50.0 | -9.1 | -4.33 | -18.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-13 | 50.0 | 50.0 | 0.0 | -0.92 | -3.5 |  |  | keep collecting (26/30) |
| money_moving+pin_move | spread | 10-16 | 38.5 | 50.0 | -11.5 | -6.55 | -25.2 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | spread | 4-5 | 44.4 | 50.0 | -5.6 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-10-1 | 33.3 | 50.0 | -16.7 | -5.24 | -32.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | spread | 5-9-1 | 35.7 | 50.0 | -14.3 | -4.24 | -28.2 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 15-18 | 45.5 | 50.0 | -4.5 | -4.16 | -12.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-5 | 44.4 | 50.0 | -5.6 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 7-13 | 35.0 | 50.0 | -15.0 | -6.37 | -31.9 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | spread | 7-12 | 36.8 | 50.0 | -13.2 | -5.37 | -28.3 |  |  | keep collecting (19/30) |
| pin_move+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 13-14 | 48.1 | 50.0 | -1.9 | -1.89 | -7.0 |  |  | keep collecting (27/30) |
| pin_rlm+rlm | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_quiet | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 4-5 | 44.4 | 50.0 | -5.6 | -1.19 | -13.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 9-13-1 | 40.9 | 50.0 | -9.1 | -4.33 | -18.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-7 | 46.2 | 50.0 | -3.8 | -1.28 | -9.9 |  |  | keep collecting (13/30) |
| rlm_quiet+rlm_ratio | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 6-6 | 50.0 | 50.0 | 0.0 | -0.28 | -2.4 |  |  | keep collecting (12/30) |
| rlm_ratio+sharp_gap | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.19 | -17.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 10-13-1 | 43.5 | 50.0 | -6.5 | -3.9 | -16.3 |  |  | keep collecting (23/30) |
| pin_move+pin_value | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.37 | -37.4 |  |  | keep collecting (9/30) |
| money_level+pin_value | spread | 9-11 | 45.0 | 50.0 | -5.0 | -3.15 | -15.8 |  |  | keep collecting (20/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 7-8 | 46.7 | 50.0 | -3.3 | -1.62 | -10.8 |  |  | keep collecting (15/30) |
| consensus_gap+money_level | spread | 4-8-1 | 33.3 | 50.0 | -16.7 | -4.53 | -34.8 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-3 | 50.0 | 50.0 | 0.0 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.0 | -25.0 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 7-7 | 50.0 | 50.0 | 0.0 | -0.36 | -2.6 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | spread | 6-4 | 60.0 | 50.0 | 10.0 | +1.64 | 16.4 |  |  | keep collecting (10/30) |
| follow_move+money_delta | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| money_delta+pin_move | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| money_delta+pin_rlm | spread | 3-2 | 60.0 | 50.0 | 10.0 | +0.9 | 18.1 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.1 | -2.4 |  |  | keep collecting (4/30) |
| follow_move+pin_value | spread | 3-2 | 60.0 | 50.0 | 10.0 | +0.64 | 12.7 |  |  | keep collecting (5/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 16-4 | 80.0 | 49.4 | 30.6 | +10.42 | 52.1 |  |  | keep collecting (20/30) |
| money_moving+sharp_gap | total | 19-13 | 59.4 | 50.8 | 8.6 | +4.24 | 13.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 17-7 | 70.8 | 48.9 | 21.9 | +8.43 | 35.1 |  |  | keep collecting (24/30) |
| follow_move+money_level | total | 16-3 | 84.2 | 53.7 | 30.5 | +11.61 | 61.1 |  |  | keep collecting (19/30) |
| follow_move+pin_move | total | 27-9 | 75.0 | 48.9 | 26.1 | +15.7 | 43.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 17-7 | 70.8 | 48.4 | 22.4 | +8.47 | 35.3 |  |  | keep collecting (24/30) |
| money_level+pin_move | total | 16-3 | 84.2 | 53.7 | 30.5 | +11.57 | 60.9 |  |  | keep collecting (19/30) |
| money_level+sharp_gap | total | 18-11 | 62.1 | 54.6 | 7.5 | +5.45 | 18.8 |  |  | keep collecting (29/30) |
| follow_move+money_delta | total | 6-2 | 75.0 | 43.6 | 31.4 | +3.45 | 43.1 |  |  | keep collecting (8/30) |
| follow_move+rlm | total | 14-9 | 60.9 | 44.2 | 16.7 | +3.78 | 16.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-8 | 61.9 | 44.2 | 17.7 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 7-2 | 77.8 | 43.6 | 34.1 | +4.31 | 47.9 |  |  | keep collecting (9/30) |
| money_delta+rlm | total | 6-2 | 75.0 | 43.6 | 31.4 | +3.45 | 43.1 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 43.6 | 27.8 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | total | 7-8 | 46.7 | 44.5 | 2.2 | -1.55 | -10.3 |  |  | keep collecting (15/30) |
| money_level+money_moving | total | 17-10 | 63.0 | 55.4 | 7.5 | +5.36 | 19.8 |  |  | keep collecting (27/30) |
| pin_move+rlm | total | 13-6 | 68.4 | 44.3 | 24.1 | +5.87 | 30.9 |  |  | keep collecting (19/30) |
| pin_move+rlm_quiet | total | 12-5 | 70.6 | 44.4 | 26.2 | +6.0 | 35.3 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | total | 13-8 | 61.9 | 44.2 | 17.7 | +3.91 | 18.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 8-5 | 61.5 | 43.6 | 17.9 | +2.26 | 17.4 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | total | 7-4 | 63.6 | 43.6 | 20.0 | +2.39 | 21.7 |  |  | keep collecting (11/30) |
| money_level+pin_value | total | 8-6 | 57.1 | 55.5 | 1.7 | +1.03 | 7.4 |  |  | keep collecting (14/30) |
| money_moving+pin_value | total | 7-7 | 50.0 | 51.8 | -1.8 | -0.8 | -5.7 |  |  | keep collecting (14/30) |
| pin_move+pin_value | total | 12-3 | 80.0 | 50.4 | 29.6 | +7.63 | 50.8 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.53 | -5.3 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 12-4 | 75.0 | 48.4 | 26.6 | +6.91 | 43.2 |  |  | keep collecting (16/30) |
| money_delta+money_moving | total | 8-10 | 44.4 | 45.1 | -0.6 | -2.69 | -14.9 |  |  | keep collecting (18/30) |
| money_moving+rlm | total | 7-2 | 77.8 | 43.6 | 34.1 | +4.32 | 48.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 6-1 | 85.7 | 43.6 | 42.1 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+pin_value | total | 8-3 | 72.7 | 50.6 | 22.1 | +4.11 | 37.4 |  |  | keep collecting (11/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 43.6 | 31.4 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 43.6 | 31.4 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-5 | 28.6 | 45.5 | -16.9 | -3.23 | -46.1 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-3 | 57.1 | 43.6 | 13.5 | +0.59 | 8.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 43.6 | 36.4 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_moving+rlm_ratio | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| pin_move+pin_rlm | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 43.6 | 31.4 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-2 | 66.7 | 43.6 | 23.0 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 4-3 | 57.1 | 43.6 | 13.5 | +0.59 | 8.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-2 | 60.0 | 43.6 | 16.4 | +0.72 | 14.4 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | total | 4-3 | 57.1 | 43.6 | 13.5 | +0.59 | 8.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 3-0 | 100.0 | 43.6 | 56.4 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_delta+rlm_ratio | total | 3-1 | 75.0 | 43.6 | 31.4 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 43.6 | 56.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 45.5 | -45.5 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 54.5 | 45.5 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 8-12 | 40.0 | 46.6 | -6.6 | -4.76 | -23.8 | 0.07 | 30.0 | keep collecting (20/30) |
| pin_move | both | 47-40 | 54.0 | 53.3 | 0.8 | +3.61 | 4.1 | 0.5 | 46.0 | no edge shown yet |
| pin_rlm | both | 6-10 | 37.5 | 30.5 | 7.0 | +1.75 | 10.9 | -0.07 | 62.5 | keep collecting (16/30) |
| pre_move | both | 24-46 | 34.3 | 35.7 | -1.4 | -12.63 | -18.0 | -0.19 | 45.7 | DROP: below break-even |
| follow_move | both | 35-32-1 | 52.2 | 51.1 | 1.2 | -0.26 | -0.4 | -0.27 | 23.5 | no edge shown yet |
| rlm | both | 8-12 | 40.0 | 45.3 | -5.3 | -4.66 | -23.3 | 0.03 | 30.0 | keep collecting (20/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 167-99-1 | 62.8 | 58.4 | 4.4 | +20.26 | 7.6 | -0.23 | 34.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 137-113 | 54.8 | 48.7 | 6.1 | +13.8 | 5.5 | 0.1 | 41.6 | no edge shown yet |
| money_moving | both | 28-23 | 54.9 | 51.7 | 3.2 | +1.13 | 2.2 | -0.35 | 35.3 | no edge shown yet |
| pin_value | both | 71-74 | 49.0 | 48.0 | 1.0 | -4.85 | -3.3 | 0.37 | 40.0 | no edge shown yet |
| book_lag | both | 13-8 | 61.9 | 46.4 | 15.5 | +7.3 | 34.7 | -1.26 | 42.9 | keep collecting (21/30) |
| consensus_gap | both | 44-74-1 | 37.3 | 35.6 | 1.7 | -13.72 | -11.5 | 0.54 | 52.1 | DROP: below break-even |
| follow_move+rlm | both | 8-12 | 40.0 | 45.3 | -5.3 | -4.66 | -23.3 | 0.03 | 30.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 8-12 | 40.0 | 46.6 | -6.6 | -4.76 | -23.8 | 0.07 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 19-13 | 59.4 | 52.5 | 6.9 | +4.36 | 13.6 | -0.09 | 28.1 | no edge shown yet |
| rlm+rlm_quiet | both | 7-11 | 38.9 | 45.5 | -6.6 | -4.59 | -25.5 | 0.06 | 27.8 | keep collecting (18/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.6 | 3.4 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-2 | 50.0 | 46.6 | 3.4 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 21-13 | 61.8 | 54.1 | 7.7 | +5.44 | 16.0 | 0.0 | 29.4 | no edge shown yet |
| money_level+sharp_gap | both | 95-52 | 64.6 | 56.0 | 8.6 | +24.29 | 16.5 | -0.06 | 36.7 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 26-23 | 53.1 | 46.7 | 6.4 | +3.27 | 6.7 | 0.5 | 44.9 | no edge shown yet |
| consensus_gap+pin_value | both | 11-17 | 39.3 | 39.3 | -0.0 | +0.04 | 0.1 | 1.33 | 53.6 | keep collecting (28/30) |
| money_level+pre_move | both | 4-4 | 50.0 | 43.4 | 6.6 | -0.11 | -1.4 | -0.77 | 25.0 | keep collecting (8/30) |
| pre_move+sharp_gap | both | 24-46 | 34.3 | 35.7 | -1.4 | -12.63 | -18.0 | -0.19 | 45.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-2 | 80.0 | 54.0 | 26.0 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 49.9 | 0.1 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 16-5-1 | 76.2 | 51.6 | 24.6 | +8.46 | 38.5 | 1.03 | 54.5 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 30-40 | 42.9 | 35.4 | 7.4 | -1.35 | -1.9 | 0.62 | 57.1 | DROP: below break-even |
| follow_move+money_level | both | 22-15-1 | 59.5 | 54.5 | 5.0 | +5.03 | 13.2 | -0.4 | 23.7 | no edge shown yet |
| consensus_gap+pre_move | both | 13-30 | 30.2 | 29.6 | 0.6 | -6.86 | -16.0 | -0.12 | 51.2 | DROP: below break-even |
| follow_move+money_moving | both | 7-4 | 63.6 | 54.3 | 9.3 | +2.02 | 18.4 | -0.37 | 27.3 | keep collecting (11/30) |
| money_level+money_moving | both | 17-11 | 60.7 | 57.2 | 3.5 | +2.8 | 10.0 | -0.56 | 35.7 | keep collecting (28/30) |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.7 | 3.6 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 16-10 | 61.5 | 51.4 | 10.1 | +4.13 | 15.9 | -0.22 | 38.5 | keep collecting (26/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 10-8 | 55.6 | 49.2 | 6.4 | +5.73 | 31.8 | 1.09 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_move | both | 9-8 | 52.9 | 36.8 | 16.2 | +8.61 | 50.7 | 1.9 | 70.6 | keep collecting (17/30) |
| pin_move+sharp_gap | both | 26-14 | 65.0 | 52.7 | 12.3 | +13.39 | 33.5 | 0.28 | 52.5 | PROMOTE: beats break-even and its own base rate |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.8 | 27.9 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 32-18 | 64.0 | 61.2 | 2.8 | +3.52 | 7.0 | 0.32 | 44.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 3-4 | 42.9 | 54.8 | -12.0 | -1.32 | -18.8 | -0.94 | 28.6 | keep collecting (7/30) |
| consensus_gap+pin_rlm | both | 5-10 | 33.3 | 29.6 | 3.7 | +0.8 | 5.3 | -0.14 | 60.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 6-10 | 37.5 | 30.5 | 7.0 | +1.75 | 10.9 | -0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-10 | 37.5 | 30.5 | 7.0 | +1.75 | 10.9 | -0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-3 | 70.0 | 56.7 | 13.3 | +2.97 | 29.7 | -0.19 | 40.0 | keep collecting (10/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.3 | 28.7 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-2 | 83.3 | 45.4 | 37.9 | +8.45 | 70.4 | -1.22 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.6 | 28.4 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 56.7 | 43.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-13 | 23.5 | 35.8 | -12.3 | -6.09 | -35.8 | 1.17 | 64.7 | keep collecting (17/30) |
| consensus_gap+money_moving | both | 3-3 | 50.0 | 38.7 | 11.3 | -0.19 | -3.1 | 1.02 | 66.7 | keep collecting (6/30) |
| money_moving+pre_move | both | 3-3 | 50.0 | 39.8 | 10.2 | -0.1 | -1.6 | 0.98 | 66.7 | keep collecting (6/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.6 | -9.6 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.6 | 70.4 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 34.1 | 65.9 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.6 | 70.4 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 9-10 | 47.4 | 54.6 | -7.2 | -1.72 | -9.1 | -0.58 | 10.5 | keep collecting (19/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.3 | 23.4 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 31.5 | 31.0 | +7.67 | 95.9 | 0.82 | 75.0 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 31.5 | 31.0 | +7.67 | 95.9 | 0.82 | 75.0 | keep collecting (8/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.0 | 46.0 | +4.19 | 83.7 | -0.38 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.3 | 48.7 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.3 | 56.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.3 | 56.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.3 | 56.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 8-11 | 42.1 | 47.5 | -5.4 | -3.76 | -19.8 | 0.05 | 26.3 | keep collecting (19/30) |
| pin_move | moneyline | 22-15 | 59.5 | 56.1 | 3.4 | +5.93 | 16.0 | 1.19 | 59.5 | no edge shown yet |
| pin_move | spread | 15-11 | 57.7 | 53.1 | 4.6 | +2.62 | 10.1 | -0.21 | 26.9 | keep collecting (26/30) |
| pin_move | total | 10-14 | 41.7 | 49.1 | -7.5 | -4.94 | -20.6 | 0.21 | 45.8 | keep collecting (24/30) |
| pin_rlm | moneyline | 5-10 | 33.3 | 29.6 | 3.7 | +0.8 | 5.3 | -0.14 | 60.0 | keep collecting (15/30) |
| pin_rlm | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 14-30 | 31.8 | 29.6 | 2.2 | -5.66 | -12.9 | -0.4 | 50.0 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 8-13 | 38.1 | 45.4 | -7.3 | -5.75 | -27.4 | 0.33 | 42.9 | keep collecting (21/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 34-30-1 | 53.1 | 51.0 | 2.1 | +1.18 | 1.8 | -0.2 | 23.1 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 8-11 | 42.1 | 46.1 | -4.0 | -3.66 | -19.3 | 0.0 | 26.3 | keep collecting (19/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 65-24 | 73.0 | 68.6 | 4.5 | +2.52 | 2.8 | -0.25 | 42.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 54-33-1 | 62.1 | 53.0 | 9.1 | +15.92 | 18.1 | -0.08 | 28.4 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 48-42 | 53.3 | 53.5 | -0.2 | +1.82 | 2.0 | -0.36 | 31.1 | no edge shown yet |
| sharp_gap | moneyline | 39-44 | 47.0 | 43.9 | 3.1 | -5.58 | -6.7 | 0.13 | 49.4 | no edge shown yet |
| sharp_gap | spread | 48-34 | 58.5 | 51.6 | 6.9 | +9.0 | 11.0 | -0.01 | 34.1 | no edge shown yet |
| sharp_gap | total | 50-35 | 58.8 | 50.5 | 8.3 | +10.38 | 12.2 | 0.18 | 41.2 | no edge shown yet |
| money_moving | moneyline | 5-5 | 50.0 | 54.1 | -4.1 | -1.9 | -19.0 | -0.22 | 50.0 | keep collecting (10/30) |
| money_moving | spread | 13-9 | 59.1 | 51.8 | 7.3 | +2.83 | 12.8 | -0.11 | 36.4 | keep collecting (22/30) |
| money_moving | total | 10-9 | 52.6 | 50.3 | 2.4 | +0.21 | 1.1 | -0.68 | 26.3 | keep collecting (19/30) |
| pin_value | moneyline | 3-14 | 17.6 | 29.6 | -11.9 | -3.7 | -21.8 | 1.98 | 64.7 | keep collecting (17/30) |
| pin_value | spread | 24-9 | 72.7 | 53.0 | 19.7 | +11.99 | 36.3 | 0.2 | 33.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 13-21 | 38.2 | 48.5 | -10.3 | -9.47 | -27.9 | 0.09 | 35.3 | DROP: below break-even |
| pin_value | tt_away | 14-12 | 53.8 | 50.2 | 3.7 | -0.28 | -1.1 | 0.19 | 34.6 | keep collecting (26/30) |
| pin_value | tt_home | 17-18 | 48.6 | 50.1 | -1.5 | -3.38 | -9.7 | 0.14 | 42.9 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 39.8 | 18.5 | +5.05 | 42.0 | -2.21 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 6-3 | 66.7 | 55.2 | 11.5 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 28-62 | 31.1 | 31.0 | 0.2 | -15.33 | -17.0 | 0.63 | 54.4 | DROP: below break-even |
| consensus_gap | spread | 16-12-1 | 57.1 | 50.5 | 6.7 | +1.61 | 5.6 | 0.24 | 44.8 | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 24-9 | 72.7 | 65.5 | 7.3 | +3.0 | 9.1 | -0.09 | 45.5 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 13-30 | 30.2 | 29.6 | 0.6 | -6.86 | -16.0 | -0.12 | 51.2 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 19-36 | 34.5 | 31.1 | 3.5 | -6.68 | -12.1 | 0.58 | 54.5 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 14-30 | 31.8 | 29.6 | 2.2 | -5.66 | -12.9 | -0.4 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-7 | 50.0 | 32.5 | 17.5 | +7.88 | 56.3 | 2.02 | 64.3 | keep collecting (14/30) |
| money_level+money_moving | moneyline | 4-1 | 80.0 | 70.4 | 9.6 | +1.02 | 20.3 | -0.54 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | moneyline | 12-8 | 60.0 | 52.0 | 8.0 | +6.82 | 34.1 | 0.43 | 55.0 | keep collecting (20/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.4 | 29.6 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.4 | 29.6 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 47.1 | 24.3 | +2.1 | 30.0 | 2.66 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 3-13 | 18.8 | 29.6 | -10.8 | -2.7 | -16.9 | 1.98 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 5-10 | 33.3 | 29.6 | 3.7 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-1 | 50.0 | 29.6 | 20.4 | +0.24 | 12.0 | -3.6 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 5-10 | 33.3 | 29.6 | 3.7 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-10 | 33.3 | 29.6 | 3.7 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 43.2 | 23.5 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 1-9 | 10.0 | 29.6 | -19.6 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 1-2 | 33.3 | 29.6 | 3.7 | -0.92 | -30.7 | 1.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.6 | -29.6 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 29.6 | 20.4 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.6 | -9.6 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 15-7 | 68.2 | 70.4 | -2.2 | -0.95 | -4.3 | 1.2 | 59.1 | keep collecting (22/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.6 | 32.9 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.6 | 70.4 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.6 | 70.4 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.6 | 70.4 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.6 | 70.4 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.6 | 70.4 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 29.6 | 27.6 | +6.72 | 96.0 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 29.6 | 27.6 | +6.72 | 96.0 | 0.8 | 71.4 | keep collecting (7/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.8 | 9.9 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.6 | 70.4 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 29.6 | 37.1 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 0-1 | 0.0 | 70.4 | -70.4 | -1.0 | -100.0 | 0.4 | 100.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 8-11 | 42.1 | 46.1 | -4.0 | -3.66 | -19.3 | 0.0 | 26.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 8-11 | 42.1 | 47.5 | -5.4 | -3.76 | -19.8 | 0.05 | 26.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-13 | 59.4 | 52.5 | 6.9 | +4.36 | 13.6 | -0.09 | 28.1 | no edge shown yet |
| rlm+rlm_quiet | spread | 7-10 | 41.2 | 46.5 | -5.3 | -3.59 | -21.1 | 0.03 | 23.5 | keep collecting (17/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.6 | 3.4 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-2 | 50.0 | 46.6 | 3.4 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.5 | 4.5 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 52.2 | 14.4 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 38-21 | 64.4 | 53.3 | 11.1 | +13.27 | 22.5 | -0.01 | 32.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-2 | 80.0 | 54.0 | 26.0 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| pin_value+sharp_gap | spread | 16-4 | 80.0 | 53.4 | 26.6 | +10.04 | 50.2 | 0.17 | 35.0 | keep collecting (20/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 56.7 | 10.0 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 11-3-1 | 78.6 | 53.8 | 24.7 | +6.36 | 42.4 | 0.27 | 46.7 | keep collecting (14/30) |
| consensus_gap+sharp_gap | spread | 11-4 | 73.3 | 51.3 | 22.0 | +5.34 | 35.6 | 0.73 | 66.7 | keep collecting (15/30) |
| follow_move+money_level | spread | 21-14-1 | 60.0 | 54.0 | 6.0 | +5.46 | 15.2 | -0.25 | 25.0 | no edge shown yet |
| money_level+pin_value | spread | 17-5 | 77.3 | 54.9 | 22.4 | +9.9 | 45.0 | 0.32 | 36.4 | keep collecting (22/30) |
| follow_move+money_moving | spread | 6-4 | 60.0 | 52.7 | 7.3 | +1.46 | 14.6 | -0.1 | 30.0 | keep collecting (10/30) |
| money_level+money_moving | spread | 7-5 | 58.3 | 54.5 | 3.9 | +1.35 | 11.2 | -0.33 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.4 | 21.6 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 7-4 | 63.6 | 54.3 | 9.4 | +2.28 | 20.7 | -0.27 | 36.4 | keep collecting (11/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.2 | 14.4 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.8 | 18.9 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 11-8 | 57.9 | 54.6 | 3.3 | +2.02 | 10.6 | -0.34 | 26.3 | keep collecting (19/30) |
| money_moving+pin_move | spread | 3-1 | 75.0 | 53.4 | 21.6 | +1.68 | 42.1 | -0.5 | 25.0 | keep collecting (4/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 56.7 | 14.7 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.7 | 18.3 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 56.7 | 14.7 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.6 | 28.4 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 56.7 | 43.3 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 9-10 | 47.4 | 54.6 | -7.2 | -1.72 | -9.1 | -0.58 | 10.5 | keep collecting (19/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 56.7 | 14.7 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 8-4 | 66.7 | 55.6 | 11.1 | +3.2 | 26.7 | -0.38 | 33.3 | keep collecting (12/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.3 | 23.4 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| pin_move+rlm_quiet | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.18 | -4.5 | -0.5 | 0.0 | keep collecting (4/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.7 | 43.3 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.7 | 43.3 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 56.7 | 10.0 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.8 | 18.9 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.3 | -43.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.7 | 43.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 4-8 | 33.3 | 52.6 | -19.2 | -4.46 | -37.2 | -0.58 | 16.7 | keep collecting (12/30) |
| money_level+sharp_gap | total | 33-22 | 60.0 | 53.2 | 6.8 | +8.02 | 14.6 | -0.11 | 36.4 | no edge shown yet |
| pin_value+sharp_gap | total | 9-10 | 47.4 | 48.7 | -1.3 | -2.07 | -10.9 | 0.16 | 42.1 | keep collecting (19/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.3 | -15.0 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 8-13 | 38.1 | 45.4 | -7.3 | -5.75 | -27.4 | 0.33 | 42.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.35 | -29.4 | 0.38 | 37.5 | keep collecting (8/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 6-5 | 54.5 | 54.2 | 0.4 | +0.44 | 4.0 | -0.82 | 27.3 | keep collecting (11/30) |
| money_moving+sharp_gap | total | 7-5 | 58.3 | 50.9 | 7.5 | +1.39 | 11.6 | -0.5 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.3 | -15.0 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 6-3 | 66.7 | 52.8 | 13.8 | +2.46 | 27.3 | -0.44 | 44.4 | keep collecting (9/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.9 | 5.1 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.9 | 5.1 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-64-1 | 36.6 | 40.1 | -3.5 | -20.69 | -20.3 |  |  | DROP: below break-even |
| pin_move | both | 110-95 | 53.7 | 49.5 | 4.1 | +1.7 | 0.8 |  |  | no edge shown yet |
| money_delta | both | 34-58 | 37.0 | 42.2 | -5.3 | -20.07 | -21.8 |  |  | DROP: below break-even |
| pin_rlm | both | 16-29 | 35.6 | 37.5 | -2.0 | -12.25 | -27.2 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 39.9 | -13.3 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 174-163-1 | 51.6 | 49.9 | 1.7 | -10.38 | -3.1 |  |  | no edge shown yet |
| rlm | both | 41-72-1 | 36.3 | 40.4 | -4.1 | -24.01 | -21.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 16-31 | 34.0 | 38.4 | -4.4 | -13.35 | -28.4 |  |  | DROP: below break-even |
| money_level | both | 178-111-1 | 61.6 | 57.8 | 3.8 | +18.9 | 6.5 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 129-145-1 | 47.1 | 48.6 | -1.5 | -26.68 | -9.7 |  |  | DROP: below break-even |
| money_moving | both | 108-141-1 | 43.4 | 49.1 | -5.7 | -44.42 | -17.8 |  |  | DROP: below break-even |
| pin_value | both | 123-123 | 50.0 | 48.5 | 1.5 | -9.31 | -3.8 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 59.0 | 24.3 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 43-76-1 | 36.1 | 35.0 | 1.2 | -14.44 | -12.0 |  |  | DROP: below break-even |
| follow_move+rlm | both | 41-72-1 | 36.3 | 40.4 | -4.1 | -24.01 | -21.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 37-64-1 | 36.6 | 40.1 | -3.5 | -20.69 | -20.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 16-31 | 34.0 | 38.4 | -4.4 | -13.35 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 62-62 | 50.0 | 48.4 | 1.6 | -7.24 | -5.8 |  |  | no edge shown yet |
| money_level+pin_value | both | 34-24 | 58.6 | 53.3 | 5.3 | +5.86 | 10.1 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 37-63-1 | 37.0 | 39.9 | -2.9 | -19.69 | -19.5 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 16-31 | 34.0 | 38.4 | -4.4 | -13.35 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 24-42 | 36.4 | 41.3 | -4.9 | -16.9 | -25.6 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 12-24 | 33.3 | 37.2 | -3.8 | -11.03 | -30.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 20-33 | 37.7 | 40.6 | -2.9 | -12.58 | -23.7 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 16-31 | 34.0 | 38.4 | -4.4 | -13.35 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 80-59-1 | 57.6 | 56.2 | 1.4 | +5.52 | 3.9 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 16-11-1 | 59.3 | 47.7 | 11.6 | +5.35 | 19.1 |  |  | keep collecting (27/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 39.9 | -13.3 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 71-35 | 67.0 | 59.1 | 7.8 | +14.16 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 65.8 | 0.8 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.6 | -12.9 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 20-42-1 | 32.3 | 33.5 | -1.3 | -13.35 | -21.2 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 25-18 | 58.1 | 47.4 | 10.7 | +6.42 | 14.9 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-12 | 33.3 | 38.5 | -5.1 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 6-12 | 33.3 | 38.5 | -5.1 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.7 | -1.4 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 26-31 | 45.6 | 45.9 | -0.3 | -8.62 | -15.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 17-31 | 35.4 | 32.7 | 2.7 | -5.59 | -11.6 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 13-30 | 30.2 | 30.2 | 0.0 | -7.88 | -18.3 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 11-28 | 28.2 | 30.3 | -2.1 | -8.78 | -22.5 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-24 | 29.4 | 34.8 | -5.4 | -7.86 | -23.1 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.3 | 56.7 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 13-35 | 27.1 | 32.4 | -5.3 | -13.62 | -28.4 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-31 | 40.4 | 45.9 | -5.5 | -10.05 | -19.3 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 1-5 | 16.7 | 39.0 | -22.3 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 71-93 | 43.3 | 48.0 | -4.7 | -26.29 | -16.0 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 47-63-1 | 42.7 | 49.0 | -6.2 | -22.18 | -20.0 |  |  | DROP: below break-even |
| money_moving+rlm | both | 20-42-1 | 32.3 | 41.2 | -8.9 | -20.99 | -33.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 16-33-1 | 32.7 | 40.5 | -7.9 | -16.67 | -33.3 |  |  | DROP: below break-even |
| money_level+money_moving | both | 68-52 | 56.7 | 57.4 | -0.7 | +0.69 | 0.6 |  |  | no edge shown yet |
| money_level+pin_move | both | 60-27 | 69.0 | 58.6 | 10.3 | +15.52 | 17.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 52-56 | 48.1 | 48.5 | -0.3 | -10.67 | -9.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 28-28 | 50.0 | 45.9 | 4.1 | -0.87 | -1.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 57-56 | 50.4 | 47.9 | 2.5 | -5.34 | -4.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 14-27 | 34.1 | 32.9 | 1.2 | -6.07 | -14.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 9-12 | 42.9 | 29.6 | 13.3 | +2.91 | 13.9 |  |  | keep collecting (21/30) |
| consensus_gap+pin_rlm | both | 5-17 | 22.7 | 29.6 | -6.9 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | both | 6-15 | 28.6 | 29.6 | -1.0 | -6.44 | -30.7 |  |  | keep collecting (21/30) |
| follow_move+money_delta | both | 16-26 | 38.1 | 41.8 | -3.7 | -8.59 | -20.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 15-24 | 38.5 | 38.1 | 0.4 | -8.25 | -21.1 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-6 | 53.8 | 40.1 | 13.8 | +2.74 | 21.1 |  |  | keep collecting (13/30) |
| money_delta+money_moving | both | 31-48 | 39.2 | 42.1 | -2.9 | -12.75 | -16.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 12-16 | 42.9 | 38.2 | 4.6 | -3.22 | -11.5 |  |  | keep collecting (28/30) |
| money_delta+rlm | both | 15-24 | 38.5 | 41.6 | -3.2 | -7.59 | -19.5 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 12-16 | 42.9 | 38.8 | 4.1 | -2.32 | -8.3 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | both | 28-43 | 39.4 | 41.5 | -2.1 | -10.57 | -14.9 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.8 | -20.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 15-23 | 39.5 | 38.6 | 0.9 | -7.57 | -19.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 15-24 | 38.5 | 38.8 | -0.3 | -7.67 | -19.7 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 15-24 | 38.5 | 38.1 | 0.4 | -8.25 | -21.1 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 15-24 | 38.5 | 38.1 | 0.4 | -8.25 | -21.1 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 16-29 | 35.6 | 37.5 | -2.0 | -12.25 | -27.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 94-77 | 55.0 | 49.9 | 5.0 | +5.77 | 3.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 32-46 | 41.0 | 40.9 | 0.2 | -8.27 | -10.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 18-25 | 41.9 | 42.8 | -1.0 | -6.79 | -15.8 |  |  | no edge shown yet |
| money_delta+pin_value | both | 3-13 | 18.8 | 41.3 | -22.5 | -10.4 | -65.0 |  |  | keep collecting (16/30) |
| money_delta+rlm_quiet | both | 11-16 | 40.7 | 40.8 | -0.0 | -4.27 | -15.8 |  |  | keep collecting (27/30) |
| pin_move+pin_rlm | both | 16-26 | 38.1 | 38.1 | -0.0 | -9.25 | -22.0 |  |  | DROP: below break-even |
| pin_move+rlm | both | 35-52 | 40.2 | 41.3 | -1.1 | -11.49 | -13.2 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 15-22 | 40.5 | 38.5 | 2.0 | -6.25 | -16.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 2-10 | 16.7 | 34.6 | -17.9 | -8.26 | -68.8 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | both | 12-18 | 40.0 | 36.4 | 3.6 | -5.03 | -16.8 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 2-6 | 25.0 | 35.3 | -10.3 | -4.26 | -53.2 |  |  | keep collecting (8/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 37.8 | -17.8 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 43.3 | 6.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 11-30 | 26.8 | 30.6 | -3.8 | -10.78 | -26.3 |  |  | DROP: below break-even |
| rlm_quiet | spread | 10-22-1 | 31.2 | 47.5 | -16.2 | -12.46 | -37.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 16-12 | 57.1 | 45.6 | 11.5 | +2.56 | 9.1 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 34-36 | 48.6 | 48.3 | 0.3 | -8.69 | -12.4 |  |  | no edge shown yet |
| pin_move | spread | 27-35 | 43.5 | 50.6 | -7.1 | -10.07 | -16.2 |  |  | no edge shown yet |
| pin_move | total | 47-23 | 67.1 | 49.9 | 17.3 | +19.72 | 28.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 48.0 | 52.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 48.0 | 2.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 9-14 | 39.1 | 33.1 | 6.0 | +0.91 | 4.0 |  |  | keep collecting (23/30) |
| money_delta | spread | 12-22 | 35.3 | 44.5 | -9.2 | -10.88 | -32.0 |  |  | DROP: below break-even |
| money_delta | total | 13-22 | 37.1 | 46.1 | -8.9 | -10.1 | -28.9 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 5-19 | 20.8 | 31.3 | -10.5 | -12.34 | -51.4 |  |  | keep collecting (24/30) |
| pin_rlm | spread | 4-7 | 36.4 | 44.5 | -8.2 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.4 | -21.1 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 43.3 | -3.3 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 44.9 | -11.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 42-45 | 48.3 | 49.3 | -1.0 | -12.19 | -14.0 |  |  | no edge shown yet |
| follow_move | spread | 39-46-1 | 45.9 | 51.3 | -5.5 | -9.92 | -11.5 |  |  | no edge shown yet |
| follow_move | total | 39-21 | 65.0 | 49.3 | 15.7 | +14.67 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 27-21 | 56.2 | 49.5 | 6.8 | +3.04 | 6.3 |  |  | no edge shown yet |
| follow_move | tt_home | 27-30 | 47.4 | 49.6 | -2.2 | -5.98 | -10.5 |  |  | no edge shown yet |
| rlm | moneyline | 13-33 | 28.3 | 31.4 | -3.1 | -10.88 | -23.7 |  |  | DROP: below break-even |
| rlm | spread | 10-25-1 | 28.6 | 47.5 | -18.9 | -15.46 | -43.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 18-14 | 56.2 | 45.5 | 10.7 | +2.34 | 7.3 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 6-17 | 26.1 | 31.4 | -5.3 | -8.44 | -36.7 |  |  | keep collecting (23/30) |
| rlm_ratio | spread | 3-10 | 23.1 | 45.4 | -22.3 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_ratio | total | 7-4 | 63.6 | 44.9 | 18.7 | +2.28 | 20.7 |  |  | keep collecting (11/30) |
| money_level | moneyline | 73-24 | 75.3 | 66.2 | 9.1 | +10.58 | 10.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 50-45-1 | 52.6 | 53.2 | -0.5 | +0.04 | 0.0 |  |  | no edge shown yet |
| money_level | total | 55-42 | 56.7 | 54.1 | 2.7 | +8.28 | 8.5 |  |  | no edge shown yet |
| sharp_gap | moneyline | 38-52 | 42.2 | 45.9 | -3.7 | -16.78 | -18.6 |  |  | DROP: below break-even |
| sharp_gap | spread | 42-48-1 | 46.7 | 49.1 | -2.4 | -9.58 | -10.5 |  |  | no edge shown yet |
| sharp_gap | total | 49-45 | 52.1 | 50.5 | 1.6 | -0.32 | -0.3 |  |  | no edge shown yet |
| money_moving | moneyline | 35-49 | 41.7 | 48.5 | -6.9 | -18.97 | -22.6 |  |  | DROP: below break-even |
| money_moving | spread | 30-50-1 | 37.5 | 48.2 | -10.7 | -22.48 | -27.7 |  |  | DROP: below break-even |
| money_moving | total | 43-42 | 50.6 | 50.5 | 0.0 | -2.97 | -3.5 |  |  | no edge shown yet |
| pin_value | moneyline | 6-21 | 22.2 | 31.1 | -8.9 | -8.62 | -31.9 |  |  | keep collecting (27/30) |
| pin_value | spread | 27-17 | 61.4 | 52.1 | 9.2 | +6.65 | 15.1 |  |  | no edge shown yet |
| pin_value | total | 26-23 | 53.1 | 50.5 | 2.5 | -0.18 | -0.4 |  |  | no edge shown yet |
| pin_value | tt_away | 28-33 | 45.9 | 50.3 | -4.4 | -8.71 | -14.3 |  |  | no edge shown yet |
| pin_value | tt_home | 36-29 | 55.4 | 50.2 | 5.2 | +1.55 | 2.4 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.4 | -20.4 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 53.4 | 46.6 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 33-65 | 33.7 | 31.3 | 2.4 | -11.91 | -12.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 10-11-1 | 47.6 | 52.2 | -4.6 | -2.54 | -11.5 |  |  | keep collecting (21/30) |
| consensus_gap+money_level | moneyline | 11-3 | 78.6 | 41.3 | 37.3 | +9.04 | 64.6 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.4 | -21.1 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.4 | -20.4 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.6 | -12.9 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 18-38 | 32.1 | 31.8 | 0.4 | -11.08 | -19.8 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 27-13 | 67.5 | 63.3 | 4.2 | +3.46 | 8.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 15-30 | 33.3 | 31.4 | 1.9 | -6.34 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 13-29 | 31.0 | 29.6 | 1.4 | -6.88 | -16.4 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 11-27 | 28.9 | 29.6 | -0.6 | -7.78 | -20.5 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 13-33 | 28.3 | 31.4 | -3.1 | -10.88 | -23.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 11-30 | 26.8 | 30.6 | -3.8 | -10.78 | -26.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 11-30 | 26.8 | 30.6 | -3.8 | -10.78 | -26.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-21 | 19.2 | 29.6 | -10.4 | -9.07 | -34.9 |  |  | keep collecting (26/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-15 | 6.2 | 32.1 | -25.9 | -14.56 | -91.0 |  |  | keep collecting (16/30) |
| follow_move+money_level | moneyline | 29-10 | 74.4 | 67.3 | 7.1 | +0.69 | 1.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 16-21 | 43.2 | 45.0 | -1.8 | -8.34 | -22.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 16-26 | 38.1 | 48.1 | -10.0 | -13.8 | -32.9 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 5-19 | 20.8 | 33.0 | -12.2 | -11.76 | -49.0 |  |  | keep collecting (24/30) |
| money_moving+rlm_quiet | moneyline | 3-16 | 15.8 | 31.7 | -16.0 | -11.66 | -61.4 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 12-31 | 27.9 | 30.5 | -2.6 | -10.4 | -24.2 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 13-24 | 35.1 | 30.7 | 4.4 | -3.97 | -10.7 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 13-19 | 40.6 | 46.2 | -5.5 | -9.38 | -29.3 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-12 | 20.0 | 32.3 | -12.3 | -6.79 | -45.3 |  |  | keep collecting (15/30) |
| pin_move+pin_value | moneyline | 3-12 | 20.0 | 32.3 | -12.3 | -6.99 | -46.6 |  |  | keep collecting (15/30) |
| consensus_gap+money_delta | moneyline | 9-12 | 42.9 | 29.6 | 13.3 | +2.91 | 13.9 |  |  | keep collecting (21/30) |
| consensus_gap+pin_rlm | moneyline | 5-17 | 22.7 | 29.6 | -6.9 | -10.34 | -47.0 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_ratio | moneyline | 6-15 | 28.6 | 29.6 | -1.0 | -6.44 | -30.7 |  |  | keep collecting (21/30) |
| follow_move+money_delta | moneyline | 5-10 | 33.3 | 35.0 | -1.7 | -2.76 | -18.4 |  |  | keep collecting (15/30) |
| follow_move+pin_rlm | moneyline | 5-15 | 25.0 | 31.6 | -6.6 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| follow_move+rlm_ratio | moneyline | 6-17 | 26.1 | 31.4 | -5.3 | -8.44 | -36.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 29.6 | 30.4 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 9-13 | 40.9 | 33.3 | 7.6 | +1.91 | 8.7 |  |  | keep collecting (22/30) |
| money_delta+pin_rlm | moneyline | 4-11 | 26.7 | 32.3 | -5.6 | -5.66 | -37.7 |  |  | keep collecting (15/30) |
| money_delta+rlm | moneyline | 5-10 | 33.3 | 35.0 | -1.7 | -2.76 | -18.4 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | moneyline | 5-9 | 35.7 | 32.5 | 3.2 | -1.76 | -12.6 |  |  | keep collecting (14/30) |
| money_delta+sharp_gap | moneyline | 9-14 | 39.1 | 33.1 | 6.0 | +0.91 | 4.0 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 27-15 | 64.3 | 64.6 | -0.3 | +0.57 | 1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 4-14 | 22.2 | 31.9 | -9.6 | -8.66 | -48.1 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | moneyline | 5-13 | 27.8 | 31.9 | -4.1 | -5.76 | -32.0 |  |  | keep collecting (18/30) |
| money_moving+sharp_gap | moneyline | 20-35 | 36.4 | 45.2 | -8.8 | -14.76 | -26.8 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 5-15 | 25.0 | 31.6 | -6.6 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_rlm+rlm_ratio | moneyline | 5-15 | 25.0 | 31.6 | -6.6 | -8.34 | -41.7 |  |  | keep collecting (20/30) |
| pin_rlm+sharp_gap | moneyline | 5-19 | 20.8 | 31.3 | -10.5 | -12.34 | -51.4 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 6-17 | 26.1 | 31.4 | -5.3 | -8.44 | -36.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 6-18 | 25.0 | 33.0 | -8.0 | -9.44 | -39.3 |  |  | keep collecting (24/30) |
| rlm_ratio+sharp_gap | moneyline | 6-17 | 26.1 | 31.4 | -5.3 | -8.44 | -36.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 32-28 | 53.3 | 49.3 | 4.0 | -2.06 | -3.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-9 | 18.2 | 33.3 | -15.1 | -4.96 | -45.1 |  |  | keep collecting (11/30) |
| money_delta+pin_move | moneyline | 4-9 | 30.8 | 35.9 | -5.1 | -3.66 | -28.2 |  |  | keep collecting (13/30) |
| money_delta+pin_value | moneyline | 0-5 | 0.0 | 29.6 | -29.6 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 3-7 | 30.0 | 33.7 | -3.7 | -2.66 | -26.6 |  |  | keep collecting (10/30) |
| pin_move+pin_rlm | moneyline | 5-16 | 23.8 | 31.5 | -7.7 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_move+rlm | moneyline | 11-21 | 34.4 | 32.1 | 2.2 | -2.54 | -7.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 10-19 | 34.5 | 31.0 | 3.5 | -1.54 | -5.3 |  |  | keep collecting (29/30) |
| pin_move+rlm_ratio | moneyline | 5-13 | 27.8 | 31.9 | -4.1 | -6.34 | -35.2 |  |  | keep collecting (18/30) |
| pin_move+sharp_gap | moneyline | 12-19 | 38.7 | 42.8 | -4.0 | -9.44 | -30.5 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-8 | 0.0 | 29.6 | -29.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | moneyline | 4-12 | 25.0 | 29.6 | -4.6 | -6.34 | -39.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | moneyline | 1-8 | 11.1 | 29.6 | -18.5 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-8 | 11.1 | 29.6 | -18.5 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 0-5 | 0.0 | 29.6 | -29.6 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-14 | 22.2 | 29.6 | -7.4 | -8.34 | -46.3 |  |  | keep collecting (18/30) |
| rlm_quiet+sharp_gap | moneyline | 4-15 | 21.1 | 31.7 | -10.7 | -9.34 | -49.2 |  |  | keep collecting (19/30) |
| money_level+pin_move | moneyline | 22-7 | 75.9 | 67.6 | 8.3 | +0.89 | 3.1 |  |  | keep collecting (29/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.2 | 23.5 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.6 | -29.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 10-25-1 | 28.6 | 47.5 | -18.9 | -15.46 | -43.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 10-22-1 | 31.2 | 47.5 | -16.2 | -12.46 | -37.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-10 | 23.1 | 45.4 | -22.3 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 22-27 | 44.9 | 50.4 | -5.5 | -6.75 | -13.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 18-13 | 58.1 | 53.2 | 4.8 | +2.94 | 9.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 10-21-1 | 32.3 | 47.2 | -14.9 | -11.46 | -35.8 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-10 | 23.1 | 45.4 | -22.3 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 6-16 | 27.3 | 47.0 | -19.7 | -10.28 | -46.7 |  |  | keep collecting (22/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 44.6 | -14.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 6-12 | 33.3 | 46.3 | -12.9 | -6.28 | -34.9 |  |  | keep collecting (18/30) |
| rlm_ratio+sharp_gap | spread | 3-10 | 23.1 | 45.4 | -22.3 | -7.19 | -55.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 20-19 | 51.3 | 55.0 | -3.7 | -0.73 | -1.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 10-3 | 76.9 | 55.7 | 21.3 | +5.83 | 44.8 |  |  | keep collecting (13/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 56.7 | 43.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 56.7 | 43.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 21-23-1 | 47.7 | 52.4 | -4.7 | -4.14 | -9.2 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 12-5 | 70.6 | 52.0 | 18.6 | +5.46 | 32.1 |  |  | keep collecting (17/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-4 | 20.0 | 48.7 | -28.7 | -3.22 | -64.4 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 51.7 | 10.8 | +1.21 | 15.1 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.5 | 2.3 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 23-30 | 43.4 | 51.1 | -7.7 | -8.75 | -16.5 |  |  | no edge shown yet |
| money_level+money_moving | spread | 15-20 | 42.9 | 52.1 | -9.2 | -6.5 | -18.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 22-33 | 40.0 | 48.2 | -8.2 | -12.81 | -23.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 7-18 | 28.0 | 47.6 | -19.6 | -11.37 | -45.5 |  |  | keep collecting (25/30) |
| money_delta+money_moving | spread | 10-19 | 34.5 | 44.7 | -10.2 | -9.65 | -33.3 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | spread | 9-16 | 36.0 | 44.9 | -8.9 | -7.65 | -30.6 |  |  | keep collecting (25/30) |
| money_delta+money_level | spread | 2-4 | 33.3 | 45.5 | -12.2 | -2.26 | -37.7 |  |  | keep collecting (6/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 43.3 | -10.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 43.3 | 6.7 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 43.3 | -10.0 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 43.3 | -3.3 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-26-1 | 33.3 | 49.8 | -16.5 | -13.84 | -34.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 13-23 | 36.1 | 48.9 | -12.8 | -10.81 | -30.0 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-17-1 | 22.7 | 47.0 | -24.2 | -12.23 | -53.2 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 46.3 | -18.5 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| pin_move+rlm | spread | 7-20 | 25.9 | 47.8 | -21.8 | -13.37 | -49.5 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | spread | 18-21 | 46.2 | 49.8 | -3.7 | -4.37 | -11.2 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-11 | 21.4 | 46.2 | -24.7 | -8.1 | -57.8 |  |  | keep collecting (14/30) |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 44.8 | -11.5 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| money_delta+pin_move | spread | 5-9 | 35.7 | 46.2 | -10.5 | -4.26 | -30.4 |  |  | keep collecting (14/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 45.2 | -2.4 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm | spread | 2-10 | 16.7 | 46.6 | -30.0 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 45.2 | -16.6 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| money_level+pin_move | spread | 13-12 | 52.0 | 54.6 | -2.6 | -0.21 | -0.8 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 44.5 | -8.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-8 | 27.3 | 44.5 | -17.2 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 44.5 | -8.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 44.8 | -11.5 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 44.8 | -11.5 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 44.8 | -11.5 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 44.5 | -8.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-6 | 25.0 | 45.0 | -20.0 | -4.1 | -51.2 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.2 | 14.4 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.4 | -28.4 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.7 | -56.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 43.3 | 56.7 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 7-6 | 53.8 | 51.5 | 2.3 | +0.16 | 1.2 |  |  | keep collecting (13/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 56.7 | 43.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-8-1 | 38.5 | 54.6 | -16.2 | -3.69 | -26.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_quiet | spread | 3-4 | 42.9 | 43.3 | -0.4 | -1.19 | -17.0 |  |  | keep collecting (7/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 43.3 | -43.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 32-23 | 58.2 | 54.0 | 4.2 | +6.2 | 11.3 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-11 | 54.2 | 50.9 | 3.3 | +0.47 | 2.0 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 44.9 | -11.6 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 14-10 | 58.3 | 54.7 | 3.7 | +2.36 | 9.8 |  |  | keep collecting (24/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 44.9 | -44.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 29-25 | 53.7 | 50.6 | 3.1 | +1.28 | 2.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 26-17 | 60.5 | 54.6 | 5.8 | +6.62 | 15.4 |  |  | no edge shown yet |
| money_level+pin_move | total | 25-8 | 75.8 | 53.9 | 21.9 | +14.84 | 45.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 26-14 | 65.0 | 50.0 | 15.0 | +9.51 | 23.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 11-13 | 45.8 | 51.3 | -5.4 | -3.3 | -13.7 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 17-10 | 63.0 | 50.6 | 12.4 | +5.08 | 18.8 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | total | 27-16 | 62.8 | 49.9 | 12.9 | +8.47 | 19.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 12-16 | 42.9 | 46.4 | -3.5 | -5.01 | -17.9 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | total | 10-13 | 43.5 | 46.2 | -2.8 | -3.82 | -16.6 |  |  | keep collecting (23/30) |
| follow_move+money_delta | total | 8-5 | 61.5 | 44.9 | 16.6 | +2.27 | 17.4 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 18-11 | 62.1 | 49.1 | 12.9 | +5.46 | 18.8 |  |  | keep collecting (29/30) |
| follow_move+pin_move | total | 37-18 | 67.3 | 49.5 | 17.7 | +15.85 | 28.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 10-6 | 62.5 | 50.0 | 12.5 | +2.94 | 18.4 |  |  | keep collecting (16/30) |
| follow_move+rlm | total | 18-14 | 56.2 | 45.5 | 10.7 | +2.34 | 7.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 16-12 | 57.1 | 45.6 | 11.5 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-4 | 63.6 | 44.9 | 18.7 | +2.28 | 20.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 24-14 | 63.2 | 48.9 | 14.2 | +7.84 | 20.6 |  |  | no edge shown yet |
| money_delta+pin_move | total | 9-7 | 56.2 | 45.5 | 10.7 | +1.13 | 7.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | total | 5-1 | 83.3 | 44.9 | 38.4 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 2-8 | 20.0 | 46.9 | -26.9 | -6.23 | -62.3 |  |  | keep collecting (10/30) |
| money_delta+rlm | total | 8-4 | 66.7 | 44.9 | 21.8 | +3.27 | 27.2 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | total | 6-3 | 66.7 | 44.9 | 21.8 | +2.49 | 27.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | total | 5-2 | 71.4 | 44.9 | 26.5 | +2.54 | 36.3 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | total | 7-2 | 77.8 | 44.9 | 32.9 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| money_moving+rlm | total | 10-6 | 62.5 | 45.5 | 17.0 | +3.01 | 18.8 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | total | 8-4 | 66.7 | 45.7 | 20.9 | +3.23 | 26.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| pin_move+pin_rlm | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 17-11 | 60.7 | 45.6 | 15.1 | +4.43 | 15.8 |  |  | keep collecting (28/30) |
| pin_move+rlm_quiet | total | 15-9 | 62.5 | 45.7 | 16.8 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 44.9 | 21.8 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 44.9 | 26.5 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-3 | 70.0 | 44.9 | 25.1 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 46.2 | 3.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 46.2 | 3.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 44.9 | 21.8 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 16-12 | 57.1 | 45.6 | 11.5 | +2.56 | 9.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 7-4 | 63.6 | 44.9 | 18.7 | +2.28 | 20.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 12-8 | 60.0 | 44.9 | 15.1 | +2.82 | 14.1 |  |  | keep collecting (20/30) |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 44.9 | 17.6 | +1.5 | 18.8 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | total | 10-6 | 62.5 | 44.9 | 17.6 | +3.04 | 19.0 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | total | 7-4 | 63.6 | 44.9 | 18.7 | +2.28 | 20.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 22-6 | 78.6 | 53.6 | 24.9 | +14.2 | 50.7 |  |  | keep collecting (28/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.9 | 55.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 48.0 | 52.0 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 48.0 | 2.0 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.3 | 50.7 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 48.0 | 52.0 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 37-64-1 | 36.6 | -3.5 | -20.3 |  |
| rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| rlm_quiet | close | pin $50k+ | 24-49-1 | 32.9 | -5.9 | -23.6 |  |
| pin_move | close | 40k+ bets | 110-95 | 53.7 | 4.1 | 0.8 |  |
| pin_move | close | pin $10-50k | 43-23 | 65.2 | 14.7 | 21.7 |  |
| pin_move | close | pin $50k+ | 65-71 | 47.8 | -1.3 | -9.8 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 18.7 | 24.4 |  |
| money_delta | close | 40k+ bets | 34-58 | 37.0 | -5.3 | -21.8 |  |
| money_delta | close | pin $10-50k | 10-21 | 32.3 | -13.5 | -38.3 |  |
| money_delta | close | pin $50k+ | 24-37 | 39.3 | -1.1 | -13.4 |  |
| pin_rlm | close | 40k+ bets | 16-29 | 35.6 | -2.0 | -27.2 |  |
| pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_rlm | close | pin $50k+ | 10-25 | 28.6 | -7.3 | -38.9 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -13.3 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -16.1 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -12.3 | -29.7 |  |
| follow_move | close | 40k+ bets | 174-163-1 | 51.6 | 1.7 | -3.1 |  |
| follow_move | close | pin $10-50k | 38-23 | 62.3 | 12.6 | 14.9 |  |
| follow_move | close | pin $50k+ | 82-89-1 | 48.0 | -2.2 | -9.6 |  |
| follow_move | close | pin limit <$10k | 54-51 | 51.4 | 1.9 | -2.8 |  |
| rlm | close | 40k+ bets | 41-72-1 | 36.3 | -4.1 | -21.1 |  |
| rlm | close | pin $10-50k | 15-17 | 46.9 | 3.1 | -10.8 |  |
| rlm | close | pin $50k+ | 26-55-1 | 32.1 | -6.9 | -25.1 |  |
| rlm_ratio | close | 40k+ bets | 16-31 | 34.0 | -4.4 | -28.4 |  |
| rlm_ratio | close | pin $10-50k | 6-5 | 54.5 | 11.0 | 3.4 |  |
| rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -9.1 | -38.1 |  |
| money_level | close | 40k+ bets | 178-111-1 | 61.6 | 3.8 | 6.5 |  |
| money_level | close | pin $10-50k | 59-37 | 61.5 | 5.9 | 11.9 |  |
| money_level | close | pin $50k+ | 119-74-1 | 61.7 | 2.7 | 3.8 |  |
| sharp_gap | close | 40k+ bets | 129-145-1 | 47.1 | -1.5 | -9.7 |  |
| sharp_gap | close | pin $10-50k | 46-45 | 50.5 | -0.2 | -5.4 |  |
| sharp_gap | close | pin $50k+ | 83-100-1 | 45.4 | -2.1 | -11.8 |  |
| money_moving | close | 40k+ bets | 108-141-1 | 43.4 | -5.7 | -17.8 |  |
| money_moving | close | pin $10-50k | 39-45 | 46.4 | -3.9 | -13.6 |  |
| money_moving | close | pin $50k+ | 69-96-1 | 41.8 | -6.7 | -19.9 |  |
| pin_value | close | 40k+ bets | 123-123 | 50.0 | 1.5 | -3.8 |  |
| pin_value | close | pin $10-50k | 25-24 | 51.0 | 1.9 | -4.2 |  |
| pin_value | close | pin $50k+ | 34-37 | 47.9 | 2.8 | -0.2 |  |
| pin_value | close | pin limit <$10k | 64-62 | 50.8 | 0.6 | -5.7 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 24.3 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 24.3 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 43-76-1 | 36.1 | 1.2 | -12.0 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.2 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 42-69-1 | 37.8 | 2.9 | -6.9 |  |
| follow_move+rlm | close | 40k+ bets | 41-72-1 | 36.3 | -4.1 | -21.1 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 37-64-1 | 36.6 | -3.5 | -20.3 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 16-31 | 34.0 | -4.4 | -28.4 |  |
| follow_move+sharp_gap | close | 40k+ bets | 62-62 | 50.0 | 1.6 | -5.8 |  |
| money_level+pin_value | close | 40k+ bets | 34-24 | 58.6 | 5.3 | 10.1 |  |
| rlm+rlm_quiet | close | 40k+ bets | 37-63-1 | 37.0 | -2.9 | -19.5 |  |
| rlm+rlm_ratio | close | 40k+ bets | 16-31 | 34.0 | -4.4 | -28.4 |  |
| rlm+sharp_gap | close | 40k+ bets | 24-42 | 36.4 | -4.9 | -25.6 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -3.8 | -30.6 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 20-33 | 37.7 | -2.9 | -23.7 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 16-31 | 34.0 | -4.4 | -28.4 |  |
| money_level+sharp_gap | close | 40k+ bets | 80-59-1 | 57.6 | 1.4 | 3.9 |  |
| consensus_gap+money_level | close | 40k+ bets | 16-11-1 | 59.3 | 11.6 | 19.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -13.3 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 71-35 | 67.0 | 7.8 | 13.4 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | 0.8 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.9 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 20-42-1 | 32.3 | -1.3 | -21.2 |  |
| follow_move+pin_value | close | 40k+ bets | 25-18 | 58.1 | 10.7 | 14.9 |  |
| pin_value+rlm | close | 40k+ bets | 6-12 | 33.3 | -5.1 | -22.2 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-12 | 33.3 | -5.1 | -22.2 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.4 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 26-31 | 45.6 | -0.3 | -15.1 |  |
| consensus_gap+follow_move | close | 40k+ bets | 17-31 | 35.4 | 2.7 | -11.6 |  |
| consensus_gap+rlm | close | 40k+ bets | 13-30 | 30.2 | 0.0 | -18.3 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 11-28 | 28.2 | -2.1 | -22.5 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-24 | 29.4 | -5.4 | -23.1 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.7 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 13-35 | 27.1 | -5.3 | -28.4 |  |
| money_moving+pin_value | close | 40k+ bets | 21-31 | 40.4 | -5.5 | -19.3 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -22.3 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 71-93 | 43.3 | -4.7 | -16.0 |  |
| follow_move+money_moving | close | 40k+ bets | 47-63-1 | 42.7 | -6.2 | -20.0 |  |
| money_moving+rlm | close | 40k+ bets | 20-42-1 | 32.3 | -8.9 | -33.3 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 16-33-1 | 32.7 | -7.9 | -33.3 |  |
| money_level+money_moving | close | 40k+ bets | 68-52 | 56.7 | -0.7 | 0.6 |  |
| money_level+pin_move | close | 40k+ bets | 60-27 | 69.0 | 10.3 | 17.8 |  |
| money_moving+pin_move | close | 40k+ bets | 52-56 | 48.1 | -0.3 | -9.9 |  |
| pin_move+pin_value | close | 40k+ bets | 28-28 | 50.0 | 4.1 | -1.6 |  |
| pin_move+sharp_gap | close | 40k+ bets | 57-56 | 50.4 | 2.5 | -4.7 |  |
| consensus_gap+pin_move | close | 40k+ bets | 14-27 | 34.1 | 1.2 | -14.8 |  |
| consensus_gap+money_delta | close | 40k+ bets | 9-12 | 42.9 | 13.3 | 13.9 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 5-17 | 22.7 | -6.9 | -47.0 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 6-15 | 28.6 | -1.0 | -30.7 |  |
| follow_move+money_delta | close | 40k+ bets | 16-26 | 38.1 | -3.7 | -20.5 |  |
| follow_move+pin_rlm | close | 40k+ bets | 15-24 | 38.5 | 0.4 | -21.1 |  |
| money_delta+money_level | close | 40k+ bets | 7-6 | 53.8 | 13.8 | 21.1 |  |
| money_delta+money_moving | close | 40k+ bets | 31-48 | 39.2 | -2.9 | -16.1 |  |
| money_delta+pin_rlm | close | 40k+ bets | 12-16 | 42.9 | 4.6 | -11.5 |  |
| money_delta+rlm | close | 40k+ bets | 15-24 | 38.5 | -3.2 | -19.5 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 12-16 | 42.9 | 4.1 | -8.3 |  |
| money_delta+sharp_gap | close | 40k+ bets | 28-43 | 39.4 | -2.1 | -14.9 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.8 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 15-23 | 39.5 | 0.9 | -19.9 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 15-24 | 38.5 | -0.3 | -19.7 |  |
| pin_rlm+rlm | close | 40k+ bets | 15-24 | 38.5 | 0.4 | -21.1 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 15-24 | 38.5 | 0.4 | -21.1 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 16-29 | 35.6 | -2.0 | -27.2 |  |
| follow_move+pin_move | close | 40k+ bets | 94-77 | 55.0 | 5.0 | 3.4 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 32-46 | 41.0 | 0.2 | -10.6 |  |
| money_delta+pin_move | close | 40k+ bets | 18-25 | 41.9 | -1.0 | -15.8 |  |
| money_delta+pin_value | close | 40k+ bets | 3-13 | 18.8 | -22.5 | -65.0 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 11-16 | 40.7 | -0.0 | -15.8 |  |
| pin_move+pin_rlm | close | 40k+ bets | 16-26 | 38.1 | -0.0 | -22.0 |  |
| pin_move+rlm | close | 40k+ bets | 35-52 | 40.2 | -1.1 | -13.2 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 15-22 | 40.5 | 2.0 | -16.9 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-10 | 16.7 | -17.9 | -68.8 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 12-18 | 40.0 | 3.6 | -16.8 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-6 | 25.0 | -10.3 | -53.2 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -17.8 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 6.7 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.6 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.6 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 32-21 | 60.4 | 5.2 | 12.2 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.1 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-13 | 50.0 | 0.8 | -5.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -16.1 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 14-8 | 63.6 | 9.0 | 19.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.6 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 24-5 | 82.8 | 26.6 | 49.7 |  |
| follow_move+sharp_gap | close | pin $10-50k | 22-15 | 59.5 | 9.7 | 10.4 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.2 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 25-27 | 48.1 | -2.2 | -9.1 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.6 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.8 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 17-13 | 56.7 | 7.3 | 4.8 |  |
| follow_move+rlm | close | pin $10-50k | 15-17 | 46.9 | 3.1 | -10.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| money_moving+rlm | close | pin $10-50k | 9-8 | 52.9 | 9.2 | 0.6 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-6 | 53.8 | 10.5 | 2.5 |  |
| rlm+rlm_quiet | close | pin $10-50k | 13-15 | 46.4 | 2.8 | -11.5 |  |
| money_level+money_moving | close | pin $10-50k | 25-16 | 61.0 | 5.0 | 12.0 |  |
| money_level+pin_move | close | pin $10-50k | 25-7 | 78.1 | 22.5 | 43.9 |  |
| money_moving+pin_move | close | pin $10-50k | 23-15 | 60.5 | 9.9 | 12.5 |  |
| money_moving+pin_value | close | pin $10-50k | 10-13 | 43.5 | -7.0 | -18.1 |  |
| pin_move+pin_value | close | pin $10-50k | 16-10 | 61.5 | 11.7 | 16.2 |  |
| pin_move+sharp_gap | close | pin $10-50k | 23-17 | 57.5 | 7.5 | 8.7 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 9-17 | 34.6 | -11.3 | -33.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 8-13 | 38.1 | -7.5 | -27.3 |  |
| follow_move+money_delta | close | pin $10-50k | 7-6 | 53.8 | 10.1 | 2.8 |  |
| follow_move+pin_move | close | pin $10-50k | 35-18 | 66.0 | 15.7 | 23.0 |  |
| follow_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| follow_move+pin_value | close | pin $10-50k | 10-6 | 62.5 | 14.1 | 18.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 6-5 | 54.5 | 11.0 | 3.4 |  |
| money_delta+pin_move | close | pin $10-50k | 7-8 | 46.7 | 2.1 | -10.9 |  |
| money_delta+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 24.3 | 27.2 |  |
| money_delta+pin_value | close | pin $10-50k | 1-9 | 10.0 | -35.4 | -80.9 |  |
| money_delta+rlm | close | pin $10-50k | 7-5 | 58.3 | 14.7 | 11.3 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-4 | 55.6 | 12.4 | 6.4 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 4-3 | 57.1 | 14.4 | 9.0 |  |
| money_moving+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 23.5 | 26.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_move+rlm | close | pin $10-50k | 14-12 | 53.8 | 9.1 | 2.5 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.9 | 4.0 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 8.9 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 14.4 | 8.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 6-4 | 60.0 | 16.6 | 13.7 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | 0.1 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 0.1 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 8.9 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 6-5 | 54.5 | 11.0 | 3.4 |  |
| rlm+sharp_gap | close | pin $10-50k | 10-9 | 52.6 | 8.5 | -0.2 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-4 | 50.0 | 7.0 | -5.1 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 8-7 | 53.3 | 9.5 | 1.3 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 6-5 | 54.5 | 11.0 | 3.4 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.1 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.1 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.1 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 26-55-1 | 32.1 | -6.9 | -25.1 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 24-49-1 | 32.9 | -5.9 | -23.6 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -9.1 | -38.1 |  |
| follow_move+sharp_gap | close | pin $50k+ | 40-47 | 46.0 | -1.8 | -12.8 |  |
| money_level+pin_value | close | pin $50k+ | 20-16 | 55.6 | 3.0 | 4.2 |  |
| rlm+rlm_quiet | close | pin $50k+ | 24-48-1 | 33.3 | -5.2 | -22.6 |  |
| rlm+rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -9.1 | -38.1 |  |
| rlm+sharp_gap | close | pin $50k+ | 14-33 | 29.8 | -10.3 | -35.9 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 8-20 | 28.6 | -6.9 | -37.9 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 12-26 | 31.6 | -7.8 | -33.6 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 10-26 | 27.8 | -9.1 | -38.1 |  |
| consensus_gap+money_level | close | pin $50k+ | 15-11-1 | 57.7 | 10.9 | 18.8 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -12.3 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 47-30 | 61.0 | 0.8 | -0.3 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | 0.8 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.6 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 19-39-1 | 32.8 | -0.4 | -18.0 |  |
| follow_move+pin_value | close | pin $50k+ | 12-12 | 50.0 | 3.5 | 3.6 |  |
| pin_value+rlm | close | pin $50k+ | 2-7 | 22.2 | -10.4 | -28.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-7 | 22.2 | -10.4 | -28.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 48-38-1 | 55.8 | -1.0 | -1.1 |  |
| consensus_gap+follow_move | close | pin $50k+ | 17-29 | 37.0 | 4.1 | -7.8 |  |
| consensus_gap+rlm | close | pin $50k+ | 13-28 | 31.7 | 1.5 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 11-26 | 29.7 | -0.6 | -18.3 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-21 | 32.3 | -3.0 | -15.7 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.6 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 13-18 | 41.9 | -1.2 | -22.9 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.7 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 13-32 | 28.9 | -3.7 | -23.6 |  |
| money_moving+pin_value | close | pin $50k+ | 11-18 | 37.9 | -4.3 | -20.3 |  |
| consensus_gap+pin_move | close | pin $50k+ | 14-26 | 35.0 | 2.0 | -12.7 |  |
| money_moving+pin_move | close | pin $50k+ | 29-41 | 41.4 | -5.9 | -22.0 |  |
| pin_move+pin_value | close | pin $50k+ | 11-18 | 37.9 | -4.3 | -20.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 9-11 | 45.0 | 15.4 | 19.6 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 5-16 | 23.8 | -5.8 | -44.5 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 6-14 | 30.0 | 0.4 | -27.2 |  |
| follow_move+money_delta | close | pin $50k+ | 9-20 | 31.0 | -9.9 | -30.9 |  |
| follow_move+money_moving | close | pin $50k+ | 30-50-1 | 37.5 | -11.3 | -29.2 |  |
| follow_move+pin_rlm | close | pin $50k+ | 9-20 | 31.0 | -5.2 | -33.2 |  |
| money_delta+money_level | close | pin $50k+ | 5-6 | 45.5 | 7.2 | 8.7 |  |
| money_delta+money_moving | close | pin $50k+ | 22-31 | 41.5 | 1.3 | -7.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 8-14 | 36.4 | -0.7 | -22.0 |  |
| money_delta+rlm | close | pin $50k+ | 8-19 | 29.6 | -11.1 | -33.1 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-13 | 38.1 | 0.6 | -14.0 |  |
| money_delta+sharp_gap | close | pin $50k+ | 20-30 | 40.0 | 0.2 | -9.7 |  |
| money_level+money_moving | close | pin $50k+ | 43-36 | 54.4 | -3.7 | -5.3 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 9-20 | 31.0 | -6.2 | -34.3 |  |
| money_moving+rlm | close | pin $50k+ | 11-34-1 | 24.4 | -15.8 | -45.8 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 9-20 | 31.0 | -6.2 | -31.2 |  |
| money_moving+sharp_gap | close | pin $50k+ | 46-66 | 41.1 | -5.8 | -19.2 |  |
| pin_rlm+rlm | close | pin $50k+ | 9-20 | 31.0 | -5.2 | -33.2 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 9-20 | 31.0 | -5.2 | -33.2 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 10-25 | 28.6 | -7.3 | -38.9 |  |
| follow_move+pin_move | close | pin $50k+ | 57-58 | 49.6 | -0.2 | -6.2 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 20-36 | 35.7 | -3.6 | -16.3 |  |
| money_delta+pin_move | close | pin $50k+ | 11-17 | 39.3 | -2.6 | -18.4 |  |
| money_delta+pin_value | close | pin $50k+ | 2-4 | 33.3 | -1.1 | -38.4 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-12 | 33.3 | -6.2 | -26.9 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 9-27-1 | 25.0 | -14.5 | -45.9 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-22 | 31.2 | -5.2 | -33.2 |  |
| pin_move+rlm | close | pin $50k+ | 21-40 | 34.4 | -5.5 | -19.9 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-18 | 33.3 | -3.4 | -28.2 |  |
| pin_move+sharp_gap | close | pin $50k+ | 34-39 | 46.6 | -0.2 | -12.1 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-8 | 0.0 | -31.3 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 8-15 | 34.8 | 0.4 | -24.4 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -29.6 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -17.8 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 6.7 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.9 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 35-20 | 63.6 | 3.2 | 2.7 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.6 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.6 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 18.7 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.7 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 52.0 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 8-11 | 42.1 | -4.7 | -19.8 | 0.08 |
| rlm_quiet | early | pin $10-50k | 6-5 | 54.5 | 6.4 | 3.7 | 0.27 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.6 | -45.2 | -0.21 |
| pin_move | early | <10k bets | 47-40 | 54.0 | 0.8 | 4.1 | 0.5 |
| pin_move | early | pin $10-50k | 13-11 | 54.2 | 0.8 | 0.2 | -0.12 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.4 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 34-28 | 54.8 | 1.9 | 7.3 | 0.66 |
| pin_rlm | early | <10k bets | 6-10 | 37.5 | 7.0 | 10.9 | -0.07 |
| pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.6 | -48.0 | 0.37 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 10.8 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.4 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 23-44 | 34.3 | -1.4 | -18.1 | -0.21 |
| pre_move | early | pin $10-50k | 6-8 | 42.9 | 6.3 | -7.5 | -0.79 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.6 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 16-30 | 34.8 | -0.7 | -12.8 | 0.14 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.7 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 33-31-1 | 51.6 | 0.3 | -1.4 | -0.29 |
| follow_move | early | pin $10-50k | 19-16 | 54.3 | 2.6 | 3.6 | -0.09 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.9 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 9-11-1 | 45.0 | -5.6 | -13.7 | -0.65 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm | early | <10k bets | 8-11 | 42.1 | -3.3 | -19.3 | 0.03 |
| rlm | early | pin $10-50k | 5-4 | 55.6 | 9.3 | 6.4 | 0.28 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.4 | -36.0 | -0.22 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.7 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.8 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.0 | -19.9 | -0.06 |
| money_level | early | <10k bets | 160-92-1 | 63.5 | 5.1 | 9.0 | -0.23 |
| money_level | early | pin $10-50k | 39-34 | 53.4 | -2.7 | -3.1 | -0.04 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.6 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 99-54-1 | 64.7 | 5.5 | 8.5 | -0.49 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.9 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.2 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 130-105 | 55.3 | 6.9 | 6.9 | 0.1 |
| sharp_gap | early | pin $10-50k | 37-33 | 52.9 | 2.8 | -0.4 | -0.41 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.9 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 78-62 | 55.7 | 8.1 | 9.5 | 0.28 |
| money_moving | early | <10k bets | 28-23 | 54.9 | 3.2 | 2.2 | -0.35 |
| money_moving | early | pin $10-50k | 11-7 | 61.1 | 8.1 | 17.9 | -0.21 |
| money_moving | early | pin limit <$10k | 13-13 | 50.0 | -2.0 | -10.5 | -0.37 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.9 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.7 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 66-70 | 48.5 | 0.7 | -3.7 | 0.39 |
| pin_value | early | pin $10-50k | 17-8 | 68.0 | 15.7 | 39.4 | 0.18 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.2 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 51-66 | 43.6 | -3.5 | -14.6 | 0.42 |
| book_lag | early | <10k bets | 13-8 | 61.9 | 15.5 | 34.7 | -1.26 |
| book_lag | early | pin $10-50k | 8-3 | 72.7 | 27.1 | 69.4 | -0.75 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.3 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.9 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.0 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 40-70-1 | 36.4 | 1.0 | -12.4 | 0.56 |
| consensus_gap | early | pin $10-50k | 15-18 | 45.5 | 4.3 | -0.1 | 1.08 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 17.8 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 20-44-1 | 31.2 | -1.5 | -17.4 | 0.21 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.9 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.9 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.4 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.4 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 6.7 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.1 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.6 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.8 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.7 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.7 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 21-15-1 | 58.3 | 3.9 | 11.4 | -0.41 |
| follow_move+money_moving | early | <10k bets | 7-4 | 63.6 | 9.3 | 18.4 | -0.37 |
| follow_move+pin_value | early | <10k bets | 6-2 | 75.0 | 20.0 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | <10k bets | 17-12 | 58.6 | 5.6 | 12.8 | -0.1 |
| money_level+money_moving | early | <10k bets | 17-11 | 60.7 | 3.5 | 10.0 | -0.56 |
| money_level+pin_value | early | <10k bets | 20-12 | 62.5 | 8.6 | 17.5 | 0.0 |
| money_level+sharp_gap | early | <10k bets | 91-47 | 65.9 | 10.2 | 19.5 | -0.06 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.6 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 16-10 | 61.5 | 10.1 | 15.9 | -0.22 |
| pin_value+sharp_gap | early | <10k bets | 24-22 | 52.2 | 5.8 | 5.7 | 0.53 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -14.3 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.6 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.6 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 8-11 | 42.1 | -3.3 | -19.3 | 0.03 |
| follow_move+rlm_quiet | early | <10k bets | 8-11 | 42.1 | -4.7 | -19.8 | 0.08 |
| rlm+rlm_quiet | early | <10k bets | 7-10 | 41.2 | -4.5 | -21.1 | 0.06 |
| pin_move+pin_value | early | <10k bets | 10-8 | 55.6 | 6.4 | 31.8 | 1.09 |
| consensus_gap+pin_move | early | <10k bets | 9-8 | 52.9 | 16.2 | 50.7 | 1.9 |
| consensus_gap+sharp_gap | early | <10k bets | 28-38 | 42.4 | 7.5 | -2.5 | 0.63 |
| pin_move+sharp_gap | early | <10k bets | 26-14 | 65.0 | 12.3 | 33.5 | 0.28 |
| consensus_gap+money_level | early | <10k bets | 15-5-1 | 75.0 | 23.7 | 36.4 | 1.08 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 27.9 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 4-3 | 57.1 | 13.9 | 12.7 | -0.89 |
| pre_move+sharp_gap | early | <10k bets | 23-44 | 34.3 | -1.4 | -18.1 | -0.21 |
| consensus_gap+pin_value | early | <10k bets | 9-17 | 34.6 | -3.9 | -6.0 | 1.43 |
| money_level+pin_move | early | <10k bets | 32-18 | 64.0 | 2.8 | 7.0 | 0.32 |
| money_moving+pin_move | early | <10k bets | 3-4 | 42.9 | -12.0 | -18.8 | -0.94 |
| consensus_gap+pin_rlm | early | <10k bets | 5-10 | 33.3 | 3.7 | 5.3 | -0.14 |
| consensus_gap+pre_move | early | <10k bets | 12-29 | 29.3 | -0.3 | -17.9 | -0.15 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.6 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 6-10 | 37.5 | 7.0 | 10.9 | -0.07 |
| pin_rlm+sharp_gap | early | <10k bets | 6-10 | 37.5 | 7.0 | 10.9 | -0.07 |
| book_lag+money_level | early | <10k bets | 7-3 | 70.0 | 13.3 | 29.7 | -0.19 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.7 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-2 | 83.3 | 37.9 | 70.4 | -1.22 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.4 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 43.3 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-13 | 23.5 | -12.3 | -35.8 | 1.17 |
| consensus_gap+money_moving | early | <10k bets | 3-3 | 50.0 | 11.3 | -3.1 | 1.02 |
| money_moving+pre_move | early | <10k bets | 3-3 | 50.0 | 10.2 | -1.6 | 0.98 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.6 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.4 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 65.9 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.4 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 9-10 | 47.4 | -7.2 | -9.1 | -0.58 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 23.4 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 2-2 | 50.0 | 0.0 | -4.5 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 2-2 | 50.0 | 0.0 | -4.5 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 5-3 | 62.5 | 31.0 | 95.9 | 0.82 |
| pin_move+pre_move | early | <10k bets | 5-3 | 62.5 | 31.0 | 95.9 | 0.82 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 46.0 | 83.7 | -0.38 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.7 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.7 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.7 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.7 | 83.3 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-4 | 73.3 | 17.6 | 38.4 | 0.17 |
| money_level+sharp_gap | early | pin $10-50k | 26-21 | 55.3 | 0.7 | 1.6 | -0.33 |
| pin_value+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 11.5 | 21.9 | 0.24 |
| money_level+pre_move | early | pin $10-50k | 2-2 | 50.0 | 6.4 | 2.8 | 0.85 |
| pre_move+sharp_gap | early | pin $10-50k | 6-8 | 42.9 | 6.3 | -7.5 | -0.79 |
| consensus_gap+pre_move | early | pin $10-50k | 4-4 | 50.0 | 20.4 | 11.0 | 0.26 |
| consensus_gap+sharp_gap | early | pin $10-50k | 10-7 | 58.8 | 19.6 | 17.6 | 0.28 |
| follow_move+money_level | early | pin $10-50k | 10-9 | 52.6 | -2.0 | 0.8 | -0.21 |
| follow_move+money_moving | early | pin $10-50k | 5-2 | 71.4 | 18.6 | 35.9 | -0.21 |
| follow_move+pin_value | early | pin $10-50k | 6-0 | 100.0 | 45.5 | 88.4 | 0.33 |
| follow_move+sharp_gap | early | pin $10-50k | 10-7 | 58.8 | 5.3 | 11.6 | -0.09 |
| money_level+money_moving | early | pin $10-50k | 4-5 | 44.4 | -12.3 | -14.8 | -0.46 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.6 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 5-3 | 62.5 | 10.9 | 20.9 | -0.2 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.2 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 10-8 | 55.6 | -2.0 | 2.0 | -0.24 |
| money_moving+pin_move | early | pin $10-50k | 3-2 | 60.0 | 3.2 | 13.7 | -0.32 |
| follow_move+rlm | early | pin $10-50k | 5-4 | 55.6 | 9.3 | 6.4 | 0.28 |
| follow_move+rlm_quiet | early | pin $10-50k | 6-5 | 54.5 | 6.4 | 3.7 | 0.27 |
| rlm+rlm_quiet | early | pin $10-50k | 5-4 | 55.6 | 9.3 | 6.4 | 0.28 |
| book_lag+money_level | early | pin $10-50k | 4-2 | 66.7 | 14.5 | 30.7 | 0.57 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.1 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-2 | 75.0 | 28.5 | 52.1 | -1.24 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.2 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 43.3 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-3 | 72.7 | 19.7 | 38.3 | 1.88 |
| consensus_gap+pin_value | early | pin $10-50k | 5-3 | 62.5 | 14.3 | 50.0 | 0.61 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.4 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.6 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 2-0 | 100.0 | 56.9 | 97.1 | 1.95 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.6 | -48.0 | 0.37 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.4 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 70.4 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-3 | 25.0 | -4.6 | -48.0 | 0.37 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-3 | 25.0 | -4.6 | -48.0 | 0.37 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 6-6 | 50.0 | -4.5 | -4.4 | -0.58 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 43.3 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 7-4 | 63.6 | 8.1 | 14.0 | -1.42 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 43.3 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 43.3 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.1 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-3 | 25.0 | -21.6 | -53.4 | 3.35 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 | 0.0 |
| pin_value+pre_move | early | pin $10-50k | 0-2 | 0.0 | -36.4 | -100.0 | 1.65 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.7 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.6 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 1-0 | 100.0 | 56.7 | 90.9 | 0.0 |
| pin_move+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 56.7 | 90.9 | 0.0 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.7 | 83.3 | 0.5 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.9 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.9 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -14.3 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.3 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.6 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.6 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.4 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.4 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 9-9 | 50.0 | -2.5 | -6.4 | -0.14 |
| money_level+sharp_gap | early | pin limit <$10k | 53-25 | 67.9 | 11.7 | 22.3 | -0.14 |
| pin_value+sharp_gap | early | pin limit <$10k | 15-18 | 45.5 | 1.5 | -4.4 | 0.64 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.1 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.6 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.6 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.4 | -36.0 | -0.22 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.6 | -45.2 | -0.21 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.6 | -45.2 | -0.21 |
| pin_move+pin_value | early | pin limit <$10k | 6-8 | 42.9 | -4.2 | 15.9 | 1.05 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 27.8 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 14-27 | 34.1 | 0.9 | -12.1 | 0.42 |
| money_level+money_moving | early | pin limit <$10k | 10-6 | 62.5 | 4.8 | 9.1 | -0.82 |
| pin_move+sharp_gap | early | pin limit <$10k | 19-9 | 67.9 | 16.9 | 45.9 | 0.76 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.3 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.6 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.5 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.8 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 16-30 | 34.8 | -0.7 | -12.8 | 0.14 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.9 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 7-7 | 50.0 | -0.7 | -8.4 | -0.26 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 6.8 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21 | 27.6 | -2.0 | -14.1 | -0.08 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.6 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 10.8 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 10.8 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -7.8 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.0 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 13.6 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -16.1 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.3 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.6 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 22-9 | 71.0 | 7.9 | 13.4 | 0.48 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.0 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-4 | 42.9 | -11.9 | -17.0 | -0.57 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.7 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-2 | 33.3 | -18.9 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-2 | 33.3 | -18.9 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 39.7 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 39.7 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.8 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.8 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.3 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 56.9 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.4 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.4 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.7 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.7 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.7 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.7 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.7 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.7 | 92.6 | 0.5 |
