# NFL scorecard

Generated 2026-11-29 22:07 UTC. 66 graded games (3 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 23 on or after it (forward).**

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
this sample ran **63.1% favourites** (n=65)
**53.0% overs** (n=66) and **77.3% moneyline favourites** (n=66) and **50.8% team-total overs** (n=132).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=23 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| pin_move | both | 9-8 | 52.9 | 56.6 | -3.6 | -1.83 | -10.8 | 0.95 | 52.9 | keep collecting (17/30) |
| pin_rlm | both | 1-3 | 25.0 | 31.5 | -6.5 | -2.05 | -51.2 | -0.93 | 25.0 | keep collecting (4/30) |
| pre_move | both | 7-16 | 30.4 | 33.6 | -3.2 | -7.81 | -34.0 | -0.82 | 39.1 | keep collecting (23/30) |
| follow_move | both | 7-12 | 36.8 | 49.5 | -12.7 | -5.47 | -28.8 | -0.37 | 15.8 | keep collecting (19/30) |
| rlm | both | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | both | 40-29 | 58.0 | 60.1 | -2.1 | -2.08 | -3.0 | 0.19 | 37.7 | no edge shown yet |
| sharp_gap | both | 26-31 | 45.6 | 45.1 | 0.5 | -6.46 | -11.3 | -0.04 | 47.4 | no edge shown yet |
| pin_value | both | 16-21 | 43.2 | 48.5 | -5.3 | -4.21 | -11.4 | 0.46 | 40.5 | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 39.6 | 43.8 | +6.4 | 106.6 | -2.88 | 33.3 | keep collecting (6/30) |
| consensus_gap | both | 10-20 | 33.3 | 34.8 | -1.4 | -4.75 | -15.8 | 0.51 | 46.7 | DROP: below break-even |
| consensus_gap+money_level | both | 4-3 | 57.1 | 61.2 | -4.1 | +0.37 | 5.3 | 2.33 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_value | both | 3-6 | 33.3 | 40.8 | -7.4 | -0.7 | -7.7 | 1.24 | 33.3 | keep collecting (9/30) |
| consensus_gap+sharp_gap | both | 6-13 | 31.6 | 33.8 | -2.2 | -6.29 | -33.1 | -0.19 | 42.1 | keep collecting (19/30) |
| follow_move+rlm | both | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 5-5 | 50.0 | 56.6 | -6.6 | -0.65 | -6.5 | 0.3 | 30.0 | keep collecting (10/30) |
| money_level+sharp_gap | both | 14-11 | 56.0 | 55.8 | 0.2 | +0.9 | 3.6 | 0.5 | 56.0 | keep collecting (25/30) |
| pin_value+sharp_gap | both | 5-8 | 38.5 | 46.6 | -8.1 | -3.65 | -28.1 | 0.64 | 53.8 | keep collecting (13/30) |
| rlm+rlm_quiet | both | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| money_level+pin_move | both | 8-6 | 57.1 | 59.7 | -2.5 | -0.78 | -5.6 | 1.15 | 57.1 | keep collecting (14/30) |
| pre_move+sharp_gap | both | 7-16 | 30.4 | 33.6 | -3.2 | -7.81 | -34.0 | -0.82 | 39.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 2-12 | 14.3 | 26.1 | -11.8 | -8.66 | -61.9 | -0.65 | 28.6 | keep collecting (14/30) |
| pin_value+pre_move | both | 1-4 | 20.0 | 34.8 | -14.8 | -3.17 | -63.3 | 0.86 | 60.0 | keep collecting (5/30) |
| follow_move+money_level | both | 4-5 | 44.4 | 55.1 | -10.6 | -1.26 | -14.0 | -0.39 | 22.2 | keep collecting (9/30) |
| follow_move+pin_move | both | 1-3 | 25.0 | 54.5 | -29.5 | -2.05 | -51.2 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+sharp_gap | both | 2-3 | 40.0 | 51.8 | -11.8 | -1.05 | -21.0 | -0.1 | 40.0 | keep collecting (5/30) |
| pin_move+sharp_gap | both | 5-4 | 55.6 | 51.3 | 4.3 | +0.5 | 5.6 | 0.57 | 66.7 | keep collecting (9/30) |
| book_lag+money_level | both | 2-0 | 100.0 | 66.5 | 33.5 | +1.25 | 62.7 | -1.25 | 50.0 | keep collecting (2/30) |
| book_lag+pin_move | both | 2-0 | 100.0 | 66.5 | 33.5 | +1.25 | 62.7 | -1.25 | 50.0 | keep collecting (2/30) |
| consensus_gap+follow_move | both | 1-1 | 50.0 | 59.1 | -9.1 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_value | both | 1-1 | 50.0 | 59.1 | -9.1 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 37.0 | 13.0 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | both | 1-1 | 50.0 | 37.0 | 13.0 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | both | 1-3 | 25.0 | 31.5 | -6.5 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 1-3 | 25.0 | 31.5 | -6.5 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 2-1 | 66.7 | 26.1 | 40.6 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | both | 2-0 | 100.0 | 26.1 | 73.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 3-0 | 100.0 | 37.1 | 62.9 | +3.41 | 113.7 | -4.37 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 42.6 | 57.4 | +4.47 | 223.5 | 0.55 | 50.0 | keep collecting (2/30) |
| pin_move+pin_value | both | 1-2 | 33.3 | 56.8 | -23.5 | -1.13 | -37.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_move | both | 0-3 | 0.0 | 53.0 | -53.0 | -3.0 | -100.0 | 4.6 | 66.7 | keep collecting (3/30) |
| rlm_quiet | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| pin_move | moneyline | 3-3 | 50.0 | 65.9 | -15.9 | -2.28 | -38.1 | 2.1 | 66.7 | keep collecting (6/30) |
| pin_move | spread | 2-4 | 33.3 | 53.0 | -19.7 | -2.18 | -36.3 | -0.08 | 33.3 | keep collecting (6/30) |
| pin_move | total | 4-1 | 80.0 | 49.6 | 30.4 | +2.63 | 52.6 | 0.8 | 60.0 | keep collecting (5/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.8 | 52.2 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 3-12 | 20.0 | 26.1 | -6.1 | -7.46 | -49.7 | -1.45 | 26.7 | keep collecting (15/30) |
| pre_move | total | 4-4 | 50.0 | 47.8 | 2.2 | -0.35 | -4.4 | 0.38 | 62.5 | keep collecting (8/30) |
| follow_move | spread | 7-12 | 36.8 | 49.5 | -12.7 | -5.47 | -28.8 | -0.37 | 15.8 | keep collecting (19/30) |
| rlm | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | moneyline | 17-6 | 73.9 | 73.9 | -0.0 | +0.13 | 0.6 | 0.63 | 47.8 | keep collecting (23/30) |
| money_level | spread | 12-11 | 52.2 | 55.1 | -3.0 | -0.34 | -1.5 | 0.02 | 30.4 | keep collecting (23/30) |
| money_level | total | 11-12 | 47.8 | 51.2 | -3.4 | -1.87 | -8.1 | -0.09 | 34.8 | keep collecting (23/30) |
| sharp_gap | moneyline | 5-14 | 26.3 | 36.2 | -9.8 | -8.29 | -43.6 | -0.89 | 36.8 | keep collecting (19/30) |
| sharp_gap | spread | 11-7 | 61.1 | 50.0 | 11.1 | +2.77 | 15.4 | 0.47 | 50.0 | keep collecting (18/30) |
| sharp_gap | total | 10-10 | 50.0 | 49.1 | 0.9 | -0.95 | -4.7 | 0.3 | 55.0 | keep collecting (20/30) |
| pin_value | moneyline | 1-4 | 20.0 | 26.1 | -6.1 | -0.4 | -8.0 | 2.04 | 40.0 | keep collecting (5/30) |
| pin_value | spread | 5-2 | 71.4 | 59.1 | 12.3 | +2.35 | 33.6 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_value | total | 3-6 | 33.3 | 49.3 | -15.9 | -3.35 | -37.2 | 0.33 | 55.6 | keep collecting (9/30) |
| pin_value | tt_away | 2-3 | 40.0 | 50.9 | -10.9 | -1.42 | -28.4 | 0.2 | 40.0 | keep collecting (5/30) |
| pin_value | tt_home | 5-6 | 45.5 | 50.4 | -4.9 | -1.39 | -12.6 | 0.0 | 36.4 | keep collecting (11/30) |
| book_lag | moneyline | 4-1 | 80.0 | 35.7 | 44.3 | +5.53 | 110.5 | -3.86 | 20.0 | keep collecting (5/30) |
| book_lag | spread | 1-0 | 100.0 | 59.1 | 40.9 | +0.87 | 87.0 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 5-18 | 21.7 | 28.2 | -6.4 | -6.95 | -30.2 | 0.42 | 43.5 | keep collecting (23/30) |
| consensus_gap | spread | 5-2 | 71.4 | 56.5 | 14.9 | +2.2 | 31.5 | 0.79 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_value | moneyline | 1-4 | 20.0 | 26.1 | -6.1 | -0.4 | -8.0 | 2.04 | 40.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 2-12 | 14.3 | 26.1 | -11.8 | -8.66 | -61.9 | -0.65 | 28.6 | keep collecting (14/30) |
| consensus_gap+sharp_gap | moneyline | 2-12 | 14.3 | 26.1 | -11.8 | -8.66 | -61.9 | -0.65 | 28.6 | keep collecting (14/30) |
| pin_value+pre_move | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pin_value+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | moneyline | 3-12 | 20.0 | 26.1 | -6.1 | -7.46 | -49.7 | -1.45 | 26.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 73.9 | 26.1 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 73.9 | 26.1 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 3-2 | 60.0 | 73.9 | -13.9 | -1.28 | -25.7 | 2.52 | 80.0 | keep collecting (5/30) |
| consensus_gap+pin_rlm | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 2-1 | 66.7 | 26.1 | 40.6 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | moneyline | 2-0 | 100.0 | 26.1 | 73.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | moneyline | 2-0 | 100.0 | 26.1 | 73.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| money_level+sharp_gap | moneyline | 2-2 | 50.0 | 73.9 | -23.9 | -0.83 | -20.7 | 1.22 | 75.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 0.3 | 50.0 | keep collecting (2/30) |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 6.4 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pre_move | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 26.1 | 73.9 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 0-1 | 0.0 | 73.9 | -73.9 | -1.0 | -100.0 | 12.8 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 4-2 | 66.7 | 59.1 | 7.6 | +1.37 | 22.8 | 0.58 | 50.0 | keep collecting (6/30) |
| consensus_gap+pin_value | spread | 2-2 | 50.0 | 59.1 | -9.1 | -0.3 | -7.4 | 0.25 | 25.0 | keep collecting (4/30) |
| consensus_gap+sharp_gap | spread | 4-1 | 80.0 | 55.5 | 24.5 | +2.37 | 47.4 | 1.1 | 80.0 | keep collecting (5/30) |
| follow_move+rlm | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 5-2 | 71.4 | 59.1 | 12.3 | +2.35 | 33.6 | 0.43 | 28.6 | redundant -- identical record to pin_value alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-4 | 63.6 | 54.1 | 9.5 | +2.23 | 20.3 | 0.41 | 54.5 | keep collecting (11/30) |
| pin_value+sharp_gap | spread | 3-1 | 75.0 | 59.1 | 15.9 | +1.61 | 40.2 | 0.75 | 50.0 | keep collecting (4/30) |
| rlm+rlm_quiet | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+money_level | spread | 4-5 | 44.4 | 55.1 | -10.6 | -1.26 | -14.0 | -0.39 | 22.2 | keep collecting (9/30) |
| follow_move+pin_move | spread | 1-3 | 25.0 | 54.5 | -29.5 | -2.05 | -51.2 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+sharp_gap | spread | 2-3 | 40.0 | 51.8 | -11.8 | -1.05 | -21.0 | -0.1 | 40.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 2-4 | 33.3 | 53.0 | -19.7 | -2.18 | -36.3 | -0.08 | 33.3 | redundant -- identical record to pin_move alone, not independent confirmation |
| pin_move+sharp_gap | spread | 2-2 | 50.0 | 54.5 | -4.5 | -0.18 | -4.4 | -0.12 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 59.1 | -9.1 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+pin_value | spread | 1-1 | 50.0 | 59.1 | -9.1 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 1-0 | 100.0 | 59.1 | 40.9 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 1-0 | 100.0 | 59.1 | 40.9 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 1-0 | 100.0 | 59.1 | 40.9 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | spread | 1-0 | 100.0 | 59.1 | 40.9 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| pin_move+pin_value | spread | 1-1 | 50.0 | 59.1 | -9.1 | -0.13 | -6.5 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 59.1 | -59.1 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 3-0 | 100.0 | 49.3 | 50.7 | +2.68 | 89.3 | 1.33 | 66.7 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 4-4 | 50.0 | 47.8 | 2.2 | -0.35 | -4.4 | 0.38 | 62.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 5-5 | 50.0 | 50.4 | -0.4 | -0.5 | -5.0 | 0.3 | 50.0 | keep collecting (10/30) |
| pin_value+pre_move | total | 1-1 | 50.0 | 47.8 | 2.2 | -0.17 | -8.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 2-4 | 33.3 | 48.6 | -15.2 | -2.26 | -37.6 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.8 | 52.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.8 | 52.2 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-0 | 100.0 | 47.8 | 52.2 | +2.68 | 89.3 | 1.67 | 100.0 | keep collecting (3/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.8 | 52.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.8 | 52.2 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 0-1 | 0.0 | 52.2 | -52.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 0-3 | 0.0 | 50.7 | -50.7 | -3.0 | -100.0 | 0.0 | 33.3 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 12-16-1 | 42.9 | 40.2 | 2.7 | -3.97 | -13.7 |  |  | keep collecting (28/30) |
| pin_move | both | 28-27 | 50.9 | 48.4 | 2.5 | -3.51 | -6.4 |  |  | no edge shown yet |
| money_delta | both | 7-10 | 41.2 | 42.1 | -0.9 | -2.01 | -11.8 |  |  | keep collecting (17/30) |
| pin_rlm | both | 0-8 | 0.0 | 31.6 | -31.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pre_move | both | 1-3 | 25.0 | 29.8 | -4.8 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 46-39-1 | 54.1 | 50.1 | 4.0 | +0.58 | 0.7 |  |  | no edge shown yet |
| rlm | both | 12-16-1 | 42.9 | 40.2 | 2.7 | -3.97 | -13.7 |  |  | keep collecting (28/30) |
| rlm_ratio | both | 0-6 | 0.0 | 33.5 | -33.5 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_level | both | 36-31-1 | 53.7 | 59.6 | -5.9 | -7.64 | -11.2 |  |  | no edge shown yet |
| sharp_gap | both | 24-36-1 | 40.0 | 45.8 | -5.8 | -11.47 | -18.8 |  |  | DROP: below break-even |
| money_moving | both | 31-33-1 | 48.4 | 51.7 | -3.3 | -4.29 | -6.6 |  |  | no edge shown yet |
| pin_value | both | 21-36 | 36.8 | 47.5 | -10.7 | -13.12 | -23.0 |  |  | DROP: below break-even |
| consensus_gap | both | 7-19-1 | 26.9 | 29.9 | -3.0 | -4.18 | -15.5 |  |  | keep collecting (26/30) |
| follow_move+money_level | both | 15-14 | 51.7 | 60.0 | -8.2 | -3.48 | -12.0 |  |  | keep collecting (29/30) |
| follow_move+money_moving | both | 11-13-1 | 45.8 | 52.8 | -6.9 | -3.89 | -15.6 |  |  | keep collecting (24/30) |
| money_level+money_moving | both | 19-18 | 51.4 | 59.6 | -8.2 | -4.81 | -13.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 4-10 | 28.6 | 42.9 | -14.3 | -6.4 | -45.7 |  |  | keep collecting (14/30) |
| money_moving+pin_move | both | 11-11 | 50.0 | 49.2 | 0.8 | -1.76 | -8.0 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | both | 14-21 | 40.0 | 48.4 | -8.4 | -7.59 | -21.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 11-15 | 42.3 | 43.6 | -1.3 | -4.91 | -18.9 |  |  | keep collecting (26/30) |
| consensus_gap+follow_move | both | 1-8 | 11.1 | 26.1 | -15.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+rlm | both | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_quiet | both | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| consensus_gap+rlm_ratio | both | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| consensus_gap+sharp_gap | both | 3-14-1 | 17.6 | 28.0 | -10.4 | -8.02 | -44.6 |  |  | keep collecting (17/30) |
| follow_move+rlm | both | 12-16-1 | 42.9 | 40.2 | 2.7 | -3.97 | -13.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 12-16-1 | 42.9 | 40.2 | 2.7 | -3.97 | -13.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 0-6 | 0.0 | 33.5 | -33.5 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 10-15 | 40.0 | 47.5 | -7.5 | -5.78 | -23.1 |  |  | keep collecting (25/30) |
| rlm+rlm_quiet | both | 12-16-1 | 42.9 | 40.2 | 2.7 | -3.97 | -13.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-6 | 0.0 | 33.5 | -33.5 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 4-8 | 33.3 | 41.0 | -7.7 | -4.24 | -35.4 |  |  | keep collecting (12/30) |
| rlm_quiet+rlm_ratio | both | 0-6 | 0.0 | 33.5 | -33.5 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 4-8 | 33.3 | 41.0 | -7.7 | -4.24 | -35.4 |  |  | keep collecting (12/30) |
| rlm_ratio+sharp_gap | both | 0-6 | 0.0 | 33.5 | -33.5 | -6.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 25-22 | 53.2 | 49.9 | 3.2 | -1.16 | -2.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_moving+rlm | both | 3-5-1 | 37.5 | 40.8 | -3.3 | -2.23 | -24.8 |  |  | keep collecting (8/30) |
| money_moving+rlm_quiet | both | 3-5-1 | 37.5 | 40.8 | -3.3 | -2.23 | -24.8 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | both | 0-4 | 0.0 | 37.2 | -37.2 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_move+pin_rlm | both | 0-8 | 0.0 | 31.6 | -31.6 | -8.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | both | 11-12 | 47.8 | 41.0 | 6.8 | -1.01 | -4.4 |  |  | keep collecting (23/30) |
| pin_move+rlm_quiet | both | 11-12 | 47.8 | 41.0 | 6.8 | -1.01 | -4.4 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | both | 0-5 | 0.0 | 35.0 | -35.0 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+sharp_gap | both | 0-8 | 0.0 | 31.6 | -31.6 | -8.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 14-10 | 58.3 | 58.0 | 0.3 | -0.19 | -0.8 |  |  | keep collecting (24/30) |
| money_level+sharp_gap | both | 11-16-1 | 40.7 | 55.4 | -14.7 | -6.88 | -24.6 |  |  | keep collecting (27/30) |
| consensus_gap+pin_move | both | 1-9 | 10.0 | 26.1 | -16.1 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| pin_move+pin_value | both | 6-9 | 40.0 | 41.1 | -1.1 | -3.74 | -24.9 |  |  | keep collecting (15/30) |
| follow_move+money_delta | both | 2-3 | 40.0 | 45.1 | -5.1 | -1.18 | -23.6 |  |  | keep collecting (5/30) |
| money_delta+pin_move | both | 2-5 | 28.6 | 39.6 | -11.1 | -3.18 | -45.5 |  |  | keep collecting (7/30) |
| money_delta+rlm | both | 2-3 | 40.0 | 45.1 | -5.1 | -1.18 | -23.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | both | 2-3 | 40.0 | 45.1 | -5.1 | -1.18 | -23.6 |  |  | keep collecting (5/30) |
| money_delta+sharp_gap | both | 4-6 | 40.0 | 40.4 | -0.4 | -0.7 | -7.0 |  |  | keep collecting (10/30) |
| consensus_gap+money_delta | both | 1-2 | 33.3 | 26.1 | 7.2 | +0.45 | 15.0 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 2-8 | 20.0 | 32.7 | -12.7 | -1.75 | -17.5 |  |  | keep collecting (10/30) |
| consensus_gap+pin_rlm | both | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| consensus_gap+pin_value | both | 3-7 | 30.0 | 32.7 | -2.7 | +0.12 | 1.2 |  |  | keep collecting (10/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 4-6 | 40.0 | 42.3 | -2.3 | -0.7 | -7.0 |  |  | keep collecting (10/30) |
| money_delta+pin_rlm | both | 0-3 | 0.0 | 31.0 | -31.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_value | both | 0-3 | 0.0 | 42.0 | -42.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 5-9 | 35.7 | 43.0 | -7.3 | -1.68 | -12.0 |  |  | keep collecting (14/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 29.8 | -4.8 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 7-7 | 50.0 | 50.4 | -0.4 | -0.88 | -6.3 |  |  | keep collecting (14/30) |
| consensus_gap+money_level | both | 1-3-1 | 25.0 | 50.8 | -25.8 | -2.13 | -42.6 |  |  | keep collecting (4/30) |
| follow_move+pin_value | both | 4-5 | 44.4 | 42.0 | 2.4 | -1.48 | -16.5 |  |  | keep collecting (9/30) |
| pin_value+rlm | both | 1-3 | 25.0 | 37.0 | -12.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-3 | 25.0 | 37.0 | -12.0 | -2.12 | -53.1 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | both | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | both | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| rlm_quiet | spread | 3-6-1 | 33.3 | 42.9 | -9.6 | -3.06 | -30.6 |  |  | keep collecting (9/30) |
| rlm_quiet | total | 8-3 | 72.7 | 48.2 | 24.5 | +4.37 | 39.7 |  |  | keep collecting (11/30) |
| pin_move | moneyline | 6-12 | 33.3 | 47.3 | -14.0 | -8.57 | -47.6 |  |  | keep collecting (18/30) |
| pin_move | spread | 4-11 | 26.7 | 48.2 | -21.5 | -7.29 | -48.6 |  |  | keep collecting (15/30) |
| pin_move | total | 18-3 | 85.7 | 49.7 | 36.0 | +13.35 | 63.6 |  |  | keep collecting (21/30) |
| pin_move | tt_home | 0-1 | 0.0 | 45.7 | -45.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.45 | 15.0 |  |  | keep collecting (3/30) |
| money_delta | spread | 3-3 | 50.0 | 40.9 | 9.1 | -0.28 | -4.6 |  |  | keep collecting (6/30) |
| money_delta | total | 3-5 | 37.5 | 48.9 | -11.4 | -2.18 | -27.3 |  |  | keep collecting (8/30) |
| pin_rlm | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 40.9 | 59.1 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 7-13 | 35.0 | 52.4 | -17.4 | -8.89 | -44.5 |  |  | keep collecting (20/30) |
| follow_move | spread | 7-13-1 | 35.0 | 50.0 | -15.0 | -6.42 | -30.6 |  |  | keep collecting (20/30) |
| follow_move | total | 15-4 | 78.9 | 49.2 | 29.7 | +9.7 | 51.1 |  |  | keep collecting (19/30) |
| follow_move | tt_away | 9-3 | 75.0 | 48.6 | 26.4 | +5.17 | 43.1 |  |  | keep collecting (12/30) |
| follow_move | tt_home | 8-6 | 57.1 | 49.4 | 7.8 | +1.02 | 7.3 |  |  | keep collecting (14/30) |
| rlm | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| rlm | spread | 3-6-1 | 33.3 | 42.9 | -9.6 | -3.06 | -30.6 |  |  | keep collecting (9/30) |
| rlm | total | 8-3 | 72.7 | 48.2 | 24.5 | +4.37 | 39.7 |  |  | keep collecting (11/30) |
| rlm_ratio | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level | moneyline | 16-7 | 69.6 | 71.8 | -2.3 | -1.62 | -7.0 |  |  | keep collecting (23/30) |
| money_level | spread | 8-13-1 | 38.1 | 55.6 | -17.5 | -5.96 | -27.1 |  |  | keep collecting (21/30) |
| money_level | total | 12-11 | 52.2 | 51.0 | 1.1 | -0.07 | -0.3 |  |  | keep collecting (23/30) |
| sharp_gap | moneyline | 5-15 | 25.0 | 35.7 | -10.7 | -8.07 | -40.3 |  |  | keep collecting (20/30) |
| sharp_gap | spread | 9-11-1 | 45.0 | 51.8 | -6.8 | -2.68 | -12.8 |  |  | keep collecting (20/30) |
| sharp_gap | total | 10-10 | 50.0 | 50.0 | -0.0 | -0.72 | -3.6 |  |  | keep collecting (20/30) |
| money_moving | moneyline | 11-10 | 52.4 | 55.7 | -3.3 | +0.47 | 2.2 |  |  | keep collecting (21/30) |
| money_moving | spread | 8-13-1 | 38.1 | 48.7 | -10.6 | -5.68 | -25.8 |  |  | keep collecting (21/30) |
| money_moving | total | 12-10 | 54.5 | 50.8 | 3.8 | +0.92 | 4.2 |  |  | keep collecting (22/30) |
| pin_value | moneyline | 2-6 | 25.0 | 26.1 | -1.1 | +0.25 | 3.1 |  |  | keep collecting (8/30) |
| pin_value | spread | 4-4 | 50.0 | 52.3 | -2.3 | -0.44 | -5.5 |  |  | keep collecting (8/30) |
| pin_value | total | 6-6 | 50.0 | 50.7 | -0.7 | -0.74 | -6.2 |  |  | keep collecting (12/30) |
| pin_value | tt_away | 3-11 | 21.4 | 50.6 | -29.2 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_value | tt_home | 6-9 | 40.0 | 50.9 | -10.9 | -4.01 | -26.7 |  |  | keep collecting (15/30) |
| consensus_gap | moneyline | 6-17 | 26.1 | 26.1 | -0.0 | -3.05 | -13.3 |  |  | keep collecting (23/30) |
| consensus_gap | spread | 1-2-1 | 33.3 | 59.1 | -25.8 | -1.13 | -28.2 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | moneyline | 1-8 | 11.1 | 26.1 | -15.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+rlm | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+sharp_gap | moneyline | 3-13 | 18.8 | 26.1 | -7.3 | -7.02 | -43.9 |  |  | keep collecting (16/30) |
| follow_move+rlm | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 0-5 | 0.0 | 35.7 | -35.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_level+money_moving | moneyline | 9-5 | 64.3 | 70.5 | -6.2 | -0.78 | -5.6 |  |  | keep collecting (14/30) |
| rlm+rlm_quiet | moneyline | 1-7 | 12.5 | 26.1 | -13.6 | -5.28 | -66.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_ratio+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 1-9 | 10.0 | 26.1 | -16.1 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| follow_move+pin_move | moneyline | 6-9 | 40.0 | 51.6 | -11.6 | -5.57 | -37.1 |  |  | keep collecting (15/30) |
| money_level+sharp_gap | moneyline | 2-3 | 40.0 | 64.3 | -24.3 | -2.05 | -41.0 |  |  | keep collecting (5/30) |
| money_moving+sharp_gap | moneyline | 3-8 | 27.3 | 43.5 | -16.2 | -4.6 | -41.8 |  |  | keep collecting (11/30) |
| pin_move+rlm | moneyline | 1-5 | 16.7 | 26.1 | -9.4 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_move+rlm_quiet | moneyline | 1-5 | 16.7 | 26.1 | -9.4 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| consensus_gap+money_delta | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.45 | 15.0 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+money_moving | moneyline | 2-6 | 25.0 | 26.1 | -1.1 | +0.25 | 3.1 |  |  | keep collecting (8/30) |
| consensus_gap+pin_rlm | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 2-6 | 25.0 | 26.1 | -1.1 | +0.25 | 3.1 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 1-1 | 50.0 | 26.1 | 23.9 | +1.45 | 72.5 |  |  | keep collecting (2/30) |
| money_delta+pin_move | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+pin_rlm | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+pin_value | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 1-2 | 33.3 | 26.1 | 7.2 | +0.45 | 15.0 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 2-5 | 28.6 | 53.4 | -24.8 | -3.91 | -55.8 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 1-4 | 20.0 | 26.1 | -6.1 | -0.2 | -4.0 |  |  | keep collecting (5/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-6 | 0.0 | 26.1 | -26.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-5 | 0.0 | 26.1 | -26.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 6-6 | 50.0 | 69.9 | -19.9 | -3.61 | -30.1 |  |  | keep collecting (12/30) |
| follow_move+money_moving | moneyline | 3-5 | 37.5 | 62.0 | -24.5 | -3.23 | -40.4 |  |  | keep collecting (8/30) |
| money_level+pin_move | moneyline | 5-4 | 55.6 | 68.6 | -13.0 | -2.29 | -25.4 |  |  | keep collecting (9/30) |
| consensus_gap+money_level | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | moneyline | 0-3 | 0.0 | 26.1 | -26.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+pin_rlm | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+rlm_ratio | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+rlm_quiet | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+rlm_ratio | moneyline | 0-2 | 0.0 | 26.1 | -26.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+rlm | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+rlm_quiet | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | moneyline | 0-1 | 0.0 | 26.1 | -26.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 2-7 | 22.2 | 55.1 | -32.8 | -5.2 | -57.8 |  |  | keep collecting (9/30) |
| follow_move+money_moving | spread | 3-8-1 | 27.3 | 47.5 | -20.2 | -5.21 | -43.4 |  |  | keep collecting (11/30) |
| money_level+money_moving | spread | 3-8 | 27.3 | 54.1 | -26.9 | -5.35 | -48.6 |  |  | keep collecting (11/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 54.5 | -4.5 | -0.18 | -4.4 |  |  | keep collecting (4/30) |
| follow_move+pin_move | spread | 4-9 | 30.8 | 49.3 | -18.5 | -5.29 | -40.7 |  |  | keep collecting (13/30) |
| follow_move+pin_rlm | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm | spread | 3-6-1 | 33.3 | 42.9 | -9.6 | -3.06 | -30.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 3-6-1 | 33.3 | 42.9 | -9.6 | -3.06 | -30.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 4-8 | 33.3 | 51.5 | -18.2 | -4.28 | -35.7 |  |  | keep collecting (12/30) |
| money_moving+pin_move | spread | 1-6 | 14.3 | 43.5 | -29.2 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 1-4-1 | 20.0 | 40.9 | -20.9 | -3.05 | -50.8 |  |  | keep collecting (5/30) |
| money_moving+rlm_quiet | spread | 1-4-1 | 20.0 | 40.9 | -20.9 | -3.05 | -50.8 |  |  | keep collecting (5/30) |
| money_moving+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 5-8 | 38.5 | 50.7 | -12.2 | -3.46 | -26.6 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 2-5 | 28.6 | 43.5 | -14.9 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| pin_move+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 3-7 | 30.0 | 48.2 | -18.2 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 3-6-1 | 33.3 | 42.9 | -9.6 | -3.06 | -30.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 44.5 | -4.5 | -1.1 | -21.9 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 44.5 | -4.5 | -1.1 | -21.9 |  |  | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 3-8-1 | 27.3 | 55.8 | -28.5 | -5.35 | -44.6 |  |  | keep collecting (11/30) |
| pin_move+pin_value | spread | 0-2 | 0.0 | 40.9 | -40.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+pin_value | spread | 3-3 | 50.0 | 53.0 | -3.0 | -0.39 | -6.5 |  |  | keep collecting (6/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 53.0 | -19.7 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pin_move | spread | 1-5 | 16.7 | 53.0 | -36.4 | -4.11 | -68.5 |  |  | keep collecting (6/30) |
| consensus_gap+money_level | spread | 1-2-1 | 33.3 | 59.1 | -25.8 | -1.13 | -28.2 |  |  | redundant -- identical record to consensus_gap alone, not independent confirmation |
| consensus_gap+money_moving | spread | 0-2 | 0.0 | 59.1 | -59.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 40.9 | 59.1 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 1-1 | 50.0 | 59.1 | -9.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-1-1 | 0.0 | 59.1 | -59.1 | -1.0 | -50.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-2 | 33.3 | 40.9 | -7.6 | -1.06 | -35.2 |  |  | keep collecting (3/30) |
| money_delta+sharp_gap | spread | 1-1 | 50.0 | 40.9 | 9.1 | -0.06 | -2.9 |  |  | keep collecting (2/30) |
| follow_move+money_delta | spread | 0-2 | 0.0 | 40.9 | -40.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+pin_move | spread | 0-2 | 0.0 | 40.9 | -40.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm | spread | 0-2 | 0.0 | 40.9 | -40.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_quiet | spread | 0-2 | 0.0 | 40.9 | -40.9 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+pin_rlm | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+rlm_ratio | spread | 0-1 | 0.0 | 40.9 | -40.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 8-0 | 100.0 | 50.5 | 49.5 | +7.2 | 90.0 |  |  | keep collecting (8/30) |
| money_moving+sharp_gap | total | 6-5 | 54.5 | 50.6 | 4.0 | +0.47 | 4.2 |  |  | keep collecting (11/30) |
| pin_move+sharp_gap | total | 8-2 | 80.0 | 49.6 | 30.4 | +5.28 | 52.8 |  |  | keep collecting (10/30) |
| follow_move+money_level | total | 7-1 | 87.5 | 50.5 | 37.0 | +5.33 | 66.7 |  |  | keep collecting (8/30) |
| follow_move+pin_move | total | 15-3 | 83.3 | 49.3 | 34.1 | +10.7 | 59.5 |  |  | keep collecting (18/30) |
| follow_move+sharp_gap | total | 6-2 | 75.0 | 48.9 | 26.1 | +3.5 | 43.8 |  |  | keep collecting (8/30) |
| money_level+pin_move | total | 8-1 | 88.9 | 50.7 | 38.2 | +6.2 | 68.9 |  |  | keep collecting (9/30) |
| money_level+sharp_gap | total | 6-5 | 54.5 | 51.0 | 3.6 | +0.52 | 4.7 |  |  | keep collecting (11/30) |
| follow_move+money_delta | total | 2-1 | 66.7 | 47.8 | 18.8 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| follow_move+rlm | total | 8-3 | 72.7 | 48.2 | 24.5 | +4.37 | 39.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 8-3 | 72.7 | 48.2 | 24.5 | +4.37 | 39.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 2-1 | 66.7 | 47.8 | 18.8 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+rlm | total | 2-1 | 66.7 | 47.8 | 18.8 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | total | 2-1 | 66.7 | 47.8 | 18.8 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+sharp_gap | total | 2-3 | 40.0 | 48.7 | -8.7 | -1.09 | -21.8 |  |  | keep collecting (5/30) |
| money_level+money_moving | total | 7-5 | 58.3 | 51.8 | 6.5 | +1.32 | 11.0 |  |  | keep collecting (12/30) |
| pin_move+rlm | total | 8-2 | 80.0 | 48.3 | 31.7 | +5.37 | 53.7 |  |  | keep collecting (10/30) |
| pin_move+rlm_quiet | total | 8-2 | 80.0 | 48.3 | 31.7 | +5.37 | 53.7 |  |  | keep collecting (10/30) |
| rlm+rlm_quiet | total | 8-3 | 72.7 | 48.2 | 24.5 | +4.37 | 39.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+sharp_gap | total | 2-2 | 50.0 | 47.8 | 2.2 | -0.15 | -3.7 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | total | 2-2 | 50.0 | 47.8 | 2.2 | -0.15 | -3.7 |  |  | keep collecting (4/30) |
| money_level+pin_value | total | 4-3 | 57.1 | 51.6 | 5.6 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| money_moving+pin_value | total | 3-3 | 50.0 | 52.2 | -2.2 | -0.35 | -5.8 |  |  | keep collecting (6/30) |
| pin_move+pin_value | total | 6-2 | 75.0 | 50.5 | 24.5 | +3.26 | 40.7 |  |  | keep collecting (8/30) |
| pin_value+sharp_gap | total | 2-3 | 40.0 | 50.4 | -10.4 | -1.22 | -24.4 |  |  | keep collecting (5/30) |
| follow_move+money_moving | total | 5-0 | 100.0 | 49.6 | 50.4 | +4.55 | 91.0 |  |  | keep collecting (5/30) |
| money_delta+money_moving | total | 2-3 | 40.0 | 49.6 | -9.6 | -1.09 | -21.8 |  |  | keep collecting (5/30) |
| money_moving+rlm | total | 2-0 | 100.0 | 47.8 | 52.2 | +1.82 | 90.9 |  |  | keep collecting (2/30) |
| money_moving+rlm_quiet | total | 2-0 | 100.0 | 47.8 | 52.2 | +1.82 | 90.9 |  |  | keep collecting (2/30) |
| follow_move+pin_value | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.52 | 25.3 |  |  | keep collecting (6/30) |
| pin_value+rlm | total | 1-1 | 50.0 | 47.8 | 2.2 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | total | 1-1 | 50.0 | 47.8 | 2.2 | -0.12 | -6.2 |  |  | keep collecting (2/30) |
| money_delta+pin_value | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 45.7 | -45.7 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |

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
| rlm_quiet | both | 4-11 | 26.7 | 44.7 | -18.0 | -7.41 | -49.4 | 0.03 | 20.0 | keep collecting (15/30) |
| pin_move | both | 23-23 | 50.0 | 59.6 | -9.6 | -7.4 | -16.1 | 1.01 | 54.3 | no edge shown yet |
| pin_rlm | both | 2-7 | 22.2 | 25.4 | -3.2 | -4.97 | -55.2 | -0.86 | 55.6 | keep collecting (9/30) |
| pre_move | both | 15-32 | 31.9 | 32.1 | -0.1 | -14.41 | -30.7 | -0.54 | 42.6 | DROP: below break-even |
| follow_move | both | 20-25 | 44.4 | 52.4 | -7.9 | -7.02 | -15.6 | -0.19 | 20.0 | no edge shown yet |
| rlm | both | 3-11 | 21.4 | 43.4 | -22.0 | -8.24 | -58.9 | 0.04 | 21.4 | keep collecting (14/30) |
| rlm_ratio | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | both | 110-62 | 64.0 | 60.7 | 3.2 | +15.43 | 9.0 | -0.12 | 30.8 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 86-72 | 54.4 | 47.8 | 6.6 | +4.52 | 2.9 | 0.01 | 39.2 | no edge shown yet |
| money_moving | both | 15-9 | 62.5 | 52.1 | 10.4 | +3.38 | 14.1 | -0.03 | 33.3 | keep collecting (24/30) |
| pin_value | both | 50-46 | 52.1 | 48.4 | 3.7 | +0.32 | 0.3 | 0.29 | 34.4 | no edge shown yet |
| book_lag | both | 7-4 | 63.6 | 40.0 | 23.7 | +5.35 | 48.6 | -1.23 | 54.5 | keep collecting (11/30) |
| consensus_gap | both | 27-51 | 34.6 | 32.5 | 2.1 | -17.34 | -22.2 | 0.27 | 50.0 | DROP: below break-even |
| follow_move+rlm | both | 3-11 | 21.4 | 43.4 | -22.0 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 4-11 | 26.7 | 44.7 | -18.0 | -7.41 | -49.4 | 0.03 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 13-9 | 59.1 | 54.8 | 4.3 | +3.01 | 13.7 | 0.16 | 27.3 | keep collecting (22/30) |
| rlm+rlm_quiet | both | 3-11 | 21.4 | 43.4 | -22.0 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 16-8 | 66.7 | 57.0 | 9.6 | +6.17 | 25.7 | 0.1 | 25.0 | keep collecting (24/30) |
| money_level+sharp_gap | both | 60-31 | 65.9 | 57.3 | 8.6 | +17.29 | 19.0 | -0.02 | 34.1 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 19-13 | 59.4 | 47.5 | 11.9 | +3.78 | 11.8 | 0.59 | 43.8 | no edge shown yet |
| consensus_gap+pin_value | both | 7-13 | 35.0 | 39.0 | -4.0 | -4.36 | -21.8 | 1.12 | 50.0 | keep collecting (20/30) |
| money_level+pre_move | both | 2-4 | 33.3 | 40.6 | -7.3 | -2.22 | -37.0 | -1.6 | 16.7 | keep collecting (6/30) |
| pre_move+sharp_gap | both | 15-32 | 31.9 | 32.1 | -0.1 | -14.41 | -30.7 | -0.54 | 42.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 6-2 | 75.0 | 59.8 | 15.2 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| consensus_gap+follow_move | both | 2-2 | 50.0 | 53.0 | -3.0 | -0.35 | -8.7 | 0.38 | 50.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 11-4 | 73.3 | 58.8 | 14.5 | +4.7 | 31.3 | 0.53 | 53.3 | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 18-28 | 39.1 | 32.7 | 6.4 | -8.36 | -18.2 | 0.12 | 54.3 | DROP: below break-even |
| follow_move+money_level | both | 14-11 | 56.0 | 59.1 | -3.1 | +1.69 | 6.7 | -0.22 | 24.0 | keep collecting (25/30) |
| consensus_gap+pre_move | both | 6-22 | 21.4 | 22.7 | -1.3 | -12.9 | -46.1 | -0.47 | 46.4 | keep collecting (28/30) |
| follow_move+money_moving | both | 3-2 | 60.0 | 60.7 | -0.7 | +0.38 | 7.5 | -0.62 | 0.0 | keep collecting (5/30) |
| money_level+money_moving | both | 10-3 | 76.9 | 59.9 | 17.1 | +4.57 | 35.1 | -0.47 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 47.5 | 23.9 | +2.56 | 36.6 | 1.0 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | both | 7-3 | 70.0 | 49.6 | 20.4 | +3.15 | 31.5 | 0.03 | 30.0 | keep collecting (10/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 4-5 | 44.4 | 57.9 | -13.5 | -1.48 | -16.5 | 0.78 | 66.7 | keep collecting (9/30) |
| consensus_gap+pin_move | both | 1-5 | 16.7 | 45.3 | -28.6 | -4.13 | -68.8 | 2.23 | 66.7 | keep collecting (6/30) |
| pin_move+sharp_gap | both | 14-7 | 66.7 | 55.4 | 11.2 | +4.71 | 22.4 | 0.72 | 61.9 | keep collecting (21/30) |
| book_lag+consensus_gap | both | 4-3 | 57.1 | 30.5 | 26.6 | +3.89 | 55.6 | 0.53 | 71.4 | keep collecting (7/30) |
| money_level+pin_move | both | 21-9 | 70.0 | 65.0 | 5.0 | +4.78 | 15.9 | 1.28 | 56.7 | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 1-0 | 100.0 | 36.9 | 63.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | both | 1-7 | 12.5 | 22.7 | -10.2 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 2-7 | 22.2 | 25.4 | -3.2 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 2-7 | 22.2 | 25.4 | -3.2 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 3-1 | 75.0 | 66.6 | 8.4 | +1.12 | 28.1 | -0.88 | 50.0 | keep collecting (4/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 42.9 | 7.1 | +0.08 | 4.0 | -0.05 | 50.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 5-1 | 83.3 | 42.9 | 40.4 | +4.36 | 72.7 | -2.03 | 50.0 | keep collecting (6/30) |
| money_moving+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 63.1 | 36.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 2-7 | 22.2 | 30.8 | -8.6 | -5.26 | -58.4 | 1.49 | 66.7 | keep collecting (9/30) |
| consensus_gap+money_moving | both | 2-1 | 66.7 | 27.5 | 39.2 | +0.95 | 31.7 | 2.63 | 100.0 | keep collecting (3/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 30.8 | 35.9 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 22.7 | 77.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 3-0 | 100.0 | 22.7 | 77.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 22.7 | 77.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 3-6 | 33.3 | 60.2 | -26.8 | -3.19 | -35.4 | -0.22 | 22.2 | keep collecting (9/30) |
| money_moving+rlm | both | 0-1 | 0.0 | 36.9 | -36.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 63.1 | -63.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 63.1 | -63.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 30.8 | 2.5 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 30.8 | 2.5 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| book_lag+pin_move | both | 3-0 | 100.0 | 67.8 | 32.2 | +2.12 | 70.8 | -0.5 | 66.7 | keep collecting (3/30) |
| book_lag+pin_value | both | 3-0 | 100.0 | 49.6 | 50.4 | +5.34 | 178.0 | 0.7 | 66.7 | keep collecting (3/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 4-10 | 28.6 | 46.3 | -17.7 | -6.41 | -45.8 | 0.0 | 14.3 | keep collecting (14/30) |
| pin_move | moneyline | 10-9 | 52.6 | 68.7 | -16.0 | -5.22 | -27.5 | 1.84 | 63.2 | keep collecting (19/30) |
| pin_move | spread | 6-7 | 46.2 | 57.0 | -10.9 | -1.5 | -11.5 | -0.12 | 30.8 | keep collecting (13/30) |
| pin_move | total | 7-7 | 50.0 | 49.6 | 0.4 | -0.68 | -4.9 | 0.93 | 64.3 | keep collecting (14/30) |
| pin_rlm | moneyline | 1-7 | 12.5 | 22.7 | -10.2 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 7-22 | 24.1 | 22.7 | 1.4 | -11.7 | -40.3 | -0.9 | 44.8 | keep collecting (29/30) |
| pre_move | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.09 | -36.4 | -0.5 | 33.3 | keep collecting (3/30) |
| pre_move | total | 7-8 | 46.7 | 47.4 | -0.7 | -1.62 | -10.8 | 0.13 | 40.0 | keep collecting (15/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 19-23 | 45.2 | 52.5 | -7.3 | -5.58 | -13.3 | -0.07 | 19.0 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 3-10 | 23.1 | 45.0 | -21.9 | -7.24 | -55.7 | 0.0 | 15.4 | keep collecting (13/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | moneyline | 44-13 | 77.2 | 75.4 | 1.8 | +4.32 | 7.6 | -0.15 | 40.4 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 36-21 | 63.2 | 55.3 | 7.9 | +11.81 | 20.7 | -0.05 | 22.8 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 30-28 | 51.7 | 51.7 | 0.1 | -0.69 | -1.2 | -0.17 | 29.3 | no edge shown yet |
| sharp_gap | moneyline | 22-30 | 42.3 | 40.6 | 1.7 | -11.34 | -21.8 | -0.15 | 46.2 | no edge shown yet |
| sharp_gap | spread | 33-20 | 62.3 | 52.7 | 9.6 | +9.82 | 18.5 | 0.21 | 34.0 | no edge shown yet |
| sharp_gap | total | 31-22 | 58.5 | 50.1 | 8.4 | +6.05 | 11.4 | -0.02 | 37.7 | no edge shown yet |
| money_moving | moneyline | 5-2 | 71.4 | 53.9 | 17.5 | +1.1 | 15.6 | 0.33 | 57.1 | keep collecting (7/30) |
| money_moving | spread | 5-5 | 50.0 | 52.6 | -2.6 | -0.41 | -4.1 | 0.0 | 30.0 | keep collecting (10/30) |
| money_moving | total | 5-2 | 71.4 | 49.6 | 21.9 | +2.7 | 38.6 | -0.43 | 14.3 | keep collecting (7/30) |
| pin_value | moneyline | 1-10 | 9.1 | 22.7 | -13.6 | -6.4 | -58.2 | 1.85 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 18-6 | 75.0 | 56.5 | 18.5 | +9.77 | 40.7 | 0.19 | 29.2 | keep collecting (24/30) |
| pin_value | total | 9-12 | 42.9 | 49.6 | -6.7 | -3.96 | -18.8 | 0.14 | 33.3 | keep collecting (21/30) |
| pin_value | tt_away | 10-7 | 58.8 | 50.0 | 8.8 | +1.46 | 8.6 | 0.06 | 29.4 | keep collecting (17/30) |
| pin_value | tt_home | 12-11 | 52.2 | 50.0 | 2.2 | -0.56 | -2.4 | -0.04 | 30.4 | keep collecting (23/30) |
| book_lag | moneyline | 5-2 | 71.4 | 30.5 | 40.9 | +5.61 | 80.1 | -2.14 | 42.9 | keep collecting (7/30) |
| book_lag | spread | 2-2 | 50.0 | 56.5 | -6.5 | -0.26 | -6.5 | 0.38 | 75.0 | keep collecting (4/30) |
| consensus_gap | moneyline | 15-43 | 25.9 | 25.5 | 0.3 | -19.55 | -33.7 | 0.2 | 51.7 | DROP: below break-even |
| consensus_gap | spread | 12-8 | 60.0 | 52.6 | 7.4 | +2.21 | 11.1 | 0.47 | 45.0 | keep collecting (20/30) |
| money_level+sharp_gap | moneyline | 14-5 | 73.7 | 71.5 | 2.2 | +1.52 | 8.0 | -0.16 | 42.1 | keep collecting (19/30) |
| consensus_gap+pre_move | moneyline | 6-22 | 21.4 | 22.7 | -1.3 | -12.9 | -46.1 | -0.47 | 46.4 | keep collecting (28/30) |
| consensus_gap+sharp_gap | moneyline | 10-26 | 27.8 | 25.8 | 2.0 | -13.16 | -36.6 | -0.07 | 50.0 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 7-22 | 24.1 | 22.7 | 1.4 | -11.7 | -40.3 | -0.9 | 44.8 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 36.4 | -36.4 | -4.0 | -100.0 | 2.85 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 77.3 | 22.7 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 3-5 | 37.5 | 56.8 | -19.3 | -3.21 | -40.2 | 0.7 | 50.0 | keep collecting (8/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 77.3 | 22.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 77.3 | 22.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 3-2 | 60.0 | 55.5 | 4.5 | -0.1 | -2.1 | 0.48 | 60.0 | keep collecting (5/30) |
| consensus_gap+pin_value | moneyline | 1-9 | 10.0 | 22.7 | -12.7 | -5.4 | -54.0 | 1.84 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | moneyline | 1-7 | 12.5 | 22.7 | -10.2 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 1-7 | 12.5 | 22.7 | -10.2 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 1-7 | 12.5 | 22.7 | -10.2 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 40.9 | 25.8 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 0-6 | 0.0 | 22.7 | -22.7 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| pin_value+sharp_gap | moneyline | 0-6 | 0.0 | 22.7 | -22.7 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 1-1 | 50.0 | 22.7 | 27.3 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 22.7 | 27.3 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 10-4 | 71.4 | 77.3 | -5.8 | -0.22 | -1.6 | 2.43 | 71.4 | keep collecting (14/30) |
| book_lag+consensus_gap | moneyline | 3-2 | 60.0 | 22.7 | 37.3 | +4.02 | 80.4 | 0.44 | 60.0 | keep collecting (5/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 22.7 | 77.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 22.7 | 77.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 3-0 | 100.0 | 22.7 | 77.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | moneyline | 3-0 | 100.0 | 22.7 | 77.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 22.7 | 77.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 77.3 | 22.7 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 77.3 | 22.7 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 22.7 | 77.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 3-10 | 23.1 | 45.0 | -21.9 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-10 | 28.6 | 46.3 | -17.7 | -6.41 | -45.8 | 0.0 | 14.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-9 | 59.1 | 54.8 | 4.3 | +3.01 | 13.7 | 0.16 | 27.3 | keep collecting (22/30) |
| rlm+rlm_quiet | spread | 3-10 | 23.1 | 45.0 | -21.9 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 6-4 | 60.0 | 55.2 | 4.8 | +1.04 | 10.4 | 0.4 | 40.0 | keep collecting (10/30) |
| money_level+sharp_gap | spread | 26-12 | 68.4 | 55.5 | 12.9 | +11.66 | 30.7 | 0.11 | 31.6 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 6-2 | 75.0 | 59.8 | 15.2 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| pin_value+sharp_gap | spread | 12-1 | 92.3 | 57.0 | 35.3 | +9.55 | 73.5 | 0.35 | 38.5 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 63.1 | 3.6 | +0.65 | 21.8 | 0.33 | 33.3 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 8-2 | 80.0 | 60.5 | 19.5 | +4.8 | 48.0 | 0.55 | 50.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | spread | 8-2 | 80.0 | 57.8 | 22.2 | +4.8 | 48.0 | 0.8 | 70.0 | keep collecting (10/30) |
| follow_move+money_level | spread | 13-10 | 56.5 | 58.5 | -2.0 | +2.12 | 9.2 | 0.02 | 26.1 | keep collecting (23/30) |
| money_level+pin_value | spread | 13-3 | 81.2 | 59.8 | 21.4 | +8.46 | 52.9 | 0.28 | 31.2 | keep collecting (16/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 56.5 | -6.5 | -0.19 | -4.7 | 0.0 | 0.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-2 | 60.0 | 52.6 | 7.4 | +0.8 | 16.0 | -0.6 | 20.0 | keep collecting (5/30) |
| money_moving+pin_value | spread | 4-1 | 80.0 | 52.6 | 27.4 | +2.63 | 52.7 | 0.4 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 2-2 | 50.0 | 56.5 | -6.5 | -0.15 | -3.8 | -0.25 | 25.0 | keep collecting (4/30) |
| book_lag+consensus_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 36.9 | 13.1 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 45.6 | -12.3 | -1.09 | -36.4 | -0.5 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 6-5 | 54.5 | 55.9 | -1.4 | +0.5 | 4.6 | -0.05 | 36.4 | keep collecting (11/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 36.9 | 63.1 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+money_level | spread | 2-1 | 66.7 | 63.1 | 3.6 | +0.74 | 24.7 | 0.33 | 66.7 | keep collecting (3/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 63.1 | -63.1 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 2-1 | 66.7 | 63.1 | 3.6 | +0.74 | 24.7 | 0.33 | 66.7 | keep collecting (3/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 63.1 | 36.9 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 3-6 | 33.3 | 60.2 | -26.8 | -3.19 | -35.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 3-2 | 60.0 | 63.1 | -3.1 | +0.65 | 13.0 | 1.0 | 80.0 | keep collecting (5/30) |
| pin_move+sharp_gap | spread | 5-2 | 71.4 | 59.3 | 12.1 | +2.55 | 36.5 | 0.21 | 57.1 | keep collecting (7/30) |
| money_moving+rlm | spread | 0-1 | 0.0 | 36.9 | -36.9 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 63.1 | -63.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 63.1 | -63.1 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 63.1 | 36.9 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 63.1 | 36.9 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 63.1 | -13.1 | -0.13 | -6.5 | 1.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 36.9 | 63.1 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-5 | 37.5 | 51.5 | -14.0 | -2.29 | -28.7 | -0.25 | 12.5 | keep collecting (8/30) |
| money_level+sharp_gap | total | 20-14 | 58.8 | 51.4 | 7.4 | +4.11 | 12.1 | -0.09 | 32.4 | no edge shown yet |
| pin_value+sharp_gap | total | 7-6 | 53.8 | 49.3 | 4.5 | +0.23 | 1.7 | 0.23 | 38.5 | keep collecting (13/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.0 | -15.7 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 7-8 | 46.7 | 47.4 | -0.7 | -1.62 | -10.8 | 0.13 | 40.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 1-3 | 25.0 | 51.5 | -26.5 | -2.13 | -53.2 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 3-1 | 75.0 | 51.5 | 23.5 | +1.75 | 43.7 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+sharp_gap | total | 3-0 | 100.0 | 49.0 | 51.0 | +2.83 | 94.3 | -0.67 | 0.0 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.93 | 92.6 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 5-0 | 100.0 | 50.6 | 49.4 | +4.5 | 89.9 | 1.0 | 60.0 | keep collecting (5/30) |
| pin_move+sharp_gap | total | 6-0 | 100.0 | 49.0 | 51.0 | +5.37 | 89.4 | 1.33 | 83.3 | keep collecting (6/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 18-44-1 | 29.0 | 36.8 | -7.8 | -25.55 | -40.6 |  |  | DROP: below break-even |
| pin_move | both | 67-61 | 52.3 | 49.9 | 2.4 | -6.92 | -5.4 |  |  | no edge shown yet |
| money_delta | both | 18-36 | 33.3 | 38.2 | -4.9 | -16.03 | -29.7 |  |  | DROP: below break-even |
| pin_rlm | both | 5-18 | 21.7 | 31.2 | -9.4 | -13.07 | -56.8 |  |  | keep collecting (23/30) |
| pre_move | both | 4-11 | 26.7 | 35.9 | -9.3 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 107-104-1 | 50.7 | 50.3 | 0.4 | -13.79 | -6.5 |  |  | no edge shown yet |
| rlm | both | 21-48-1 | 30.4 | 36.5 | -6.1 | -25.74 | -36.8 |  |  | DROP: below break-even |
| rlm_ratio | both | 6-20 | 23.1 | 33.4 | -10.3 | -13.17 | -50.7 |  |  | keep collecting (26/30) |
| money_level | both | 119-74-1 | 61.7 | 60.9 | 0.8 | +9.51 | 4.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 83-102-1 | 44.9 | 47.6 | -2.8 | -27.14 | -14.6 |  |  | DROP: below break-even |
| money_moving | both | 70-91-1 | 43.5 | 47.6 | -4.1 | -28.91 | -17.8 |  |  | DROP: below break-even |
| pin_value | both | 82-81 | 50.3 | 48.3 | 2.0 | -5.64 | -3.5 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 63.4 | 19.9 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 25-52-1 | 32.5 | 30.0 | 2.5 | -16.85 | -21.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 21-48-1 | 30.4 | 36.5 | -6.1 | -25.74 | -36.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 18-44-1 | 29.0 | 36.8 | -7.8 | -25.55 | -40.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 6-20 | 23.1 | 33.4 | -10.3 | -13.17 | -50.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 35-44 | 44.3 | 48.2 | -3.9 | -13.13 | -16.6 |  |  | no edge shown yet |
| money_level+pin_value | both | 23-13 | 63.9 | 54.5 | 9.4 | +6.98 | 19.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 18-43-1 | 29.5 | 36.4 | -6.9 | -24.55 | -39.6 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 6-20 | 23.1 | 33.4 | -10.3 | -13.17 | -50.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 11-27 | 28.9 | 37.0 | -8.1 | -15.55 | -40.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 3-16 | 15.8 | 32.4 | -16.6 | -12.98 | -68.3 |  |  | keep collecting (19/30) |
| rlm_quiet+sharp_gap | both | 8-22 | 26.7 | 36.9 | -10.3 | -14.36 | -47.9 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 6-20 | 23.1 | 33.4 | -10.3 | -13.17 | -50.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 53-42-1 | 55.8 | 58.0 | -2.2 | -1.2 | -1.2 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 8-4-1 | 66.7 | 54.4 | 12.3 | +2.73 | 21.0 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 35.9 | -9.3 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 46-29 | 61.3 | 62.5 | -1.1 | +3.19 | 4.2 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-1 | 66.7 | 72.5 | -5.9 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 22.7 | -6.1 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 12-29-1 | 29.3 | 28.4 | 0.9 | -11.86 | -28.2 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 16-12 | 57.1 | 47.8 | 9.4 | +1.79 | 6.4 |  |  | keep collecting (28/30) |
| pin_value+rlm | both | 3-9 | 25.0 | 38.7 | -13.7 | -6.38 | -53.2 |  |  | keep collecting (12/30) |
| pin_value+rlm_quiet | both | 3-9 | 25.0 | 38.7 | -13.7 | -6.38 | -53.2 |  |  | keep collecting (12/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 30.8 | 2.5 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 21-22 | 48.8 | 45.6 | 3.3 | -4.04 | -9.4 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 7-23 | 23.3 | 27.7 | -4.4 | -13.94 | -46.5 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 5-22 | 18.5 | 24.2 | -5.7 | -14.48 | -53.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | both | 3-21 | 12.5 | 24.4 | -11.9 | -16.38 | -68.2 |  |  | keep collecting (24/30) |
| consensus_gap+pin_value | both | 6-14 | 30.0 | 28.2 | 1.8 | -4.3 | -21.5 |  |  | keep collecting (20/30) |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 54.4 | 45.6 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 36.9 | 63.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 9-23 | 28.1 | 27.4 | 0.7 | -8.48 | -26.5 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 16-19 | 45.7 | 44.4 | 1.3 | -2.43 | -6.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 33.9 | -17.2 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 41-60 | 40.6 | 45.8 | -5.2 | -22.16 | -21.9 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 28-42-1 | 40.0 | 48.0 | -8.0 | -17.86 | -25.2 |  |  | DROP: below break-even |
| money_moving+rlm | both | 9-27-1 | 25.0 | 35.1 | -10.1 | -17.4 | -47.0 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 6-22-1 | 21.4 | 34.5 | -13.1 | -16.21 | -55.9 |  |  | keep collecting (28/30) |
| money_level+money_moving | both | 45-33 | 57.7 | 59.3 | -1.7 | +0.45 | 0.6 |  |  | no edge shown yet |
| money_level+pin_move | both | 40-20 | 66.7 | 61.7 | 5.0 | +7.54 | 12.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 31-34 | 47.7 | 47.5 | 0.2 | -8.12 | -12.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 18-19 | 48.6 | 44.4 | 4.2 | -3.47 | -9.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 32-36 | 47.1 | 46.1 | 1.0 | -8.15 | -12.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 6-17 | 26.1 | 26.9 | -0.8 | -9.81 | -42.6 |  |  | keep collecting (23/30) |
| consensus_gap+money_delta | both | 5-7 | 41.7 | 22.7 | 18.9 | +1.05 | 8.7 |  |  | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 2-11 | 15.4 | 22.7 | -7.3 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | both | 3-9 | 25.0 | 22.7 | 2.3 | -4.86 | -40.5 |  |  | keep collecting (12/30) |
| follow_move+money_delta | both | 8-16 | 33.3 | 36.6 | -3.3 | -7.22 | -30.1 |  |  | keep collecting (24/30) |
| follow_move+pin_rlm | both | 5-15 | 25.0 | 32.4 | -7.4 | -10.07 | -50.4 |  |  | keep collecting (20/30) |
| money_delta+money_level | both | 3-5 | 37.5 | 38.7 | -1.2 | -1.76 | -22.0 |  |  | keep collecting (8/30) |
| money_delta+money_moving | both | 15-29 | 34.1 | 37.9 | -3.9 | -11.72 | -26.6 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 4-11 | 26.7 | 32.2 | -5.5 | -6.94 | -46.3 |  |  | keep collecting (15/30) |
| money_delta+rlm | both | 7-14 | 33.3 | 36.1 | -2.8 | -6.22 | -29.6 |  |  | keep collecting (21/30) |
| money_delta+rlm_ratio | both | 5-10 | 33.3 | 33.1 | 0.2 | -4.04 | -26.9 |  |  | keep collecting (15/30) |
| money_delta+sharp_gap | both | 14-28 | 33.3 | 37.0 | -3.7 | -11.67 | -27.8 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | both | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | both | 0-3 | 0.0 | 40.9 | -40.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | both | 5-15 | 25.0 | 32.4 | -7.4 | -10.07 | -50.4 |  |  | keep collecting (20/30) |
| money_moving+rlm_ratio | both | 6-16 | 27.3 | 32.8 | -5.6 | -9.17 | -41.7 |  |  | keep collecting (22/30) |
| pin_rlm+rlm | both | 5-15 | 25.0 | 32.4 | -7.4 | -10.07 | -50.4 |  |  | keep collecting (20/30) |
| pin_rlm+rlm_ratio | both | 5-15 | 25.0 | 32.4 | -7.4 | -10.07 | -50.4 |  |  | keep collecting (20/30) |
| pin_rlm+sharp_gap | both | 5-18 | 21.7 | 31.2 | -9.4 | -13.07 | -56.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 57-50 | 53.3 | 51.0 | 2.3 | -4.82 | -4.5 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 16-30 | 34.8 | 38.2 | -3.5 | -13.46 | -29.3 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 8-16 | 33.3 | 38.3 | -5.0 | -8.29 | -34.5 |  |  | keep collecting (24/30) |
| money_delta+pin_value | both | 1-8 | 11.1 | 39.1 | -28.0 | -7.17 | -79.6 |  |  | keep collecting (9/30) |
| money_delta+rlm_quiet | both | 4-9 | 30.8 | 35.3 | -4.6 | -5.03 | -38.7 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | both | 5-16 | 23.8 | 32.0 | -8.2 | -11.07 | -52.7 |  |  | keep collecting (21/30) |
| pin_move+rlm | both | 18-32 | 36.0 | 38.2 | -2.2 | -13.55 | -27.1 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 5-13 | 27.8 | 33.5 | -5.7 | -8.07 | -44.8 |  |  | keep collecting (18/30) |
| pin_rlm+pin_value | both | 1-6 | 14.3 | 29.7 | -15.4 | -5.13 | -73.3 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_quiet | both | 3-12 | 20.0 | 30.4 | -10.4 | -8.98 | -59.9 |  |  | keep collecting (15/30) |
| pin_value+rlm_ratio | both | 1-4 | 20.0 | 32.4 | -12.4 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 31.2 | -11.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 36.9 | 13.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 3-22 | 12.0 | 22.7 | -10.7 | -17.38 | -69.5 |  |  | keep collecting (25/30) |
| rlm_quiet | spread | 4-15-1 | 21.1 | 45.2 | -24.1 | -11.19 | -55.9 |  |  | keep collecting (19/30) |
| rlm_quiet | total | 11-7 | 61.1 | 47.6 | 13.5 | +3.02 | 16.8 |  |  | keep collecting (18/30) |
| pin_move | moneyline | 21-23 | 47.7 | 48.8 | -1.0 | -10.65 | -24.2 |  |  | no edge shown yet |
| pin_move | spread | 12-21 | 36.4 | 51.2 | -14.8 | -10.05 | -30.4 |  |  | DROP: below break-even |
| pin_move | total | 32-16 | 66.7 | 50.1 | 16.5 | +13.04 | 27.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 49.2 | 50.8 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 49.2 | 0.8 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 5-7 | 41.7 | 22.7 | 18.9 | +1.05 | 8.7 |  |  | keep collecting (12/30) |
| money_delta | spread | 6-17 | 26.1 | 38.1 | -12.0 | -11.58 | -50.3 |  |  | keep collecting (23/30) |
| money_delta | total | 7-12 | 36.8 | 48.2 | -11.4 | -5.5 | -29.0 |  |  | keep collecting (19/30) |
| pin_rlm | moneyline | 2-12 | 14.3 | 22.7 | -8.4 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| pin_rlm | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | keep collecting (4/30) |
| pre_move | moneyline | 1-6 | 14.3 | 30.5 | -16.2 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 36.9 | 3.1 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 47.0 | -13.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 24-31 | 43.6 | 48.5 | -4.9 | -16.02 | -29.1 |  |  | no edge shown yet |
| follow_move | spread | 23-34-1 | 40.4 | 53.0 | -12.6 | -12.74 | -22.0 |  |  | DROP: below break-even |
| follow_move | total | 25-13 | 65.8 | 49.5 | 16.3 | +9.85 | 25.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 18-10 | 64.3 | 49.8 | 14.5 | +6.13 | 21.9 |  |  | keep collecting (28/30) |
| follow_move | tt_home | 17-16 | 51.5 | 49.8 | 1.7 | -1.02 | -3.1 |  |  | no edge shown yet |
| rlm | moneyline | 5-23 | 17.9 | 22.7 | -4.9 | -15.48 | -55.3 |  |  | keep collecting (28/30) |
| rlm | spread | 4-17-1 | 19.0 | 44.4 | -25.3 | -13.19 | -59.9 |  |  | keep collecting (21/30) |
| rlm | total | 12-8 | 60.0 | 47.6 | 12.4 | +2.93 | 14.6 |  |  | keep collecting (20/30) |
| rlm_ratio | moneyline | 3-10 | 23.1 | 22.7 | 0.3 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| rlm_ratio | spread | 0-9 | 0.0 | 42.7 | -42.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | keep collecting (4/30) |
| money_level | moneyline | 51-14 | 78.5 | 73.9 | 4.5 | +7.75 | 11.9 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 33-30-1 | 52.4 | 56.4 | -4.1 | -0.33 | -0.5 |  |  | no edge shown yet |
| money_level | total | 35-30 | 53.8 | 52.2 | 1.7 | +2.09 | 3.2 |  |  | no edge shown yet |
| sharp_gap | moneyline | 26-34 | 43.3 | 44.5 | -1.2 | -10.86 | -18.1 |  |  | no edge shown yet |
| sharp_gap | spread | 26-36-1 | 41.9 | 47.9 | -6.0 | -12.59 | -20.0 |  |  | DROP: below break-even |
| sharp_gap | total | 31-32 | 49.2 | 50.3 | -1.1 | -3.69 | -5.9 |  |  | no edge shown yet |
| money_moving | moneyline | 25-29 | 46.3 | 46.0 | 0.3 | -7.73 | -14.3 |  |  | no edge shown yet |
| money_moving | spread | 18-34-1 | 34.6 | 46.0 | -11.4 | -17.77 | -33.5 |  |  | DROP: below break-even |
| money_moving | total | 27-28 | 49.1 | 50.6 | -1.5 | -3.4 | -6.2 |  |  | no edge shown yet |
| pin_value | moneyline | 4-13 | 23.5 | 25.9 | -2.4 | -5.34 | -31.4 |  |  | keep collecting (17/30) |
| pin_value | spread | 20-7 | 74.1 | 54.4 | 19.7 | +10.51 | 38.9 |  |  | keep collecting (27/30) |
| pin_value | total | 18-17 | 51.4 | 50.4 | 1.0 | -1.25 | -3.6 |  |  | no edge shown yet |
| pin_value | tt_away | 17-23 | 42.5 | 50.1 | -7.6 | -8.04 | -20.1 |  |  | no edge shown yet |
| pin_value | tt_home | 23-21 | 52.3 | 50.0 | 2.3 | -1.51 | -3.4 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 77.3 | -27.3 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 56.5 | 43.5 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 19-47 | 28.8 | 26.0 | 2.8 | -16.85 | -25.5 |  |  | DROP: below break-even |
| consensus_gap | spread | 6-5-1 | 54.5 | 53.6 | 1.0 | -0.0 | -0.0 |  |  | keep collecting (11/30) |
| consensus_gap+money_level | moneyline | 6-2 | 75.0 | 50.0 | 25.0 | +3.02 | 37.8 |  |  | keep collecting (8/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 30.5 | -16.2 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 77.3 | -27.3 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 22.7 | -6.1 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 11-27 | 28.9 | 27.0 | 1.9 | -10.7 | -28.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 19-7 | 73.1 | 71.0 | 2.1 | +3.12 | 12.0 |  |  | keep collecting (26/30) |
| consensus_gap+follow_move | moneyline | 7-22 | 24.1 | 26.5 | -2.4 | -12.94 | -44.6 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 5-21 | 19.2 | 22.7 | -3.5 | -13.48 | -51.8 |  |  | keep collecting (26/30) |
| consensus_gap+rlm_quiet | moneyline | 3-20 | 13.0 | 22.7 | -9.7 | -15.38 | -66.9 |  |  | keep collecting (23/30) |
| follow_move+rlm | moneyline | 5-23 | 17.9 | 22.7 | -4.9 | -15.48 | -55.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 3-22 | 12.0 | 22.7 | -10.7 | -17.38 | -69.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 3-22 | 12.0 | 22.7 | -10.7 | -17.38 | -69.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 3-13 | 18.8 | 22.7 | -4.0 | -5.79 | -36.2 |  |  | keep collecting (16/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-10 | 9.1 | 27.7 | -18.6 | -9.56 | -86.9 |  |  | keep collecting (11/30) |
| follow_move+money_level | moneyline | 19-8 | 70.4 | 73.2 | -2.9 | -0.54 | -2.0 |  |  | keep collecting (27/30) |
| follow_move+sharp_gap | moneyline | 9-13 | 40.9 | 42.6 | -1.7 | -5.89 | -26.8 |  |  | keep collecting (22/30) |
| follow_move+money_moving | moneyline | 11-17 | 39.3 | 46.1 | -6.8 | -8.56 | -30.6 |  |  | keep collecting (28/30) |
| money_moving+rlm | moneyline | 3-12 | 20.0 | 22.7 | -2.7 | -7.86 | -52.4 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | moneyline | 1-11 | 8.3 | 22.7 | -14.4 | -9.76 | -81.3 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 8-21 | 27.6 | 24.6 | 3.0 | -7.26 | -25.0 |  |  | keep collecting (29/30) |
| consensus_gap+pin_move | moneyline | 6-16 | 27.3 | 25.2 | 2.1 | -8.81 | -40.0 |  |  | keep collecting (22/30) |
| money_moving+pin_move | moneyline | 9-11 | 45.0 | 44.5 | 0.5 | -5.1 | -25.5 |  |  | keep collecting (20/30) |
| money_moving+pin_value | moneyline | 3-8 | 27.3 | 27.7 | -0.4 | -2.79 | -25.4 |  |  | keep collecting (11/30) |
| pin_move+pin_value | moneyline | 2-8 | 20.0 | 28.2 | -8.2 | -6.59 | -65.9 |  |  | keep collecting (10/30) |
| consensus_gap+money_delta | moneyline | 5-7 | 41.7 | 22.7 | 18.9 | +1.05 | 8.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| consensus_gap+pin_rlm | moneyline | 2-11 | 15.4 | 22.7 | -7.3 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| consensus_gap+rlm_ratio | moneyline | 3-9 | 25.0 | 22.7 | 2.3 | -4.86 | -40.5 |  |  | keep collecting (12/30) |
| follow_move+money_delta | moneyline | 3-5 | 37.5 | 22.7 | 14.8 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| follow_move+pin_rlm | moneyline | 2-9 | 18.2 | 22.7 | -4.5 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| follow_move+rlm_ratio | moneyline | 3-10 | 23.1 | 22.7 | 0.3 | -5.86 | -45.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 1-1 | 50.0 | 22.7 | 27.3 | +0.46 | 23.0 |  |  | keep collecting (2/30) |
| money_delta+money_moving | moneyline | 5-6 | 45.5 | 22.7 | 22.7 | +2.05 | 18.6 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | moneyline | 2-7 | 22.2 | 22.7 | -0.5 | -4.76 | -52.9 |  |  | keep collecting (9/30) |
| money_delta+rlm | moneyline | 3-5 | 37.5 | 22.7 | 14.8 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| money_delta+rlm_ratio | moneyline | 3-5 | 37.5 | 22.7 | 14.8 | -0.86 | -10.7 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | moneyline | 5-7 | 41.7 | 22.7 | 18.9 | +1.05 | 8.7 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 19-7 | 73.1 | 71.0 | 2.1 | +2.91 | 11.2 |  |  | keep collecting (26/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 22.7 | -22.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 2-9 | 18.2 | 22.7 | -4.5 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| money_moving+rlm_ratio | moneyline | 3-8 | 27.3 | 22.7 | 4.5 | -3.86 | -35.1 |  |  | keep collecting (11/30) |
| money_moving+sharp_gap | moneyline | 13-20 | 39.4 | 40.9 | -1.5 | -7.56 | -22.9 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 2-9 | 18.2 | 22.7 | -4.5 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | moneyline | 2-9 | 18.2 | 22.7 | -4.5 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | moneyline | 2-12 | 14.3 | 22.7 | -8.4 | -9.76 | -69.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-10 | 23.1 | 22.7 | 0.3 | -5.86 | -45.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-10 | 23.1 | 22.7 | 0.3 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| rlm_ratio+sharp_gap | moneyline | 3-10 | 23.1 | 22.7 | 0.3 | -5.86 | -45.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 20-18 | 52.6 | 51.4 | 1.2 | -6.61 | -17.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 1-6 | 14.3 | 30.5 | -16.2 | -5.56 | -79.4 |  |  | keep collecting (7/30) |
| money_delta+pin_move | moneyline | 2-5 | 28.6 | 22.7 | 5.8 | -2.76 | -39.4 |  |  | keep collecting (7/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 22.7 | -22.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-4 | 20.0 | 22.7 | -2.7 | -2.76 | -55.2 |  |  | keep collecting (5/30) |
| pin_move+pin_rlm | moneyline | 2-10 | 16.7 | 22.7 | -6.1 | -7.76 | -64.7 |  |  | keep collecting (12/30) |
| pin_move+rlm | moneyline | 4-13 | 23.5 | 22.7 | 0.8 | -7.38 | -43.4 |  |  | keep collecting (17/30) |
| pin_move+rlm_quiet | moneyline | 3-13 | 18.8 | 22.7 | -4.0 | -8.38 | -52.4 |  |  | keep collecting (16/30) |
| pin_move+rlm_ratio | moneyline | 2-7 | 22.2 | 22.7 | -0.5 | -4.76 | -52.9 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | moneyline | 6-11 | 35.3 | 35.6 | -0.3 | -6.81 | -40.1 |  |  | keep collecting (17/30) |
| pin_rlm+pin_value | moneyline | 0-5 | 0.0 | 22.7 | -22.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | moneyline | 1-8 | 11.1 | 22.7 | -11.6 | -6.76 | -75.1 |  |  | keep collecting (9/30) |
| pin_value+rlm | moneyline | 0-5 | 0.0 | 22.7 | -22.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | moneyline | 0-5 | 0.0 | 22.7 | -22.7 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_value+rlm_ratio | moneyline | 0-3 | 0.0 | 22.7 | -22.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-9 | 10.0 | 22.7 | -12.7 | -7.76 | -77.6 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | moneyline | 1-9 | 10.0 | 22.7 | -12.7 | -7.76 | -77.6 |  |  | keep collecting (10/30) |
| money_level+pin_move | moneyline | 16-5 | 76.2 | 74.7 | 1.5 | +0.77 | 3.7 |  |  | keep collecting (21/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.56 | -27.8 |  |  | keep collecting (2/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 22.7 | -22.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 4-17-1 | 19.0 | 44.4 | -25.3 | -13.19 | -59.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-15-1 | 21.1 | 45.2 | -24.1 | -11.19 | -55.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-9 | 0.0 | 42.7 | -42.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-22 | 37.1 | 51.1 | -14.0 | -10.11 | -28.9 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 12-5 | 70.6 | 56.9 | 13.7 | +5.7 | 33.5 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | spread | 4-14-1 | 22.2 | 44.2 | -22.0 | -10.19 | -53.6 |  |  | keep collecting (18/30) |
| rlm+rlm_ratio | spread | 0-9 | 0.0 | 42.7 | -42.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-12 | 14.3 | 42.5 | -28.2 | -10.1 | -72.1 |  |  | keep collecting (14/30) |
| rlm_quiet+rlm_ratio | spread | 0-6 | 0.0 | 41.3 | -41.3 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | spread | 2-9 | 18.2 | 41.7 | -23.5 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | spread | 0-9 | 0.0 | 42.7 | -42.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 14-17 | 45.2 | 58.9 | -13.7 | -4.2 | -13.6 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 7-1 | 87.5 | 59.8 | 27.7 | +5.19 | 64.9 |  |  | keep collecting (8/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 63.1 | 36.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 63.1 | 36.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 14-18-1 | 43.8 | 54.1 | -10.3 | -5.58 | -16.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 1-2-1 | 33.3 | 45.6 | -12.3 | -1.17 | -29.2 |  |  | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 54.4 | 45.6 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 10-3 | 76.9 | 53.0 | 23.9 | +5.74 | 44.1 |  |  | keep collecting (13/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 36.9 | 63.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-2 | 33.3 | 54.4 | -21.0 | -1.22 | -40.6 |  |  | keep collecting (3/30) |
| consensus_gap+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.48 | 37.1 |  |  | keep collecting (4/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 53.3 | 21.7 | +3.21 | 40.1 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 10-19 | 34.5 | 52.3 | -17.8 | -9.79 | -33.8 |  |  | keep collecting (29/30) |
| money_level+money_moving | spread | 10-14 | 41.7 | 54.4 | -12.7 | -5.05 | -21.0 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | spread | 12-23 | 34.3 | 45.9 | -11.6 | -12.1 | -34.6 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 2-11 | 15.4 | 45.0 | -29.6 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+money_moving | spread | 4-14 | 22.2 | 38.4 | -16.2 | -10.35 | -57.5 |  |  | keep collecting (18/30) |
| money_delta+sharp_gap | spread | 4-13 | 23.5 | 38.5 | -14.9 | -9.35 | -55.0 |  |  | keep collecting (17/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 42.2 | -22.2 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 36.9 | -3.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 36.9 | 13.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 36.9 | -3.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 36.9 | 3.1 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 6-18-1 | 25.0 | 48.9 | -23.9 | -12.4 | -49.6 |  |  | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-13 | 23.5 | 46.2 | -22.6 | -9.31 | -54.7 |  |  | keep collecting (17/30) |
| money_moving+rlm | spread | 1-11-1 | 8.3 | 41.3 | -32.9 | -10.05 | -77.3 |  |  | keep collecting (12/30) |
| money_moving+rlm_quiet | spread | 1-8-1 | 11.1 | 39.8 | -28.7 | -7.05 | -70.5 |  |  | keep collecting (9/30) |
| pin_move+rlm | spread | 2-12 | 14.3 | 44.4 | -30.1 | -10.1 | -72.1 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | spread | 8-14 | 36.4 | 48.8 | -12.4 | -6.67 | -30.3 |  |  | keep collecting (22/30) |
| follow_move+money_delta | spread | 1-7 | 12.5 | 40.2 | -27.7 | -6.0 | -75.0 |  |  | keep collecting (8/30) |
| follow_move+pin_rlm | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-5 | 28.6 | 40.7 | -12.1 | -3.17 | -45.2 |  |  | keep collecting (7/30) |
| money_delta+pin_rlm | spread | 0-3 | 0.0 | 45.6 | -45.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm | spread | 0-6 | 0.0 | 41.3 | -41.3 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | spread | 0-4 | 0.0 | 43.5 | -43.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+pin_move | spread | 7-9 | 43.8 | 58.2 | -14.4 | -2.69 | -16.8 |  |  | keep collecting (16/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 0-7 | 0.0 | 40.7 | -40.7 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-5 | 0.0 | 42.2 | -42.2 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 0-3 | 0.0 | 36.9 | -36.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 0-1 | 0.0 | 63.1 | -63.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 63.1 | -63.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 63.1 | -63.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 63.1 | -63.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 36.9 | 63.1 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.52 | 25.3 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 63.1 | 36.9 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 2-2-1 | 50.0 | 63.1 | -13.1 | -0.3 | -5.9 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_quiet | spread | 0-3 | 0.0 | 36.9 | -36.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+sharp_gap | total | 20-17 | 54.1 | 52.2 | 1.8 | +1.27 | 3.4 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 10-9 | 52.6 | 50.8 | 1.8 | -0.22 | -1.1 |  |  | keep collecting (19/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 47.0 | -13.6 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 10-7 | 58.8 | 52.7 | 6.1 | +1.84 | 10.8 |  |  | keep collecting (17/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 47.0 | -47.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 16-17 | 48.5 | 50.5 | -2.0 | -2.49 | -7.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 16-12 | 57.1 | 52.8 | 4.3 | +2.58 | 9.2 |  |  | keep collecting (28/30) |
| money_level+pin_move | total | 17-6 | 73.9 | 52.2 | 21.7 | +9.47 | 41.2 |  |  | keep collecting (23/30) |
| money_moving+pin_move | total | 18-10 | 64.3 | 50.4 | 13.9 | +6.29 | 22.5 |  |  | keep collecting (28/30) |
| money_moving+pin_value | total | 7-9 | 43.8 | 51.5 | -7.8 | -2.85 | -17.8 |  |  | keep collecting (16/30) |
| pin_move+pin_value | total | 11-9 | 55.0 | 50.6 | 4.4 | +0.71 | 3.6 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | total | 18-11 | 62.1 | 50.1 | 12.0 | +5.32 | 18.4 |  |  | keep collecting (29/30) |
| money_delta+money_level | total | 1-0 | 100.0 | 53.0 | 47.0 | +0.91 | 90.9 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 6-9 | 40.0 | 48.6 | -8.6 | -3.41 | -22.7 |  |  | keep collecting (15/30) |
| money_delta+sharp_gap | total | 5-8 | 38.5 | 48.4 | -9.9 | -3.36 | -25.9 |  |  | keep collecting (13/30) |
| follow_move+money_delta | total | 4-4 | 50.0 | 47.0 | 3.0 | -0.36 | -4.5 |  |  | keep collecting (8/30) |
| follow_move+money_moving | total | 11-7 | 61.1 | 49.7 | 11.4 | +3.1 | 17.2 |  |  | keep collecting (18/30) |
| follow_move+pin_move | total | 25-12 | 67.6 | 49.6 | 18.0 | +10.85 | 29.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 6-5 | 54.5 | 49.7 | 4.8 | +0.34 | 3.1 |  |  | keep collecting (11/30) |
| follow_move+rlm | total | 12-8 | 60.0 | 47.6 | 12.4 | +2.93 | 14.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 11-7 | 61.1 | 47.6 | 13.5 | +3.02 | 16.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 13-9 | 59.1 | 49.2 | 9.9 | +2.87 | 13.1 |  |  | keep collecting (22/30) |
| money_delta+pin_move | total | 4-6 | 40.0 | 47.6 | -7.6 | -2.36 | -23.6 |  |  | keep collecting (10/30) |
| money_delta+pin_rlm | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+pin_value | total | 0-5 | 0.0 | 49.4 | -49.4 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| money_delta+rlm | total | 4-3 | 57.1 | 47.0 | 10.2 | +0.64 | 9.1 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | total | 3-2 | 60.0 | 47.0 | 13.0 | +0.73 | 14.5 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 5-4 | 55.6 | 47.6 | 7.9 | +0.51 | 5.6 |  |  | keep collecting (9/30) |
| money_moving+rlm_quiet | total | 4-3 | 57.1 | 47.8 | 9.3 | +0.6 | 8.5 |  |  | keep collecting (7/30) |
| money_moving+rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 12-7 | 63.2 | 47.6 | 15.6 | +3.93 | 20.7 |  |  | keep collecting (19/30) |
| pin_move+rlm_quiet | total | 11-6 | 64.7 | 47.7 | 17.0 | +4.02 | 23.6 |  |  | keep collecting (17/30) |
| pin_move+rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-1 | 50.0 | 47.0 | 3.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.78 | 26.0 |  |  | keep collecting (3/30) |
| pin_rlm+rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 2-4 | 33.3 | 48.0 | -14.6 | -2.25 | -37.6 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | total | 2-4 | 33.3 | 48.0 | -14.6 | -2.25 | -37.6 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | total | 1-1 | 50.0 | 47.0 | 3.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| rlm+rlm_quiet | total | 11-7 | 61.1 | 47.6 | 13.5 | +3.02 | 16.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 6-5 | 54.5 | 47.0 | 7.6 | +0.41 | 3.7 |  |  | keep collecting (11/30) |
| rlm_quiet+rlm_ratio | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.78 | 26.0 |  |  | keep collecting (3/30) |
| rlm_quiet+sharp_gap | total | 5-4 | 55.6 | 47.0 | 8.6 | +0.5 | 5.6 |  |  | keep collecting (9/30) |
| rlm_ratio+sharp_gap | total | 3-1 | 75.0 | 47.0 | 28.0 | +1.69 | 42.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 13-4 | 76.5 | 52.0 | 24.5 | +7.93 | 46.6 |  |  | keep collecting (17/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 49.2 | 50.8 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 49.2 | 0.8 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 2-0 | 100.0 | 49.2 | 50.8 | +1.81 | 90.5 |  |  | keep collecting (2/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 49.2 | 50.8 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 18-44-1 | 29.0 | -7.8 | -40.6 |  |
| rlm_quiet | close | pin $10-50k | 9-10 | 47.4 | 3.9 | -9.7 |  |
| rlm_quiet | close | pin $50k+ | 9-34-1 | 20.9 | -13.0 | -53.9 |  |
| pin_move | close | 40k+ bets | 67-61 | 52.3 | 2.4 | -5.4 |  |
| pin_move | close | pin $10-50k | 30-16 | 65.2 | 14.0 | 20.4 |  |
| pin_move | close | pin $50k+ | 35-44 | 44.3 | -4.9 | -21.6 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.4 | 24.4 |  |
| money_delta | close | 40k+ bets | 18-36 | 33.3 | -4.9 | -29.7 |  |
| money_delta | close | pin $10-50k | 6-12 | 33.3 | -13.6 | -36.1 |  |
| money_delta | close | pin $50k+ | 12-24 | 33.3 | -0.5 | -26.5 |  |
| pin_rlm | close | 40k+ bets | 5-18 | 21.7 | -9.4 | -56.8 |  |
| pin_rlm | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_rlm | close | pin $50k+ | 2-16 | 11.1 | -17.0 | -76.4 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -9.3 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -15.9 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -6.9 | -29.7 |  |
| follow_move | close | 40k+ bets | 107-104-1 | 50.7 | 0.4 | -6.5 |  |
| follow_move | close | pin $10-50k | 25-15 | 62.5 | 12.3 | 13.0 |  |
| follow_move | close | pin $50k+ | 47-63-1 | 42.7 | -7.9 | -21.7 |  |
| follow_move | close | pin limit <$10k | 35-26 | 57.4 | 7.6 | 8.4 |  |
| rlm | close | 40k+ bets | 21-48-1 | 30.4 | -6.1 | -36.8 |  |
| rlm | close | pin $10-50k | 10-11 | 47.6 | 3.8 | -9.3 |  |
| rlm | close | pin $50k+ | 11-37-1 | 22.9 | -10.4 | -48.6 |  |
| rlm_ratio | close | 40k+ bets | 6-20 | 23.1 | -10.3 | -50.7 |  |
| rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| rlm_ratio | close | pin $50k+ | 3-18 | 14.3 | -17.0 | -66.0 |  |
| money_level | close | 40k+ bets | 119-74-1 | 61.7 | 0.8 | 4.9 |  |
| money_level | close | pin $10-50k | 40-27 | 59.7 | 4.4 | 6.2 |  |
| money_level | close | pin $50k+ | 79-47-1 | 62.7 | -1.2 | 4.2 |  |
| sharp_gap | close | 40k+ bets | 83-102-1 | 44.9 | -2.8 | -14.6 |  |
| sharp_gap | close | pin $10-50k | 29-34 | 46.0 | -4.4 | -14.9 |  |
| sharp_gap | close | pin $50k+ | 54-68-1 | 44.3 | -1.9 | -14.4 |  |
| money_moving | close | 40k+ bets | 70-91-1 | 43.5 | -4.1 | -17.8 |  |
| money_moving | close | pin $10-50k | 26-31 | 45.6 | -4.4 | -16.1 |  |
| money_moving | close | pin $50k+ | 44-60-1 | 42.3 | -3.9 | -18.8 |  |
| pin_value | close | 40k+ bets | 82-81 | 50.3 | 2.0 | -3.5 |  |
| pin_value | close | pin $10-50k | 18-18 | 50.0 | 2.0 | -6.3 |  |
| pin_value | close | pin $50k+ | 24-19 | 55.8 | 10.5 | 14.3 |  |
| pin_value | close | pin limit <$10k | 40-44 | 47.6 | -2.4 | -11.4 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 19.9 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 19.9 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 25-52-1 | 32.5 | 2.5 | -21.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -17.0 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 24-45-1 | 34.8 | 4.8 | -14.5 |  |
| follow_move+rlm | close | 40k+ bets | 21-48-1 | 30.4 | -6.1 | -36.8 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 18-44-1 | 29.0 | -7.8 | -40.6 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 6-20 | 23.1 | -10.3 | -50.7 |  |
| follow_move+sharp_gap | close | 40k+ bets | 35-44 | 44.3 | -3.9 | -16.6 |  |
| money_level+pin_value | close | 40k+ bets | 23-13 | 63.9 | 9.4 | 19.4 |  |
| rlm+rlm_quiet | close | 40k+ bets | 18-43-1 | 29.5 | -6.9 | -39.6 |  |
| rlm+rlm_ratio | close | 40k+ bets | 6-20 | 23.1 | -10.3 | -50.7 |  |
| rlm+sharp_gap | close | 40k+ bets | 11-27 | 28.9 | -8.1 | -40.9 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 3-16 | 15.8 | -16.6 | -68.3 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 8-22 | 26.7 | -10.3 | -47.9 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 6-20 | 23.1 | -10.3 | -50.7 |  |
| money_level+sharp_gap | close | 40k+ bets | 53-42-1 | 55.8 | -2.2 | -1.2 |  |
| consensus_gap+money_level | close | 40k+ bets | 8-4-1 | 66.7 | 12.3 | 21.0 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -9.3 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 46-29 | 61.3 | -1.1 | 4.2 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -5.9 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -6.1 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 12-29-1 | 29.3 | 0.9 | -28.2 |  |
| follow_move+pin_value | close | 40k+ bets | 16-12 | 57.1 | 9.4 | 6.4 |  |
| pin_value+rlm | close | 40k+ bets | 3-9 | 25.0 | -13.7 | -53.2 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 3-9 | 25.0 | -13.7 | -53.2 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | 2.5 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 21-22 | 48.8 | 3.3 | -9.4 |  |
| consensus_gap+follow_move | close | 40k+ bets | 7-23 | 23.3 | -4.4 | -46.5 |  |
| consensus_gap+rlm | close | 40k+ bets | 5-22 | 18.5 | -5.7 | -53.6 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 3-21 | 12.5 | -11.9 | -68.2 |  |
| consensus_gap+pin_value | close | 40k+ bets | 6-14 | 30.0 | 1.8 | -21.5 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 45.6 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 63.1 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 9-23 | 28.1 | 0.7 | -26.5 |  |
| money_moving+pin_value | close | 40k+ bets | 16-19 | 45.7 | 1.3 | -6.9 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -17.2 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 41-60 | 40.6 | -5.2 | -21.9 |  |
| follow_move+money_moving | close | 40k+ bets | 28-42-1 | 40.0 | -8.0 | -25.2 |  |
| money_moving+rlm | close | 40k+ bets | 9-27-1 | 25.0 | -10.1 | -47.0 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 6-22-1 | 21.4 | -13.1 | -55.9 |  |
| money_level+money_moving | close | 40k+ bets | 45-33 | 57.7 | -1.7 | 0.6 |  |
| money_level+pin_move | close | 40k+ bets | 40-20 | 66.7 | 5.0 | 12.6 |  |
| money_moving+pin_move | close | 40k+ bets | 31-34 | 47.7 | 0.2 | -12.5 |  |
| pin_move+pin_value | close | 40k+ bets | 18-19 | 48.6 | 4.2 | -9.4 |  |
| pin_move+sharp_gap | close | 40k+ bets | 32-36 | 47.1 | 1.0 | -12.0 |  |
| consensus_gap+pin_move | close | 40k+ bets | 6-17 | 26.1 | -0.8 | -42.6 |  |
| consensus_gap+money_delta | close | 40k+ bets | 5-7 | 41.7 | 18.9 | 8.7 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 2-11 | 15.4 | -7.3 | -67.4 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 3-9 | 25.0 | 2.3 | -40.5 |  |
| follow_move+money_delta | close | 40k+ bets | 8-16 | 33.3 | -3.3 | -30.1 |  |
| follow_move+pin_rlm | close | 40k+ bets | 5-15 | 25.0 | -7.4 | -50.4 |  |
| money_delta+money_level | close | 40k+ bets | 3-5 | 37.5 | -1.2 | -22.0 |  |
| money_delta+money_moving | close | 40k+ bets | 15-29 | 34.1 | -3.9 | -26.6 |  |
| money_delta+pin_rlm | close | 40k+ bets | 4-11 | 26.7 | -5.5 | -46.3 |  |
| money_delta+rlm | close | 40k+ bets | 7-14 | 33.3 | -2.8 | -29.6 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 5-10 | 33.3 | 0.2 | -26.9 |  |
| money_delta+sharp_gap | close | 40k+ bets | 14-28 | 33.3 | -3.7 | -27.8 |  |
| money_level+pin_rlm | close | 40k+ bets | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_level+rlm | close | 40k+ bets | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_level+rlm_ratio | close | 40k+ bets | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_moving+pin_rlm | close | 40k+ bets | 5-15 | 25.0 | -7.4 | -50.4 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 6-16 | 27.3 | -5.6 | -41.7 |  |
| pin_rlm+rlm | close | 40k+ bets | 5-15 | 25.0 | -7.4 | -50.4 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 5-15 | 25.0 | -7.4 | -50.4 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 5-18 | 21.7 | -9.4 | -56.8 |  |
| follow_move+pin_move | close | 40k+ bets | 57-50 | 53.3 | 2.3 | -4.5 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 16-30 | 34.8 | -3.5 | -29.3 |  |
| money_delta+pin_move | close | 40k+ bets | 8-16 | 33.3 | -5.0 | -34.5 |  |
| money_delta+pin_value | close | 40k+ bets | 1-8 | 11.1 | -28.0 | -79.6 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 4-9 | 30.8 | -4.6 | -38.7 |  |
| pin_move+pin_rlm | close | 40k+ bets | 5-16 | 23.8 | -8.2 | -52.7 |  |
| pin_move+rlm | close | 40k+ bets | 18-32 | 36.0 | -2.2 | -27.1 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 5-13 | 27.8 | -5.7 | -44.8 |  |
| pin_rlm+pin_value | close | 40k+ bets | 1-6 | 14.3 | -15.4 | -73.3 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 3-12 | 20.0 | -10.4 | -59.9 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -12.4 | -62.6 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -11.2 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 13.1 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -22.7 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -22.7 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 20-16 | 55.6 | 1.0 | 1.4 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 53.0 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 10-11 | 47.6 | -0.5 | -10.6 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -15.9 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 10-5 | 66.7 | 14.0 | 25.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -22.7 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 15-3 | 83.3 | 25.6 | 45.2 |  |
| follow_move+sharp_gap | close | pin $10-50k | 12-10 | 54.5 | 4.0 | -0.9 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -34.8 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 13-19 | 40.6 | -9.0 | -23.8 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 22.7 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -11.4 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 11-9 | 55.0 | 5.3 | -0.0 |  |
| follow_move+rlm | close | pin $10-50k | 10-11 | 47.6 | 3.8 | -9.3 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 9-10 | 47.4 | 3.9 | -9.7 |  |
| money_moving+rlm | close | pin $10-50k | 5-6 | 45.5 | 2.3 | -13.6 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | 2.2 | -15.6 |  |
| rlm+rlm_quiet | close | pin $10-50k | 9-10 | 47.4 | 3.9 | -9.7 |  |
| money_level+money_moving | close | pin $10-50k | 16-11 | 59.3 | 3.5 | 6.6 |  |
| money_level+pin_move | close | pin $10-50k | 17-5 | 77.3 | 21.5 | 39.4 |  |
| money_moving+pin_move | close | pin $10-50k | 17-11 | 60.7 | 9.4 | 11.7 |  |
| money_moving+pin_value | close | pin $10-50k | 7-9 | 43.8 | -5.9 | -17.8 |  |
| pin_move+pin_value | close | pin $10-50k | 11-9 | 55.0 | 5.9 | 3.6 |  |
| pin_move+sharp_gap | close | pin $10-50k | 15-12 | 55.6 | 5.4 | 4.6 |  |
| money_delta+money_level | close | pin $10-50k | 1-0 | 100.0 | 47.0 | 90.9 |  |
| money_delta+money_moving | close | pin $10-50k | 5-10 | 33.3 | -13.6 | -36.1 |  |
| money_delta+sharp_gap | close | pin $10-50k | 4-9 | 30.8 | -15.7 | -41.3 |  |
| follow_move+money_delta | close | pin $10-50k | 4-5 | 44.4 | 0.2 | -15.2 |  |
| follow_move+pin_move | close | pin $10-50k | 24-12 | 66.7 | 15.7 | 22.5 |  |
| follow_move+pin_rlm | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| follow_move+pin_value | close | pin $10-50k | 6-5 | 54.5 | 7.6 | 3.1 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| money_delta+pin_move | close | pin $10-50k | 4-7 | 36.4 | -9.0 | -30.6 |  |
| money_delta+pin_rlm | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -4.5 |  |
| money_delta+pin_value | close | pin $10-50k | 0-6 | 0.0 | -44.9 | -100.0 |  |
| money_delta+rlm | close | pin $10-50k | 4-4 | 50.0 | 6.1 | -4.5 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 3-3 | 50.0 | 7.1 | -4.6 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -4.5 |  |
| money_moving+pin_rlm | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_move+pin_rlm | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_move+rlm | close | pin $10-50k | 10-8 | 55.6 | 9.6 | 5.9 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 9-7 | 56.2 | 10.4 | 7.2 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_rlm+pin_value | close | pin $10-50k | 1-2 | 33.3 | -5.6 | -37.7 |  |
| pin_rlm+rlm | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -5.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| pin_value+rlm | close | pin $10-50k | 2-5 | 28.6 | -15.8 | -46.5 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 2-5 | 28.6 | -15.8 | -46.5 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 1-2 | 33.3 | -5.6 | -37.7 |  |
| rlm+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| rlm+sharp_gap | close | pin $10-50k | 5-6 | 45.5 | 0.7 | -13.9 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 9.1 | -5.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 4-5 | 44.4 | 0.2 | -16.0 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 3-2 | 60.0 | 17.9 | 13.8 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 |  |
| follow_move+rlm | close | pin $50k+ | 11-37-1 | 22.9 | -10.4 | -48.6 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 9-34-1 | 20.9 | -13.0 | -53.9 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 3-18 | 14.3 | -17.0 | -66.0 |  |
| follow_move+sharp_gap | close | pin $50k+ | 23-34 | 40.4 | -6.9 | -22.7 |  |
| money_level+pin_value | close | pin $50k+ | 13-8 | 61.9 | 6.0 | 15.0 |  |
| rlm+rlm_quiet | close | pin $50k+ | 9-33-1 | 21.4 | -11.8 | -52.8 |  |
| rlm+rlm_ratio | close | pin $50k+ | 3-18 | 14.3 | -17.0 | -66.0 |  |
| rlm+sharp_gap | close | pin $50k+ | 6-21 | 22.2 | -11.7 | -51.9 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 1-14 | 6.7 | -23.5 | -85.1 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 4-17 | 19.0 | -14.8 | -61.5 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 3-18 | 14.3 | -17.0 | -66.0 |  |
| consensus_gap+money_level | close | pin $50k+ | 7-4-1 | 63.6 | 11.4 | 20.3 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -6.9 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 31-26 | 54.4 | -9.6 | -8.7 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -5.9 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -2.7 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 11-26-1 | 29.7 | 2.2 | -24.1 |  |
| follow_move+pin_value | close | pin $50k+ | 8-7 | 53.3 | 5.2 | -2.4 |  |
| pin_value+rlm | close | pin $50k+ | 1-4 | 20.0 | -10.8 | -62.6 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 1-4 | 20.0 | -10.8 | -62.6 |  |
| money_level+sharp_gap | close | pin $50k+ | 33-26-1 | 55.9 | -4.1 | -2.9 |  |
| consensus_gap+follow_move | close | pin $50k+ | 7-21 | 25.0 | -3.1 | -42.7 |  |
| consensus_gap+rlm | close | pin $50k+ | 5-20 | 20.0 | -4.3 | -49.9 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 3-19 | 13.6 | -10.9 | -65.4 |  |
| consensus_gap+pin_value | close | pin $50k+ | 6-11 | 35.3 | 6.1 | -7.7 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -22.7 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 11-11 | 50.0 | 6.9 | -8.3 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 45.6 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 63.1 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 9-20 | 31.0 | 3.2 | -18.9 |  |
| money_moving+pin_value | close | pin $50k+ | 9-10 | 47.4 | 7.3 | 2.2 |  |
| consensus_gap+pin_move | close | pin $50k+ | 6-16 | 27.3 | 0.2 | -40.0 |  |
| money_moving+pin_move | close | pin $50k+ | 14-23 | 37.8 | -6.8 | -30.8 |  |
| pin_move+pin_value | close | pin $50k+ | 6-10 | 37.5 | -0.8 | -31.7 |  |
| consensus_gap+money_delta | close | pin $50k+ | 5-6 | 45.5 | 22.7 | 18.6 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 2-10 | 16.7 | -6.1 | -64.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 3-8 | 27.3 | 4.5 | -35.1 |  |
| follow_move+money_delta | close | pin $50k+ | 4-11 | 26.7 | -5.4 | -39.1 |  |
| follow_move+money_moving | close | pin $50k+ | 17-33-1 | 34.0 | -13.3 | -35.0 |  |
| follow_move+pin_rlm | close | pin $50k+ | 2-13 | 13.3 | -15.9 | -71.7 |  |
| money_delta+money_level | close | pin $50k+ | 2-5 | 28.6 | -8.0 | -38.1 |  |
| money_delta+money_moving | close | pin $50k+ | 10-19 | 34.5 | 1.2 | -21.7 |  |
| money_delta+pin_rlm | close | pin $50k+ | 2-9 | 18.2 | -10.8 | -61.5 |  |
| money_delta+rlm | close | pin $50k+ | 3-10 | 23.1 | -8.2 | -45.1 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 3-8 | 27.3 | -3.0 | -35.1 |  |
| money_delta+sharp_gap | close | pin $50k+ | 10-19 | 34.5 | 1.7 | -21.7 |  |
| money_level+money_moving | close | pin $50k+ | 29-22 | 56.9 | -4.4 | -2.6 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -40.9 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 2-13 | 13.3 | -15.9 | -71.7 |  |
| money_moving+rlm | close | pin $50k+ | 4-21-1 | 16.0 | -15.6 | -61.2 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 3-14 | 17.6 | -12.5 | -58.0 |  |
| money_moving+sharp_gap | close | pin $50k+ | 28-41 | 40.6 | -3.4 | -21.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 2-13 | 13.3 | -15.9 | -71.7 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 2-13 | 13.3 | -15.9 | -71.7 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 2-16 | 11.1 | -17.0 | -76.4 |  |
| follow_move+pin_move | close | pin $50k+ | 31-37 | 45.6 | -5.4 | -20.1 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 7-23 | 23.3 | -10.9 | -48.7 |  |
| money_delta+pin_move | close | pin $50k+ | 4-9 | 30.8 | -1.6 | -37.9 |  |
| money_delta+pin_value | close | pin $50k+ | 1-2 | 33.3 | 5.9 | -38.9 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 1-6 | 14.3 | -14.5 | -68.0 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 2-17-1 | 10.5 | -20.3 | -74.0 |  |
| pin_move+pin_rlm | close | pin $50k+ | 2-14 | 12.5 | -16.3 | -73.5 |  |
| pin_move+rlm | close | pin $50k+ | 8-24 | 25.0 | -8.9 | -45.6 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 2-11 | 15.4 | -14.8 | -67.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 17-24 | 41.5 | -1.9 | -22.9 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-4 | 0.0 | -22.7 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 1-10 | 9.1 | -17.5 | -79.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-2 | 0.0 | -22.7 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -11.2 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 13.1 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -8.4 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 23-15 | 60.5 | -4.6 | -3.0 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -22.7 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -22.7 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.4 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 2-0 | 100.0 | 50.8 | 90.5 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 50.8 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 4-10 | 28.6 | -16.7 | -45.8 | 0.04 |
| rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -5.3 | -19.1 | 0.14 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -26.6 | -67.9 | -0.08 |
| pin_move | early | <10k bets | 23-23 | 50.0 | -9.6 | -16.1 | 1.01 |
| pin_move | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -28.4 | 1.66 |
| pin_move | early | pin limit <$10k | 20-18 | 52.6 | -8.9 | -13.5 | 0.87 |
| pin_rlm | early | <10k bets | 2-7 | 22.2 | -3.2 | -55.2 | -0.86 |
| pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 10.6 | -30.7 | -0.93 |
| pin_rlm | early | pin limit <$10k | 1-5 | 16.7 | -10.1 | -67.5 | -0.82 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 27.3 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 14-30 | 31.8 | -0.3 | -31.5 | -0.6 |
| pre_move | early | pin $10-50k | 3-6 | 33.3 | 1.9 | -25.1 | -1.93 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -22.7 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 10-21 | 32.3 | 0.3 | -30.5 | -0.06 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 13.1 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 18-24 | 42.9 | -10.0 | -18.3 | -0.2 |
| follow_move | early | pin $10-50k | 10-10 | 50.0 | -2.6 | -4.8 | 0.17 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 21.0 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 6-10 | 37.5 | -16.8 | -29.1 | -0.35 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm | early | <10k bets | 3-10 | 23.1 | -20.8 | -55.7 | 0.04 |
| rlm | early | pin $10-50k | 2-4 | 33.3 | -12.3 | -36.1 | 0.17 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 1-5 | 16.7 | -26.6 | -67.9 | -0.08 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -9.1 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -13.9 | -19.9 | -0.06 |
| money_level | early | <10k bets | 103-55 | 65.2 | 4.6 | 11.3 | -0.12 |
| money_level | early | pin $10-50k | 23-21 | 52.3 | -5.8 | -4.1 | 0.36 |
| money_level | early | pin $50k+ | 5-2 | 71.4 | 6.0 | 20.1 | -0.36 |
| money_level | early | pin limit <$10k | 71-32 | 68.9 | 7.8 | 14.6 | -0.25 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.7 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -13.5 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 79-64 | 55.2 | 8.0 | 4.9 | 0.01 |
| sharp_gap | early | pin $10-50k | 22-19 | 53.7 | 3.6 | 2.4 | -0.31 |
| sharp_gap | early | pin $50k+ | 3-5 | 37.5 | -17.5 | -37.5 | 0.33 |
| sharp_gap | early | pin limit <$10k | 52-40 | 56.5 | 9.8 | 6.1 | 0.13 |
| money_moving | early | <10k bets | 15-9 | 62.5 | 10.4 | 14.1 | -0.03 |
| money_moving | early | pin $10-50k | 5-2 | 71.4 | 21.6 | 40.0 | -0.16 |
| money_moving | early | pin limit <$10k | 9-6 | 60.0 | 5.5 | 4.2 | 0.16 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -21.0 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 20.4 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 45-42 | 51.7 | 3.4 | 0.2 | 0.32 |
| pin_value | early | pin $10-50k | 12-4 | 75.0 | 16.7 | 59.3 | -0.03 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 54.4 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 35-42 | 45.5 | -1.0 | -15.1 | 0.37 |
| book_lag | early | <10k bets | 7-4 | 63.6 | 23.7 | 48.6 | -1.23 |
| book_lag | early | pin $10-50k | 4-2 | 66.7 | 28.1 | 79.2 | -1.87 |
| book_lag | early | pin limit <$10k | 2-2 | 50.0 | 3.5 | -18.6 | 0.02 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 23.7 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 23-47 | 32.9 | 0.6 | -24.8 | 0.27 |
| consensus_gap | early | pin $10-50k | 9-11 | 45.0 | 3.3 | 6.1 | 0.72 |
| consensus_gap | early | pin $50k+ | 3-3 | 50.0 | 11.5 | -7.3 | 0.43 |
| consensus_gap | early | pin limit <$10k | 11-33 | 25.0 | -3.0 | -43.1 | -0.09 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.1 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -8.1 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 27.3 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 27.3 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 13.1 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -53.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -21.1 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 5.0 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 63.1 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 63.1 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 13-11 | 54.2 | -4.7 | 3.6 | -0.23 |
| follow_move+money_moving | early | <10k bets | 3-2 | 60.0 | -0.7 | 7.5 | -0.62 |
| follow_move+pin_value | early | <10k bets | 4-2 | 66.7 | 3.6 | 25.9 | 0.33 |
| follow_move+sharp_gap | early | <10k bets | 11-8 | 57.9 | 1.7 | 12.4 | 0.18 |
| money_level+money_moving | early | <10k bets | 10-3 | 76.9 | 17.1 | 35.1 | -0.47 |
| money_level+pin_value | early | <10k bets | 15-7 | 68.2 | 11.2 | 28.9 | 0.11 |
| money_level+sharp_gap | early | <10k bets | 56-26 | 68.3 | 11.6 | 24.3 | -0.02 |
| money_moving+pin_value | early | <10k bets | 5-2 | 71.4 | 23.9 | 36.6 | 1.0 |
| money_moving+sharp_gap | early | <10k bets | 7-3 | 70.0 | 20.4 | 31.5 | 0.03 |
| pin_value+sharp_gap | early | <10k bets | 17-12 | 58.6 | 11.5 | 10.8 | 0.65 |
| consensus_gap+follow_move | early | <10k bets | 1-2 | 33.3 | -16.3 | -38.9 | 0.5 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -22.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -22.7 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 3-10 | 23.1 | -20.8 | -55.7 | 0.04 |
| follow_move+rlm_quiet | early | <10k bets | 4-10 | 28.6 | -16.7 | -45.8 | 0.04 |
| rlm+rlm_quiet | early | <10k bets | 3-10 | 23.1 | -20.8 | -55.7 | 0.04 |
| pin_move+pin_value | early | <10k bets | 4-5 | 44.4 | -13.5 | -16.5 | 0.78 |
| consensus_gap+pin_move | early | <10k bets | 1-5 | 16.7 | -28.6 | -68.8 | 2.23 |
| consensus_gap+sharp_gap | early | <10k bets | 16-26 | 38.1 | 6.3 | -20.6 | 0.09 |
| pin_move+sharp_gap | early | <10k bets | 14-7 | 66.7 | 11.2 | 22.4 | 0.72 |
| consensus_gap+money_level | early | <10k bets | 10-4 | 71.4 | 12.9 | 27.7 | 0.56 |
| book_lag+consensus_gap | early | <10k bets | 4-3 | 57.1 | 26.6 | 55.6 | 0.53 |
| money_level+pre_move | early | <10k bets | 2-3 | 40.0 | 0.7 | -24.4 | -1.92 |
| pre_move+sharp_gap | early | <10k bets | 14-30 | 31.8 | -0.3 | -31.5 | -0.6 |
| consensus_gap+pin_value | early | <10k bets | 5-13 | 27.8 | -10.0 | -33.1 | 1.24 |
| money_level+pin_move | early | <10k bets | 21-9 | 70.0 | 5.0 | 15.9 | 1.28 |
| money_moving+pin_move | early | <10k bets | 1-0 | 100.0 | 63.1 | 95.2 | -2.0 |
| consensus_gap+pin_rlm | early | <10k bets | 1-7 | 12.5 | -10.2 | -74.0 | -1.09 |
| consensus_gap+pre_move | early | <10k bets | 5-21 | 19.2 | -3.5 | -51.4 | -0.55 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -22.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 2-7 | 22.2 | -3.2 | -55.2 | -0.86 |
| pin_rlm+sharp_gap | early | <10k bets | 2-7 | 22.2 | -3.2 | -55.2 | -0.86 |
| book_lag+money_level | early | <10k bets | 3-1 | 75.0 | 8.4 | 28.1 | -0.88 |
| book_lag+money_moving | early | <10k bets | 1-1 | 50.0 | 7.1 | 4.0 | -0.05 |
| book_lag+sharp_gap | early | <10k bets | 5-1 | 83.3 | 40.4 | 72.7 | -2.03 |
| money_moving+rlm_quiet | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 36.9 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 2-7 | 22.2 | -8.6 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | <10k bets | 2-1 | 66.7 | 39.2 | 31.7 | 2.63 |
| money_moving+pre_move | early | <10k bets | 2-1 | 66.7 | 35.9 | 34.4 | 1.63 |
| pin_rlm+pin_value | early | <10k bets | 0-2 | 0.0 | -22.7 | -100.0 | 0.9 |
| book_lag+pin_rlm | early | <10k bets | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | <10k bets | 3-0 | 100.0 | 77.3 | 120.7 | -4.4 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | <10k bets | 3-6 | 33.3 | -26.8 | -35.4 | -0.22 |
| money_moving+rlm | early | <10k bets | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| pin_move+rlm | early | <10k bets | 0-2 | 0.0 | -63.1 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 0-2 | 0.0 | -63.1 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 1-2 | 33.3 | 2.5 | -34.9 | 0.67 |
| pin_move+pre_move | early | <10k bets | 1-2 | 33.3 | 2.5 | -34.9 | 0.67 |
| book_lag+pin_move | early | <10k bets | 3-0 | 100.0 | 32.2 | 70.8 | -0.5 |
| book_lag+pin_value | early | <10k bets | 3-0 | 100.0 | 50.4 | 178.0 | 0.7 |
| money_level+pin_value | early | pin $10-50k | 8-2 | 80.0 | 17.9 | 52.0 | 0.15 |
| money_level+sharp_gap | early | pin $10-50k | 15-12 | 55.6 | -0.6 | 2.6 | 0.06 |
| pin_value+sharp_gap | early | pin $10-50k | 6-1 | 85.7 | 24.1 | 63.7 | 0.21 |
| money_level+pre_move | early | pin $10-50k | 0-2 | 0.0 | -41.9 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | pin $10-50k | 3-6 | 33.3 | 1.9 | -25.1 | -1.93 |
| consensus_gap+pre_move | early | pin $10-50k | 2-3 | 40.0 | 17.3 | -9.2 | -1.04 |
| consensus_gap+sharp_gap | early | pin $10-50k | 5-3 | 62.5 | 24.6 | 26.4 | -0.46 |
| follow_move+money_level | early | pin $10-50k | 6-5 | 54.5 | -1.4 | 4.5 | 0.45 |
| follow_move+money_moving | early | pin $10-50k | 2-0 | 100.0 | 36.9 | 90.6 | 0.0 |
| follow_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 36.9 | 88.9 | 0.25 |
| follow_move+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 4.8 | 15.0 | 0.5 |
| money_level+money_moving | early | pin $10-50k | 2-1 | 66.7 | 12.3 | 31.1 | -1.33 |
| money_moving+pin_value | early | pin $10-50k | 3-1 | 75.0 | 18.5 | 44.1 | 0.25 |
| money_moving+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 17.0 | 35.3 | -0.03 |
| book_lag+consensus_gap | early | pin $10-50k | 2-1 | 66.7 | 39.2 | 122.7 | 0.5 |
| money_level+pin_move | early | pin $10-50k | 3-4 | 42.9 | -11.0 | -18.1 | 1.9 |
| money_moving+pin_move | early | pin $10-50k | 1-0 | 100.0 | 63.1 | 95.2 | -2.0 |
| follow_move+rlm | early | pin $10-50k | 2-4 | 33.3 | -12.3 | -36.1 | 0.17 |
| follow_move+rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -5.3 | -19.1 | 0.14 |
| rlm+rlm_quiet | early | pin $10-50k | 2-4 | 33.3 | -12.3 | -36.1 | 0.17 |
| book_lag+money_level | early | pin $10-50k | 1-1 | 50.0 | -13.1 | -6.5 | 0.0 |
| book_lag+money_moving | early | pin $10-50k | 1-1 | 50.0 | 7.1 | 4.0 | -0.05 |
| book_lag+sharp_gap | early | pin $10-50k | 3-1 | 75.0 | 32.1 | 53.8 | -2.7 |
| money_moving+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 36.9 | 83.3 | 0.0 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 36.9 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 4-2 | 66.7 | 1.2 | 23.4 | 2.38 |
| consensus_gap+pin_value | early | pin $10-50k | 3-2 | 60.0 | 5.0 | 66.1 | -0.18 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 2-0 | 100.0 | 77.3 | 114.0 | -5.4 |
| consensus_gap+money_moving | early | pin $10-50k | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 10.6 | -30.7 | -0.93 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 77.3 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-2 | 33.3 | 10.6 | -30.7 | -0.93 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-2 | 33.3 | 10.6 | -30.7 | -0.93 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 1-2 | 33.3 | -21.0 | -36.4 | 0.33 |
| pin_move+pin_value | early | pin $10-50k | 2-0 | 100.0 | 36.9 | 88.9 | 1.5 |
| pin_move+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 3.5 | -5.5 | 0.62 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 36.9 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 1-0 | 100.0 | 36.9 | 87.0 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 2-0 | 100.0 | 57.1 | 223.5 | 0.55 |
| consensus_gap+pin_move | early | pin $10-50k | 0-2 | 0.0 | -50.0 | -100.0 | 6.4 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -22.7 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 21.0 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -36.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-2 | 50.0 | -20.2 | -20.9 | 0.0 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -16.3 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 36.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -22.7 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -22.7 | -100.0 | 2.1 |
| money_level+pin_value | early | pin limit <$10k | 7-6 | 53.8 | 1.1 | 1.1 | 0.08 |
| money_level+sharp_gap | early | pin limit <$10k | 38-14 | 73.1 | 16.2 | 31.6 | -0.0 |
| pin_value+sharp_gap | early | pin limit <$10k | 11-12 | 47.8 | 4.9 | -10.1 | 0.76 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2 | 0.0 | -42.9 | -100.0 | 0.75 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -22.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -22.7 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 1-5 | 16.7 | -26.6 | -67.9 | -0.08 |
| follow_move+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -26.6 | -67.9 | -0.08 |
| rlm+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -26.6 | -67.9 | -0.08 |
| pin_move+pin_value | early | pin limit <$10k | 2-5 | 28.6 | -27.9 | -46.6 | 0.57 |
| consensus_gap+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -17.9 | -53.2 | 0.15 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 8-21 | 27.6 | -2.2 | -41.9 | -0.06 |
| money_level+money_moving | early | pin limit <$10k | 8-2 | 80.0 | 18.5 | 36.3 | -0.21 |
| pin_move+sharp_gap | early | pin limit <$10k | 12-5 | 70.6 | 13.1 | 29.0 | 0.74 |
| follow_move+money_level | early | pin limit <$10k | 5-4 | 55.6 | -8.0 | 4.6 | -0.57 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -20.2 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2 | 71.4 | 19.6 | 23.4 | -1.06 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 10.1 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 10-21 | 32.3 | 0.3 | -30.5 | -0.06 |
| consensus_gap+pin_value | early | pin limit <$10k | 2-11 | 15.4 | -15.7 | -71.2 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 4-2 | 66.7 | 16.7 | 19.0 | 0.4 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 0-5 | 0.0 | -22.7 | -100.0 | -1.18 |
| consensus_gap+pre_move | early | pin limit <$10k | 3-16 | 15.8 | -6.9 | -56.7 | -0.32 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -22.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 1-5 | 16.7 | -10.1 | -67.5 | -0.82 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 1-5 | 16.7 | -10.1 | -67.5 | -0.82 |
| money_moving+pin_value | early | pin limit <$10k | 2-1 | 66.7 | 31.1 | 26.5 | 2.0 |
| pin_value+pre_move | early | pin limit <$10k | 2-7 | 22.2 | -8.6 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 20.2 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 0-1 | 0.0 | -22.7 | -100.0 | 5.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 4-3 | 57.1 | -2.2 | 12.2 | 0.14 |
| pin_rlm+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -22.7 | -100.0 | 0.9 |
| money_level+pin_move | early | pin limit <$10k | 18-5 | 78.3 | 9.9 | 26.3 | 1.1 |
| book_lag+consensus_gap | early | pin limit <$10k | 1-2 | 33.3 | -2.8 | -37.7 | 1.53 |
| follow_move+pin_move | early | pin limit <$10k | 2-4 | 33.3 | -29.7 | -34.9 | -0.5 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -63.1 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 0-2 | 0.0 | -63.1 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | pin limit <$10k | 0-2 | 0.0 | -63.1 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | pin limit <$10k | 1-1 | 50.0 | 15.2 | -2.4 | 1.0 |
| pin_move+pre_move | early | pin limit <$10k | 1-1 | 50.0 | 15.2 | -2.4 | 1.0 |
| book_lag+money_level | early | pin limit <$10k | 2-0 | 100.0 | 29.8 | 62.7 | -1.75 |
| book_lag+pin_move | early | pin limit <$10k | 2-0 | 100.0 | 29.8 | 62.7 | -1.75 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 36.9 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 36.9 | 87.0 | 1.0 |
