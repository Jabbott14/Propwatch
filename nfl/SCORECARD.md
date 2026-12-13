# NFL scorecard

Generated 2026-12-13 21:22 UTC. 93 graded games (3 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 50 on or after it (forward).**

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
this sample ran **57.6% favourites** (n=92)
**53.8% overs** (n=93) and **71.0% moneyline favourites** (n=93) and **51.1% team-total overs** (n=186).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=50 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 4-6 | 40.0 | 49.4 | -9.4 | -2.17 | -21.6 | 0.05 | 30.0 | keep collecting (10/30) |
| pin_move | both | 29-22 | 56.9 | 50.4 | 6.4 | +8.41 | 16.5 | 0.31 | 43.1 | no edge shown yet |
| pin_rlm | both | 5-6 | 45.5 | 36.9 | 8.5 | +4.67 | 42.5 | 0.26 | 54.5 | keep collecting (11/30) |
| pre_move | both | 15-27 | 35.7 | 39.5 | -3.8 | -4.13 | -9.8 | 0.02 | 47.6 | DROP: below break-even |
| follow_move | both | 19-18-1 | 51.4 | 50.0 | 1.3 | -0.45 | -1.2 | -0.43 | 23.7 | no edge shown yet |
| rlm | both | 5-6 | 45.5 | 49.2 | -3.7 | -1.24 | -11.3 | -0.05 | 27.3 | keep collecting (11/30) |
| rlm_ratio | both | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | keep collecting (3/30) |
| money_level | both | 87-61-1 | 58.8 | 55.6 | 3.2 | +0.02 | 0.0 | -0.21 | 39.6 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 68-66 | 50.7 | 48.3 | 2.5 | +0.8 | 0.6 | 0.18 | 47.0 | no edge shown yet |
| money_moving | both | 11-10 | 52.4 | 51.2 | 1.1 | -0.04 | -0.2 | -0.73 | 33.3 | keep collecting (21/30) |
| pin_value | both | 37-43 | 46.2 | 48.0 | -1.7 | -3.37 | -4.2 | 0.54 | 48.8 | no edge shown yet |
| book_lag | both | 11-5 | 68.8 | 46.9 | 21.9 | +8.35 | 52.2 | -1.89 | 31.2 | keep collecting (16/30) |
| consensus_gap | both | 25-37-1 | 40.3 | 39.2 | 1.1 | +2.29 | 3.6 | 1.03 | 54.0 | DROP: below break-even |
| consensus_gap+money_level | both | 9-3-1 | 75.0 | 49.3 | 25.7 | +5.14 | 39.5 | 2.38 | 61.5 | keep collecting (12/30) |
| consensus_gap+pin_value | both | 7-10 | 41.2 | 41.2 | -0.0 | +3.7 | 21.8 | 1.53 | 47.1 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 16-22 | 42.1 | 38.9 | 3.2 | +1.15 | 3.0 | 1.02 | 55.3 | no edge shown yet |
| follow_move+rlm | both | 5-6 | 45.5 | 49.2 | -3.7 | -1.24 | -11.3 | -0.05 | 27.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 4-6 | 40.0 | 49.4 | -9.4 | -2.17 | -21.6 | 0.05 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 10-9 | 52.6 | 51.0 | 1.6 | -0.38 | -2.0 | 0.03 | 36.8 | keep collecting (19/30) |
| money_level+sharp_gap | both | 43-30 | 58.9 | 53.5 | 5.4 | +5.3 | 7.3 | 0.06 | 47.9 | no edge shown yet |
| pin_value+sharp_gap | both | 12-15 | 44.4 | 45.9 | -1.4 | -1.16 | -4.3 | 0.51 | 51.9 | keep collecting (27/30) |
| rlm+rlm_quiet | both | 4-5 | 44.4 | 49.2 | -4.8 | -1.16 | -12.9 | 0.0 | 22.2 | keep collecting (9/30) |
| money_level+pin_move | both | 17-14 | 54.8 | 55.7 | -0.8 | -2.41 | -7.8 | -0.13 | 38.7 | no edge shown yet |
| pre_move+sharp_gap | both | 15-27 | 35.7 | 39.5 | -3.8 | -4.13 | -9.8 | 0.02 | 47.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 8-19 | 29.6 | 36.0 | -6.4 | -2.72 | -10.1 | 0.24 | 48.1 | keep collecting (27/30) |
| pin_value+pre_move | both | 3-8 | 27.3 | 39.9 | -12.6 | -2.0 | -18.2 | 0.98 | 63.6 | keep collecting (11/30) |
| follow_move+money_level | both | 11-9-1 | 55.0 | 50.5 | 4.5 | +1.08 | 5.1 | -0.57 | 23.8 | keep collecting (20/30) |
| follow_move+pin_move | both | 5-6 | 45.5 | 50.6 | -5.2 | -1.49 | -13.5 | -0.91 | 9.1 | keep collecting (11/30) |
| follow_move+sharp_gap | both | 7-7 | 50.0 | 50.4 | -0.4 | -0.53 | -3.8 | -0.54 | 28.6 | keep collecting (14/30) |
| pin_move+sharp_gap | both | 15-11 | 57.7 | 50.1 | 7.6 | +7.33 | 28.2 | 0.06 | 50.0 | keep collecting (26/30) |
| book_lag+money_level | both | 6-2 | 75.0 | 52.4 | 22.6 | +3.1 | 38.7 | -0.11 | 37.5 | keep collecting (8/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 50.5 | 49.5 | +3.32 | 82.9 | -0.72 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 51.0 | -1.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 3-1 | 75.0 | 50.5 | 24.5 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 5-2 | 71.4 | 37.4 | 34.0 | +8.67 | 123.9 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | both | 5-2 | 71.4 | 37.4 | 34.0 | +8.67 | 123.9 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_rlm+pre_move | both | 5-6 | 45.5 | 36.9 | 8.5 | +4.67 | 42.5 | 0.26 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 5-6 | 45.5 | 36.9 | 8.5 | +4.67 | 42.5 | 0.26 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 4-6 | 40.0 | 36.0 | 4.0 | +3.72 | 37.2 | 0.19 | 50.0 | keep collecting (10/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 36.0 | -11.0 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 38.1 | 33.3 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 39.0 | 61.0 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-1 | 88.9 | 44.3 | 44.5 | +7.5 | 83.3 | -1.73 | 22.2 | keep collecting (9/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.3 | 52.7 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 7-5 | 58.3 | 46.5 | 11.8 | +6.08 | 50.7 | 1.23 | 50.0 | keep collecting (12/30) |
| consensus_gap+pin_move | both | 7-5 | 58.3 | 40.8 | 17.5 | +9.26 | 77.2 | 2.7 | 75.0 | keep collecting (12/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.0 | 49.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 7-7 | 50.0 | 52.5 | -2.5 | -0.77 | -5.5 | -0.71 | 35.7 | keep collecting (14/30) |
| money_moving+sharp_gap | both | 8-5 | 61.5 | 52.0 | 9.5 | +2.15 | 16.5 | -0.5 | 38.5 | keep collecting (13/30) |
| follow_move+money_moving | both | 3-2 | 60.0 | 50.6 | 9.4 | +0.81 | 16.3 | -0.3 | 40.0 | keep collecting (5/30) |
| money_moving+pin_move | both | 2-3 | 40.0 | 50.6 | -10.6 | -1.27 | -25.4 | -1.0 | 20.0 | keep collecting (5/30) |
| money_moving+pin_value | both | 3-3 | 50.0 | 51.2 | -1.2 | -0.36 | -6.0 | -0.67 | 50.0 | keep collecting (6/30) |
| consensus_gap+money_moving | both | 1-1 | 50.0 | 43.5 | 6.5 | -0.14 | -6.9 | 0.35 | 50.0 | keep collecting (2/30) |
| money_moving+rlm | both | 1-0 | 100.0 | 49.0 | 51.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | both | 1-0 | 100.0 | 49.0 | 51.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pre_move | both | 2-0 | 100.0 | 43.5 | 56.5 | +2.11 | 105.5 | 1.7 | 50.0 | keep collecting (2/30) |
| money_moving+pre_move | both | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 36.0 | 64.0 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 1-0 | 100.0 | 49.0 | 51.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | both | 1-0 | 100.0 | 49.0 | 51.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 49.0 | 51.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 49.0 | 51.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 4-6 | 40.0 | 49.4 | -9.4 | -2.17 | -21.6 | 0.05 | 30.0 | keep collecting (10/30) |
| pin_move | moneyline | 13-7 | 65.0 | 51.4 | 13.6 | +9.02 | 45.1 | 1.16 | 60.0 | keep collecting (20/30) |
| pin_move | spread | 9-7 | 56.2 | 50.4 | 5.9 | +1.03 | 6.4 | -0.22 | 31.2 | keep collecting (16/30) |
| pin_move | total | 7-8 | 46.7 | 49.2 | -2.5 | -1.63 | -10.9 | -0.27 | 33.3 | keep collecting (15/30) |
| pin_rlm | moneyline | 4-6 | 40.0 | 36.0 | 4.0 | +3.72 | 37.2 | 0.19 | 50.0 | keep collecting (10/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 9-19 | 32.1 | 36.0 | -3.9 | -1.52 | -5.4 | -0.22 | 46.4 | keep collecting (28/30) |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 5-7 | 41.7 | 46.0 | -4.3 | -2.48 | -20.7 | 0.67 | 58.3 | keep collecting (12/30) |
| follow_move | spread | 19-18-1 | 51.4 | 50.0 | 1.3 | -0.45 | -1.2 | -0.43 | 23.7 | no edge shown yet |
| rlm | spread | 5-6 | 45.5 | 49.2 | -3.7 | -1.24 | -11.3 | -0.05 | 27.3 | keep collecting (11/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | keep collecting (3/30) |
| money_level | moneyline | 35-15 | 70.0 | 62.9 | 7.1 | -0.96 | -1.9 | -0.08 | 46.0 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 27-21-1 | 56.2 | 50.6 | 5.7 | +3.0 | 6.1 | -0.09 | 36.7 | no edge shown yet |
| money_level | total | 25-25 | 50.0 | 53.0 | -3.0 | -2.02 | -4.0 | -0.46 | 36.0 | no edge shown yet |
| sharp_gap | moneyline | 18-27 | 40.0 | 44.7 | -4.7 | -5.09 | -11.3 | 0.18 | 48.9 | DROP: below break-even |
| sharp_gap | spread | 23-19 | 54.8 | 50.2 | 4.5 | +1.35 | 3.2 | -0.17 | 38.1 | no edge shown yet |
| sharp_gap | total | 27-20 | 57.4 | 49.9 | 7.5 | +4.54 | 9.7 | 0.49 | 53.2 | no edge shown yet |
| money_moving | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.45 | 0.0 | keep collecting (2/30) |
| money_moving | spread | 7-3 | 70.0 | 50.6 | 19.4 | +3.41 | 34.1 | -0.05 | 40.0 | keep collecting (10/30) |
| money_moving | total | 4-5 | 44.4 | 52.2 | -7.8 | -1.44 | -16.0 | -1.11 | 33.3 | keep collecting (9/30) |
| pin_value | moneyline | 3-8 | 27.3 | 36.0 | -8.7 | +2.3 | 20.9 | 2.14 | 54.5 | keep collecting (11/30) |
| pin_value | spread | 11-5 | 68.8 | 50.6 | 18.1 | +4.57 | 28.6 | 0.31 | 37.5 | keep collecting (16/30) |
| pin_value | total | 7-12 | 36.8 | 48.1 | -11.3 | -5.87 | -30.9 | 0.16 | 47.4 | keep collecting (19/30) |
| pin_value | tt_away | 6-6 | 50.0 | 50.5 | -0.5 | -1.16 | -9.7 | 0.42 | 50.0 | keep collecting (12/30) |
| pin_value | tt_home | 10-12 | 45.5 | 50.5 | -5.1 | -3.21 | -14.6 | 0.32 | 54.5 | keep collecting (22/30) |
| book_lag | moneyline | 6-4 | 60.0 | 44.4 | 15.6 | +4.97 | 49.7 | -3.08 | 30.0 | keep collecting (10/30) |
| book_lag | spread | 5-1 | 83.3 | 51.0 | 32.3 | +3.38 | 56.4 | 0.08 | 33.3 | keep collecting (6/30) |
| consensus_gap | moneyline | 16-34 | 32.0 | 36.6 | -4.6 | -2.31 | -4.6 | 1.21 | 54.0 | DROP: below break-even |
| consensus_gap | spread | 9-3-1 | 75.0 | 50.3 | 24.7 | +4.6 | 35.4 | 0.35 | 53.8 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-8 | 27.3 | 36.0 | -8.7 | +2.3 | 20.9 | 2.14 | 54.5 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 8-19 | 29.6 | 36.0 | -6.4 | -2.72 | -10.1 | 0.24 | 48.1 | keep collecting (27/30) |
| consensus_gap+sharp_gap | moneyline | 9-21 | 30.0 | 36.0 | -6.0 | -3.76 | -12.5 | 1.04 | 50.0 | DROP: below break-even |
| pin_value+pre_move | moneyline | 1-6 | 14.3 | 36.0 | -21.7 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pin_value+sharp_gap | moneyline | 1-6 | 14.3 | 36.0 | -21.7 | -1.7 | -24.3 | 1.26 | 57.1 | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 9-19 | 32.1 | 36.0 | -3.9 | -1.52 | -5.4 | -0.22 | 46.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.7 | 12.0 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 7-4 | 63.6 | 64.0 | -0.4 | -1.38 | -12.6 | 0.59 | 54.5 | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 4-6 | 40.0 | 36.0 | 4.0 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 36.0 | -11.0 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 4-6 | 40.0 | 36.0 | 4.0 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 4-6 | 40.0 | 36.0 | 4.0 | +3.72 | 37.2 | 0.19 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 36.0 | 30.7 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 36.0 | 64.0 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 36.0 | 64.0 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 10-6 | 62.5 | 60.5 | 2.0 | -0.33 | -2.1 | 0.36 | 56.2 | keep collecting (16/30) |
| pin_move+sharp_gap | moneyline | 7-5 | 58.3 | 50.0 | 8.3 | +6.19 | 51.6 | 0.33 | 58.3 | keep collecting (12/30) |
| consensus_gap+pin_move | moneyline | 6-4 | 60.0 | 38.8 | 21.2 | +9.4 | 94.0 | 2.94 | 70.0 | keep collecting (10/30) |
| pin_move+pin_rlm | moneyline | 4-2 | 66.7 | 36.0 | 30.7 | +7.72 | 128.7 | 0.77 | 66.7 | keep collecting (6/30) |
| pin_move+pre_move | moneyline | 4-2 | 66.7 | 36.0 | 30.7 | +7.72 | 128.7 | 0.77 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 36.0 | 64.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 2-1 | 66.7 | 45.3 | 21.3 | +1.2 | 40.1 | 9.67 | 100.0 | keep collecting (3/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 36.0 | 30.7 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| consensus_gap+money_moving | moneyline | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 | -1.3 | 0.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 36.0 | 64.0 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-0 | 100.0 | 36.0 | 64.0 | +1.24 | 124.0 | 3.4 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-2-1 | 77.8 | 50.6 | 27.2 | +3.93 | 39.3 | 0.2 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 50.7 | 16.0 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 7-1 | 87.5 | 50.0 | 37.5 | +4.91 | 61.3 | 0.94 | 75.0 | keep collecting (8/30) |
| follow_move+rlm | spread | 5-6 | 45.5 | 49.2 | -3.7 | -1.24 | -11.3 | -0.05 | 27.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-6 | 40.0 | 49.4 | -9.4 | -2.17 | -21.6 | 0.05 | 30.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-4 | 69.2 | 50.9 | 18.4 | +3.79 | 29.1 | 0.42 | 38.5 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 17-12 | 58.6 | 50.6 | 8.0 | +3.06 | 10.5 | -0.09 | 41.4 | keep collecting (29/30) |
| pin_value+sharp_gap | spread | 7-4 | 63.6 | 50.6 | 13.0 | +2.09 | 19.0 | 0.18 | 36.4 | keep collecting (11/30) |
| rlm+rlm_quiet | spread | 4-5 | 44.4 | 49.2 | -4.8 | -1.16 | -12.9 | 0.0 | 22.2 | keep collecting (9/30) |
| follow_move+money_level | spread | 11-9-1 | 55.0 | 50.5 | 4.5 | +1.08 | 5.1 | -0.57 | 23.8 | keep collecting (20/30) |
| follow_move+pin_move | spread | 5-6 | 45.5 | 50.6 | -5.2 | -1.49 | -13.5 | -0.91 | 9.1 | keep collecting (11/30) |
| follow_move+sharp_gap | spread | 7-7 | 50.0 | 50.4 | -0.4 | -0.53 | -3.8 | -0.54 | 28.6 | keep collecting (14/30) |
| money_level+pin_move | spread | 6-7 | 46.2 | 50.7 | -4.6 | -1.67 | -12.8 | -0.42 | 23.1 | keep collecting (13/30) |
| pin_move+sharp_gap | spread | 5-4 | 55.6 | 50.8 | 4.8 | +0.47 | 5.2 | -0.72 | 22.2 | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 51.0 | -1.0 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 3-1 | 75.0 | 50.5 | 24.5 | +1.58 | 39.5 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.07 | -35.8 | -0.17 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-1 | 80.0 | 51.0 | 29.0 | +2.47 | 49.4 | 0.2 | 40.0 | keep collecting (5/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.0 | 49.0 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.0 | 49.0 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-1 | 80.0 | 51.0 | 29.0 | +2.52 | 50.4 | -0.3 | 20.0 | keep collecting (5/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 51.0 | 24.0 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 51.0 | -1.0 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.0 | 49.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 4-3 | 57.1 | 51.0 | 6.1 | +0.54 | 7.8 | -0.14 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 4-2 | 66.7 | 51.0 | 15.6 | +1.59 | 26.5 | -0.42 | 33.3 | keep collecting (6/30) |
| follow_move+money_moving | spread | 3-2 | 60.0 | 50.6 | 9.4 | +0.81 | 16.3 | -0.3 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.0 | 49.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 51.0 | 49.0 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | spread | 2-1 | 66.7 | 51.0 | 15.6 | +0.73 | 24.4 | 0.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 51.0 | 15.6 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 1-0 | 100.0 | 49.0 | 51.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 49.0 | 51.0 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.0 | 49.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 51.0 | 49.0 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm_quiet | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.91 | 90.9 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 4-3 | 57.1 | 51.7 | 5.4 | +0.64 | 9.1 | -0.71 | 42.9 | keep collecting (7/30) |
| pre_move+sharp_gap | total | 5-7 | 41.7 | 46.0 | -4.3 | -2.48 | -20.7 | 0.67 | 58.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 16-12 | 57.1 | 52.6 | 4.6 | +2.57 | 9.2 | 0.04 | 50.0 | keep collecting (28/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 46.0 | 20.7 | +0.7 | 23.4 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_value+sharp_gap | total | 4-5 | 44.4 | 47.8 | -3.3 | -1.55 | -17.3 | 0.33 | 66.7 | keep collecting (9/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 49.2 | 10.8 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 2-3 | 40.0 | 49.2 | -9.2 | -1.22 | -24.4 | 0.0 | 20.0 | keep collecting (5/30) |
| money_level+pin_value | total | 1-5 | 16.7 | 51.3 | -34.7 | -4.17 | -69.5 | -0.83 | 33.3 | keep collecting (6/30) |
| money_level+money_moving | total | 3-4 | 42.9 | 54.0 | -11.1 | -1.31 | -18.7 | -1.29 | 28.6 | keep collecting (7/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-2 | 33.3 | 51.3 | -18.0 | -1.13 | -37.7 | -2.0 | 33.3 | keep collecting (3/30) |
| money_moving+sharp_gap | total | 4-3 | 57.1 | 52.9 | 4.3 | +0.56 | 8.0 | -0.57 | 42.9 | keep collecting (7/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 28-32-1 | 46.7 | 44.0 | 2.7 | +1.65 | 2.7 |  |  | no edge shown yet |
| pin_move | both | 62-58 | 51.7 | 49.1 | 2.6 | +0.58 | 0.5 |  |  | no edge shown yet |
| money_delta | both | 21-29 | 42.0 | 46.1 | -4.1 | -5.38 | -10.8 |  |  | no edge shown yet |
| pin_rlm | both | 8-19 | 29.6 | 42.6 | -13.0 | -10.42 | -38.6 |  |  | keep collecting (27/30) |
| pre_move | both | 1-3 | 25.0 | 39.2 | -14.2 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 103-92-1 | 52.8 | 49.7 | 3.1 | +1.26 | 0.6 |  |  | no edge shown yet |
| rlm | both | 29-36-1 | 44.6 | 44.4 | 0.2 | -1.48 | -2.2 |  |  | no edge shown yet |
| rlm_ratio | both | 7-15 | 31.8 | 42.9 | -11.1 | -7.42 | -33.7 |  |  | keep collecting (22/30) |
| money_level | both | 85-63-1 | 57.4 | 54.7 | 2.7 | -0.99 | -0.7 |  |  | no edge shown yet |
| sharp_gap | both | 63-73-1 | 46.3 | 48.6 | -2.3 | -12.15 | -8.9 |  |  | no edge shown yet |
| money_moving | both | 63-75-1 | 45.7 | 51.1 | -5.4 | -17.82 | -12.8 |  |  | DROP: below break-even |
| pin_value | both | 59-72 | 45.0 | 48.8 | -3.7 | -13.39 | -10.2 |  |  | DROP: below break-even |
| consensus_gap | both | 23-38-1 | 37.7 | 38.6 | -0.9 | +0.73 | 1.2 |  |  | DROP: below break-even |
| follow_move+money_level | both | 36-20 | 64.3 | 55.4 | 8.9 | +4.86 | 8.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 26-30-1 | 46.4 | 50.9 | -4.5 | -8.41 | -14.7 |  |  | no edge shown yet |
| money_level+money_moving | both | 39-36 | 52.0 | 55.3 | -3.3 | -6.34 | -8.5 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 9-18 | 33.3 | 45.5 | -12.2 | -9.98 | -37.0 |  |  | keep collecting (27/30) |
| money_moving+pin_move | both | 28-31 | 47.5 | 49.9 | -2.5 | -6.5 | -11.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 38-49 | 43.7 | 49.8 | -6.1 | -12.74 | -14.6 |  |  | DROP: below break-even |
| pin_move+sharp_gap | both | 32-35 | 47.8 | 48.3 | -0.5 | -6.28 | -9.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 10-15 | 40.0 | 37.1 | 2.9 | +1.69 | 6.8 |  |  | keep collecting (25/30) |
| consensus_gap+rlm | both | 8-14 | 36.4 | 36.0 | 0.4 | +0.94 | 4.3 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | both | 8-13 | 38.1 | 36.0 | 2.1 | +1.94 | 9.2 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | both | 2-8 | 20.0 | 36.0 | -16.0 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 9-25-1 | 26.5 | 37.7 | -11.2 | -10.01 | -28.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 29-36-1 | 44.6 | 44.4 | 0.2 | -1.48 | -2.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 28-32-1 | 46.7 | 44.0 | 2.7 | +1.65 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 7-15 | 31.8 | 42.9 | -11.1 | -7.42 | -33.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 33-31 | 51.6 | 48.8 | 2.7 | -2.09 | -3.3 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 28-32-1 | 46.7 | 44.0 | 2.7 | +1.65 | 2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 7-15 | 31.8 | 42.9 | -11.1 | -7.42 | -33.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 14-21 | 40.0 | 45.3 | -5.3 | -6.84 | -19.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 6-12 | 33.3 | 41.8 | -8.5 | -5.29 | -29.4 |  |  | keep collecting (18/30) |
| rlm_quiet+sharp_gap | both | 13-17 | 43.3 | 44.8 | -1.5 | -3.71 | -12.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 7-15 | 31.8 | 42.9 | -11.1 | -7.42 | -33.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 55-47 | 53.9 | 49.3 | 4.6 | +5.22 | 5.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 7-14 | 33.3 | 43.3 | -9.9 | -6.42 | -30.6 |  |  | keep collecting (21/30) |
| money_moving+pin_rlm | both | 7-13 | 35.0 | 44.4 | -9.4 | -5.74 | -28.7 |  |  | keep collecting (20/30) |
| money_moving+rlm | both | 11-17-1 | 39.3 | 46.6 | -7.4 | -6.06 | -20.9 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | both | 10-13-1 | 43.5 | 46.2 | -2.7 | -2.93 | -12.2 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | both | 6-10 | 37.5 | 44.9 | -7.4 | -3.74 | -23.3 |  |  | keep collecting (16/30) |
| pin_move+pin_rlm | both | 8-18 | 30.8 | 42.9 | -12.1 | -9.42 | -36.2 |  |  | keep collecting (26/30) |
| pin_move+rlm | both | 25-30 | 45.5 | 44.6 | 0.8 | -0.19 | -0.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 24-26 | 48.0 | 44.2 | 3.8 | +2.94 | 5.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 7-14 | 33.3 | 43.3 | -9.9 | -6.42 | -30.6 |  |  | keep collecting (21/30) |
| pin_rlm+rlm | both | 7-14 | 33.3 | 43.3 | -9.9 | -6.42 | -30.6 |  |  | keep collecting (21/30) |
| pin_rlm+rlm_quiet | both | 6-11 | 35.3 | 42.2 | -6.9 | -4.29 | -25.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_ratio | both | 7-14 | 33.3 | 43.3 | -9.9 | -6.42 | -30.6 |  |  | keep collecting (21/30) |
| pin_rlm+sharp_gap | both | 8-19 | 29.6 | 42.6 | -13.0 | -10.42 | -38.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 30-17 | 63.8 | 54.3 | 9.5 | +5.32 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 34-31-1 | 52.3 | 53.4 | -1.1 | -2.06 | -3.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 8-18 | 30.8 | 37.7 | -6.9 | -3.93 | -15.1 |  |  | keep collecting (26/30) |
| pin_move+pin_value | both | 15-18 | 45.5 | 45.9 | -0.4 | -2.05 | -6.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 8-11 | 42.1 | 47.6 | -5.5 | -2.88 | -15.2 |  |  | keep collecting (19/30) |
| money_delta+pin_move | both | 10-14 | 41.7 | 46.6 | -4.9 | -4.02 | -16.7 |  |  | keep collecting (24/30) |
| money_delta+rlm | both | 8-11 | 42.1 | 47.6 | -5.5 | -2.88 | -15.2 |  |  | keep collecting (19/30) |
| money_delta+rlm_quiet | both | 7-8 | 46.7 | 47.2 | -0.5 | -0.75 | -5.0 |  |  | keep collecting (15/30) |
| money_delta+sharp_gap | both | 16-19 | 45.7 | 45.3 | 0.4 | +0.07 | 0.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 4-6 | 40.0 | 36.0 | 4.0 | +1.93 | 19.3 |  |  | keep collecting (10/30) |
| consensus_gap+money_moving | both | 5-17 | 22.7 | 38.5 | -15.8 | -5.27 | -24.0 |  |  | keep collecting (22/30) |
| consensus_gap+pin_rlm | both | 2-11 | 15.4 | 36.0 | -20.6 | -7.96 | -61.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | both | 7-16 | 30.4 | 39.8 | -9.4 | -2.43 | -10.6 |  |  | keep collecting (23/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 18-23 | 43.9 | 46.1 | -2.2 | -2.07 | -5.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 6-8 | 42.9 | 43.9 | -1.0 | -1.61 | -11.5 |  |  | keep collecting (14/30) |
| money_delta+pin_value | both | 2-7 | 22.2 | 43.6 | -21.3 | -5.23 | -58.1 |  |  | keep collecting (9/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 10-20 | 33.3 | 46.9 | -13.5 | -8.3 | -27.7 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-7 | 12.5 | 38.9 | -26.4 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 39.2 | -14.2 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 17-18 | 48.6 | 50.7 | -2.1 | -2.87 | -8.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 8-8-1 | 50.0 | 45.1 | 4.9 | +1.37 | 8.1 |  |  | keep collecting (16/30) |
| follow_move+pin_value | both | 12-11 | 52.2 | 46.2 | 6.0 | +2.24 | 9.7 |  |  | keep collecting (23/30) |
| pin_value+rlm | both | 4-6 | 40.0 | 40.0 | 0.0 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | both | 4-6 | 40.0 | 40.0 | 0.0 | +0.26 | 2.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | both | 5-5 | 50.0 | 45.7 | 4.3 | +0.39 | 3.9 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | both | 1-3 | 25.0 | 38.5 | -13.5 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_delta+money_level | both | 4-1 | 80.0 | 40.6 | 39.4 | +4.5 | 90.0 |  |  | keep collecting (5/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 41.0 | 9.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 41.0 | 9.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 41.0 | 9.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 8-14 | 36.4 | 37.3 | -0.9 | +0.94 | 4.3 |  |  | keep collecting (22/30) |
| rlm_quiet | spread | 7-12-1 | 36.8 | 49.4 | -12.6 | -5.2 | -26.0 |  |  | keep collecting (19/30) |
| rlm_quiet | total | 13-6 | 68.4 | 46.4 | 22.0 | +5.91 | 31.1 |  |  | keep collecting (19/30) |
| pin_move | moneyline | 16-24 | 40.0 | 47.9 | -7.9 | -7.6 | -19.0 |  |  | DROP: below break-even |
| pin_move | spread | 15-24 | 38.5 | 50.0 | -11.5 | -9.99 | -25.6 |  |  | DROP: below break-even |
| pin_move | total | 31-9 | 77.5 | 49.4 | 28.1 | +19.17 | 47.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 47.0 | -47.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 4-8 | 33.3 | 40.7 | -7.3 | -0.07 | -0.6 |  |  | keep collecting (12/30) |
| money_delta | spread | 8-8 | 50.0 | 49.2 | 0.8 | -0.53 | -3.3 |  |  | keep collecting (16/30) |
| money_delta | total | 9-13 | 40.9 | 46.7 | -5.8 | -4.78 | -21.7 |  |  | keep collecting (22/30) |
| pin_rlm | moneyline | 2-12 | 14.3 | 38.0 | -23.7 | -8.96 | -64.0 |  |  | keep collecting (14/30) |
| pin_rlm | spread | 2-5 | 28.6 | 49.0 | -20.4 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| pin_rlm | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| pre_move | moneyline | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 22-25 | 46.8 | 50.3 | -3.5 | -5.22 | -11.1 |  |  | no edge shown yet |
| follow_move | spread | 19-24-1 | 44.2 | 50.1 | -5.9 | -6.27 | -14.3 |  |  | no edge shown yet |
| follow_move | total | 28-10 | 73.7 | 49.2 | 24.5 | +15.57 | 41.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 18-13 | 58.1 | 49.3 | 8.7 | +3.08 | 9.9 |  |  | no edge shown yet |
| follow_move | tt_home | 16-20 | 44.4 | 49.3 | -4.9 | -5.9 | -16.4 |  |  | no edge shown yet |
| rlm | moneyline | 8-16 | 33.3 | 38.3 | -5.0 | -1.06 | -4.4 |  |  | keep collecting (24/30) |
| rlm | spread | 7-13-1 | 35.0 | 49.5 | -14.5 | -6.2 | -29.5 |  |  | keep collecting (20/30) |
| rlm | total | 14-7 | 66.7 | 46.4 | 20.3 | +5.78 | 27.5 |  |  | keep collecting (21/30) |
| rlm_ratio | moneyline | 2-9 | 18.2 | 38.5 | -20.4 | -5.96 | -54.2 |  |  | keep collecting (11/30) |
| rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| rlm_ratio | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | keep collecting (6/30) |
| money_level | moneyline | 34-16 | 68.0 | 60.6 | 7.4 | -0.09 | -0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 23-25-1 | 47.9 | 50.6 | -2.6 | -4.37 | -8.9 |  |  | no edge shown yet |
| money_level | total | 28-22 | 56.0 | 52.9 | 3.1 | +3.47 | 6.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 15-31 | 32.6 | 45.7 | -13.1 | -14.49 | -31.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 23-21-1 | 52.3 | 50.1 | 2.1 | +0.46 | 1.0 |  |  | no edge shown yet |
| sharp_gap | total | 25-21 | 54.3 | 50.0 | 4.3 | +1.88 | 4.1 |  |  | no edge shown yet |
| money_moving | moneyline | 20-26 | 43.5 | 53.0 | -9.6 | -8.15 | -17.7 |  |  | no edge shown yet |
| money_moving | spread | 18-26-1 | 40.9 | 49.9 | -9.0 | -9.25 | -20.6 |  |  | DROP: below break-even |
| money_moving | total | 25-23 | 52.1 | 50.3 | 1.8 | -0.42 | -0.9 |  |  | no edge shown yet |
| pin_value | moneyline | 4-13 | 23.5 | 36.0 | -12.5 | -2.03 | -11.9 |  |  | keep collecting (17/30) |
| pin_value | spread | 10-14 | 41.7 | 50.3 | -8.6 | -5.2 | -21.7 |  |  | keep collecting (24/30) |
| pin_value | total | 13-11 | 54.2 | 50.7 | 3.5 | +0.46 | 1.9 |  |  | keep collecting (24/30) |
| pin_value | tt_away | 13-19 | 40.6 | 50.6 | -9.9 | -7.67 | -24.0 |  |  | no edge shown yet |
| pin_value | tt_home | 19-15 | 55.9 | 51.1 | 4.8 | +1.05 | 3.1 |  |  | no edge shown yet |
| consensus_gap | moneyline | 18-32 | 36.0 | 36.0 | 0.0 | +2.39 | 4.8 |  |  | DROP: below break-even |
| consensus_gap | spread | 5-6-1 | 45.5 | 50.5 | -5.0 | -1.67 | -13.9 |  |  | keep collecting (11/30) |
| consensus_gap+follow_move | moneyline | 8-15 | 34.8 | 36.0 | -1.2 | -0.06 | -0.3 |  |  | keep collecting (23/30) |
| consensus_gap+rlm | moneyline | 8-14 | 36.4 | 36.0 | 0.4 | +0.94 | 4.3 |  |  | keep collecting (22/30) |
| consensus_gap+rlm_quiet | moneyline | 8-13 | 38.1 | 36.0 | 2.1 | +1.94 | 9.2 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | moneyline | 2-8 | 20.0 | 36.0 | -16.0 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| consensus_gap+sharp_gap | moneyline | 8-22 | 26.7 | 36.0 | -9.3 | -7.9 | -26.3 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 8-16 | 33.3 | 38.3 | -5.0 | -1.06 | -4.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 8-14 | 36.4 | 37.3 | -0.9 | +0.94 | 4.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 2-9 | 18.2 | 38.5 | -20.4 | -5.96 | -54.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 6-12 | 33.3 | 46.9 | -13.6 | -7.82 | -43.5 |  |  | keep collecting (18/30) |
| money_level+money_moving | moneyline | 17-13 | 56.7 | 60.3 | -3.6 | -3.12 | -10.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 8-14 | 36.4 | 37.3 | -0.9 | +0.94 | 4.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 2-9 | 18.2 | 38.5 | -20.4 | -5.96 | -54.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 2-10 | 16.7 | 40.7 | -24.0 | -6.96 | -58.0 |  |  | keep collecting (12/30) |
| rlm_quiet+rlm_ratio | moneyline | 2-7 | 22.2 | 36.0 | -13.8 | -3.96 | -44.0 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | moneyline | 2-8 | 20.0 | 38.8 | -18.8 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| rlm_ratio+sharp_gap | moneyline | 2-9 | 18.2 | 38.5 | -20.4 | -5.96 | -54.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-16 | 30.4 | 36.0 | -5.6 | -2.82 | -12.3 |  |  | keep collecting (23/30) |
| follow_move+pin_move | moneyline | 16-19 | 45.7 | 48.8 | -3.1 | -2.6 | -7.4 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 9-9 | 50.0 | 57.8 | -7.8 | -2.83 | -15.7 |  |  | keep collecting (18/30) |
| money_moving+sharp_gap | moneyline | 9-21 | 30.0 | 49.1 | -19.1 | -11.17 | -37.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+rlm | moneyline | 7-13 | 35.0 | 38.8 | -3.8 | +0.18 | 0.9 |  |  | keep collecting (20/30) |
| pin_move+rlm_quiet | moneyline | 7-11 | 38.9 | 37.6 | 1.3 | +2.18 | 12.1 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 4-6 | 40.0 | 36.0 | 4.0 | +1.93 | 19.3 |  |  | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 5-13 | 27.8 | 36.0 | -8.2 | -1.27 | -7.1 |  |  | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 2-11 | 15.4 | 36.0 | -20.6 | -7.96 | -61.2 |  |  | keep collecting (13/30) |
| consensus_gap+pin_value | moneyline | 4-13 | 23.5 | 36.0 | -12.5 | -2.03 | -11.9 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 4-7 | 36.4 | 41.1 | -4.7 | +0.93 | 8.5 |  |  | keep collecting (11/30) |
| money_delta+pin_move | moneyline | 1-6 | 14.3 | 44.0 | -29.7 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| money_delta+pin_rlm | moneyline | 1-6 | 14.3 | 40.0 | -25.7 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 4-8 | 33.3 | 40.7 | -7.3 | -0.07 | -0.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 5-12 | 29.4 | 50.8 | -21.4 | -8.56 | -50.4 |  |  | keep collecting (17/30) |
| money_moving+pin_rlm | moneyline | 1-7 | 12.5 | 39.5 | -27.0 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| money_moving+pin_value | moneyline | 1-7 | 12.5 | 36.0 | -23.5 | -3.2 | -40.0 |  |  | keep collecting (8/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 2-11 | 15.4 | 38.2 | -22.8 | -7.96 | -61.2 |  |  | keep collecting (13/30) |
| pin_move+pin_value | moneyline | 1-9 | 10.0 | 36.0 | -26.0 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 5-14 | 26.3 | 44.8 | -18.5 | -10.01 | -52.7 |  |  | keep collecting (19/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 36.0 | -36.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 36.0 | -36.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 2-12 | 14.3 | 38.0 | -23.7 | -8.96 | -64.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-9 | 0.0 | 36.0 | -36.0 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 14-8 | 63.6 | 61.5 | 2.2 | -3.16 | -14.4 |  |  | keep collecting (22/30) |
| follow_move+money_moving | moneyline | 7-12 | 36.8 | 53.7 | -16.8 | -7.85 | -41.3 |  |  | keep collecting (19/30) |
| money_level+pin_move | moneyline | 9-6 | 60.0 | 60.3 | -0.3 | -2.78 | -18.5 |  |  | keep collecting (15/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 36.0 | 30.7 | +3.9 | 65.0 |  |  | keep collecting (6/30) |
| follow_move+pin_value | moneyline | 1-6 | 14.3 | 36.0 | -21.7 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 36.0 | 14.0 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | moneyline | 1-5 | 16.7 | 36.0 | -19.3 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | moneyline | 2-8 | 20.0 | 38.8 | -18.8 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| pin_move+rlm_ratio | moneyline | 2-8 | 20.0 | 38.8 | -18.8 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| pin_rlm+rlm | moneyline | 2-8 | 20.0 | 38.8 | -18.8 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | moneyline | 2-6 | 25.0 | 36.0 | -11.0 | -2.96 | -37.0 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | moneyline | 2-8 | 20.0 | 38.8 | -18.8 | -4.96 | -49.6 |  |  | keep collecting (10/30) |
| money_moving+rlm | moneyline | 1-7 | 12.5 | 43.0 | -30.5 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | moneyline | 1-5 | 16.7 | 40.7 | -24.0 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_moving+rlm_ratio | moneyline | 1-5 | 16.7 | 40.7 | -24.0 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | moneyline | 0-3 | 0.0 | 36.0 | -36.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| follow_move+money_delta | moneyline | 1-4 | 20.0 | 47.2 | -27.2 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_delta+rlm | moneyline | 1-4 | 20.0 | 47.2 | -27.2 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | moneyline | 1-3 | 25.0 | 43.0 | -18.0 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_delta+money_level | moneyline | 2-1 | 66.7 | 36.0 | 30.7 | +2.76 | 92.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-2 | 33.3 | 45.3 | -12.0 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 36.0 | -36.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 7-9 | 43.8 | 50.8 | -7.0 | -2.64 | -16.5 |  |  | keep collecting (16/30) |
| follow_move+money_moving | spread | 8-15-1 | 34.8 | 50.0 | -15.2 | -7.52 | -31.3 |  |  | keep collecting (23/30) |
| money_level+money_moving | spread | 8-13 | 38.1 | 50.4 | -12.3 | -5.8 | -27.6 |  |  | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 4-4 | 50.0 | 50.5 | -0.5 | -0.45 | -5.6 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 13-19 | 40.6 | 50.1 | -9.4 | -6.94 | -21.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| follow_move+rlm | spread | 7-13-1 | 35.0 | 49.5 | -14.5 | -6.2 | -29.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-12-1 | 36.8 | 49.4 | -12.6 | -5.2 | -26.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 11-13 | 45.8 | 50.2 | -4.3 | -2.78 | -11.6 |  |  | keep collecting (24/30) |
| money_moving+pin_move | spread | 8-15 | 34.8 | 49.8 | -15.0 | -7.41 | -32.2 |  |  | keep collecting (23/30) |
| money_moving+pin_rlm | spread | 2-5 | 28.6 | 49.0 | -20.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 3-9-1 | 25.0 | 49.5 | -24.5 | -6.1 | -46.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | spread | 3-8-1 | 27.3 | 49.4 | -22.1 | -5.1 | -42.5 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 13-16 | 44.8 | 50.0 | -5.2 | -4.02 | -13.9 |  |  | keep collecting (29/30) |
| pin_move+pin_rlm | spread | 2-5 | 28.6 | 49.0 | -20.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 5-12 | 29.4 | 49.6 | -20.2 | -7.24 | -42.6 |  |  | keep collecting (17/30) |
| pin_move+rlm_quiet | spread | 5-11 | 31.2 | 49.5 | -18.2 | -6.24 | -39.0 |  |  | keep collecting (16/30) |
| pin_move+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 11-14 | 44.0 | 50.0 | -6.0 | -3.75 | -15.0 |  |  | keep collecting (25/30) |
| pin_rlm+rlm | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 2-5 | 28.6 | 49.0 | -20.4 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 7-12-1 | 36.8 | 49.4 | -12.6 | -5.2 | -26.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 4-7 | 36.4 | 49.7 | -13.4 | -3.14 | -28.6 |  |  | keep collecting (11/30) |
| rlm_quiet+rlm_ratio | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 4-6 | 40.0 | 49.6 | -9.6 | -2.14 | -21.4 |  |  | keep collecting (10/30) |
| rlm_ratio+sharp_gap | spread | 1-4 | 20.0 | 49.0 | -29.0 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 10-12-1 | 45.5 | 50.6 | -5.2 | -2.9 | -12.6 |  |  | keep collecting (22/30) |
| pin_move+pin_value | spread | 2-6 | 25.0 | 50.0 | -25.0 | -4.27 | -53.4 |  |  | keep collecting (8/30) |
| money_level+pin_value | spread | 9-11 | 45.0 | 50.4 | -5.4 | -3.15 | -15.8 |  |  | keep collecting (20/30) |
| money_moving+pin_value | spread | 2-6 | 25.0 | 50.3 | -25.3 | -4.3 | -53.7 |  |  | keep collecting (8/30) |
| money_level+pin_move | spread | 6-8 | 42.9 | 50.6 | -7.7 | -2.53 | -18.1 |  |  | keep collecting (14/30) |
| consensus_gap+money_level | spread | 4-6-1 | 40.0 | 50.6 | -10.6 | -2.53 | -23.0 |  |  | keep collecting (10/30) |
| consensus_gap+money_moving | spread | 0-4 | 0.0 | 50.0 | -50.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-3 | 50.0 | 50.7 | -0.7 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.5 | -25.5 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 6-7 | 46.2 | 49.3 | -3.1 | -1.31 | -10.1 |  |  | keep collecting (13/30) |
| money_delta+sharp_gap | spread | 5-4 | 55.6 | 49.4 | 6.1 | +0.69 | 7.7 |  |  | keep collecting (9/30) |
| follow_move+money_delta | spread | 1-6 | 14.3 | 49.6 | -35.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 2-6 | 25.0 | 49.5 | -24.5 | -4.05 | -50.6 |  |  | keep collecting (8/30) |
| money_delta+rlm | spread | 1-6 | 14.3 | 49.6 | -35.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | spread | 1-5 | 16.7 | 49.3 | -32.7 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+pin_rlm | spread | 2-2 | 50.0 | 49.0 | 1.0 | -0.05 | -1.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | spread | 1-2 | 33.3 | 49.0 | -15.6 | -1.05 | -34.9 |  |  | keep collecting (3/30) |
| follow_move+pin_value | spread | 2-2 | 50.0 | 51.0 | -1.0 | -0.27 | -6.9 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.3 | -17.0 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 49.0 | -49.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | spread | 1-0 | 100.0 | 49.0 | 51.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 15-4 | 78.9 | 49.4 | 29.6 | +9.47 | 49.8 |  |  | keep collecting (19/30) |
| money_moving+sharp_gap | total | 16-12 | 57.1 | 50.3 | 6.9 | +2.46 | 8.8 |  |  | keep collecting (28/30) |
| pin_move+sharp_gap | total | 16-7 | 69.6 | 49.1 | 20.4 | +7.48 | 32.5 |  |  | keep collecting (23/30) |
| follow_move+money_level | total | 15-3 | 83.3 | 52.2 | 31.1 | +10.66 | 59.2 |  |  | keep collecting (18/30) |
| follow_move+pin_move | total | 26-8 | 76.5 | 49.3 | 27.2 | +15.75 | 46.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 16-6 | 72.7 | 48.9 | 23.8 | +8.52 | 38.7 |  |  | keep collecting (22/30) |
| money_level+pin_move | total | 15-3 | 83.3 | 52.2 | 31.1 | +10.62 | 59.0 |  |  | keep collecting (18/30) |
| money_level+sharp_gap | total | 15-10 | 60.0 | 52.7 | 7.3 | +3.67 | 14.7 |  |  | keep collecting (25/30) |
| follow_move+money_delta | total | 6-1 | 85.7 | 46.0 | 39.7 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| follow_move+rlm | total | 14-7 | 66.7 | 46.4 | 20.3 | +5.78 | 27.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-6 | 68.4 | 46.4 | 22.0 | +5.91 | 31.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 7-2 | 77.8 | 46.0 | 31.8 | +4.31 | 47.9 |  |  | keep collecting (9/30) |
| money_delta+rlm | total | 6-1 | 85.7 | 46.0 | 39.7 | +4.45 | 63.6 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | total | 5-1 | 83.3 | 46.0 | 37.3 | +3.58 | 59.6 |  |  | keep collecting (6/30) |
| money_delta+sharp_gap | total | 7-7 | 50.0 | 46.6 | 3.4 | -0.55 | -3.9 |  |  | keep collecting (14/30) |
| money_level+money_moving | total | 14-10 | 58.3 | 53.3 | 5.0 | +2.58 | 10.7 |  |  | keep collecting (24/30) |
| pin_move+rlm | total | 13-5 | 72.2 | 46.4 | 25.8 | +6.87 | 38.2 |  |  | keep collecting (18/30) |
| pin_move+rlm_quiet | total | 12-4 | 75.0 | 46.5 | 28.5 | +7.0 | 43.7 |  |  | keep collecting (16/30) |
| rlm+rlm_quiet | total | 13-6 | 68.4 | 46.4 | 22.0 | +5.91 | 31.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 8-4 | 66.7 | 46.0 | 20.7 | +3.26 | 27.2 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 7-3 | 70.0 | 46.0 | 24.0 | +3.39 | 33.9 |  |  | keep collecting (10/30) |
| money_level+pin_value | total | 7-6 | 53.8 | 53.4 | 0.5 | +0.16 | 1.2 |  |  | keep collecting (13/30) |
| money_moving+pin_value | total | 7-7 | 50.0 | 51.1 | -1.1 | -0.8 | -5.7 |  |  | keep collecting (14/30) |
| pin_move+pin_value | total | 12-3 | 80.0 | 50.3 | 29.7 | +7.63 | 50.8 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | total | 5-5 | 50.0 | 50.0 | 0.0 | -0.53 | -5.3 |  |  | keep collecting (10/30) |
| follow_move+money_moving | total | 11-3 | 78.6 | 48.9 | 29.7 | +6.96 | 49.7 |  |  | keep collecting (14/30) |
| money_delta+money_moving | total | 8-9 | 47.1 | 46.9 | 0.1 | -1.69 | -9.9 |  |  | keep collecting (17/30) |
| money_moving+rlm | total | 7-1 | 87.5 | 46.0 | 41.5 | +5.32 | 66.5 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | total | 6-0 | 100.0 | 46.0 | 54.0 | +5.45 | 90.8 |  |  | keep collecting (6/30) |
| follow_move+pin_value | total | 8-3 | 72.7 | 50.4 | 22.4 | +4.11 | 37.4 |  |  | keep collecting (11/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 46.0 | 29.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 46.0 | 29.0 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-4 | 33.3 | 47.3 | -14.0 | -2.23 | -37.1 |  |  | keep collecting (6/30) |
| follow_move+pin_rlm | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 46.0 | 34.0 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 46.0 | 34.0 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| pin_move+pin_rlm | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 46.0 | 29.0 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 3-1 | 75.0 | 46.0 | 29.0 | +1.72 | 43.0 |  |  | keep collecting (4/30) |
| rlm_ratio+sharp_gap | total | 4-2 | 66.7 | 46.0 | 20.7 | +1.59 | 26.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 3-0 | 100.0 | 46.0 | 54.0 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_delta+rlm_ratio | total | 3-0 | 100.0 | 46.0 | 54.0 | +2.72 | 90.7 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 46.0 | 54.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 47.0 | -47.0 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 53.0 | 47.0 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 6-12 | 33.3 | 46.7 | -13.4 | -6.5 | -36.1 | 0.06 | 27.8 | keep collecting (18/30) |
| pin_move | both | 43-37 | 53.8 | 53.7 | 0.0 | +2.85 | 3.6 | 0.57 | 47.5 | no edge shown yet |
| pin_rlm | both | 6-10 | 37.5 | 30.1 | 7.4 | +1.75 | 10.9 | -0.07 | 62.5 | keep collecting (16/30) |
| pre_move | both | 23-43 | 34.8 | 35.6 | -0.7 | -10.73 | -16.3 | -0.09 | 47.0 | DROP: below break-even |
| follow_move | both | 32-31-1 | 50.8 | 51.3 | -0.5 | -2.0 | -3.1 | -0.28 | 23.4 | no edge shown yet |
| rlm | both | 6-12 | 33.3 | 45.0 | -11.7 | -6.41 | -35.6 | 0.0 | 27.8 | keep collecting (18/30) |
| rlm_ratio | both | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | keep collecting (5/30) |
| money_level | both | 157-94-1 | 62.5 | 58.3 | 4.3 | +17.53 | 7.0 | -0.26 | 34.1 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 128-107 | 54.5 | 48.7 | 5.8 | +11.79 | 5.0 | 0.12 | 41.7 | no edge shown yet |
| money_moving | both | 26-19 | 57.8 | 52.2 | 5.6 | +3.35 | 7.4 | -0.36 | 33.3 | no edge shown yet |
| pin_value | both | 71-68 | 51.1 | 48.0 | 3.0 | +1.15 | 0.8 | 0.39 | 41.0 | no edge shown yet |
| book_lag | both | 13-8 | 61.9 | 46.5 | 15.4 | +7.3 | 34.7 | -1.26 | 42.9 | keep collecting (21/30) |
| consensus_gap | both | 42-68-1 | 38.2 | 35.1 | 3.0 | -10.3 | -9.3 | 0.64 | 53.2 | DROP: below break-even |
| follow_move+rlm | both | 6-12 | 33.3 | 45.0 | -11.7 | -6.41 | -35.6 | 0.0 | 27.8 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 6-12 | 33.3 | 46.7 | -13.4 | -6.5 | -36.1 | 0.06 | 27.8 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 18-13 | 58.1 | 53.2 | 4.9 | +3.52 | 11.4 | -0.11 | 25.8 | no edge shown yet |
| rlm+rlm_quiet | both | 5-11 | 31.2 | 45.4 | -14.1 | -6.33 | -39.6 | 0.03 | 25.0 | keep collecting (16/30) |
| rlm+rlm_ratio | both | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 47.5 | -14.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 47.5 | -14.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 21-12 | 63.6 | 54.3 | 9.4 | +6.44 | 19.5 | 0.0 | 30.3 | no edge shown yet |
| money_level+sharp_gap | both | 89-50 | 64.0 | 55.9 | 8.2 | +21.69 | 15.6 | -0.07 | 37.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 26-20 | 56.5 | 46.8 | 9.8 | +6.27 | 13.6 | 0.53 | 45.7 | no edge shown yet |
| consensus_gap+pin_value | both | 11-17 | 39.3 | 39.1 | 0.2 | +0.04 | 0.1 | 1.33 | 53.6 | keep collecting (28/30) |
| money_level+pre_move | both | 4-4 | 50.0 | 43.3 | 6.7 | -0.11 | -1.4 | -0.77 | 25.0 | keep collecting (8/30) |
| pre_move+sharp_gap | both | 23-43 | 34.8 | 35.6 | -0.7 | -10.73 | -16.3 | -0.09 | 47.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-2 | 80.0 | 54.6 | 25.4 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 50.5 | -0.5 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 16-4-1 | 80.0 | 51.6 | 28.4 | +9.46 | 45.1 | 1.08 | 57.1 | keep collecting (20/30) |
| consensus_gap+sharp_gap | both | 28-37 | 43.1 | 34.9 | 8.2 | -0.93 | -1.4 | 0.74 | 58.5 | DROP: below break-even |
| follow_move+money_level | both | 21-15-1 | 58.3 | 54.9 | 3.4 | +4.03 | 10.9 | -0.38 | 24.3 | no edge shown yet |
| consensus_gap+pre_move | both | 12-29 | 29.3 | 29.0 | 0.2 | -6.96 | -17.0 | 0.06 | 53.7 | DROP: below break-even |
| follow_move+money_moving | both | 6-4 | 60.0 | 55.9 | 4.1 | +1.19 | 11.9 | -0.46 | 20.0 | keep collecting (10/30) |
| money_level+money_moving | both | 17-10 | 63.0 | 56.6 | 6.3 | +3.8 | 14.1 | -0.6 | 33.3 | keep collecting (27/30) |
| money_moving+pin_value | both | 8-5 | 61.5 | 50.7 | 10.8 | +2.2 | 16.9 | 0.23 | 46.2 | keep collecting (13/30) |
| money_moving+sharp_gap | both | 15-8 | 65.2 | 52.4 | 12.8 | +5.3 | 23.1 | -0.27 | 34.8 | keep collecting (23/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 10-8 | 55.6 | 49.5 | 6.1 | +5.73 | 31.8 | 1.09 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_move | both | 8-7 | 53.3 | 37.5 | 15.8 | +8.13 | 54.2 | 2.13 | 73.3 | keep collecting (15/30) |
| pin_move+sharp_gap | both | 24-14 | 63.2 | 53.1 | 10.1 | +11.54 | 30.4 | 0.3 | 52.6 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.4 | 28.2 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 30-17 | 63.8 | 61.3 | 2.6 | +3.15 | 6.7 | 0.39 | 44.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 3-3 | 50.0 | 52.5 | -2.5 | -0.32 | -5.3 | -1.17 | 16.7 | keep collecting (6/30) |
| consensus_gap+pin_rlm | both | 5-10 | 33.3 | 29.0 | 4.3 | +0.8 | 5.3 | -0.14 | 60.0 | keep collecting (15/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 6-10 | 37.5 | 30.1 | 7.4 | +1.75 | 10.9 | -0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 6-10 | 37.5 | 30.1 | 7.4 | +1.75 | 10.9 | -0.07 | 62.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-3 | 70.0 | 57.4 | 12.6 | +2.97 | 29.7 | -0.19 | 40.0 | keep collecting (10/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 51.9 | 28.1 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-2 | 83.3 | 45.7 | 37.6 | +8.45 | 70.4 | -1.22 | 33.3 | keep collecting (12/30) |
| money_moving+rlm_quiet | both | 2-1 | 66.7 | 47.5 | 19.2 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 4-11 | 26.7 | 34.5 | -7.8 | -4.09 | -27.3 | 1.33 | 66.7 | keep collecting (15/30) |
| consensus_gap+money_moving | both | 3-2 | 60.0 | 37.4 | 22.6 | +0.81 | 16.2 | 1.72 | 80.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 3-1 | 75.0 | 37.6 | 37.4 | +1.9 | 47.6 | 1.48 | 75.0 | keep collecting (4/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.0 | -9.0 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.0 | 71.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.8 | 66.2 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 7-9 | 43.8 | 55.7 | -12.0 | -2.63 | -16.4 | -0.62 | 12.5 | keep collecting (16/30) |
| money_moving+rlm | both | 1-1 | 50.0 | 42.4 | 7.6 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 1-2 | 33.3 | 52.5 | -19.2 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | both | 1-2 | 33.3 | 52.5 | -19.2 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+pin_rlm | both | 5-3 | 62.5 | 31.2 | 31.3 | +7.67 | 95.9 | 0.82 | 75.0 | keep collecting (8/30) |
| pin_move+pre_move | both | 5-3 | 62.5 | 31.2 | 31.3 | +7.67 | 95.9 | 0.82 | 75.0 | keep collecting (8/30) |
| book_lag+pin_move | both | 5-0 | 100.0 | 54.6 | 45.4 | +4.19 | 83.7 | -0.38 | 60.0 | keep collecting (5/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 51.9 | 48.1 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 6-11 | 35.3 | 47.8 | -12.5 | -5.5 | -32.3 | 0.03 | 23.5 | keep collecting (17/30) |
| pin_move | moneyline | 20-13 | 60.6 | 57.0 | 3.6 | +6.08 | 18.4 | 1.38 | 60.6 | no edge shown yet |
| pin_move | spread | 13-10 | 56.5 | 53.6 | 2.9 | +1.71 | 7.4 | -0.2 | 30.4 | keep collecting (23/30) |
| pin_move | total | 10-14 | 41.7 | 49.4 | -7.7 | -4.94 | -20.6 | 0.21 | 45.8 | keep collecting (24/30) |
| pin_rlm | moneyline | 5-10 | 33.3 | 29.0 | 4.3 | +0.8 | 5.3 | -0.14 | 60.0 | keep collecting (15/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 13-29 | 31.0 | 29.0 | 1.9 | -5.76 | -13.7 | -0.25 | 52.4 | DROP: below break-even |
| pre_move | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 8-11 | 42.1 | 46.6 | -4.5 | -3.75 | -19.8 | 0.37 | 42.1 | keep collecting (19/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 31-29-1 | 51.7 | 51.3 | 0.4 | -0.56 | -0.9 | -0.2 | 23.0 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 6-11 | 35.3 | 46.0 | -10.7 | -5.41 | -31.8 | -0.03 | 23.5 | keep collecting (17/30) |
| rlm_ratio | spread | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | keep collecting (5/30) |
| money_level | moneyline | 62-22 | 73.8 | 69.0 | 4.8 | +3.24 | 3.9 | -0.32 | 41.7 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 51-31-1 | 62.2 | 53.3 | 8.9 | +15.14 | 18.2 | -0.1 | 28.9 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 44-41 | 51.8 | 52.5 | -0.8 | -0.84 | -1.0 | -0.36 | 31.8 | no edge shown yet |
| sharp_gap | moneyline | 35-43 | 44.9 | 43.5 | 1.3 | -8.14 | -10.4 | 0.22 | 50.0 | no edge shown yet |
| sharp_gap | spread | 45-32 | 58.4 | 52.1 | 6.4 | +8.39 | 10.9 | -0.06 | 32.5 | no edge shown yet |
| sharp_gap | total | 48-32 | 60.0 | 50.4 | 9.6 | +11.54 | 14.4 | 0.2 | 42.5 | no edge shown yet |
| money_moving | moneyline | 5-4 | 55.6 | 52.3 | 3.2 | -0.9 | -10.1 | -0.29 | 44.4 | keep collecting (9/30) |
| money_moving | spread | 12-8 | 60.0 | 53.0 | 7.0 | +2.99 | 15.0 | -0.03 | 35.0 | keep collecting (20/30) |
| money_moving | total | 9-7 | 56.2 | 50.9 | 5.3 | +1.26 | 7.9 | -0.81 | 25.0 | keep collecting (16/30) |
| pin_value | moneyline | 3-14 | 17.6 | 29.0 | -11.4 | -3.7 | -21.8 | 1.98 | 64.7 | keep collecting (17/30) |
| pin_value | spread | 24-9 | 72.7 | 53.5 | 19.3 | +11.99 | 36.3 | 0.2 | 33.3 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 13-18 | 41.9 | 48.9 | -7.0 | -6.47 | -20.9 | 0.1 | 35.5 | no edge shown yet |
| pin_value | tt_away | 14-10 | 58.3 | 50.1 | 8.2 | +1.72 | 7.2 | 0.21 | 37.5 | keep collecting (24/30) |
| pin_value | tt_home | 17-17 | 50.0 | 50.1 | -0.1 | -2.38 | -7.0 | 0.18 | 44.1 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 39.5 | 18.8 | +5.05 | 42.0 | -2.21 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 6-3 | 66.7 | 55.9 | 10.7 | +2.25 | 25.0 | 0.0 | 44.4 | keep collecting (9/30) |
| consensus_gap | moneyline | 26-59 | 30.6 | 30.5 | 0.1 | -14.91 | -17.5 | 0.73 | 55.3 | DROP: below break-even |
| consensus_gap | spread | 16-9-1 | 64.0 | 50.9 | 13.1 | +4.61 | 17.7 | 0.33 | 46.2 | keep collecting (25/30) |
| money_level+sharp_gap | moneyline | 22-9 | 71.0 | 65.6 | 5.4 | +2.02 | 6.5 | -0.07 | 45.2 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+pre_move | moneyline | 12-29 | 29.3 | 29.0 | 0.2 | -6.96 | -17.0 | 0.06 | 53.7 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 17-35 | 32.7 | 30.6 | 2.0 | -8.26 | -15.9 | 0.73 | 55.8 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 13-29 | 31.0 | 29.0 | 1.9 | -5.76 | -13.7 | -0.25 | 52.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 6-6 | 50.0 | 32.5 | 17.5 | +7.4 | 61.7 | 2.33 | 66.7 | keep collecting (12/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 71.0 | 29.0 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 10-8 | 55.6 | 52.3 | 3.2 | +4.97 | 27.6 | 0.5 | 55.6 | keep collecting (18/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 71.0 | 29.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 71.0 | 29.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 5-2 | 71.4 | 47.0 | 24.4 | +2.1 | 30.0 | 2.66 | 71.4 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 3-13 | 18.8 | 29.0 | -10.3 | -2.7 | -16.9 | 1.98 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 5-10 | 33.3 | 29.0 | 4.3 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 1-1 | 50.0 | 29.0 | 21.0 | +0.24 | 12.0 | -3.6 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 5-10 | 33.3 | 29.0 | 4.3 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-10 | 33.3 | 29.0 | 4.3 | +0.8 | 5.3 | -0.14 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 43.0 | 23.7 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 1-9 | 10.0 | 29.0 | -19.0 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 1-9 | 10.0 | 29.0 | -19.0 | -4.7 | -47.0 | 1.79 | 70.0 | keep collecting (10/30) |
| consensus_gap+money_moving | moneyline | 1-2 | 33.3 | 29.0 | 4.3 | -0.92 | -30.7 | 1.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.0 | -29.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 29.0 | 21.0 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.0 | -9.0 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 14-6 | 70.0 | 71.0 | -1.0 | -0.32 | -1.6 | 1.4 | 60.0 | keep collecting (20/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.0 | 33.5 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.0 | 71.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.0 | 71.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.0 | 71.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 29.0 | 28.1 | +6.72 | 96.0 | 0.8 | 71.4 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 29.0 | 28.1 | +6.72 | 96.0 | 0.8 | 71.4 | keep collecting (7/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.0 | 9.7 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-0 | 100.0 | 50.0 | 50.0 | +1.58 | 79.2 | -3.45 | 0.0 | keep collecting (2/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.0 | 71.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-1 | 66.7 | 29.0 | 37.6 | +5.7 | 190.0 | 3.23 | 66.7 | keep collecting (3/30) |
| follow_move+rlm | spread | 6-11 | 35.3 | 46.0 | -10.7 | -5.41 | -31.8 | -0.03 | 23.5 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-11 | 35.3 | 47.8 | -12.5 | -5.5 | -32.3 | 0.03 | 23.5 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 18-13 | 58.1 | 53.2 | 4.9 | +3.52 | 11.4 | -0.11 | 25.8 | no edge shown yet |
| rlm+rlm_quiet | spread | 5-10 | 33.3 | 46.4 | -13.1 | -5.33 | -35.5 | 0.0 | 20.0 | keep collecting (15/30) |
| rlm+rlm_ratio | spread | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 47.5 | -14.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 47.5 | -14.1 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-3 | 40.0 | 45.4 | -5.4 | -1.24 | -24.8 | -0.1 | 20.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 52.5 | 14.1 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 36-20 | 64.3 | 53.8 | 10.5 | +12.49 | 22.3 | -0.05 | 32.1 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 8-2 | 80.0 | 54.6 | 25.4 | +4.96 | 49.5 | 0.3 | 30.0 | keep collecting (10/30) |
| pin_value+sharp_gap | spread | 16-4 | 80.0 | 53.8 | 26.2 | +10.04 | 50.2 | 0.17 | 35.0 | keep collecting (20/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 57.6 | 9.1 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 11-2-1 | 84.6 | 54.1 | 30.5 | +7.36 | 52.6 | 0.29 | 50.0 | keep collecting (13/30) |
| consensus_gap+sharp_gap | spread | 11-2 | 84.6 | 51.8 | 32.9 | +7.34 | 56.4 | 0.77 | 69.2 | keep collecting (13/30) |
| follow_move+money_level | spread | 20-14-1 | 58.8 | 54.5 | 4.3 | +4.46 | 12.8 | -0.23 | 25.7 | no edge shown yet |
| money_level+pin_value | spread | 17-5 | 77.3 | 55.5 | 21.7 | +9.9 | 45.0 | 0.32 | 36.4 | keep collecting (22/30) |
| follow_move+money_moving | spread | 5-4 | 55.6 | 54.2 | 1.3 | +0.63 | 7.0 | -0.17 | 22.2 | keep collecting (9/30) |
| money_level+money_moving | spread | 7-5 | 58.3 | 55.1 | 3.3 | +1.35 | 11.2 | -0.33 | 33.3 | keep collecting (12/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.8 | 21.2 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 6-4 | 60.0 | 56.1 | 3.9 | +1.44 | 14.4 | -0.35 | 30.0 | keep collecting (10/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.5 | 14.1 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.5 | 19.2 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.5 | -8.5 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 10-8 | 55.6 | 55.1 | 0.5 | +1.02 | 5.6 | -0.31 | 27.8 | keep collecting (18/30) |
| money_moving+pin_move | spread | 3-1 | 75.0 | 53.8 | 21.2 | +1.68 | 42.1 | -0.5 | 25.0 | keep collecting (4/30) |
| book_lag+money_level | spread | 5-2 | 71.4 | 57.6 | 13.8 | +2.34 | 33.5 | 0.0 | 42.9 | keep collecting (7/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 57.6 | 17.4 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-2 | 71.4 | 57.6 | 13.8 | +2.39 | 34.1 | -0.36 | 28.6 | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 47.5 | 19.2 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 7-9 | 43.8 | 55.7 | -12.0 | -2.63 | -16.4 | -0.62 | 12.5 | keep collecting (16/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 57.6 | 13.8 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 8-4 | 66.7 | 56.3 | 10.3 | +3.2 | 26.7 | -0.38 | 33.3 | keep collecting (12/30) |
| money_moving+rlm | spread | 1-1 | 50.0 | 42.4 | 7.6 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 1-2 | 33.3 | 52.5 | -19.2 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| pin_move+rlm_quiet | spread | 1-2 | 33.3 | 52.5 | -19.2 | -1.09 | -36.4 | -0.67 | 0.0 | keep collecting (3/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 57.6 | 42.4 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 57.6 | 42.4 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 57.6 | 9.1 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 1.5 | 100.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 42.4 | -42.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 4-7 | 36.4 | 51.7 | -15.3 | -3.46 | -31.5 | -0.64 | 18.2 | keep collecting (11/30) |
| money_level+sharp_gap | total | 31-21 | 59.6 | 52.3 | 7.3 | +7.18 | 13.8 | -0.1 | 38.5 | no edge shown yet |
| pin_value+sharp_gap | total | 9-7 | 56.2 | 49.1 | 7.2 | +0.93 | 5.8 | 0.19 | 43.8 | keep collecting (16/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.7 | -15.4 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 8-11 | 42.1 | 46.6 | -4.5 | -3.75 | -19.8 | 0.37 | 42.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 3-5 | 37.5 | 50.0 | -12.5 | -2.35 | -29.4 | 0.38 | 37.5 | keep collecting (8/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.8 | -53.8 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 6-5 | 54.5 | 53.1 | 1.5 | +0.44 | 4.0 | -0.82 | 27.3 | keep collecting (11/30) |
| money_moving+sharp_gap | total | 7-3 | 70.0 | 51.5 | 18.5 | +3.39 | 33.9 | -0.6 | 30.0 | keep collecting (10/30) |
| money_moving+pin_value | total | 2-2 | 50.0 | 50.0 | 0.0 | -0.2 | -5.1 | -1.5 | 25.0 | keep collecting (4/30) |
| money_level+pin_move | total | 6-3 | 66.7 | 52.1 | 14.6 | +2.46 | 27.3 | -0.44 | 44.4 | keep collecting (9/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 2-0 | 100.0 | 46.2 | 53.8 | +1.82 | 91.1 | -0.5 | 50.0 | keep collecting (2/30) |
| pin_value+pre_move | total | 3-1 | 75.0 | 46.2 | 28.8 | +1.61 | 40.3 | 0.75 | 75.0 | keep collecting (4/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 34-60-1 | 36.2 | 40.0 | -3.8 | -19.93 | -21.0 |  |  | DROP: below break-even |
| pin_move | both | 101-92 | 52.3 | 49.5 | 2.8 | -2.83 | -1.5 |  |  | no edge shown yet |
| money_delta | both | 32-55 | 36.8 | 42.5 | -5.7 | -19.4 | -22.3 |  |  | DROP: below break-even |
| pin_rlm | both | 13-29 | 31.0 | 37.4 | -6.4 | -15.49 | -36.9 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 39.7 | -13.1 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 164-157-1 | 51.1 | 50.0 | 1.1 | -13.12 | -4.1 |  |  | no edge shown yet |
| rlm | both | 38-68-1 | 35.8 | 40.3 | -4.5 | -23.25 | -21.7 |  |  | DROP: below break-even |
| rlm_ratio | both | 13-29 | 31.0 | 38.4 | -7.4 | -14.59 | -34.7 |  |  | DROP: below break-even |
| money_level | both | 168-106-1 | 61.3 | 57.9 | 3.4 | +16.16 | 5.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 122-139-1 | 46.7 | 48.7 | -2.0 | -27.82 | -10.6 |  |  | DROP: below break-even |
| money_moving | both | 102-133-1 | 43.4 | 49.2 | -5.8 | -42.44 | -18.0 |  |  | DROP: below break-even |
| pin_value | both | 120-117 | 50.6 | 48.4 | 2.2 | -5.91 | -2.5 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 59.5 | 23.8 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 41-71-1 | 36.6 | 34.4 | 2.2 | -11.94 | -10.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 38-68-1 | 35.8 | 40.3 | -4.5 | -23.25 | -21.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 34-60-1 | 36.2 | 40.0 | -3.8 | -19.93 | -21.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 13-29 | 31.0 | 38.4 | -7.4 | -14.59 | -34.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 58-60 | 49.2 | 48.8 | 0.3 | -9.44 | -8.0 |  |  | no edge shown yet |
| money_level+pin_value | both | 33-24 | 57.9 | 53.0 | 4.9 | +4.99 | 8.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 34-59-1 | 36.6 | 39.8 | -3.2 | -18.93 | -20.1 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 13-29 | 31.0 | 38.4 | -7.4 | -14.59 | -34.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 21-40 | 34.4 | 41.6 | -7.2 | -18.14 | -29.7 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 9-22 | 29.0 | 36.9 | -7.8 | -12.27 | -39.6 |  |  | DROP: below break-even |
| rlm_quiet+sharp_gap | both | 17-31 | 35.4 | 41.0 | -5.6 | -13.82 | -28.8 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 13-29 | 31.0 | 38.4 | -7.4 | -14.59 | -34.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 76-57-1 | 57.1 | 56.3 | 0.8 | +3.62 | 2.7 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 15-9-1 | 62.5 | 47.9 | 14.6 | +6.23 | 24.9 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 39.7 | -13.1 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 67-35 | 65.7 | 59.2 | 6.5 | +11.53 | 11.3 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 66.5 | 0.2 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.0 | -12.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 18-40-1 | 31.0 | 33.4 | -2.3 | -13.85 | -23.5 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 24-18 | 57.1 | 47.3 | 9.8 | +5.51 | 13.1 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-12 | 33.3 | 38.7 | -5.4 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+rlm_quiet | both | 6-12 | 33.3 | 38.7 | -5.4 | -4.0 | -22.2 |  |  | keep collecting (18/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.8 | -1.4 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 26-30 | 46.4 | 46.1 | 0.3 | -7.62 | -13.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 16-30 | 34.8 | 32.4 | 2.4 | -5.97 | -13.0 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 12-29 | 29.3 | 29.7 | -0.5 | -8.26 | -20.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 10-27 | 27.0 | 29.8 | -2.8 | -9.16 | -24.8 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-23 | 30.3 | 34.6 | -4.3 | -6.86 | -20.8 |  |  | DROP: below break-even |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 42.4 | 57.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 12-32 | 27.3 | 32.2 | -4.9 | -12.0 | -27.3 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 21-30 | 41.2 | 46.0 | -4.8 | -9.05 | -17.7 |  |  | DROP: below break-even |
| money_moving+pre_move | both | 1-5 | 16.7 | 38.6 | -21.9 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 65-88 | 42.5 | 48.2 | -5.7 | -27.31 | -17.8 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 43-59-1 | 42.2 | 49.2 | -7.0 | -22.37 | -21.7 |  |  | DROP: below break-even |
| money_moving+rlm | both | 17-39-1 | 30.4 | 41.2 | -10.8 | -21.23 | -37.2 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 13-30-1 | 30.2 | 40.3 | -10.1 | -16.91 | -38.4 |  |  | DROP: below break-even |
| money_level+money_moving | both | 65-51 | 56.0 | 57.4 | -1.3 | -1.09 | -0.9 |  |  | no edge shown yet |
| money_level+pin_move | both | 56-27 | 67.5 | 58.4 | 9.1 | +13.05 | 15.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 48-54 | 47.1 | 48.8 | -1.7 | -12.87 | -12.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 27-28 | 49.1 | 45.5 | 3.6 | -1.78 | -3.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 53-56 | 48.6 | 48.1 | 0.5 | -9.53 | -8.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 13-26 | 33.3 | 32.6 | 0.7 | -6.45 | -16.6 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 29.0 | 13.1 | +2.53 | 13.3 |  |  | keep collecting (19/30) |
| consensus_gap+pin_rlm | both | 4-17 | 19.0 | 29.0 | -10.0 | -11.72 | -55.8 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | both | 5-14 | 26.3 | 29.0 | -2.7 | -6.82 | -35.9 |  |  | keep collecting (19/30) |
| follow_move+money_delta | both | 14-24 | 36.8 | 42.4 | -5.6 | -8.92 | -23.5 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 12-24 | 33.3 | 38.0 | -4.7 | -11.49 | -31.9 |  |  | DROP: below break-even |
| money_delta+money_level | both | 7-6 | 53.8 | 39.6 | 14.3 | +2.74 | 21.1 |  |  | keep collecting (13/30) |
| money_delta+money_moving | both | 29-46 | 38.7 | 42.3 | -3.7 | -13.09 | -17.4 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 10-16 | 38.5 | 38.3 | 0.2 | -5.55 | -21.3 |  |  | keep collecting (26/30) |
| money_delta+rlm | both | 13-22 | 37.1 | 42.3 | -5.2 | -7.92 | -22.6 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 10-14 | 41.7 | 39.1 | 2.6 | -2.65 | -11.0 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | both | 26-41 | 38.8 | 41.7 | -2.9 | -10.9 | -16.3 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 12-23 | 34.3 | 38.5 | -4.2 | -10.81 | -30.9 |  |  | DROP: below break-even |
| money_moving+rlm_ratio | both | 12-22 | 35.3 | 38.8 | -3.5 | -8.91 | -26.2 |  |  | DROP: below break-even |
| pin_rlm+rlm | both | 12-24 | 33.3 | 38.0 | -4.7 | -11.49 | -31.9 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 12-24 | 33.3 | 38.0 | -4.7 | -11.49 | -31.9 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 13-29 | 31.0 | 37.4 | -6.4 | -15.49 | -36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 87-75 | 53.7 | 50.0 | 3.7 | +1.56 | 1.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 29-44 | 39.7 | 40.7 | -1.0 | -9.51 | -13.0 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 16-25 | 39.0 | 43.3 | -4.3 | -9.13 | -22.3 |  |  | DROP: below break-even |
| money_delta+pin_value | both | 3-12 | 20.0 | 41.2 | -21.2 | -9.4 | -62.6 |  |  | keep collecting (15/30) |
| money_delta+rlm_quiet | both | 9-14 | 39.1 | 41.6 | -2.4 | -4.6 | -20.0 |  |  | keep collecting (23/30) |
| pin_move+pin_rlm | both | 13-26 | 33.3 | 38.0 | -4.7 | -12.49 | -32.0 |  |  | DROP: below break-even |
| pin_move+rlm | both | 32-50 | 39.0 | 41.3 | -2.3 | -12.73 | -15.5 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 12-22 | 35.3 | 38.5 | -3.2 | -9.49 | -27.9 |  |  | DROP: below break-even |
| pin_rlm+pin_value | both | 2-10 | 16.7 | 34.4 | -17.8 | -8.26 | -68.8 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | both | 9-18 | 33.3 | 36.0 | -2.6 | -8.27 | -30.6 |  |  | keep collecting (27/30) |
| pin_value+rlm_ratio | both | 2-6 | 25.0 | 35.5 | -10.5 | -4.26 | -53.2 |  |  | keep collecting (8/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 37.0 | -17.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 42.4 | 7.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 10-29 | 25.6 | 30.1 | -4.5 | -11.16 | -28.6 |  |  | DROP: below break-even |
| rlm_quiet | spread | 8-21-1 | 27.6 | 47.1 | -19.5 | -13.32 | -44.4 |  |  | keep collecting (29/30) |
| rlm_quiet | total | 16-10 | 61.5 | 46.8 | 14.7 | +4.56 | 17.5 |  |  | keep collecting (26/30) |
| pin_move | moneyline | 31-35 | 47.0 | 48.1 | -1.1 | -9.68 | -14.7 |  |  | no edge shown yet |
| pin_move | spread | 23-34 | 40.4 | 50.7 | -10.3 | -12.75 | -22.4 |  |  | DROP: below break-even |
| pin_move | total | 45-22 | 67.2 | 49.9 | 17.2 | +18.86 | 28.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 48.9 | 51.1 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 48.9 | 1.1 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-13 | 38.1 | 33.0 | 5.1 | +0.53 | 2.5 |  |  | keep collecting (21/30) |
| money_delta | spread | 11-22 | 33.3 | 43.8 | -10.4 | -11.83 | -35.8 |  |  | DROP: below break-even |
| money_delta | total | 13-20 | 39.4 | 47.1 | -7.8 | -8.1 | -24.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 4-19 | 17.4 | 30.9 | -13.5 | -13.72 | -59.7 |  |  | keep collecting (23/30) |
| pin_rlm | spread | 2-7 | 22.2 | 44.1 | -21.9 | -5.05 | -56.1 |  |  | keep collecting (9/30) |
| pin_rlm | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.0 | -20.7 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 42.4 | -2.4 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 46.2 | -12.9 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 39-43 | 47.6 | 49.0 | -1.4 | -12.34 | -15.1 |  |  | no edge shown yet |
| follow_move | spread | 35-45-1 | 43.8 | 51.5 | -7.8 | -12.6 | -15.5 |  |  | DROP: below break-even |
| follow_move | total | 38-19 | 66.7 | 49.5 | 17.1 | +15.72 | 27.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 27-20 | 57.4 | 49.7 | 7.7 | +4.04 | 8.6 |  |  | no edge shown yet |
| follow_move | tt_home | 25-30 | 45.5 | 49.7 | -4.3 | -7.95 | -14.4 |  |  | no edge shown yet |
| rlm | moneyline | 12-32 | 27.3 | 30.9 | -3.7 | -11.26 | -25.6 |  |  | DROP: below break-even |
| rlm | spread | 8-24-1 | 25.0 | 47.1 | -22.1 | -16.33 | -49.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 18-12 | 60.0 | 46.7 | 13.3 | +4.34 | 14.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -8.82 | -42.0 |  |  | keep collecting (21/30) |
| rlm_ratio | spread | 1-10 | 9.1 | 45.2 | -36.1 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | keep collecting (10/30) |
| money_level | moneyline | 69-23 | 75.0 | 66.9 | 8.1 | +9.28 | 10.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 48-42-1 | 53.3 | 53.7 | -0.4 | +1.26 | 1.4 |  |  | no edge shown yet |
| money_level | total | 51-41 | 55.4 | 52.9 | 2.5 | +5.63 | 6.1 |  |  | no edge shown yet |
| sharp_gap | moneyline | 36-50 | 41.9 | 46.6 | -4.7 | -17.28 | -20.1 |  |  | DROP: below break-even |
| sharp_gap | spread | 40-46-1 | 46.5 | 49.3 | -2.8 | -9.44 | -10.9 |  |  | no edge shown yet |
| sharp_gap | total | 46-43 | 51.7 | 50.3 | 1.4 | -1.1 | -1.2 |  |  | no edge shown yet |
| money_moving | moneyline | 34-45 | 43.0 | 49.2 | -6.2 | -16.35 | -20.7 |  |  | DROP: below break-even |
| money_moving | spread | 28-47-1 | 37.3 | 48.1 | -10.7 | -21.34 | -28.1 |  |  | DROP: below break-even |
| money_moving | total | 40-41 | 49.4 | 50.3 | -0.9 | -4.75 | -5.9 |  |  | no edge shown yet |
| pin_value | moneyline | 6-20 | 23.1 | 30.6 | -7.6 | -7.62 | -29.3 |  |  | keep collecting (26/30) |
| pin_value | spread | 26-17 | 60.5 | 52.3 | 8.2 | +5.74 | 13.4 |  |  | no edge shown yet |
| pin_value | total | 25-22 | 53.2 | 50.4 | 2.8 | -0.05 | -0.1 |  |  | no edge shown yet |
| pin_value | tt_away | 27-31 | 46.6 | 50.1 | -3.6 | -7.53 | -13.0 |  |  | no edge shown yet |
| pin_value | tt_home | 36-27 | 57.1 | 50.1 | 7.0 | +3.55 | 5.6 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 71.0 | -21.0 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 53.8 | 46.2 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 31-62 | 33.3 | 30.8 | 2.5 | -11.41 | -12.3 |  |  | DROP: below break-even |
| consensus_gap | spread | 10-9-1 | 52.6 | 52.0 | 0.6 | -0.54 | -2.7 |  |  | keep collecting (19/30) |
| consensus_gap+money_level | moneyline | 10-3 | 76.9 | 41.9 | 35.0 | +7.92 | 60.9 |  |  | keep collecting (13/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.0 | -20.7 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 71.0 | -21.0 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.0 | -12.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 16-36 | 30.8 | 31.5 | -0.7 | -11.58 | -22.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 26-13 | 66.7 | 64.5 | 2.2 | +2.34 | 6.0 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 14-29 | 32.6 | 31.0 | 1.6 | -6.72 | -15.6 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 12-28 | 30.0 | 29.0 | 1.0 | -7.26 | -18.1 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 10-26 | 27.8 | 29.0 | -1.3 | -8.16 | -22.7 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 12-32 | 27.3 | 30.9 | -3.7 | -11.26 | -25.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-29 | 25.6 | 30.1 | -4.5 | -11.16 | -28.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 10-29 | 25.6 | 30.1 | -4.5 | -11.16 | -28.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-20 | 20.0 | 29.0 | -9.0 | -8.07 | -32.3 |  |  | keep collecting (25/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-14 | 6.7 | 31.8 | -25.2 | -13.56 | -90.4 |  |  | keep collecting (15/30) |
| follow_move+money_level | moneyline | 27-10 | 73.0 | 67.6 | 5.4 | -0.08 | -0.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 15-20 | 42.9 | 45.8 | -2.9 | -8.72 | -24.9 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 15-24 | 38.5 | 48.4 | -9.9 | -13.18 | -33.8 |  |  | DROP: below break-even |
| money_moving+rlm | moneyline | 4-18 | 18.2 | 32.8 | -14.7 | -12.14 | -55.2 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | moneyline | 2-15 | 11.8 | 31.5 | -19.7 | -12.04 | -70.8 |  |  | keep collecting (17/30) |
| consensus_gap+money_moving | moneyline | 11-28 | 28.2 | 30.1 | -1.9 | -8.78 | -22.5 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 12-23 | 34.3 | 30.2 | 4.1 | -4.35 | -12.4 |  |  | DROP: below break-even |
| money_moving+pin_move | moneyline | 12-18 | 40.0 | 47.2 | -7.2 | -9.76 | -32.5 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 3-11 | 21.4 | 32.0 | -10.6 | -5.79 | -41.4 |  |  | keep collecting (14/30) |
| pin_move+pin_value | moneyline | 3-12 | 20.0 | 31.8 | -11.8 | -6.99 | -46.6 |  |  | keep collecting (15/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 29.0 | 13.1 | +2.53 | 13.3 |  |  | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 4-17 | 19.0 | 29.0 | -10.0 | -11.72 | -55.8 |  |  | keep collecting (21/30) |
| consensus_gap+rlm_ratio | moneyline | 5-14 | 26.3 | 29.0 | -2.7 | -6.82 | -35.9 |  |  | keep collecting (19/30) |
| follow_move+money_delta | moneyline | 4-9 | 30.8 | 35.5 | -4.7 | -3.14 | -24.2 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | moneyline | 4-15 | 21.1 | 31.2 | -10.2 | -9.72 | -51.2 |  |  | keep collecting (19/30) |
| follow_move+rlm_ratio | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -8.82 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 29.0 | 31.0 | +3.22 | 64.4 |  |  | keep collecting (5/30) |
| money_delta+money_moving | moneyline | 8-12 | 40.0 | 33.2 | 6.8 | +1.53 | 7.7 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | moneyline | 3-11 | 21.4 | 32.0 | -10.6 | -7.04 | -50.3 |  |  | keep collecting (14/30) |
| money_delta+rlm | moneyline | 4-9 | 30.8 | 35.5 | -4.7 | -3.14 | -24.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | moneyline | 4-8 | 33.3 | 32.5 | 0.8 | -2.14 | -17.8 |  |  | keep collecting (12/30) |
| money_delta+sharp_gap | moneyline | 8-13 | 38.1 | 33.0 | 5.1 | +0.53 | 2.5 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 27-15 | 64.3 | 65.0 | -0.7 | +0.57 | 1.4 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 3-14 | 17.6 | 31.5 | -13.9 | -10.04 | -59.1 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | moneyline | 4-12 | 25.0 | 31.7 | -6.7 | -6.14 | -38.4 |  |  | keep collecting (16/30) |
| money_moving+sharp_gap | moneyline | 19-33 | 36.5 | 46.0 | -9.4 | -14.14 | -27.2 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 4-15 | 21.1 | 31.2 | -10.2 | -9.72 | -51.2 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_ratio | moneyline | 4-15 | 21.1 | 31.2 | -10.2 | -9.72 | -51.2 |  |  | keep collecting (19/30) |
| pin_rlm+sharp_gap | moneyline | 4-19 | 17.4 | 30.9 | -13.5 | -13.72 | -59.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -8.82 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 5-17 | 22.7 | 32.8 | -10.1 | -9.82 | -44.6 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | moneyline | 5-16 | 23.8 | 31.0 | -7.2 | -8.82 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 30-28 | 51.7 | 49.3 | 2.4 | -3.64 | -6.3 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-9 | 18.2 | 32.8 | -14.7 | -4.96 | -45.1 |  |  | keep collecting (11/30) |
| money_delta+pin_move | moneyline | 3-9 | 25.0 | 36.0 | -11.0 | -5.04 | -42.0 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 0-5 | 0.0 | 29.0 | -29.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-6 | 25.0 | 34.3 | -9.3 | -3.04 | -38.0 |  |  | keep collecting (8/30) |
| pin_move+pin_rlm | moneyline | 4-16 | 20.0 | 31.1 | -11.1 | -10.72 | -53.6 |  |  | keep collecting (20/30) |
| pin_move+rlm | moneyline | 10-21 | 32.3 | 31.7 | 0.5 | -3.92 | -12.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | moneyline | 9-19 | 32.1 | 30.5 | 1.6 | -2.92 | -10.4 |  |  | keep collecting (28/30) |
| pin_move+rlm_ratio | moneyline | 4-13 | 23.5 | 31.5 | -8.0 | -7.72 | -45.4 |  |  | keep collecting (17/30) |
| pin_move+sharp_gap | moneyline | 11-19 | 36.7 | 43.0 | -6.3 | -10.82 | -36.1 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 0-8 | 0.0 | 29.0 | -29.0 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | moneyline | 3-12 | 20.0 | 29.0 | -9.0 | -7.72 | -51.5 |  |  | keep collecting (15/30) |
| pin_value+rlm | moneyline | 1-8 | 11.1 | 29.0 | -17.9 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | moneyline | 1-8 | 11.1 | 29.0 | -17.9 | -4.4 | -48.9 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | moneyline | 0-5 | 0.0 | 29.0 | -29.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | moneyline | 3-13 | 18.8 | 29.0 | -10.3 | -8.72 | -54.5 |  |  | keep collecting (16/30) |
| rlm_quiet+sharp_gap | moneyline | 3-14 | 17.6 | 31.5 | -13.9 | -9.72 | -57.2 |  |  | keep collecting (17/30) |
| money_level+pin_move | moneyline | 20-7 | 74.1 | 67.9 | 6.2 | +0.28 | 1.0 |  |  | keep collecting (27/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.0 | 23.7 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.0 | -29.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 8-24-1 | 25.0 | 47.1 | -22.1 | -16.33 | -49.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 8-21-1 | 27.6 | 47.1 | -19.5 | -13.32 | -44.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-10 | 9.1 | 45.2 | -36.1 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-27 | 42.6 | 50.8 | -8.3 | -8.61 | -18.3 |  |  | no edge shown yet |
| money_level+pin_value | spread | 18-13 | 58.1 | 53.7 | 4.4 | +2.94 | 9.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 8-20-1 | 28.6 | 46.7 | -18.2 | -12.32 | -42.5 |  |  | keep collecting (28/30) |
| rlm+rlm_ratio | spread | 1-10 | 9.1 | 45.2 | -36.1 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 4-16 | 20.0 | 47.0 | -27.0 | -12.14 | -60.7 |  |  | keep collecting (20/30) |
| rlm_quiet+rlm_ratio | spread | 1-7 | 12.5 | 44.3 | -31.8 | -6.05 | -75.6 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | spread | 4-12 | 25.0 | 46.2 | -21.2 | -8.14 | -50.9 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 1-10 | 9.1 | 45.2 | -36.1 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 19-19 | 50.0 | 55.6 | -5.6 | -1.64 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-3 | 75.0 | 56.3 | 18.7 | +4.92 | 41.0 |  |  | keep collecting (12/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 21-22-1 | 48.8 | 53.0 | -4.2 | -3.14 | -7.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.5 | 47.5 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 12-5 | 70.6 | 52.2 | 18.4 | +5.46 | 32.1 |  |  | keep collecting (17/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-4 | 20.0 | 48.5 | -28.5 | -3.22 | -64.4 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 51.9 | 10.6 | +1.21 | 15.1 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 7-6 | 53.8 | 51.8 | 2.1 | +0.04 | 0.3 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 19-29 | 39.6 | 51.3 | -11.7 | -11.43 | -23.8 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-19 | 44.1 | 52.7 | -8.6 | -5.5 | -16.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | spread | 20-31 | 39.2 | 48.4 | -9.1 | -12.67 | -24.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 5-17 | 22.7 | 47.2 | -24.5 | -12.23 | -55.6 |  |  | keep collecting (22/30) |
| money_delta+money_moving | spread | 9-19 | 32.1 | 44.0 | -11.9 | -10.61 | -37.9 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | spread | 8-16 | 33.3 | 44.3 | -11.0 | -8.61 | -35.9 |  |  | keep collecting (24/30) |
| money_delta+money_level | spread | 2-4 | 33.3 | 44.9 | -11.6 | -2.26 | -37.7 |  |  | keep collecting (6/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 42.4 | -9.1 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 42.4 | 7.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 42.4 | -9.1 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 42.4 | -2.4 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 11-25-1 | 30.6 | 50.0 | -19.4 | -14.7 | -39.7 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 11-22 | 33.3 | 48.8 | -15.5 | -11.67 | -35.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 3-16-1 | 15.8 | 46.4 | -30.6 | -13.1 | -65.5 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | spread | 3-12-1 | 20.0 | 45.4 | -25.4 | -9.1 | -56.9 |  |  | keep collecting (15/30) |
| pin_move+rlm | spread | 5-19 | 20.8 | 47.5 | -26.6 | -14.23 | -59.3 |  |  | keep collecting (24/30) |
| pin_move+sharp_gap | spread | 16-21 | 43.2 | 50.2 | -7.0 | -6.23 | -16.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 2-11 | 15.4 | 45.9 | -30.5 | -9.05 | -69.6 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 1-6 | 14.3 | 44.6 | -30.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 4-9 | 30.8 | 45.9 | -15.1 | -5.21 | -40.1 |  |  | keep collecting (13/30) |
| money_delta+pin_rlm | spread | 2-4 | 33.3 | 44.9 | -11.6 | -2.05 | -34.1 |  |  | keep collecting (6/30) |
| money_delta+rlm | spread | 1-10 | 9.1 | 46.5 | -37.5 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | spread | 1-5 | 16.7 | 44.9 | -28.3 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_level+pin_move | spread | 12-12 | 50.0 | 55.1 | -5.1 | -1.11 | -4.6 |  |  | keep collecting (24/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 2-7 | 22.2 | 44.1 | -21.9 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-8 | 11.1 | 44.1 | -33.0 | -7.05 | -78.3 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | spread | 2-7 | 22.2 | 44.1 | -21.9 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-6 | 14.3 | 44.6 | -30.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm | spread | 1-6 | 14.3 | 44.6 | -30.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 1-6 | 14.3 | 44.6 | -30.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | spread | 2-7 | 22.2 | 44.1 | -21.9 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-6 | 14.3 | 44.6 | -30.3 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.5 | 14.1 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.8 | -28.8 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 57.6 | -57.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 57.6 | -57.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 42.4 | 57.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 6-6 | 50.0 | 51.3 | -1.3 | -0.75 | -6.3 |  |  | keep collecting (12/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 57.6 | 42.4 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-6-1 | 45.5 | 54.8 | -9.4 | -1.69 | -14.1 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 42.4 | -22.4 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 42.4 | -42.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 29-22 | 56.9 | 52.9 | 4.0 | +4.42 | 8.7 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 13-11 | 54.2 | 50.6 | 3.5 | +0.47 | 2.0 |  |  | keep collecting (24/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 46.2 | -12.9 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 13-10 | 56.5 | 53.4 | 3.1 | +1.49 | 6.5 |  |  | keep collecting (23/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 46.2 | -46.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 26-24 | 52.0 | 50.3 | 1.7 | -0.5 | -1.0 |  |  | no edge shown yet |
| money_level+money_moving | total | 23-17 | 57.5 | 53.4 | 4.1 | +3.84 | 9.6 |  |  | no edge shown yet |
| money_level+pin_move | total | 24-8 | 75.0 | 52.8 | 22.2 | +13.89 | 43.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 25-14 | 64.1 | 49.9 | 14.2 | +8.56 | 22.0 |  |  | no edge shown yet |
| money_moving+pin_value | total | 11-13 | 45.8 | 50.9 | -5.1 | -3.3 | -13.7 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 17-10 | 63.0 | 50.4 | 12.5 | +5.08 | 18.8 |  |  | keep collecting (27/30) |
| pin_move+sharp_gap | total | 26-16 | 61.9 | 49.8 | 12.1 | +7.52 | 17.9 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 12-15 | 44.4 | 47.4 | -2.9 | -4.01 | -14.9 |  |  | keep collecting (27/30) |
| money_delta+sharp_gap | total | 10-12 | 45.5 | 47.3 | -1.8 | -2.82 | -12.8 |  |  | keep collecting (22/30) |
| follow_move+money_delta | total | 8-4 | 66.7 | 46.2 | 20.4 | +3.27 | 27.2 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 17-10 | 63.0 | 49.3 | 13.7 | +5.51 | 20.4 |  |  | keep collecting (27/30) |
| follow_move+pin_move | total | 36-17 | 67.9 | 49.6 | 18.3 | +15.9 | 30.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 10-6 | 62.5 | 50.0 | 12.5 | +2.94 | 18.4 |  |  | keep collecting (16/30) |
| follow_move+rlm | total | 18-12 | 60.0 | 46.7 | 13.3 | +4.34 | 14.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 16-10 | 61.5 | 46.8 | 14.7 | +4.56 | 17.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 23-13 | 63.9 | 49.2 | 14.7 | +7.89 | 21.9 |  |  | no edge shown yet |
| money_delta+pin_move | total | 9-7 | 56.2 | 46.7 | 9.5 | +1.13 | 7.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | total | 5-1 | 83.3 | 46.2 | 37.1 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 2-7 | 22.2 | 47.9 | -25.7 | -5.23 | -58.1 |  |  | keep collecting (9/30) |
| money_delta+rlm | total | 8-3 | 72.7 | 46.2 | 26.5 | +4.27 | 38.8 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | total | 6-2 | 75.0 | 46.2 | 28.8 | +3.49 | 43.6 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | total | 5-1 | 83.3 | 46.2 | 37.1 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_moving+pin_rlm | total | 7-2 | 77.8 | 46.2 | 31.5 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| money_moving+rlm | total | 10-5 | 66.7 | 46.7 | 19.9 | +4.01 | 26.7 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | total | 8-3 | 72.7 | 46.9 | 25.8 | +4.23 | 38.4 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | total | 7-2 | 77.8 | 46.2 | 31.5 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 17-10 | 63.0 | 46.8 | 16.2 | +5.43 | 20.1 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | total | 15-8 | 65.2 | 46.9 | 18.3 | +5.65 | 24.6 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 46.2 | 20.4 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 46.2 | 25.2 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 47.2 | 2.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 47.2 | 2.8 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 46.2 | 20.4 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 16-10 | 61.5 | 46.8 | 14.7 | +4.56 | 17.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 12-7 | 63.2 | 46.2 | 16.9 | +3.82 | 20.1 |  |  | keep collecting (19/30) |
| rlm_quiet+rlm_ratio | total | 5-2 | 71.4 | 46.2 | 25.2 | +2.5 | 35.7 |  |  | keep collecting (7/30) |
| rlm_quiet+sharp_gap | total | 10-5 | 66.7 | 46.2 | 20.4 | +4.04 | 26.9 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | total | 7-3 | 70.0 | 46.2 | 23.8 | +3.28 | 32.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 21-6 | 77.8 | 52.6 | 25.1 | +13.25 | 49.1 |  |  | keep collecting (27/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 46.2 | 53.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 48.9 | 51.1 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 48.9 | 1.1 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.6 | 50.4 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 48.9 | 51.1 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 34-60-1 | 36.2 | -3.8 | -21.0 |  |
| rlm_quiet | close | pin $10-50k | 13-13 | 50.0 | 5.5 | -4.7 |  |
| rlm_quiet | close | pin $50k+ | 21-47-1 | 30.9 | -7.3 | -27.1 |  |
| pin_move | close | 40k+ bets | 101-92 | 52.3 | 2.8 | -1.5 |  |
| pin_move | close | pin $10-50k | 41-22 | 65.1 | 14.5 | 21.3 |  |
| pin_move | close | pin $50k+ | 58-69 | 45.7 | -3.3 | -13.4 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.7 | 24.4 |  |
| money_delta | close | 40k+ bets | 32-55 | 36.8 | -5.7 | -22.3 |  |
| money_delta | close | pin $10-50k | 10-19 | 34.5 | -12.2 | -34.0 |  |
| money_delta | close | pin $50k+ | 22-36 | 37.9 | -2.4 | -16.4 |  |
| pin_rlm | close | 40k+ bets | 13-29 | 31.0 | -6.4 | -36.9 |  |
| pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_rlm | close | pin $50k+ | 7-25 | 21.9 | -13.2 | -52.7 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -13.1 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -16.9 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -11.6 | -29.7 |  |
| follow_move | close | 40k+ bets | 164-157-1 | 51.1 | 1.1 | -4.1 |  |
| follow_move | close | pin $10-50k | 37-21 | 63.8 | 13.9 | 17.5 |  |
| follow_move | close | pin $50k+ | 75-86-1 | 46.6 | -3.5 | -12.0 |  |
| follow_move | close | pin limit <$10k | 52-50 | 51.0 | 1.2 | -3.8 |  |
| rlm | close | 40k+ bets | 38-68-1 | 35.8 | -4.5 | -21.7 |  |
| rlm | close | pin $10-50k | 15-15 | 50.0 | 5.2 | -4.8 |  |
| rlm | close | pin $50k+ | 23-53-1 | 30.3 | -8.3 | -28.3 |  |
| rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.4 | -34.7 |  |
| rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.5 | -49.9 |  |
| money_level | close | 40k+ bets | 168-106-1 | 61.3 | 3.4 | 5.9 |  |
| money_level | close | pin $10-50k | 55-36 | 60.4 | 5.8 | 9.7 |  |
| money_level | close | pin $50k+ | 113-70-1 | 61.7 | 2.3 | 4.0 |  |
| sharp_gap | close | 40k+ bets | 122-139-1 | 46.7 | -2.0 | -10.6 |  |
| sharp_gap | close | pin $10-50k | 43-43 | 50.0 | -0.4 | -6.6 |  |
| sharp_gap | close | pin $50k+ | 79-96-1 | 45.1 | -2.8 | -12.6 |  |
| money_moving | close | 40k+ bets | 102-133-1 | 43.4 | -5.8 | -18.0 |  |
| money_moving | close | pin $10-50k | 36-44 | 45.0 | -5.1 | -16.5 |  |
| money_moving | close | pin $50k+ | 66-89-1 | 42.6 | -6.2 | -18.7 |  |
| pin_value | close | 40k+ bets | 120-117 | 50.6 | 2.2 | -2.5 |  |
| pin_value | close | pin $10-50k | 24-23 | 51.1 | 2.1 | -4.1 |  |
| pin_value | close | pin $50k+ | 33-36 | 47.8 | 2.7 | -0.0 |  |
| pin_value | close | pin limit <$10k | 63-58 | 52.1 | 1.9 | -3.3 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 23.8 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 23.8 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 41-71-1 | 36.6 | 2.2 | -10.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.8 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 40-64-1 | 38.5 | 4.0 | -5.0 |  |
| follow_move+rlm | close | 40k+ bets | 38-68-1 | 35.8 | -4.5 | -21.7 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 34-60-1 | 36.2 | -3.8 | -21.0 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.4 | -34.7 |  |
| follow_move+sharp_gap | close | 40k+ bets | 58-60 | 49.2 | 0.3 | -8.0 |  |
| money_level+pin_value | close | 40k+ bets | 33-24 | 57.9 | 4.9 | 8.8 |  |
| rlm+rlm_quiet | close | 40k+ bets | 34-59-1 | 36.6 | -3.2 | -20.1 |  |
| rlm+rlm_ratio | close | 40k+ bets | 13-29 | 31.0 | -7.4 | -34.7 |  |
| rlm+sharp_gap | close | 40k+ bets | 21-40 | 34.4 | -7.2 | -29.7 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 9-22 | 29.0 | -7.8 | -39.6 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 17-31 | 35.4 | -5.6 | -28.8 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 13-29 | 31.0 | -7.4 | -34.7 |  |
| money_level+sharp_gap | close | 40k+ bets | 76-57-1 | 57.1 | 0.8 | 2.7 |  |
| consensus_gap+money_level | close | 40k+ bets | 15-9-1 | 62.5 | 14.6 | 24.9 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -13.1 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 67-35 | 65.7 | 6.5 | 11.3 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | 0.2 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.4 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 18-40-1 | 31.0 | -2.3 | -23.5 |  |
| follow_move+pin_value | close | 40k+ bets | 24-18 | 57.1 | 9.8 | 13.1 |  |
| pin_value+rlm | close | 40k+ bets | 6-12 | 33.3 | -5.4 | -22.2 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-12 | 33.3 | -5.4 | -22.2 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.4 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 26-30 | 46.4 | 0.3 | -13.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 16-30 | 34.8 | 2.4 | -13.0 |  |
| consensus_gap+rlm | close | 40k+ bets | 12-29 | 29.3 | -0.5 | -20.1 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 10-27 | 27.0 | -2.8 | -24.8 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-23 | 30.3 | -4.3 | -20.8 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 57.6 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 12-32 | 27.3 | -4.9 | -27.3 |  |
| money_moving+pin_value | close | 40k+ bets | 21-30 | 41.2 | -4.8 | -17.7 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -21.9 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 65-88 | 42.5 | -5.7 | -17.8 |  |
| follow_move+money_moving | close | 40k+ bets | 43-59-1 | 42.2 | -7.0 | -21.7 |  |
| money_moving+rlm | close | 40k+ bets | 17-39-1 | 30.4 | -10.8 | -37.2 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 13-30-1 | 30.2 | -10.1 | -38.4 |  |
| money_level+money_moving | close | 40k+ bets | 65-51 | 56.0 | -1.3 | -0.9 |  |
| money_level+pin_move | close | 40k+ bets | 56-27 | 67.5 | 9.1 | 15.7 |  |
| money_moving+pin_move | close | 40k+ bets | 48-54 | 47.1 | -1.7 | -12.6 |  |
| pin_move+pin_value | close | 40k+ bets | 27-28 | 49.1 | 3.6 | -3.2 |  |
| pin_move+sharp_gap | close | 40k+ bets | 53-56 | 48.6 | 0.5 | -8.7 |  |
| consensus_gap+pin_move | close | 40k+ bets | 13-26 | 33.3 | 0.7 | -16.6 |  |
| consensus_gap+money_delta | close | 40k+ bets | 8-11 | 42.1 | 13.1 | 13.3 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 4-17 | 19.0 | -10.0 | -55.8 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 5-14 | 26.3 | -2.7 | -35.9 |  |
| follow_move+money_delta | close | 40k+ bets | 14-24 | 36.8 | -5.6 | -23.5 |  |
| follow_move+pin_rlm | close | 40k+ bets | 12-24 | 33.3 | -4.7 | -31.9 |  |
| money_delta+money_level | close | 40k+ bets | 7-6 | 53.8 | 14.3 | 21.1 |  |
| money_delta+money_moving | close | 40k+ bets | 29-46 | 38.7 | -3.7 | -17.4 |  |
| money_delta+pin_rlm | close | 40k+ bets | 10-16 | 38.5 | 0.2 | -21.3 |  |
| money_delta+rlm | close | 40k+ bets | 13-22 | 37.1 | -5.2 | -22.6 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 10-14 | 41.7 | 2.6 | -11.0 |  |
| money_delta+sharp_gap | close | 40k+ bets | 26-41 | 38.8 | -2.9 | -16.3 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 12-23 | 34.3 | -4.2 | -30.9 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 12-22 | 35.3 | -3.5 | -26.2 |  |
| pin_rlm+rlm | close | 40k+ bets | 12-24 | 33.3 | -4.7 | -31.9 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -4.7 | -31.9 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 13-29 | 31.0 | -6.4 | -36.9 |  |
| follow_move+pin_move | close | 40k+ bets | 87-75 | 53.7 | 3.7 | 1.0 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 29-44 | 39.7 | -1.0 | -13.0 |  |
| money_delta+pin_move | close | 40k+ bets | 16-25 | 39.0 | -4.3 | -22.3 |  |
| money_delta+pin_value | close | 40k+ bets | 3-12 | 20.0 | -21.2 | -62.6 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 9-14 | 39.1 | -2.4 | -20.0 |  |
| pin_move+pin_rlm | close | 40k+ bets | 13-26 | 33.3 | -4.7 | -32.0 |  |
| pin_move+rlm | close | 40k+ bets | 32-50 | 39.0 | -2.3 | -15.5 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 12-22 | 35.3 | -3.2 | -27.9 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-10 | 16.7 | -17.8 | -68.8 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 9-18 | 33.3 | -2.6 | -30.6 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-6 | 25.0 | -10.5 | -53.2 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -17.0 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 7.6 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.0 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 29-20 | 59.2 | 5.0 | 9.5 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 53.8 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 13-13 | 50.0 | 1.0 | -5.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -16.9 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 13-8 | 61.9 | 8.5 | 16.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.0 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 23-5 | 82.1 | 26.7 | 48.1 |  |
| follow_move+sharp_gap | close | pin $10-50k | 21-14 | 60.0 | 10.0 | 11.2 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.6 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 22-26 | 45.8 | -4.1 | -13.6 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.0 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.5 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 16-12 | 57.1 | 7.7 | 5.4 |  |
| follow_move+rlm | close | pin $10-50k | 15-15 | 50.0 | 5.2 | -4.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 13-13 | 50.0 | 5.5 | -4.7 |  |
| money_moving+rlm | close | pin $10-50k | 9-7 | 56.2 | 11.7 | 6.9 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 14.3 | 11.0 |  |
| rlm+rlm_quiet | close | pin $10-50k | 13-13 | 50.0 | 5.5 | -4.7 |  |
| money_level+money_moving | close | pin $10-50k | 22-16 | 57.9 | 3.0 | 5.6 |  |
| money_level+pin_move | close | pin $10-50k | 24-7 | 77.4 | 22.7 | 42.2 |  |
| money_moving+pin_move | close | pin $10-50k | 22-15 | 59.5 | 8.9 | 10.2 |  |
| money_moving+pin_value | close | pin $10-50k | 10-13 | 43.5 | -6.6 | -18.1 |  |
| pin_move+pin_value | close | pin $10-50k | 16-10 | 61.5 | 11.9 | 16.2 |  |
| pin_move+sharp_gap | close | pin $10-50k | 22-17 | 56.4 | 6.5 | 6.5 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 9-16 | 36.0 | -10.8 | -31.1 |  |
| money_delta+sharp_gap | close | pin $10-50k | 8-12 | 40.0 | -6.5 | -23.7 |  |
| follow_move+money_delta | close | pin $10-50k | 7-5 | 58.3 | 13.5 | 11.3 |  |
| follow_move+pin_move | close | pin $10-50k | 34-17 | 66.7 | 16.2 | 24.0 |  |
| follow_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| follow_move+pin_value | close | pin $10-50k | 10-6 | 62.5 | 14.0 | 18.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| money_delta+pin_move | close | pin $10-50k | 7-8 | 46.7 | 1.1 | -10.9 |  |
| money_delta+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 23.3 | 27.2 |  |
| money_delta+pin_value | close | pin $10-50k | 1-8 | 11.1 | -34.9 | -78.8 |  |
| money_delta+rlm | close | pin $10-50k | 7-4 | 63.6 | 19.0 | 21.4 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-3 | 62.5 | 18.4 | 19.7 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.3 | 27.2 |  |
| money_moving+pin_rlm | close | pin $10-50k | 6-3 | 66.7 | 22.3 | 26.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 22.3 | 26.3 |  |
| pin_move+pin_rlm | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_move+rlm | close | pin $10-50k | 14-11 | 56.0 | 10.2 | 6.6 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-9 | 57.1 | 11.4 | 8.9 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 8.1 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 13.4 | 8.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | -0.7 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | -0.7 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 8.1 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| rlm+sharp_gap | close | pin $10-50k | 10-8 | 55.6 | 10.3 | 5.4 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-3 | 57.1 | 13.4 | 8.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 8-6 | 57.1 | 12.1 | 8.5 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 6-4 | 60.0 | 15.5 | 13.7 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 53.8 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 53.8 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 53.8 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 23-53-1 | 30.3 | -8.3 | -28.3 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 21-47-1 | 30.9 | -7.3 | -27.1 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.5 | -49.9 |  |
| follow_move+sharp_gap | close | pin $50k+ | 37-46 | 44.6 | -3.8 | -16.1 |  |
| money_level+pin_value | close | pin $50k+ | 20-16 | 55.6 | 2.8 | 4.2 |  |
| rlm+rlm_quiet | close | pin $50k+ | 21-46-1 | 31.3 | -6.6 | -26.0 |  |
| rlm+rlm_ratio | close | pin $50k+ | 7-25 | 21.9 | -14.5 | -49.9 |  |
| rlm+sharp_gap | close | pin $50k+ | 11-32 | 25.6 | -14.5 | -44.4 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 5-19 | 20.8 | -14.0 | -53.6 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 9-25 | 26.5 | -12.9 | -44.2 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 7-25 | 21.9 | -14.5 | -49.9 |  |
| consensus_gap+money_level | close | pin $50k+ | 14-9-1 | 60.9 | 14.0 | 24.8 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -11.6 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 44-30 | 59.5 | -1.1 | -2.6 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | 0.2 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.0 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 17-37-1 | 31.5 | -1.4 | -20.3 |  |
| follow_move+pin_value | close | pin $50k+ | 11-12 | 47.8 | 1.6 | -0.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-7 | 22.2 | -10.0 | -28.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-7 | 22.2 | -10.0 | -28.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 47-37-1 | 56.0 | -1.6 | -1.2 |  |
| consensus_gap+follow_move | close | pin $50k+ | 16-28 | 36.4 | 3.8 | -9.0 |  |
| consensus_gap+rlm | close | pin $50k+ | 12-27 | 30.8 | 1.0 | -16.1 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 10-25 | 28.6 | -1.3 | -20.5 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-20 | 33.3 | -1.8 | -12.9 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 13-17 | 43.3 | -0.2 | -20.3 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.5 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 57.6 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 12-29 | 29.3 | -3.2 | -22.0 |  |
| money_moving+pin_value | close | pin $50k+ | 11-17 | 39.3 | -3.3 | -17.5 |  |
| consensus_gap+pin_move | close | pin $50k+ | 13-25 | 34.2 | 1.5 | -14.4 |  |
| money_moving+pin_move | close | pin $50k+ | 26-39 | 40.0 | -7.7 | -25.6 |  |
| pin_move+pin_value | close | pin $50k+ | 10-18 | 35.7 | -5.8 | -24.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 8-10 | 44.4 | 15.4 | 19.6 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 4-16 | 20.0 | -9.0 | -53.6 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 5-13 | 27.8 | -1.3 | -32.3 |  |
| follow_move+money_delta | close | pin $50k+ | 7-19 | 26.9 | -14.4 | -39.5 |  |
| follow_move+money_moving | close | pin $50k+ | 27-47-1 | 36.5 | -12.6 | -31.8 |  |
| follow_move+pin_rlm | close | pin $50k+ | 6-20 | 23.1 | -12.4 | -49.5 |  |
| money_delta+money_level | close | pin $50k+ | 5-6 | 45.5 | 7.8 | 8.7 |  |
| money_delta+money_moving | close | pin $50k+ | 20-30 | 40.0 | -0.1 | -10.6 |  |
| money_delta+pin_rlm | close | pin $50k+ | 6-14 | 30.0 | -6.8 | -35.9 |  |
| money_delta+rlm | close | pin $50k+ | 6-18 | 25.0 | -16.3 | -42.8 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 6-12 | 33.3 | -4.3 | -23.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 18-29 | 38.3 | -1.4 | -13.1 |  |
| money_level+money_moving | close | pin $50k+ | 43-35 | 55.1 | -3.4 | -4.1 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.5 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 6-20 | 23.1 | -13.4 | -50.7 |  |
| money_moving+rlm | close | pin $50k+ | 8-32-1 | 20.0 | -19.8 | -54.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 6-19 | 24.0 | -12.8 | -45.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 43-62 | 41.0 | -6.4 | -19.8 |  |
| pin_rlm+rlm | close | pin $50k+ | 6-20 | 23.1 | -12.4 | -49.5 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 6-20 | 23.1 | -12.4 | -49.5 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 7-25 | 21.9 | -13.2 | -52.7 |  |
| follow_move+pin_move | close | pin $50k+ | 51-57 | 47.2 | -2.6 | -10.6 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 17-35 | 32.7 | -6.0 | -21.9 |  |
| money_delta+pin_move | close | pin $50k+ | 9-17 | 34.6 | -7.4 | -28.8 |  |
| money_delta+pin_value | close | pin $50k+ | 2-4 | 33.3 | -0.8 | -38.4 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 4-11 | 26.7 | -13.6 | -41.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 6-25-1 | 19.4 | -19.5 | -57.0 |  |
| pin_move+pin_rlm | close | pin $50k+ | 7-22 | 24.1 | -11.6 | -47.8 |  |
| pin_move+rlm | close | pin $50k+ | 18-39 | 31.6 | -7.7 | -25.2 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 6-18 | 25.0 | -11.0 | -45.2 |  |
| pin_move+sharp_gap | close | pin $50k+ | 31-39 | 44.3 | -2.8 | -17.2 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-8 | 0.0 | -30.7 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 5-15 | 25.0 | -8.2 | -44.3 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -29.0 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -17.0 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 7.6 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -14.1 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 32-20 | 61.5 | 1.0 | -0.1 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.0 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.7 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.4 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 51.1 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 6-11 | 35.3 | -11.7 | -32.3 | 0.06 |
| rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.7 | -14.8 | 0.28 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| pin_move | early | <10k bets | 43-37 | 53.8 | 0.0 | 3.6 | 0.57 |
| pin_move | early | pin $10-50k | 10-8 | 55.6 | 2.3 | 4.3 | 0.07 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.0 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 33-28 | 54.1 | 0.5 | 5.0 | 0.64 |
| pin_rlm | early | <10k bets | 6-10 | 37.5 | 7.4 | 10.9 | -0.07 |
| pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.0 | -48.0 | 0.37 |
| pin_rlm | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.0 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.2 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 22-41 | 34.9 | -0.7 | -16.2 | -0.11 |
| pre_move | early | pin $10-50k | 5-8 | 38.5 | 1.7 | -16.5 | -0.82 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.0 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 16-28 | 36.4 | 1.4 | -8.8 | 0.15 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 7.6 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 30-30-1 | 50.0 | -1.5 | -4.3 | -0.3 |
| follow_move | early | pin $10-50k | 16-15 | 51.6 | -0.6 | -1.6 | -0.08 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 19.2 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 9-11-1 | 45.0 | -5.6 | -13.7 | -0.65 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm | early | <10k bets | 6-11 | 35.3 | -9.9 | -31.8 | 0.0 |
| rlm | early | pin $10-50k | 3-4 | 42.9 | -3.9 | -16.7 | 0.29 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 2-2 | 50.0 | 3.8 | -6.0 | -0.12 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -42.4 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 7.6 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.0 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.2 | -19.9 | -0.06 |
| money_level | early | <10k bets | 150-87-1 | 63.3 | 5.0 | 8.4 | -0.27 |
| money_level | early | pin $10-50k | 35-31 | 53.0 | -2.9 | -3.2 | -0.01 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.1 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 96-52-1 | 64.9 | 5.8 | 8.2 | -0.5 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.2 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.1 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 121-99 | 55.0 | 6.6 | 6.5 | 0.12 |
| sharp_gap | early | pin $10-50k | 32-31 | 50.8 | 0.7 | -3.3 | -0.46 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.2 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 76-59 | 56.3 | 8.7 | 10.2 | 0.27 |
| money_moving | early | <10k bets | 26-19 | 57.8 | 5.6 | 7.4 | -0.36 |
| money_moving | early | pin $10-50k | 10-6 | 62.5 | 9.6 | 21.2 | -0.29 |
| money_moving | early | pin limit <$10k | 12-11 | 52.2 | -0.6 | -7.3 | -0.42 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -19.2 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 18.4 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 66-64 | 50.8 | 2.8 | 0.8 | 0.42 |
| pin_value | early | pin $10-50k | 17-8 | 68.0 | 15.3 | 39.4 | 0.18 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.5 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 51-60 | 45.9 | -1.1 | -10.0 | 0.45 |
| book_lag | early | <10k bets | 13-8 | 61.9 | 15.4 | 34.7 | -1.26 |
| book_lag | early | pin $10-50k | 8-3 | 72.7 | 26.9 | 69.4 | -0.75 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.2 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.7 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.6 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 38-64-1 | 37.3 | 2.3 | -10.0 | 0.66 |
| consensus_gap | early | pin $10-50k | 14-14 | 50.0 | 8.4 | 10.2 | 1.23 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.0 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 19-44-1 | 30.2 | -2.2 | -20.0 | 0.19 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.7 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 42.4 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.7 | -9.0 | 0.0 |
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
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -53.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.8 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 1.9 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.6 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.2 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -46.2 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 57.6 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 20-15-1 | 57.1 | 2.3 | 8.9 | -0.39 |
| follow_move+money_moving | early | <10k bets | 6-4 | 60.0 | 4.1 | 11.9 | -0.46 |
| follow_move+pin_value | early | <10k bets | 6-2 | 75.0 | 19.3 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | <10k bets | 16-12 | 57.1 | 3.3 | 10.3 | -0.12 |
| money_level+money_moving | early | <10k bets | 17-10 | 63.0 | 6.3 | 14.1 | -0.6 |
| money_level+pin_value | early | <10k bets | 20-11 | 64.5 | 10.3 | 21.3 | 0.0 |
| money_level+sharp_gap | early | <10k bets | 85-45 | 65.4 | 9.8 | 18.7 | -0.08 |
| money_moving+pin_value | early | <10k bets | 8-5 | 61.5 | 10.8 | 16.9 | 0.23 |
| money_moving+sharp_gap | early | <10k bets | 15-8 | 65.2 | 12.8 | 23.1 | -0.27 |
| pin_value+sharp_gap | early | <10k bets | 24-19 | 55.8 | 9.4 | 13.1 | 0.57 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -14.7 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 6-11 | 35.3 | -9.9 | -31.8 | 0.0 |
| follow_move+rlm_quiet | early | <10k bets | 6-11 | 35.3 | -11.7 | -32.3 | 0.06 |
| rlm+rlm_quiet | early | <10k bets | 5-10 | 33.3 | -12.2 | -35.5 | 0.03 |
| pin_move+pin_value | early | <10k bets | 10-8 | 55.6 | 6.1 | 31.8 | 1.09 |
| consensus_gap+pin_move | early | <10k bets | 8-7 | 53.3 | 15.8 | 54.2 | 2.13 |
| consensus_gap+sharp_gap | early | <10k bets | 26-35 | 42.6 | 8.3 | -2.0 | 0.76 |
| pin_move+sharp_gap | early | <10k bets | 24-14 | 63.2 | 10.1 | 30.4 | 0.3 |
| consensus_gap+money_level | early | <10k bets | 15-4-1 | 78.9 | 27.6 | 43.2 | 1.13 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.2 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 4-3 | 57.1 | 14.2 | 12.7 | -0.89 |
| pre_move+sharp_gap | early | <10k bets | 22-41 | 34.9 | -0.7 | -16.2 | -0.11 |
| consensus_gap+pin_value | early | <10k bets | 9-17 | 34.6 | -3.7 | -6.0 | 1.43 |
| money_level+pin_move | early | <10k bets | 30-17 | 63.8 | 2.6 | 6.7 | 0.39 |
| money_moving+pin_move | early | <10k bets | 3-3 | 50.0 | -2.5 | -5.3 | -1.17 |
| consensus_gap+pin_rlm | early | <10k bets | 5-10 | 33.3 | 4.3 | 5.3 | -0.14 |
| consensus_gap+pre_move | early | <10k bets | 11-28 | 28.2 | -0.8 | -19.0 | 0.03 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 6-10 | 37.5 | 7.4 | 10.9 | -0.07 |
| pin_rlm+sharp_gap | early | <10k bets | 6-10 | 37.5 | 7.4 | 10.9 | -0.07 |
| book_lag+money_level | early | <10k bets | 7-3 | 70.0 | 12.6 | 29.7 | -0.19 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 28.1 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-2 | 83.3 | 37.6 | 70.4 | -1.22 |
| money_moving+rlm_quiet | early | <10k bets | 2-1 | 66.7 | 19.2 | 27.8 | 0.33 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-11 | 26.7 | -7.8 | -27.3 | 1.33 |
| consensus_gap+money_moving | early | <10k bets | 3-2 | 60.0 | 22.6 | 16.2 | 1.72 |
| money_moving+pre_move | early | <10k bets | 3-1 | 75.0 | 37.4 | 47.6 | 1.48 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.0 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 71.0 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.2 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 2-2 | 50.0 | 3.8 | -6.0 | -0.12 |
| rlm+rlm_ratio | early | <10k bets | 2-2 | 50.0 | 3.8 | -6.0 | -0.12 |
| rlm+sharp_gap | early | <10k bets | 2-2 | 50.0 | 3.8 | -6.0 | -0.12 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 2-2 | 50.0 | 3.8 | -6.0 | -0.12 |
| follow_move+pin_move | early | <10k bets | 7-9 | 43.8 | -12.0 | -16.4 | -0.62 |
| money_moving+rlm | early | <10k bets | 1-1 | 50.0 | 7.6 | 0.0 | 0.5 |
| pin_move+rlm | early | <10k bets | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | <10k bets | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | <10k bets | 5-3 | 62.5 | 31.3 | 95.9 | 0.82 |
| pin_move+pre_move | early | <10k bets | 5-3 | 62.5 | 31.3 | 95.9 | 0.82 |
| book_lag+pin_move | early | <10k bets | 5-0 | 100.0 | 45.4 | 83.7 | -0.38 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 48.1 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 57.6 | 92.6 | 0.5 |
| money_level+pin_value | early | pin $10-50k | 11-4 | 73.3 | 17.0 | 38.4 | 0.17 |
| money_level+sharp_gap | early | pin $10-50k | 23-20 | 53.5 | -0.9 | -0.2 | -0.34 |
| pin_value+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 11.2 | 21.9 | 0.24 |
| money_level+pre_move | early | pin $10-50k | 2-2 | 50.0 | 6.2 | 2.8 | 0.85 |
| pre_move+sharp_gap | early | pin $10-50k | 5-8 | 38.5 | 1.7 | -16.5 | -0.82 |
| consensus_gap+pre_move | early | pin $10-50k | 3-4 | 42.9 | 13.8 | -3.1 | 0.36 |
| consensus_gap+sharp_gap | early | pin $10-50k | 9-5 | 64.3 | 26.3 | 27.8 | 0.3 |
| follow_move+money_level | early | pin $10-50k | 9-9 | 50.0 | -5.1 | -4.7 | -0.17 |
| follow_move+money_moving | early | pin $10-50k | 4-2 | 66.7 | 11.6 | 28.0 | -0.33 |
| follow_move+pin_value | early | pin $10-50k | 6-0 | 100.0 | 44.9 | 88.4 | 0.33 |
| follow_move+sharp_gap | early | pin $10-50k | 9-7 | 56.2 | 1.5 | 7.2 | -0.12 |
| money_level+money_moving | early | pin $10-50k | 4-4 | 50.0 | -5.7 | -4.2 | -0.56 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.0 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 4-3 | 57.1 | 3.6 | 12.0 | -0.3 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.6 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 8-7 | 53.3 | -3.0 | -0.1 | -0.12 |
| money_moving+pin_move | early | pin $10-50k | 3-1 | 75.0 | 21.2 | 42.1 | -0.5 |
| follow_move+rlm | early | pin $10-50k | 3-4 | 42.9 | -3.9 | -16.7 | 0.29 |
| follow_move+rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.7 | -14.8 | 0.28 |
| rlm+rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -3.9 | -16.7 | 0.29 |
| book_lag+money_level | early | pin $10-50k | 4-2 | 66.7 | 13.8 | 30.7 | 0.57 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 24.5 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-2 | 75.0 | 28.1 | 52.1 | -1.24 |
| money_moving+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 91.6 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 8-2 | 80.0 | 27.0 | 52.1 | 2.07 |
| consensus_gap+pin_value | early | pin $10-50k | 5-3 | 62.5 | 13.9 | 50.0 | 0.61 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.8 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 2-0 | 100.0 | 56.7 | 97.1 | 1.95 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-3 | 25.0 | -4.0 | -48.0 | 0.37 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 71.0 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-3 | 25.0 | -4.0 | -48.0 | 0.37 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-3 | 25.0 | -4.0 | -48.0 | 0.37 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 4-5 | 44.4 | -11.5 | -16.0 | -0.67 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 42.4 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 5.4 | 11.7 | -1.36 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 42.4 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 42.4 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 49.5 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-2 | 33.3 | -19.2 | -37.9 | 4.93 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 | 0.0 |
| pin_value+pre_move | early | pin $10-50k | 0-2 | 0.0 | -35.7 | -100.0 | 1.65 |
| money_moving+rlm | early | pin $10-50k | 1-0 | 100.0 | 57.6 | 100.0 | 1.0 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.0 | -100.0 | 4.3 |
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
| money_level+pin_value | early | pin limit <$10k | 9-8 | 52.9 | 0.7 | -0.9 | -0.15 |
| money_level+sharp_gap | early | pin limit <$10k | 52-24 | 68.4 | 12.4 | 23.0 | -0.14 |
| pin_value+sharp_gap | early | pin limit <$10k | 15-15 | 50.0 | 6.4 | 5.1 | 0.7 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.3 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-6 | 33.3 | -11.0 | -36.0 | -0.22 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-5 | 28.6 | -16.3 | -45.2 | -0.21 |
| pin_move+pin_value | early | pin limit <$10k | 6-8 | 42.9 | -4.3 | 15.9 | 1.05 |
| consensus_gap+pin_move | early | pin limit <$10k | 7-5 | 58.3 | 24.5 | 77.2 | 1.43 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 13-27 | 32.5 | -0.4 | -16.1 | 0.39 |
| money_level+money_moving | early | pin limit <$10k | 10-6 | 62.5 | 5.4 | 9.1 | -0.82 |
| pin_move+sharp_gap | early | pin limit <$10k | 18-9 | 66.7 | 14.8 | 42.1 | 0.73 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 7.9 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -14.3 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 20.3 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 7.1 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 16-28 | 36.4 | 1.4 | -8.8 | 0.15 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.5 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 7-5 | 58.3 | 7.1 | 6.9 | -0.3 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.3 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 8-21 | 27.6 | -1.4 | -14.1 | -0.08 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 5-7 | 41.7 | 11.2 | 30.6 | -0.22 |
| money_moving+pin_value | early | pin limit <$10k | 3-3 | 50.0 | 4.8 | -5.6 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-9 | 30.8 | -3.6 | -16.1 | 1.28 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 14.3 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 1-1 | 50.0 | 12.4 | -6.5 | 3.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.0 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.0 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 22-9 | 71.0 | 7.6 | 13.4 | 0.48 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.3 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-4 | 42.9 | -12.6 | -17.0 | -0.57 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -57.6 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-2 | 33.3 | -19.2 | -36.4 | -0.67 |
| pin_move+pin_rlm | early | pin limit <$10k | 5-2 | 71.4 | 39.9 | 123.9 | 0.94 |
| pin_move+pre_move | early | pin limit <$10k | 5-2 | 71.4 | 39.9 | 123.9 | 0.94 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.2 | 8.5 | -1.43 |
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
