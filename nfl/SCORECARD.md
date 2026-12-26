# NFL scorecard

Generated 2026-12-26 07:35 UTC. 120 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 77 on or after it (forward).**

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
last number before kickoff. Break-even at -110 is 52.4%; PROMOTE/DROP z is against
the break-even of the prices actually taken (`breakeven_pct` in summary.json), so
moneyline favourites and dogs are not judged as if they were -110. CLV = points of
closing-line value; positive means the number you would have taken beat the close.

`expected %` is the base rate of the sides that signal actually picked, measured on
this sample. `edge` is hit% minus that. A signal that is structurally long dogs or
unders will beat 50% in any week dogs or unders run, which is not an edge --
this sample ran **55.5% favourites** (n=119)
**54.2% overs** (n=120) and **70.6% moneyline favourites** (n=119) and **49.6% team-total overs** (n=240).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=77 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | both | 47-49 | 49.0 | 50.4 | -1.5 | -3.84 | -4.0 | 0.56 | 45.8 | no edge shown yet |
| pin_rlm | both | 7-9 | 43.8 | 35.6 | 8.1 | +4.78 | 29.9 | 0.4 | 50.0 | keep collecting (16/30) |
| pre_move | both | 24-41-1 | 36.9 | 38.2 | -1.2 | -2.44 | -3.7 | -0.11 | 42.4 | no edge shown yet |
| follow_move | both | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 132-96-2 | 57.9 | 55.6 | 2.3 | -0.44 | -0.2 | -0.24 | 37.4 | no edge shown yet |
| sharp_gap | both | 108-102-1 | 51.4 | 47.7 | 3.8 | +7.28 | 3.4 | -0.02 | 40.8 | no edge shown yet |
| money_moving | both | 23-24 | 48.9 | 49.9 | -1.0 | -1.9 | -4.0 | -0.68 | 29.8 | no edge shown yet |
| pin_value | both | 63-74 | 46.0 | 48.1 | -2.1 | -11.57 | -8.4 | 0.23 | 39.4 | no edge shown yet |
| book_lag | both | 12-8 | 60.0 | 48.4 | 11.6 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 37.4 | 0.1 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.0 | 12.9 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 39.5 | -6.1 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 37.2 | 1.8 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 15-17 | 46.9 | 50.9 | -4.1 | -3.78 | -11.8 | -0.25 | 34.4 | no edge shown yet |
| money_level+sharp_gap | both | 67-47 | 58.8 | 52.9 | 5.8 | +9.0 | 7.9 | -0.19 | 38.6 | no edge shown yet |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 45.9 | -7.4 | -7.47 | -19.1 | 0.26 | 43.6 | no edge shown yet |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 50.0 | -6.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 28-25 | 52.8 | 55.8 | -3.0 | -5.41 | -10.2 | 0.07 | 41.5 | no edge shown yet |
| pre_move+sharp_gap | both | 24-41-1 | 36.9 | 38.2 | -1.2 | -2.44 | -3.7 | -0.11 | 42.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 34.2 | -2.5 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.4 | -17.9 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 50.0 | 4.2 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 50.0 | -7.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 9-9 | 50.0 | 50.0 | 0.0 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 25-21 | 54.3 | 49.2 | 5.2 | +6.64 | 14.4 | 0.16 | 45.7 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 51.6 | 8.4 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 53.2 | 26.8 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 50.0 | -16.7 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 50.0 | 0.0 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 50.0 | -10.0 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 50.0 | -16.7 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 6-4 | 60.0 | 36.5 | 23.5 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_move+pre_move | both | 6-4 | 60.0 | 36.5 | 23.5 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_rlm+pre_move | both | 7-9 | 43.8 | 35.6 | 8.1 | +4.78 | 29.9 | 0.4 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-9 | 43.8 | 35.6 | 8.1 | +4.78 | 29.9 | 0.4 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 34.2 | 4.3 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 34.2 | -9.2 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 36.5 | 35.0 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 37.4 | 62.6 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.3 | 28.5 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.1 | 53.9 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-13 | 43.5 | 46.8 | -3.3 | +0.55 | 2.4 | 0.73 | 47.8 | keep collecting (23/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 38.6 | 5.8 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 50.0 | 50.0 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-14 | 46.2 | 52.7 | -6.6 | -3.71 | -14.3 | -1.01 | 30.8 | keep collecting (26/30) |
| money_moving+sharp_gap | both | 14-12 | 53.8 | 48.6 | 5.2 | +2.42 | 9.3 | -0.57 | 42.3 | keep collecting (26/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.0 | 12.5 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-7 | 36.4 | 53.3 | -16.9 | -4.14 | -37.7 | -0.15 | 36.4 | keep collecting (11/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.4 | -11.9 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 38.7 | 4.1 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-2 | 60.0 | 37.4 | 22.6 | +1.75 | 35.0 | -0.5 | 20.0 | keep collecting (5/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 50.0 | 10.0 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.8 | -6.5 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 34.2 | 65.8 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | moneyline | 19-19 | 50.0 | 50.8 | -0.8 | +0.58 | 1.5 | 1.23 | 60.5 | no edge shown yet |
| pin_move | spread | 14-16 | 46.7 | 50.0 | -3.3 | -3.21 | -10.7 | 0.08 | 30.0 | no edge shown yet |
| pin_move | total | 14-14 | 50.0 | 50.3 | -0.3 | -1.21 | -4.3 | 0.18 | 42.9 | keep collecting (28/30) |
| pin_rlm | moneyline | 5-9 | 35.7 | 34.2 | 1.5 | +2.92 | 20.9 | 0.31 | 42.9 | keep collecting (14/30) |
| pin_rlm | total | 2-0 | 100.0 | 45.5 | 54.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 14-29-1 | 32.6 | 34.2 | -1.7 | +0.42 | 1.0 | -0.44 | 36.4 | no edge shown yet |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 9-11 | 45.0 | 45.5 | -0.5 | -2.73 | -13.6 | 0.65 | 60.0 | keep collecting (20/30) |
| follow_move | spread | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | spread | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 52-24-1 | 68.4 | 62.9 | 5.5 | -1.38 | -1.8 | -0.26 | 46.8 | no edge shown yet |
| money_level | spread | 39-36-1 | 52.0 | 50.0 | 2.0 | -1.04 | -1.4 | -0.09 | 30.3 | no edge shown yet |
| money_level | total | 41-36 | 53.2 | 53.8 | -0.6 | +1.97 | 2.6 | -0.36 | 35.1 | no edge shown yet |
| sharp_gap | moneyline | 30-39-1 | 43.5 | 42.9 | 0.6 | -0.34 | -0.5 | -0.4 | 40.0 | no edge shown yet |
| sharp_gap | spread | 36-31 | 53.7 | 50.0 | 3.7 | +1.11 | 1.7 | -0.07 | 34.3 | no edge shown yet |
| sharp_gap | total | 42-32 | 56.8 | 50.0 | 6.8 | +6.51 | 8.8 | 0.38 | 47.3 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.1 | -8.6 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 13-8 | 61.9 | 50.0 | 11.9 | +3.93 | 18.7 | -0.17 | 28.6 | keep collecting (21/30) |
| money_moving | total | 7-11 | 38.9 | 51.5 | -12.6 | -4.58 | -25.4 | -0.78 | 27.8 | keep collecting (18/30) |
| pin_value | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -1.02 | -6.3 | 1.59 | 56.2 | keep collecting (16/30) |
| pin_value | spread | 13-10 | 56.5 | 50.0 | 6.5 | +1.39 | 6.0 | 0.11 | 30.4 | keep collecting (23/30) |
| pin_value | total | 13-21 | 38.2 | 48.9 | -10.7 | -9.41 | -27.7 | 0.0 | 41.2 | DROP: below break-even |
| pin_value | tt_away | 17-12 | 58.6 | 50.0 | 8.6 | +2.5 | 8.6 | 0.03 | 34.5 | keep collecting (29/30) |
| pin_value | tt_home | 16-19 | 45.7 | 50.0 | -4.3 | -5.03 | -14.4 | 0.09 | 40.0 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 47.4 | 11.0 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 34.6 | -1.3 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.0 | 6.2 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 34.2 | -12.8 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 34.2 | -2.5 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 34.2 | -0.9 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 34.2 | -21.7 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 34.2 | -23.1 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 14-29-1 | 32.6 | 34.2 | -1.7 | +0.42 | 1.0 | -0.44 | 36.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.3 | 11.4 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 55.3 | 11.4 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 64.0 | -2.9 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 34.2 | 4.3 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 34.2 | -9.2 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-9 | 35.7 | 34.2 | 1.5 | +2.92 | 20.9 | 0.31 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-9 | 35.7 | 34.2 | 1.5 | +2.92 | 20.9 | 0.31 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 34.2 | 32.5 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 34.2 | 65.8 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 34.2 | 65.8 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 17-9 | 65.4 | 57.3 | 8.1 | +1.64 | 6.3 | -0.74 | 42.3 | keep collecting (26/30) |
| pin_move+sharp_gap | moneyline | 9-8 | 52.9 | 47.2 | 5.7 | +5.04 | 29.6 | 0.0 | 47.1 | keep collecting (17/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 36.3 | 10.4 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 34.2 | 15.8 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 34.2 | 15.8 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 34.2 | 65.8 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 38.2 | 11.8 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 38.7 | 4.1 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 34.2 | 5.8 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 34.2 | 65.8 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 55.3 | 11.4 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 65.8 | -15.8 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 2-2 | 50.0 | 34.2 | 15.8 | +0.88 | 22.0 | -0.63 | 25.0 | keep collecting (4/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 34.2 | -0.9 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 34.2 | 15.8 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 50.0 | 13.6 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 50.0 | 7.1 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.0 | 13.6 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 50.0 | -5.6 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 50.0 | 8.8 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-21 | 54.3 | 50.0 | 4.3 | +1.4 | 3.0 | -0.07 | 34.8 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-8 | 50.0 | 50.0 | 0.0 | -1.0 | -6.2 | 0.0 | 31.2 | keep collecting (16/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 50.0 | -6.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 50.0 | 4.2 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 50.0 | -7.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 9-9 | 50.0 | 50.0 | 0.0 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 50.0 | -7.9 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 7-8 | 46.7 | 50.0 | -3.3 | -1.59 | -10.6 | -0.3 | 26.7 | keep collecting (15/30) |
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
| money_level+money_moving | spread | 5-6 | 45.5 | 50.0 | -4.5 | -1.46 | -13.2 | -0.09 | 36.4 | keep collecting (11/30) |
| money_moving+sharp_gap | spread | 7-3 | 70.0 | 50.0 | 20.0 | +3.29 | 33.0 | -0.1 | 40.0 | keep collecting (10/30) |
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
| money_level+pin_move | total | 9-7 | 56.2 | 53.4 | 2.8 | +1.24 | 7.8 | -0.12 | 43.8 | keep collecting (16/30) |
| pre_move+sharp_gap | total | 9-11 | 45.0 | 45.5 | -0.5 | -2.73 | -13.6 | 0.65 | 60.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-17 | 59.5 | 53.5 | 6.1 | +5.96 | 14.2 | 0.02 | 40.5 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 45.5 | -5.5 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 48.7 | -5.8 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 45.5 | 54.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 45.5 | 54.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 9-5 | 64.3 | 50.6 | 13.6 | +3.19 | 22.8 | 0.86 | 64.3 | keep collecting (14/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 45.5 | 54.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 45.5 | 54.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.5 | -6.1 | -1.44 | -15.9 | -0.11 | 22.2 | keep collecting (9/30) |
| money_level+pin_value | total | 5-9 | 35.7 | 53.2 | -17.5 | -4.48 | -32.0 | -0.64 | 35.7 | keep collecting (14/30) |
| money_level+money_moving | total | 5-7 | 41.7 | 54.5 | -12.9 | -2.4 | -20.0 | -1.08 | 25.0 | keep collecting (12/30) |
| money_moving+pin_move | total | 0-3 | 0.0 | 51.5 | -51.5 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 49.1 | -29.1 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-7 | 41.7 | 52.3 | -10.6 | -2.49 | -20.8 | -0.33 | 41.7 | keep collecting (12/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 45.5 | -12.1 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 39-47-1 | 45.3 | 43.5 | 1.9 | -1.43 | -1.6 |  |  | no edge shown yet |
| pin_move | both | 96-93 | 50.8 | 49.4 | 1.4 | -5.47 | -2.9 |  |  | no edge shown yet |
| money_delta | both | 35-44 | 44.3 | 45.0 | -0.7 | -1.35 | -1.7 |  |  | no edge shown yet |
| pin_rlm | both | 17-27 | 38.6 | 41.7 | -3.1 | -3.96 | -9.0 |  |  | no edge shown yet |
| pre_move | both | 3-3 | 50.0 | 41.3 | 8.7 | -0.28 | -4.7 |  |  | keep collecting (6/30) |
| follow_move | both | 151-136-2 | 52.6 | 50.5 | 2.2 | -2.4 | -0.8 |  |  | no edge shown yet |
| rlm | both | 41-50-1 | 45.1 | 43.7 | 1.4 | -2.69 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | both | 15-24 | 38.5 | 42.5 | -4.1 | -7.26 | -18.6 |  |  | no edge shown yet |
| money_level | both | 128-100-2 | 56.1 | 55.1 | 1.0 | -6.19 | -2.7 |  |  | no edge shown yet |
| sharp_gap | both | 104-105-2 | 49.8 | 48.4 | 1.3 | -0.7 | -0.3 |  |  | no edge shown yet |
| money_moving | both | 101-114-2 | 47.0 | 50.5 | -3.5 | -17.09 | -7.9 |  |  | no edge shown yet |
| pin_value | both | 97-101 | 49.0 | 48.2 | 0.8 | -3.21 | -1.6 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 37.4 | 0.4 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 53-33-1 | 61.6 | 56.9 | 4.7 | +2.36 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 43-49-2 | 46.7 | 51.0 | -4.3 | -11.95 | -12.7 |  |  | no edge shown yet |
| money_level+money_moving | both | 57-52-1 | 52.3 | 55.4 | -3.1 | -7.74 | -7.0 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 44.2 | -5.8 | -6.33 | -16.2 |  |  | no edge shown yet |
| money_moving+pin_move | both | 44-47 | 48.4 | 49.8 | -1.5 | -9.11 | -10.0 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 69-73-1 | 48.6 | 49.3 | -0.7 | -2.32 | -1.6 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 51-50 | 50.5 | 48.3 | 2.2 | -4.16 | -4.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 35.2 | 3.5 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 34.2 | 1.5 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 34.2 | 2.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 34.2 | -7.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 35.5 | -4.9 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 41-50-1 | 45.1 | 43.7 | 1.4 | -2.69 | -2.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 39-47-1 | 45.3 | 43.5 | 1.9 | -1.43 | -1.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 15-24 | 38.5 | 42.5 | -4.1 | -7.26 | -18.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 50-48-1 | 51.0 | 49.1 | 1.9 | -2.88 | -2.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 39-46-1 | 45.9 | 43.4 | 2.5 | -0.43 | -0.5 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 15-24 | 38.5 | 42.5 | -4.1 | -7.26 | -18.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 23-30 | 43.4 | 44.3 | -0.9 | -5.69 | -10.7 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 13-21 | 38.2 | 41.8 | -3.6 | -6.0 | -17.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 21-26 | 44.7 | 43.8 | 0.8 | -3.42 | -7.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 15-24 | 38.5 | 42.5 | -4.1 | -7.26 | -18.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 80-70 | 53.3 | 49.8 | 3.5 | +2.24 | 1.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 15-20 | 42.9 | 42.7 | 0.2 | -3.26 | -9.3 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 16-19 | 45.7 | 43.0 | 2.7 | +2.72 | 7.8 |  |  | no edge shown yet |
| money_moving+rlm | both | 20-26-1 | 43.5 | 45.2 | -1.7 | -5.03 | -10.7 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 18-23-1 | 43.9 | 44.9 | -1.0 | -3.77 | -9.0 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 14-18 | 43.8 | 43.6 | 0.1 | -2.58 | -8.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 15-26 | 36.6 | 42.2 | -5.6 | -10.71 | -26.1 |  |  | no edge shown yet |
| pin_move+rlm | both | 35-41 | 46.1 | 44.0 | 2.1 | -1.72 | -2.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 33-38 | 46.5 | 43.8 | 2.7 | -0.46 | -0.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 14-20 | 41.2 | 43.0 | -1.8 | -5.71 | -16.8 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 15-20 | 42.9 | 42.7 | 0.2 | -3.26 | -9.3 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 13-17 | 43.3 | 41.9 | 1.4 | -2.0 | -6.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 15-20 | 42.9 | 42.7 | 0.2 | -3.26 | -9.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 17-27 | 38.6 | 41.7 | -3.1 | -3.96 | -9.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 47-32 | 59.5 | 55.0 | 4.5 | +2.54 | 3.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 57-47-2 | 54.8 | 53.6 | 1.2 | +1.74 | 1.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 35.6 | -5.3 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 21-26 | 44.7 | 45.7 | -1.0 | -3.35 | -7.1 |  |  | no edge shown yet |
| follow_move+money_delta | both | 13-22 | 37.1 | 45.4 | -8.3 | -8.97 | -25.6 |  |  | no edge shown yet |
| money_delta+pin_move | both | 17-22 | 43.6 | 45.4 | -1.8 | -5.37 | -13.8 |  |  | no edge shown yet |
| money_delta+rlm | both | 13-20 | 39.4 | 45.1 | -5.7 | -6.97 | -21.1 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 11-18 | 37.9 | 44.8 | -6.8 | -6.71 | -23.2 |  |  | keep collecting (29/30) |
| money_delta+sharp_gap | both | 29-30 | 49.2 | 44.1 | 5.0 | +7.17 | 12.2 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 34.2 | 7.9 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 36.8 | -9.1 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 34.2 | -7.9 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.2 | -3.8 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 34.2 | -34.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 32-36 | 47.1 | 45.1 | 2.0 | +3.96 | 5.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 12-13 | 48.0 | 42.6 | 5.4 | +3.6 | 14.4 |  |  | keep collecting (25/30) |
| money_delta+pin_value | both | 5-10 | 33.3 | 42.6 | -9.3 | -1.23 | -8.2 |  |  | keep collecting (15/30) |
| money_delta+pre_move | both | 2-2 | 50.0 | 41.0 | 9.0 | -0.24 | -6.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | both | 17-25 | 40.5 | 46.2 | -5.7 | -2.8 | -6.7 |  |  | no edge shown yet |
| money_moving+pre_move | both | 2-2 | 50.0 | 41.0 | 9.0 | -0.24 | -6.0 |  |  | keep collecting (4/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 39.5 | -6.1 | -1.17 | -38.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | both | 4-10 | 28.6 | 38.9 | -10.3 | -2.13 | -15.2 |  |  | keep collecting (14/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 3-3 | 50.0 | 41.3 | 8.7 | -0.28 | -4.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 23-22 | 51.1 | 50.8 | 0.3 | -1.6 | -3.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 43.4 | 2.4 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 18-15 | 54.5 | 46.3 | 8.2 | +3.49 | 10.6 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-8 | 42.9 | 40.2 | 2.7 | -0.04 | -0.3 |  |  | keep collecting (14/30) |
| pin_value+rlm_quiet | both | 6-8 | 42.9 | 40.2 | 2.7 | -0.04 | -0.3 |  |  | keep collecting (14/30) |
| money_delta+rlm_ratio | both | 10-13 | 43.5 | 43.8 | -0.3 | -2.7 | -11.7 |  |  | keep collecting (23/30) |
| pin_value+rlm_ratio | both | 3-5 | 37.5 | 40.4 | -2.9 | -2.43 | -30.3 |  |  | keep collecting (8/30) |
| money_delta+money_level | both | 6-4 | 60.0 | 41.7 | 18.3 | +4.05 | 40.5 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.8 | 10.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.8 | 10.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.8 | 10.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_level+pre_move | both | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-20 | 33.3 | 35.3 | -1.9 | -1.23 | -4.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 11-17-1 | 39.3 | 50.0 | -10.7 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 18-10 | 64.3 | 45.8 | 18.5 | +6.24 | 22.3 |  |  | keep collecting (28/30) |
| pin_move | moneyline | 25-36 | 41.0 | 48.2 | -7.2 | -13.08 | -21.5 |  |  | no edge shown yet |
| pin_move | spread | 24-36 | 40.0 | 50.0 | -10.0 | -13.77 | -23.0 |  |  | DROP: below break-even |
| pin_move | total | 46-19 | 70.8 | 49.9 | 20.8 | +22.5 | 34.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-14 | 36.4 | 37.1 | -0.7 | +4.09 | 18.6 |  |  | keep collecting (22/30) |
| money_delta | spread | 14-15 | 48.3 | 50.0 | -1.7 | -2.16 | -7.5 |  |  | keep collecting (29/30) |
| money_delta | total | 13-15 | 46.4 | 46.1 | 0.3 | -3.28 | -11.7 |  |  | keep collecting (28/30) |
| pin_rlm | moneyline | 5-17 | 22.7 | 35.6 | -12.9 | -4.83 | -22.0 |  |  | keep collecting (22/30) |
| pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | keep collecting (11/30) |
| pre_move | moneyline | 0-3 | 0.0 | 34.2 | -34.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.79 | 89.8 |  |  | keep collecting (2/30) |
| pre_move | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 36-37-1 | 49.3 | 52.4 | -3.1 | -7.88 | -10.7 |  |  | no edge shown yet |
| follow_move | spread | 27-34-1 | 44.3 | 50.0 | -5.7 | -8.84 | -14.3 |  |  | no edge shown yet |
| follow_move | total | 39-18 | 68.4 | 49.3 | 19.1 | +17.29 | 30.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 26-20 | 56.5 | 50.0 | 6.5 | +3.34 | 7.3 |  |  | no edge shown yet |
| follow_move | tt_home | 23-27 | 46.0 | 50.0 | -4.0 | -6.3 | -12.6 |  |  | no edge shown yet |
| rlm | moneyline | 10-22 | 31.2 | 36.2 | -4.9 | -3.23 | -10.1 |  |  | no edge shown yet |
| rlm | spread | 11-17-1 | 39.3 | 50.0 | -10.7 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm | total | 20-11 | 64.5 | 45.7 | 18.8 | +6.98 | 22.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 4-13 | 23.5 | 36.1 | -12.5 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 8-4 | 66.7 | 45.5 | 21.2 | +3.06 | 25.5 |  |  | keep collecting (12/30) |
| money_level | moneyline | 52-24-1 | 68.4 | 61.6 | 6.8 | +1.28 | 1.7 |  |  | no edge shown yet |
| money_level | spread | 33-42-1 | 44.0 | 50.0 | -6.0 | -12.48 | -16.4 |  |  | DROP: below break-even |
| money_level | total | 43-34 | 55.8 | 53.7 | 2.1 | +5.01 | 6.5 |  |  | no edge shown yet |
| sharp_gap | moneyline | 27-44-1 | 38.0 | 44.9 | -6.9 | -10.34 | -14.4 |  |  | no edge shown yet |
| sharp_gap | spread | 35-32-1 | 52.2 | 50.0 | 2.2 | +0.36 | 0.5 |  |  | no edge shown yet |
| sharp_gap | total | 42-29 | 59.2 | 50.4 | 8.7 | +9.27 | 13.1 |  |  | no edge shown yet |
| money_moving | moneyline | 32-38-1 | 45.7 | 51.4 | -5.6 | -3.8 | -5.3 |  |  | no edge shown yet |
| money_moving | spread | 28-43-1 | 39.4 | 50.0 | -10.6 | -17.21 | -23.9 |  |  | DROP: below break-even |
| money_moving | total | 41-33 | 55.4 | 50.2 | 5.2 | +3.92 | 5.3 |  |  | no edge shown yet |
| pin_value | moneyline | 6-18 | 25.0 | 34.2 | -9.2 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| pin_value | spread | 17-18 | 48.6 | 50.0 | -1.4 | -2.96 | -8.5 |  |  | no edge shown yet |
| pin_value | total | 19-14 | 57.6 | 50.4 | 7.2 | +2.66 | 8.0 |  |  | no edge shown yet |
| pin_value | tt_away | 27-26 | 50.9 | 50.0 | 0.9 | -2.27 | -4.3 |  |  | no edge shown yet |
| pin_value | tt_home | 28-25 | 52.8 | 50.0 | 2.8 | -1.2 | -2.3 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 34.2 | 1.9 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 50.0 | -5.6 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 34.2 | 0.3 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 34.2 | 1.5 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 34.2 | 2.8 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 34.2 | -7.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 34.2 | -3.1 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 10-22 | 31.2 | 36.2 | -4.9 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-20 | 33.3 | 35.3 | -1.9 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-13 | 23.5 | 36.1 | -12.5 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 12-18-1 | 40.0 | 47.9 | -7.9 | -7.62 | -24.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 24-16-1 | 60.0 | 61.1 | -1.1 | -1.43 | -3.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-20 | 33.3 | 35.3 | -1.9 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-13 | 23.5 | 36.1 | -12.5 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-14 | 22.2 | 37.7 | -15.5 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-11 | 26.7 | 34.2 | -7.5 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 4-12 | 25.0 | 36.2 | -11.2 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 4-13 | 23.5 | 36.1 | -12.5 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 34.2 | -4.2 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 23-27 | 46.0 | 50.0 | -4.0 | -6.79 | -13.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 17-13-1 | 56.7 | 57.4 | -0.7 | -0.57 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | moneyline | 19-31-1 | 38.0 | 47.5 | -9.5 | -5.71 | -11.2 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 8-18 | 30.8 | 36.6 | -5.9 | -3.44 | -13.2 |  |  | keep collecting (26/30) |
| pin_move+rlm_quiet | moneyline | 8-16 | 33.3 | 35.5 | -2.2 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 34.2 | 7.9 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 34.2 | -0.9 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 34.2 | -7.9 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 34.2 | -9.2 | +0.57 | 2.4 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 34.2 | -34.2 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 8-12 | 40.0 | 37.4 | 2.6 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| money_delta+pin_move | moneyline | 2-10 | 16.7 | 39.5 | -22.8 | -6.9 | -57.5 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | moneyline | 3-9 | 25.0 | 36.8 | -11.8 | -0.6 | -5.0 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 1-4 | 20.0 | 34.2 | -14.2 | +1.3 | 26.0 |  |  | keep collecting (5/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 8-13 | 38.1 | 37.2 | 0.9 | +5.09 | 24.2 |  |  | keep collecting (21/30) |
| money_moving+pin_move | moneyline | 9-18 | 33.3 | 49.4 | -16.1 | -11.85 | -43.9 |  |  | keep collecting (27/30) |
| money_moving+pin_rlm | moneyline | 4-11 | 26.7 | 36.3 | -9.6 | -0.15 | -1.0 |  |  | keep collecting (15/30) |
| money_moving+pin_value | moneyline | 2-9 | 18.2 | 34.2 | -16.0 | +0.1 | 0.9 |  |  | keep collecting (11/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-16 | 15.8 | 35.9 | -20.1 | -11.58 | -60.9 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 34.2 | -18.8 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-20 | 25.9 | 43.6 | -17.6 | -14.2 | -52.6 |  |  | keep collecting (27/30) |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 34.2 | -23.1 | -2.7 | -30.0 |  |  | keep collecting (9/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 34.2 | -34.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 5-17 | 22.7 | 35.6 | -12.9 | -4.83 | -22.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 1-13 | 7.1 | 34.2 | -27.1 | -7.7 | -55.0 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 34.2 | -34.2 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 24-12-1 | 66.7 | 64.0 | 2.6 | -3.0 | -8.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-19-1 | 42.4 | 53.3 | -10.9 | -8.33 | -24.5 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 62.9 | 0.7 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 34.2 | 25.8 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 34.2 | -21.7 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 34.2 | 15.8 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 34.2 | -19.9 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 34.2 | -19.9 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-11 | 26.7 | 36.3 | -9.6 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_move+rlm_ratio | moneyline | 3-11 | 21.4 | 36.5 | -15.0 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm | moneyline | 4-11 | 26.7 | 36.3 | -9.6 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | moneyline | 4-9 | 30.8 | 34.2 | -3.4 | -2.13 | -16.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 4-11 | 26.7 | 36.3 | -9.6 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| money_moving+rlm | moneyline | 3-11 | 21.4 | 38.7 | -17.3 | -5.45 | -38.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | moneyline | 3-9 | 25.0 | 36.8 | -11.8 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 3-9 | 25.0 | 36.8 | -11.8 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 34.2 | -34.2 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-9 | 18.2 | 40.0 | -21.8 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm | moneyline | 2-9 | 18.2 | 40.0 | -21.8 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | moneyline | 2-7 | 22.2 | 37.7 | -15.5 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 34.2 | 25.8 | +3.48 | 69.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-7 | 22.2 | 37.7 | -15.5 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 34.2 | -34.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-14 | 39.1 | 50.0 | -10.9 | -5.82 | -25.3 |  |  | keep collecting (23/30) |
| follow_move+money_moving | spread | 10-23-1 | 30.3 | 50.0 | -19.7 | -13.66 | -40.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 10-22 | 31.2 | 50.0 | -18.8 | -13.09 | -40.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_value+sharp_gap | spread | 7-5 | 58.3 | 50.0 | 8.3 | +1.2 | 10.0 |  |  | keep collecting (12/30) |
| follow_move+pin_move | spread | 20-27 | 42.6 | 50.0 | -7.4 | -8.46 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 11-17-1 | 39.3 | 50.0 | -10.7 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-1 | 39.3 | 50.0 | -10.7 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-19 | 44.1 | 50.0 | -5.9 | -5.01 | -14.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 12-22 | 35.3 | 50.0 | -14.7 | -10.81 | -31.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-1 | 27.8 | 50.0 | -22.2 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 50.0 | -22.2 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 22-27 | 44.9 | 50.0 | -5.1 | -6.91 | -14.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-15 | 37.5 | 50.0 | -12.5 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | spread | 9-15 | 37.5 | 50.0 | -12.5 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 17-18 | 48.6 | 50.0 | -1.4 | -2.24 | -6.4 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 50.0 | -16.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 50.0 | -13.6 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-1 | 40.7 | 50.0 | -9.3 | -5.44 | -19.4 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10 | 41.2 | 50.0 | -8.8 | -3.28 | -19.3 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9 | 43.8 | 50.0 | -6.2 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 14-19-1 | 42.4 | 50.0 | -7.6 | -6.41 | -18.9 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 4-10 | 28.6 | 50.0 | -21.4 | -6.46 | -46.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | spread | 12-14 | 46.2 | 50.0 | -3.8 | -3.5 | -13.4 |  |  | keep collecting (26/30) |
| money_moving+pin_value | spread | 3-7 | 30.0 | 50.0 | -20.0 | -4.43 | -44.3 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 9-15 | 37.5 | 50.0 | -12.5 | -6.88 | -28.7 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 50.0 | -14.3 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 50.0 | -50.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.79 | 89.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.0 | -25.0 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 12-14 | 46.2 | 50.0 | -3.8 | -2.94 | -11.3 |  |  | keep collecting (26/30) |
| money_delta+sharp_gap | spread | 10-9 | 52.6 | 50.0 | 2.6 | +0.13 | 0.7 |  |  | keep collecting (19/30) |
| follow_move+money_delta | spread | 2-11 | 15.4 | 50.0 | -34.6 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 5-10 | 33.3 | 50.0 | -16.7 | -5.35 | -35.7 |  |  | keep collecting (15/30) |
| money_delta+rlm | spread | 2-9 | 18.2 | 50.0 | -31.8 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 50.0 | -31.8 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 50.0 | -7.1 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 50.0 | -21.4 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 4-4 | 50.0 | 50.0 | 0.0 | -0.46 | -5.7 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.0 | -16.7 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 2-2 | 50.0 | 50.0 | 0.0 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 50.0 | 50.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 23-7 | 76.7 | 50.0 | 26.7 | +13.55 | 45.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | total | 28-15 | 65.1 | 50.5 | 14.6 | +10.3 | 24.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | total | 27-12 | 69.2 | 50.1 | 19.1 | +12.28 | 31.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 20-7 | 74.1 | 53.2 | 20.9 | +11.18 | 41.4 |  |  | keep collecting (27/30) |
| follow_move+pin_move | total | 36-15 | 70.6 | 49.6 | 21.0 | +17.6 | 34.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 23-11 | 67.6 | 49.2 | 18.4 | +9.75 | 28.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 24-9 | 72.7 | 53.4 | 19.3 | +12.7 | 38.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-15 | 63.4 | 53.7 | 9.8 | +8.72 | 21.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 9-2 | 81.8 | 45.5 | 36.4 | +6.02 | 54.7 |  |  | keep collecting (11/30) |
| follow_move+rlm | total | 20-11 | 64.5 | 45.7 | 18.8 | +6.98 | 22.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 18-10 | 64.3 | 45.8 | 18.5 | +6.24 | 22.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 10-2 | 83.3 | 45.5 | 37.9 | +6.88 | 57.4 |  |  | keep collecting (12/30) |
| money_delta+rlm | total | 9-2 | 81.8 | 45.5 | 36.4 | +6.02 | 54.7 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | total | 7-2 | 77.8 | 45.5 | 32.3 | +4.28 | 47.6 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | total | 11-8 | 57.9 | 45.9 | 12.0 | +1.95 | 10.3 |  |  | keep collecting (19/30) |
| money_level+money_moving | total | 23-14 | 62.2 | 54.1 | 8.1 | +6.78 | 18.3 |  |  | no edge shown yet |
| pin_move+rlm | total | 18-8 | 69.2 | 45.8 | 23.4 | +8.21 | 31.6 |  |  | keep collecting (26/30) |
| pin_move+rlm_quiet | total | 16-7 | 69.6 | 45.8 | 23.7 | +7.47 | 32.5 |  |  | keep collecting (23/30) |
| rlm+rlm_quiet | total | 18-10 | 64.3 | 45.8 | 18.5 | +6.24 | 22.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 12-6 | 66.7 | 45.5 | 21.2 | +4.73 | 26.3 |  |  | keep collecting (18/30) |
| rlm_quiet+sharp_gap | total | 10-5 | 66.7 | 45.5 | 21.2 | +3.99 | 26.6 |  |  | keep collecting (15/30) |
| money_level+pin_value | total | 10-7 | 58.8 | 54.0 | 4.8 | +1.78 | 10.5 |  |  | keep collecting (17/30) |
| money_moving+pin_value | total | 12-9 | 57.1 | 50.6 | 6.5 | +1.53 | 7.3 |  |  | keep collecting (21/30) |
| pin_move+pin_value | total | 15-4 | 78.9 | 50.2 | 28.7 | +9.21 | 48.5 |  |  | keep collecting (19/30) |
| pin_value+sharp_gap | total | 7-6 | 53.8 | 49.7 | 4.2 | +0.17 | 1.3 |  |  | keep collecting (13/30) |
| follow_move+money_moving | total | 19-7 | 73.1 | 49.3 | 23.8 | +10.03 | 38.6 |  |  | keep collecting (26/30) |
| money_delta+money_moving | total | 12-10 | 54.5 | 46.3 | 8.3 | +0.81 | 3.7 |  |  | keep collecting (22/30) |
| money_moving+rlm | total | 12-2 | 85.7 | 45.5 | 40.3 | +8.65 | 61.8 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | total | 10-1 | 90.9 | 45.5 | 45.5 | +7.92 | 72.0 |  |  | keep collecting (11/30) |
| follow_move+pin_value | total | 11-4 | 73.3 | 50.3 | 23.0 | +5.69 | 38.0 |  |  | keep collecting (15/30) |
| pin_value+rlm | total | 5-1 | 83.3 | 45.5 | 37.9 | +3.36 | 56.0 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | total | 5-1 | 83.3 | 45.5 | 37.9 | +3.36 | 56.0 |  |  | keep collecting (6/30) |
| money_delta+pin_value | total | 4-5 | 44.4 | 46.5 | -2.0 | -1.53 | -17.0 |  |  | keep collecting (9/30) |
| follow_move+pin_rlm | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 8-4 | 66.7 | 45.5 | 21.2 | +3.06 | 25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 8-1 | 88.9 | 45.5 | 43.4 | +6.06 | 67.3 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 8-2 | 80.0 | 45.5 | 34.5 | +5.06 | 50.6 |  |  | keep collecting (10/30) |
| pin_move+pin_rlm | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | keep collecting (11/30) |
| pin_rlm+pin_value | total | 3-0 | 100.0 | 45.5 | 54.5 | +2.57 | 85.8 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 6-2 | 75.0 | 45.5 | 29.5 | +3.32 | 41.5 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_ratio | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 8-3 | 72.7 | 45.5 | 27.3 | +4.06 | 36.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 3-0 | 100.0 | 45.5 | 54.5 | +2.57 | 85.8 |  |  | keep collecting (3/30) |
| rlm+rlm_ratio | total | 8-4 | 66.7 | 45.5 | 21.2 | +3.06 | 25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 6-3 | 66.7 | 45.5 | 21.2 | +2.32 | 25.8 |  |  | keep collecting (9/30) |
| rlm_ratio+sharp_gap | total | 8-4 | 66.7 | 45.5 | 21.2 | +3.06 | 25.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 6-0 | 100.0 | 45.5 | 54.5 | +5.29 | 88.2 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | total | 6-1 | 85.7 | 45.5 | 40.3 | +4.29 | 61.4 |  |  | keep collecting (7/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 45.5 | 54.5 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 50.0 | 50.0 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 50.0 | -50.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| sharp_gap | both | 60-41 | 59.4 | 49.9 | 9.5 | +10.98 | 10.9 | 0.04 | 34.7 | HYPOTHESIS (in-sample) -- PROMOTE: beats break-even and its own base rate |
| money_moving | both | 15-9 | 62.5 | 52.3 | 10.2 | +3.38 | 14.1 | -0.03 | 33.3 | keep collecting (24/30) |
| pin_value | both | 34-25 | 57.6 | 48.4 | 9.3 | +4.52 | 7.7 | 0.18 | 30.5 | HYPOTHESIS (in-sample) -- no edge shown yet |
| book_lag | both | 2-3 | 40.0 | 41.4 | -1.4 | -1.05 | -21.0 | 0.76 | 80.0 | keep collecting (5/30) |
| consensus_gap | both | 17-31 | 35.4 | 30.9 | 4.5 | -12.59 | -26.2 | 0.12 | 52.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| money_level | moneyline | 27-7 | 79.4 | 75.6 | 3.8 | +4.19 | 12.3 | -0.68 | 35.3 | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| consensus_gap | moneyline | 10-25 | 28.6 | 24.3 | 4.3 | -12.6 | -36.0 | 0.05 | 57.1 | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| consensus_gap | both | 18-33 | 35.3 | 30.1 | 5.2 | -12.67 | -24.8 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| money_level+sharp_gap | both | 42-26 | 61.8 | 59.1 | 2.7 | +5.68 | 8.4 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
| consensus_gap+money_level | both | 7-1 | 87.5 | 55.5 | 32.0 | +4.86 | 60.7 |  |  | keep collecting (8/30) |
| pre_move+sharp_gap | both | 3-8 | 27.3 | 38.3 | -11.0 | -3.38 | -30.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 31-15 | 67.4 | 64.2 | 3.2 | +6.66 | 14.5 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| money_moving+sharp_gap | both | 27-39 | 40.9 | 43.8 | -2.9 | -14.57 | -22.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| consensus_gap | moneyline | 13-30 | 30.2 | 26.3 | 3.9 | -13.79 | -32.1 |  |  | HYPOTHESIS (in-sample) -- no edge shown yet |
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
| pin_move | both | 61-64 | 48.8 | 52.4 | -3.6 | -9.41 | -7.5 | 0.68 | 48.0 | no edge shown yet |
| pin_rlm | both | 8-13 | 38.1 | 31.0 | 7.1 | +1.86 | 8.9 | 0.11 | 57.1 | keep collecting (21/30) |
| pre_move | both | 32-57-1 | 36.0 | 35.6 | 0.4 | -9.04 | -10.0 | -0.16 | 43.3 | no edge shown yet |
| follow_move | both | 38-39-1 | 49.4 | 50.8 | -1.4 | -4.42 | -5.7 | -0.14 | 26.9 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.6 | -10.6 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 202-129-2 | 61.0 | 57.6 | 3.5 | +17.07 | 5.1 | -0.27 | 33.9 | no edge shown yet |
| sharp_gap | both | 168-143-1 | 54.0 | 48.0 | 6.0 | +18.26 | 5.9 | -0.0 | 38.8 | no edge shown yet |
| money_moving | both | 38-33 | 53.5 | 50.2 | 3.3 | +1.48 | 2.1 | -0.46 | 31.0 | no edge shown yet |
| pin_value | both | 97-99 | 49.5 | 48.2 | 1.3 | -7.04 | -3.6 | 0.22 | 36.7 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.7 | 7.3 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 34.8 | 1.9 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.6 | -10.6 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-16 | 36.0 | 47.4 | -11.4 | -7.85 | -31.4 | 0.3 | 36.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-15 | 57.1 | 52.3 | 4.8 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.7 | -11.9 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.7 | -4.8 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 47.3 | 2.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.9 | -8.9 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 26-20 | 56.5 | 52.6 | 3.9 | +3.03 | 6.6 | -0.18 | 30.4 | no edge shown yet |
| money_level+sharp_gap | both | 113-67 | 62.8 | 54.8 | 8.0 | +25.38 | 14.1 | -0.2 | 33.9 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-29 | 50.0 | 46.6 | 3.4 | -0.04 | -0.1 | 0.36 | 41.4 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.6 | -4.3 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-6 | 45.5 | 39.8 | 5.7 | -0.47 | -4.3 | -1.1 | 18.2 | keep collecting (11/30) |
| pre_move+sharp_gap | both | 32-57-1 | 36.0 | 35.6 | 0.4 | -9.04 | -10.0 | -0.16 | 43.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 53.6 | 13.0 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.3 | -10.3 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.2 | 19.4 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 34.5 | 6.2 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 23-17-1 | 57.5 | 53.9 | 3.6 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 29.4 | 1.5 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.3 | 8.3 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-17 | 56.4 | 55.3 | 1.2 | +0.86 | 2.2 | -0.83 | 30.8 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.5 | 3.8 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-15 | 58.3 | 48.6 | 9.7 | +5.58 | 15.5 | -0.41 | 38.9 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-16 | 44.8 | 48.2 | -3.4 | +0.2 | 0.7 | 0.75 | 51.7 | keep collecting (29/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.3 | 6.5 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 34-24 | 58.6 | 50.8 | 7.8 | +10.85 | 18.7 | 0.3 | 48.3 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.5 | 28.1 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-28 | 59.4 | 59.6 | -0.2 | +0.15 | 0.2 | 0.38 | 44.9 | no edge shown yet |
| money_moving+pin_move | both | 5-7 | 41.7 | 55.1 | -13.5 | -3.19 | -26.6 | -0.3 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 29.4 | 3.9 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 8-13 | 38.1 | 31.0 | 7.1 | +1.86 | 8.9 | 0.11 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 8-13 | 38.1 | 31.0 | 7.1 | +1.86 | 8.9 | 0.11 | 57.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 55.8 | 2.5 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.3 | 29.7 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.2 | 25.3 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 47.3 | 27.7 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 55.5 | -5.5 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.7 | -13.5 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 35.0 | 15.0 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.7 | 7.7 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.4 | -9.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.4 | 70.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.8 | 66.2 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.4 | 70.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.4 | -11.1 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 44.5 | 22.1 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.8 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.8 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 6-5 | 54.5 | 32.4 | 22.1 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| pin_move+pre_move | both | 6-5 | 54.5 | 32.4 | 22.1 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.2 | 27.2 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.3 | 49.7 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 44.5 | 55.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 44.5 | 55.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 44.5 | 55.5 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 48.2 | -10.7 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| pin_move | moneyline | 26-25 | 51.0 | 54.4 | -3.5 | -2.36 | -4.6 | 1.35 | 60.8 | no edge shown yet |
| pin_move | spread | 18-19 | 48.6 | 51.9 | -3.3 | -2.53 | -6.8 | 0.04 | 29.7 | no edge shown yet |
| pin_move | total | 17-20 | 45.9 | 50.1 | -4.2 | -4.52 | -12.2 | 0.38 | 48.6 | no edge shown yet |
| pin_rlm | moneyline | 6-13 | 31.6 | 29.4 | 2.2 | -0.0 | -0.0 | 0.02 | 52.6 | keep collecting (19/30) |
| pin_rlm | total | 2-0 | 100.0 | 45.8 | 54.2 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 18-39-1 | 31.6 | 29.4 | 2.2 | -3.82 | -6.6 | -0.41 | 43.1 | no edge shown yet |
| pre_move | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 12-15 | 44.4 | 46.1 | -1.7 | -4.0 | -14.8 | 0.44 | 48.1 | keep collecting (27/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-37-1 | 50.0 | 50.7 | -0.7 | -2.98 | -4.0 | -0.07 | 26.7 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 54.2 | -54.2 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 47.3 | -9.8 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 79-31-1 | 71.8 | 67.2 | 4.6 | +2.81 | 2.5 | -0.39 | 43.2 | no edge shown yet |
| money_level | spread | 63-46-1 | 57.8 | 52.4 | 5.4 | +11.11 | 10.1 | -0.1 | 26.4 | no edge shown yet |
| money_level | total | 60-52 | 53.6 | 53.1 | 0.4 | +3.14 | 2.8 | -0.32 | 32.1 | no edge shown yet |
| sharp_gap | moneyline | 47-55-1 | 46.1 | 42.3 | 3.7 | -3.39 | -3.3 | -0.19 | 43.7 | no edge shown yet |
| sharp_gap | spread | 58-44 | 56.9 | 51.3 | 5.6 | +8.15 | 8.0 | -0.02 | 31.4 | no edge shown yet |
| sharp_gap | total | 63-44 | 58.9 | 50.4 | 8.5 | +13.5 | 12.6 | 0.2 | 41.1 | no edge shown yet |
| money_moving | moneyline | 8-7 | 53.3 | 48.6 | 4.7 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 18-13 | 58.1 | 50.5 | 7.5 | +3.52 | 11.4 | -0.11 | 29.0 | no edge shown yet |
| money_moving | total | 12-13 | 48.0 | 50.8 | -2.8 | -1.88 | -7.5 | -0.68 | 24.0 | keep collecting (25/30) |
| pin_value | moneyline | 4-18 | 18.2 | 31.3 | -13.1 | -7.02 | -31.9 | 1.61 | 63.6 | keep collecting (22/30) |
| pin_value | spread | 26-14 | 65.0 | 52.5 | 12.5 | +8.81 | 22.0 | 0.1 | 30.0 | no edge shown yet |
| pin_value | total | 19-27 | 41.3 | 49.3 | -8.0 | -10.02 | -21.8 | 0.0 | 34.8 | DROP: below break-even |
| pin_value | tt_away | 25-16 | 61.0 | 50.0 | 10.9 | +5.38 | 13.1 | 0.02 | 31.7 | no edge shown yet |
| pin_value | tt_home | 23-24 | 48.9 | 50.0 | -1.1 | -4.2 | -8.9 | 0.04 | 36.2 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 44.1 | 13.0 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 54.5 | 0.1 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 30.6 | 1.2 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.6 | 4.6 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 29-12 | 70.7 | 61.5 | 9.2 | +3.99 | 9.7 | -0.67 | 39.0 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 29.4 | 1.5 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 30.6 | 3.7 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 18-39-1 | 31.6 | 29.4 | 2.2 | -3.82 | -6.6 | -0.41 | 43.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 31.8 | 9.3 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.7 | 21.0 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-11 | 52.2 | 49.1 | 3.1 | +3.82 | 16.6 | 0.22 | 47.8 | keep collecting (23/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.6 | 29.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.6 | 29.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.7 | 18.6 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 29.4 | -13.6 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 29.4 | 3.9 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 29.4 | 10.6 | -0.12 | -2.4 | -2.62 | 20.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-13 | 31.6 | 29.4 | 2.2 | -0.0 | -0.0 | 0.02 | 52.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-13 | 31.6 | 29.4 | 2.2 | -0.0 | -0.0 | 0.02 | 52.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 35.3 | 21.8 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 29.4 | -20.3 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 29.4 | -21.1 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 29.4 | 13.4 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 29.4 | 10.6 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.4 | -9.4 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 69.1 | -2.4 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.4 | 33.1 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.4 | 70.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.4 | 70.6 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.4 | 70.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.4 | 70.6 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.4 | 70.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-5 | 44.4 | 29.4 | 15.0 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| pin_move+pre_move | moneyline | 4-5 | 44.4 | 29.4 | 15.0 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.9 | 9.8 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.9 | 9.8 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.4 | 70.6 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 35.3 | 7.6 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 70.6 | -20.6 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 29.4 | -29.4 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 47.3 | -9.8 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 48.2 | -10.7 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-15 | 57.1 | 52.3 | 4.8 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.5 | -11.2 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.7 | -4.8 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 47.3 | 2.7 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 46.4 | 3.6 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.1 | 9.4 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-29 | 60.3 | 52.6 | 7.7 | +10.82 | 14.8 | -0.05 | 30.1 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 53.6 | 13.0 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-8 | 68.0 | 52.4 | 15.6 | +6.94 | 27.8 | 0.06 | 32.0 | keep collecting (25/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 55.5 | -5.5 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.3 | 20.1 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.4 | 17.4 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 53.4 | 4.4 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 53.4 | 15.9 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 51.8 | 6.5 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-8 | 50.0 | 52.7 | -2.7 | -0.65 | -4.1 | -0.25 | 31.2 | keep collecting (16/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.7 | 22.3 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-5 | 64.3 | 52.3 | 11.9 | +3.15 | 22.5 | -0.14 | 35.7 | keep collecting (14/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 51.8 | 14.8 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 48.2 | 18.5 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 53.6 | -3.6 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.3 | 4.8 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 55.5 | 0.1 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 55.5 | 19.5 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 55.5 | 0.1 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 47.3 | 27.7 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.5 | -5.5 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.4 | -11.1 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 54.4 | -4.4 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 10-8 | 55.6 | 53.0 | 2.5 | +1.15 | 6.4 | -0.14 | 33.3 | keep collecting (18/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 44.5 | 22.1 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.8 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.8 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 55.5 | 44.5 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 55.5 | 44.5 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 55.5 | -5.5 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 48.2 | 18.5 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 44.5 | -44.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 55.5 | 44.5 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 44.5 | 55.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 44.5 | 55.5 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 44.5 | 55.5 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-11 | 42.1 | 52.9 | -10.7 | -3.77 | -19.9 | -0.58 | 26.3 | keep collecting (19/30) |
| money_level+sharp_gap | total | 40-26 | 60.6 | 52.9 | 7.7 | +10.57 | 16.0 | -0.08 | 34.8 | no edge shown yet |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.4 | 3.0 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.6 | -15.3 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 12-15 | 44.4 | 46.1 | -1.7 | -4.0 | -14.8 | 0.44 | 48.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.7 | -9.0 | -2.56 | -21.4 | 0.17 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 54.2 | -54.2 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-8 | 50.0 | 53.6 | -3.6 | -0.65 | -4.1 | -0.81 | 25.0 | keep collecting (16/30) |
| money_moving+sharp_gap | total | 8-7 | 53.3 | 51.4 | 1.9 | +0.34 | 2.3 | -0.4 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.6 | -15.3 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-7 | 61.1 | 53.2 | 7.9 | +3.06 | 17.0 | -0.06 | 44.4 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 12-5 | 70.6 | 50.7 | 19.9 | +5.88 | 34.6 | 0.88 | 64.7 | keep collecting (17/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 45.8 | 4.2 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 45.8 | 4.2 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 45.8 | 54.2 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 45.8 | 54.2 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 45.8 | 54.2 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 45.8 | 54.2 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-3 | 0.0 | 51.4 | -51.4 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 45-75-1 | 37.5 | 40.6 | -3.1 | -23.01 | -19.0 |  |  | DROP: below break-even |
| pin_move | both | 135-127 | 51.5 | 49.6 | 1.9 | -8.88 | -3.4 |  |  | no edge shown yet |
| money_delta | both | 46-70 | 39.7 | 42.6 | -2.9 | -15.37 | -13.3 |  |  | DROP: below break-even |
| pin_rlm | both | 22-37 | 37.3 | 38.0 | -0.7 | -9.03 | -15.3 |  |  | no edge shown yet |
| pre_move | both | 6-11 | 35.3 | 41.0 | -5.7 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| follow_move | both | 212-201-2 | 51.3 | 50.5 | 0.9 | -16.78 | -4.0 |  |  | no edge shown yet |
| rlm | both | 50-82-1 | 37.9 | 40.8 | -2.9 | -24.46 | -18.4 |  |  | DROP: below break-even |
| rlm_ratio | both | 21-38 | 35.6 | 39.2 | -3.6 | -14.43 | -24.5 |  |  | no edge shown yet |
| money_level | both | 211-143-2 | 59.6 | 57.3 | 2.3 | +10.96 | 3.1 |  |  | no edge shown yet |
| sharp_gap | both | 163-171-2 | 48.8 | 48.6 | 0.2 | -16.38 | -4.9 |  |  | no edge shown yet |
| money_moving | both | 140-172-2 | 44.9 | 49.2 | -4.3 | -41.71 | -13.3 |  |  | DROP: below break-even |
| pin_value | both | 158-146 | 52.0 | 48.3 | 3.7 | +4.27 | 1.4 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.2 | 13.2 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 34.5 | 2.3 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 50-82-1 | 37.9 | 40.8 | -2.9 | -24.46 | -18.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 45-75-1 | 37.5 | 40.6 | -3.1 | -23.01 | -19.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 21-38 | 35.6 | 39.2 | -3.6 | -14.43 | -24.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 75-77-1 | 49.3 | 49.0 | 0.3 | -10.23 | -6.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 39-28 | 58.2 | 52.8 | 5.4 | +6.27 | 9.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 45-73-1 | 38.1 | 40.4 | -2.3 | -21.01 | -17.7 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 21-38 | 35.6 | 39.2 | -3.6 | -14.43 | -24.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 30-49 | 38.0 | 41.7 | -3.8 | -16.99 | -21.5 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 16-31 | 34.0 | 38.3 | -4.2 | -12.98 | -27.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 25-40 | 38.5 | 41.2 | -2.8 | -13.54 | -20.8 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 21-38 | 35.6 | 39.2 | -3.6 | -14.43 | -24.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 99-73-2 | 57.6 | 55.7 | 1.9 | +7.42 | 4.3 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.7 | 10.5 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 6-11 | 35.3 | 41.0 | -5.7 | -3.66 | -21.5 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 84-48-1 | 63.6 | 59.3 | 4.4 | +9.02 | 6.8 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 63.0 | -13.0 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.4 | -12.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 32.8 | 0.1 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 30-22 | 57.7 | 47.5 | 10.2 | +6.76 | 13.0 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm | both | 8-14 | 36.4 | 39.6 | -3.3 | -4.3 | -19.5 |  |  | keep collecting (22/30) |
| pin_value+rlm_quiet | both | 8-14 | 36.4 | 39.6 | -3.3 | -4.3 | -19.5 |  |  | keep collecting (22/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.9 | -1.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 32-36 | 47.1 | 45.5 | 1.6 | -3.96 | -5.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 32.3 | 2.3 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 30.0 | -0.2 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 30.0 | -2.1 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 34.3 | -1.0 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 51.8 | 48.2 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 44.5 | 55.5 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 51.8 | 14.8 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 32.3 | -3.0 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 28-35 | 44.4 | 45.9 | -1.4 | -3.55 | -5.6 |  |  | no edge shown yet |
| money_moving+pre_move | both | 3-5 | 37.5 | 41.1 | -3.6 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| money_moving+sharp_gap | both | 96-112-1 | 46.2 | 48.2 | -2.0 | -16.89 | -8.1 |  |  | no edge shown yet |
| follow_move+money_moving | both | 60-78-2 | 43.5 | 49.6 | -6.1 | -25.92 | -18.5 |  |  | DROP: below break-even |
| money_moving+rlm | both | 26-48-1 | 35.1 | 41.4 | -6.3 | -20.2 | -26.9 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 21-40-1 | 34.4 | 40.9 | -6.5 | -17.75 | -28.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 83-67-1 | 55.3 | 56.8 | -1.4 | -2.49 | -1.6 |  |  | no edge shown yet |
| money_level+pin_move | both | 73-42 | 63.5 | 57.7 | 5.7 | +10.28 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_move | both | 64-70 | 47.8 | 48.8 | -1.1 | -15.47 | -11.5 |  |  | no edge shown yet |
| pin_move+pin_value | both | 33-36 | 47.8 | 45.9 | 1.9 | -3.08 | -4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 72-71 | 50.3 | 48.1 | 2.3 | -7.4 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 32.3 | 0.3 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 29.4 | 13.4 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 29.4 | -3.5 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 29.4 | -0.2 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 19-35 | 35.2 | 42.1 | -7.0 | -15.02 | -27.8 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 20-30 | 40.0 | 38.9 | 1.1 | -8.33 | -16.7 |  |  | no edge shown yet |
| money_delta+money_level | both | 9-9 | 50.0 | 40.5 | 9.5 | +2.29 | 12.7 |  |  | keep collecting (18/30) |
| money_delta+money_moving | both | 43-59 | 42.2 | 42.5 | -0.4 | -7.06 | -6.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 16-21 | 43.2 | 38.8 | 4.5 | -0.34 | -0.9 |  |  | no edge shown yet |
| money_delta+rlm | both | 18-31 | 36.7 | 41.6 | -4.9 | -12.02 | -24.5 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 15-22 | 40.5 | 39.6 | 0.9 | -5.74 | -15.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 39-52 | 42.9 | 42.0 | 0.9 | -3.8 | -4.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 21-29 | 42.0 | 38.9 | 3.1 | -2.35 | -4.7 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 20-30 | 40.0 | 39.5 | 0.5 | -7.75 | -15.5 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 20-30 | 40.0 | 38.9 | 1.1 | -8.33 | -16.7 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 20-30 | 40.0 | 38.9 | 1.1 | -8.33 | -16.7 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 22-37 | 37.3 | 38.0 | -0.7 | -9.03 | -15.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 112-98 | 53.3 | 50.3 | 3.0 | -1.41 | -0.7 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 38-56 | 40.4 | 41.3 | -0.8 | -12.91 | -13.7 |  |  | no edge shown yet |
| money_delta+pin_move | both | 23-33 | 41.1 | 43.0 | -1.9 | -10.48 | -18.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 6-15 | 28.6 | 41.5 | -13.0 | -5.39 | -25.7 |  |  | keep collecting (21/30) |
| money_delta+rlm_quiet | both | 13-24 | 35.1 | 40.9 | -5.8 | -10.57 | -28.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 20-34 | 37.0 | 38.8 | -1.7 | -13.78 | -25.5 |  |  | no edge shown yet |
| pin_move+rlm | both | 42-61 | 40.8 | 41.7 | -0.9 | -14.26 | -13.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 19-28 | 40.4 | 39.5 | 0.9 | -8.78 | -18.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 5-13 | 27.8 | 36.3 | -8.5 | -4.26 | -23.6 |  |  | keep collecting (18/30) |
| pin_rlm+rlm_quiet | both | 16-24 | 40.0 | 37.6 | 2.4 | -5.98 | -15.0 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 4-8 | 33.3 | 38.4 | -5.1 | -4.56 | -38.0 |  |  | keep collecting (12/30) |
| money_delta+pre_move | both | 3-4 | 42.9 | 40.4 | 2.5 | -1.37 | -19.6 |  |  | keep collecting (7/30) |
| money_level+pre_move | both | 2-1 | 66.7 | 44.5 | 22.1 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 34.5 | -1.1 | -1.17 | -38.9 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-35 | 25.5 | 30.3 | -4.8 | -13.33 | -28.4 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-1 | 31.6 | 48.0 | -16.4 | -14.57 | -37.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 21-14 | 60.0 | 46.3 | 13.7 | +4.89 | 14.0 |  |  | no edge shown yet |
| pin_move | moneyline | 40-47 | 46.0 | 48.3 | -2.4 | -15.16 | -17.4 |  |  | no edge shown yet |
| pin_move | spread | 32-46 | 41.0 | 50.4 | -9.4 | -16.52 | -21.2 |  |  | DROP: below break-even |
| pin_move | total | 60-32 | 65.2 | 50.2 | 15.0 | +22.19 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 50.4 | 49.6 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 50.1 | -16.8 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 12-19 | 38.7 | 32.1 | 6.6 | +4.69 | 15.1 |  |  | no edge shown yet |
| money_delta | spread | 17-29 | 37.0 | 46.2 | -9.2 | -13.46 | -29.3 |  |  | DROP: below break-even |
| money_delta | total | 17-22 | 43.6 | 46.7 | -3.1 | -6.6 | -16.9 |  |  | no edge shown yet |
| pin_rlm | moneyline | 7-24 | 22.6 | 30.7 | -8.2 | -9.59 | -30.9 |  |  | no edge shown yet |
| pin_rlm | spread | 4-9 | 30.8 | 46.2 | -15.4 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | keep collecting (15/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.3 | -21.0 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 3-3 | 50.0 | 44.5 | 5.5 | -0.33 | -5.6 |  |  | keep collecting (6/30) |
| pre_move | total | 2-2 | 50.0 | 45.8 | 4.2 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 53-55-1 | 49.1 | 51.1 | -2.1 | -15.01 | -13.8 |  |  | no edge shown yet |
| follow_move | spread | 43-55-1 | 43.9 | 51.0 | -7.1 | -15.16 | -15.3 |  |  | DROP: below break-even |
| follow_move | total | 49-27 | 64.5 | 49.6 | 14.9 | +17.44 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 35-27 | 56.5 | 50.1 | 6.4 | +4.29 | 6.9 |  |  | no edge shown yet |
| follow_move | tt_home | 32-37 | 46.4 | 50.1 | -3.7 | -8.34 | -12.1 |  |  | no edge shown yet |
| rlm | moneyline | 14-38 | 26.9 | 31.0 | -4.1 | -13.43 | -25.8 |  |  | no edge shown yet |
| rlm | spread | 12-28-1 | 30.0 | 48.1 | -18.1 | -16.57 | -40.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 24-16 | 60.0 | 46.3 | 13.7 | +5.54 | 13.9 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-20 | 25.9 | 30.9 | -5.0 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.6 | -27.8 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 11-5 | 68.8 | 45.8 | 22.9 | +4.75 | 29.7 |  |  | keep collecting (16/30) |
| money_level | moneyline | 87-31-1 | 73.7 | 66.1 | 7.7 | +10.64 | 8.9 |  |  | no edge shown yet |
| money_level | spread | 58-59-1 | 49.6 | 52.5 | -2.9 | -6.85 | -5.8 |  |  | no edge shown yet |
| money_level | total | 66-53 | 55.5 | 53.5 | 2.0 | +7.17 | 6.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 48-63-1 | 43.2 | 45.7 | -2.5 | -13.13 | -11.7 |  |  | no edge shown yet |
| sharp_gap | spread | 52-57-1 | 47.7 | 49.5 | -1.8 | -9.55 | -8.7 |  |  | no edge shown yet |
| sharp_gap | total | 63-51 | 55.3 | 50.5 | 4.8 | +6.3 | 5.5 |  |  | no edge shown yet |
| money_moving | moneyline | 46-57-1 | 44.7 | 48.6 | -3.9 | -12.0 | -11.5 |  |  | no edge shown yet |
| money_moving | spread | 38-64-1 | 37.3 | 48.6 | -11.4 | -29.3 | -28.4 |  |  | DROP: below break-even |
| money_moving | total | 56-51 | 52.3 | 50.3 | 2.1 | -0.41 | -0.4 |  |  | no edge shown yet |
| pin_value | moneyline | 8-25 | 24.2 | 30.7 | -6.4 | -5.02 | -15.2 |  |  | no edge shown yet |
| pin_value | spread | 33-21 | 61.1 | 51.8 | 9.3 | +7.98 | 14.8 |  |  | no edge shown yet |
| pin_value | total | 31-25 | 55.4 | 50.3 | 5.1 | +2.14 | 3.8 |  |  | no edge shown yet |
| pin_value | tt_away | 41-38 | 51.9 | 50.0 | 1.9 | -2.13 | -2.7 |  |  | no edge shown yet |
| pin_value | tt_home | 45-37 | 54.9 | 50.0 | 4.9 | +1.3 | 1.6 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.6 | -20.6 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.3 | 26.7 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 30.8 | 3.1 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 50.8 | -0.8 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 39.1 | 31.5 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.3 | -21.0 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.6 | -20.6 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.4 | -12.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 31.3 | 1.6 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 34-17-1 | 66.7 | 62.5 | 4.2 | +4.6 | 8.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 31.1 | 1.6 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 29.4 | 1.0 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 29.4 | -0.8 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 14-38 | 26.9 | 31.0 | -4.1 | -13.43 | -25.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-35 | 25.5 | 30.3 | -4.8 | -13.33 | -28.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-35 | 25.5 | 30.3 | -4.8 | -13.33 | -28.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 29.4 | -7.5 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 2-18 | 10.0 | 31.5 | -21.5 | -12.26 | -61.3 |  |  | keep collecting (20/30) |
| follow_move+money_level | moneyline | 37-14-1 | 72.5 | 68.2 | 4.4 | +0.08 | 0.1 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 21-26-1 | 44.7 | 46.9 | -2.3 | -8.51 | -17.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-31-1 | 41.5 | 49.6 | -8.1 | -13.66 | -25.3 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-22 | 21.4 | 32.4 | -10.9 | -12.31 | -44.0 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | moneyline | 4-19 | 17.4 | 31.2 | -13.8 | -12.21 | -53.1 |  |  | keep collecting (23/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 30.2 | 1.2 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 30.4 | 2.9 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-24 | 40.0 | 46.9 | -6.9 | -13.05 | -32.6 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 4-13 | 23.5 | 31.8 | -8.3 | -2.49 | -14.7 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 31.7 | -9.5 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 29.4 | 13.4 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 29.4 | -3.5 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 29.4 | -0.2 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | moneyline | 6-18 | 25.0 | 31.1 | -6.1 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| follow_move+rlm_ratio | moneyline | 7-20 | 25.9 | 30.9 | -5.0 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 4-3 | 57.1 | 29.4 | 27.7 | +3.94 | 56.3 |  |  | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 12-17 | 41.4 | 32.3 | 9.1 | +6.69 | 23.1 |  |  | keep collecting (29/30) |
| money_delta+pin_rlm | moneyline | 5-14 | 26.3 | 31.6 | -5.3 | -3.36 | -17.7 |  |  | keep collecting (19/30) |
| money_delta+rlm | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| money_delta+rlm_ratio | moneyline | 5-12 | 29.4 | 31.8 | -2.4 | -4.76 | -28.0 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | moneyline | 12-18 | 40.0 | 32.2 | 7.8 | +5.69 | 19.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 34-18-1 | 65.4 | 64.3 | 1.1 | +2.27 | 4.3 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 6-18 | 25.0 | 31.1 | -6.1 | -4.91 | -20.5 |  |  | keep collecting (24/30) |
| money_moving+rlm_ratio | moneyline | 6-16 | 27.3 | 31.3 | -4.0 | -6.31 | -28.7 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | moneyline | 29-43-1 | 40.3 | 45.4 | -5.1 | -8.68 | -11.9 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 6-18 | 25.0 | 31.1 | -6.1 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | moneyline | 6-18 | 25.0 | 31.1 | -6.1 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+sharp_gap | moneyline | 7-24 | 22.6 | 30.7 | -8.2 | -9.59 | -30.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-20 | 25.9 | 30.9 | -5.0 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-21 | 25.0 | 32.4 | -7.4 | -9.99 | -35.7 |  |  | keep collecting (28/30) |
| rlm_ratio+sharp_gap | moneyline | 7-20 | 25.9 | 30.9 | -5.0 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-36 | 50.7 | 50.3 | 0.4 | -7.83 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 32.8 | -16.2 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-13 | 23.5 | 34.3 | -10.7 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+pin_value | moneyline | 1-6 | 14.3 | 29.4 | -15.1 | -0.7 | -10.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-11 | 21.4 | 32.4 | -10.9 | -6.66 | -47.6 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | moneyline | 5-21 | 19.2 | 31.0 | -11.8 | -14.34 | -55.2 |  |  | keep collecting (26/30) |
| pin_move+rlm | moneyline | 11-26 | 29.7 | 31.6 | -1.9 | -7.54 | -20.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-24 | 29.4 | 30.6 | -1.2 | -6.54 | -19.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 5-16 | 23.8 | 31.4 | -7.6 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_move+sharp_gap | moneyline | 13-25 | 34.2 | 42.4 | -8.2 | -15.01 | -39.5 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 1-10 | 9.1 | 29.4 | -20.3 | -4.7 | -42.7 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | moneyline | 5-15 | 25.0 | 29.4 | -4.4 | -6.89 | -34.5 |  |  | keep collecting (20/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 29.4 | -19.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 29.4 | -19.4 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 29.4 | -29.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-17 | 22.7 | 29.4 | -6.7 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | moneyline | 5-18 | 21.7 | 31.2 | -9.5 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 68.2 | 5.4 | -0.23 | -0.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.1 | 23.5 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.4 | -29.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 12-28-1 | 30.0 | 48.1 | -18.1 | -16.57 | -40.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-1 | 31.6 | 48.0 | -16.4 | -14.57 | -37.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.6 | -27.8 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-33 | 42.1 | 50.5 | -8.4 | -10.84 | -19.0 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 21-16 | 56.8 | 52.8 | 4.0 | +2.6 | 7.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-1 | 33.3 | 47.9 | -14.5 | -12.57 | -34.0 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.6 | -27.8 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19 | 26.9 | 47.9 | -21.0 | -12.28 | -47.2 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 46.2 | -23.1 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15 | 31.8 | 47.5 | -15.7 | -8.28 | -37.7 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.6 | -27.8 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-24 | 46.7 | 54.0 | -7.3 | -4.82 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-5 | 68.8 | 54.8 | 14.0 | +4.74 | 29.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 55.5 | -5.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.5 | -5.5 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 25-29-1 | 46.3 | 52.0 | -5.7 | -6.65 | -12.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 51.8 | 48.2 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 15-6 | 71.4 | 52.3 | 19.1 | +7.12 | 33.9 |  |  | keep collecting (21/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 44.5 | 55.5 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 51.8 | 14.8 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.7 | -33.4 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 8-7 | 53.3 | 51.8 | 1.5 | -0.09 | -0.6 |  |  | keep collecting (15/30) |
| follow_move+pin_move | spread | 26-37 | 41.3 | 51.0 | -9.7 | -12.95 | -20.6 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 17-28 | 37.8 | 51.6 | -13.8 | -12.79 | -28.4 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 29-42 | 40.8 | 48.8 | -8.0 | -15.56 | -21.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21 | 30.0 | 48.2 | -18.2 | -12.48 | -41.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 15-26 | 36.6 | 46.4 | -9.8 | -12.24 | -29.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 13-21 | 38.2 | 46.8 | -8.6 | -9.17 | -27.0 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 3-6 | 33.3 | 47.0 | -13.6 | -3.43 | -38.1 |  |  | keep collecting (9/30) |
| money_delta+pre_move | spread | 2-2 | 50.0 | 44.5 | 5.5 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 44.5 | 22.1 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | spread | 2-2 | 50.0 | 44.5 | 5.5 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 3-3 | 50.0 | 44.5 | 5.5 | -0.33 | -5.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-33-1 | 28.3 | 49.8 | -21.5 | -20.84 | -44.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 15-29 | 34.1 | 49.0 | -14.9 | -15.07 | -34.2 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-20-1 | 20.0 | 47.6 | -27.6 | -15.23 | -58.6 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-1 | 22.7 | 47.0 | -24.3 | -12.23 | -53.2 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-22 | 29.0 | 48.4 | -19.4 | -13.48 | -43.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 22-25 | 46.8 | 49.9 | -3.1 | -4.72 | -10.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-16 | 15.8 | 47.4 | -31.6 | -13.1 | -68.9 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.5 | -19.3 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 7-13 | 35.0 | 47.3 | -12.3 | -6.52 | -32.6 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 47.0 | -13.6 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13 | 13.3 | 47.5 | -34.1 | -11.1 | -74.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.7 | -26.7 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 15-19 | 44.1 | 53.2 | -9.1 | -5.46 | -16.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 46.2 | -15.4 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 46.1 | -24.7 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 46.2 | -15.4 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.5 | -19.3 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.5 | -19.3 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.5 | -19.3 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 46.2 | -15.4 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10 | 16.7 | 46.4 | -29.7 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 51.8 | 14.8 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 52.7 | -27.7 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 8-10 | 44.4 | 51.8 | -7.4 | -2.94 | -16.3 |  |  | keep collecting (18/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 55.5 | -5.5 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.3 | -13.3 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 45.8 | -12.4 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 55.5 | -55.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 44.5 | 55.5 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-27 | 59.7 | 53.4 | 6.3 | +9.47 | 14.1 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 45.8 | 54.2 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 15-12 | 55.6 | 50.5 | 5.1 | +1.18 | 4.4 |  |  | keep collecting (27/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 45.8 | 4.2 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-11 | 59.3 | 53.9 | 5.4 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 45.8 | 4.2 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 38-27 | 58.5 | 50.4 | 8.0 | +7.34 | 11.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 32-21 | 60.4 | 53.9 | 6.5 | +8.04 | 15.2 |  |  | no edge shown yet |
| money_level+pin_move | total | 33-14 | 70.2 | 53.5 | 16.8 | +15.97 | 34.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 33-17 | 66.0 | 50.2 | 15.8 | +12.64 | 25.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 16-15 | 51.6 | 50.7 | 0.9 | -0.97 | -3.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 20-11 | 64.5 | 50.4 | 14.1 | +6.66 | 21.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 37-21 | 63.8 | 50.3 | 13.5 | +12.32 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 16-16 | 50.0 | 46.9 | 3.1 | -1.51 | -4.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 14-13 | 51.9 | 46.8 | 5.1 | -0.32 | -1.2 |  |  | keep collecting (27/30) |
| follow_move+money_delta | total | 11-5 | 68.8 | 45.8 | 22.9 | +4.84 | 30.3 |  |  | keep collecting (16/30) |
| follow_move+money_moving | total | 25-14 | 64.1 | 49.5 | 14.6 | +8.58 | 22.0 |  |  | no edge shown yet |
| follow_move+pin_move | total | 46-24 | 65.7 | 49.8 | 16.0 | +17.75 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 13-7 | 65.0 | 50.0 | 15.0 | +4.52 | 22.6 |  |  | keep collecting (20/30) |
| follow_move+rlm | total | 24-16 | 60.0 | 46.3 | 13.7 | +5.54 | 13.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 21-14 | 60.0 | 46.3 | 13.7 | +4.89 | 14.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 11-5 | 68.8 | 45.8 | 22.9 | +4.75 | 29.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 30-18 | 62.5 | 49.3 | 13.2 | +9.12 | 19.0 |  |  | no edge shown yet |
| money_delta+pin_move | total | 12-7 | 63.2 | 46.3 | 16.9 | +3.7 | 19.5 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | total | 8-1 | 88.9 | 45.8 | 43.1 | +6.11 | 67.9 |  |  | keep collecting (9/30) |
| money_delta+pin_value | total | 4-8 | 33.3 | 47.2 | -13.9 | -4.53 | -37.7 |  |  | keep collecting (12/30) |
| money_delta+rlm | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.84 | 38.9 |  |  | keep collecting (15/30) |
| money_delta+rlm_quiet | total | 8-3 | 72.7 | 45.8 | 26.9 | +4.19 | 38.1 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | total | 8-2 | 80.0 | 45.8 | 34.2 | +5.11 | 51.1 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | total | 11-2 | 84.6 | 45.8 | 38.8 | +7.75 | 59.6 |  |  | keep collecting (13/30) |
| money_moving+rlm | total | 15-6 | 71.4 | 46.2 | 25.2 | +7.34 | 35.0 |  |  | keep collecting (21/30) |
| money_moving+rlm_quiet | total | 12-4 | 75.0 | 46.4 | 28.6 | +6.69 | 41.8 |  |  | keep collecting (16/30) |
| money_moving+rlm_ratio | total | 11-3 | 78.6 | 45.8 | 32.7 | +6.75 | 48.2 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 22-13 | 62.9 | 46.3 | 16.5 | +6.76 | 19.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 19-11 | 63.3 | 46.4 | 16.9 | +6.11 | 20.4 |  |  | no edge shown yet |
| pin_move+rlm_ratio | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | keep collecting (15/30) |
| pin_rlm+pin_value | total | 4-1 | 80.0 | 45.8 | 34.2 | +2.44 | 48.9 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 8-3 | 72.7 | 45.8 | 26.9 | +4.1 | 37.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 11-4 | 73.3 | 45.8 | 27.5 | +5.75 | 38.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 6-4 | 60.0 | 46.7 | 13.3 | +1.23 | 12.3 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | total | 6-4 | 60.0 | 46.7 | 13.3 | +1.23 | 12.3 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | total | 4-1 | 80.0 | 45.8 | 34.2 | +2.44 | 48.9 |  |  | keep collecting (5/30) |
| rlm+rlm_quiet | total | 21-14 | 60.0 | 46.3 | 13.7 | +4.89 | 14.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 11-5 | 68.8 | 45.8 | 22.9 | +4.75 | 29.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 16-9 | 64.0 | 45.8 | 18.2 | +5.29 | 21.1 |  |  | keep collecting (25/30) |
| rlm_quiet+rlm_ratio | total | 8-4 | 66.7 | 45.8 | 20.8 | +3.1 | 25.8 |  |  | keep collecting (12/30) |
| rlm_quiet+sharp_gap | total | 13-7 | 65.0 | 45.8 | 19.2 | +4.64 | 23.2 |  |  | keep collecting (20/30) |
| rlm_ratio+sharp_gap | total | 11-5 | 68.8 | 45.8 | 22.9 | +4.75 | 29.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 26-10 | 72.2 | 53.2 | 19.0 | +13.77 | 38.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 45.8 | 54.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 45.8 | 54.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 45.8 | 54.2 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 45.8 | 54.2 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 50.4 | 49.6 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 50.4 | 49.6 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 50.4 | -0.4 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.1 | 49.9 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 45-75-1 | 37.5 | -3.1 | -19.0 |  |
| rlm_quiet | close | pin $10-50k | 17-17 | 50.0 | 5.4 | -5.2 |  |
| rlm_quiet | close | pin $50k+ | 28-58-1 | 32.6 | -6.4 | -24.4 |  |
| pin_move | close | 40k+ bets | 135-127 | 51.5 | 1.9 | -3.4 |  |
| pin_move | close | pin $10-50k | 51-31 | 62.2 | 11.7 | 16.2 |  |
| pin_move | close | pin $50k+ | 81-94 | 46.3 | -2.9 | -13.0 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 9.7 | 12.3 |  |
| money_delta | close | 40k+ bets | 46-70 | 39.7 | -2.9 | -13.3 |  |
| money_delta | close | pin $10-50k | 14-21 | 40.0 | -6.3 | -23.9 |  |
| money_delta | close | pin $50k+ | 32-49 | 39.5 | -1.5 | -8.6 |  |
| pin_rlm | close | 40k+ bets | 22-37 | 37.3 | -0.7 | -15.3 |  |
| pin_rlm | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_rlm | close | pin $50k+ | 12-32 | 27.3 | -8.4 | -29.2 |  |
| pre_move | close | 40k+ bets | 6-11 | 35.3 | -5.7 | -21.5 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -2.5 | -24.5 |  |
| pre_move | close | pin $50k+ | 4-8 | 33.3 | -7.1 | -20.3 |  |
| follow_move | close | 40k+ bets | 212-201-2 | 51.3 | 0.9 | -4.0 |  |
| follow_move | close | pin $10-50k | 44-28 | 61.1 | 11.5 | 13.0 |  |
| follow_move | close | pin $50k+ | 101-109-2 | 48.1 | -2.9 | -10.4 |  |
| follow_move | close | pin limit <$10k | 67-64 | 51.1 | 1.1 | -3.1 |  |
| rlm | close | 40k+ bets | 50-82-1 | 37.9 | -2.9 | -18.4 |  |
| rlm | close | pin $10-50k | 20-19 | 51.3 | 6.5 | -2.8 |  |
| rlm | close | pin $50k+ | 30-63-1 | 32.3 | -6.9 | -24.8 |  |
| rlm_ratio | close | 40k+ bets | 21-38 | 35.6 | -3.6 | -24.5 |  |
| rlm_ratio | close | pin $10-50k | 10-6 | 62.5 | 17.7 | 17.7 |  |
| rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.6 | -40.2 |  |
| money_level | close | 40k+ bets | 211-143-2 | 59.6 | 2.3 | 3.1 |  |
| money_level | close | pin $10-50k | 66-46 | 58.9 | 4.2 | 7.8 |  |
| money_level | close | pin $50k+ | 145-97-2 | 59.9 | 1.4 | 0.9 |  |
| sharp_gap | close | 40k+ bets | 163-171-2 | 48.8 | 0.2 | -4.9 |  |
| sharp_gap | close | pin $10-50k | 58-49 | 54.2 | 3.6 | 1.7 |  |
| sharp_gap | close | pin $50k+ | 105-122-2 | 46.3 | -1.4 | -8.0 |  |
| money_moving | close | 40k+ bets | 140-172-2 | 44.9 | -4.3 | -13.3 |  |
| money_moving | close | pin $10-50k | 49-51 | 49.0 | -1.1 | -8.5 |  |
| money_moving | close | pin $50k+ | 91-121-2 | 42.9 | -5.8 | -15.5 |  |
| pin_value | close | 40k+ bets | 158-146 | 52.0 | 3.7 | 1.4 |  |
| pin_value | close | pin $10-50k | 28-25 | 52.8 | 3.7 | -0.9 |  |
| pin_value | close | pin $50k+ | 44-46 | 48.9 | 4.2 | 6.2 |  |
| pin_value | close | pin limit <$10k | 86-75 | 53.4 | 3.4 | -0.5 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 13.2 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 13.2 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 2.3 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.1 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 3.8 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 50-82-1 | 37.9 | -2.9 | -18.4 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 45-75-1 | 37.5 | -3.1 | -19.0 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 21-38 | 35.6 | -3.6 | -24.5 |  |
| follow_move+sharp_gap | close | 40k+ bets | 75-77-1 | 49.3 | 0.3 | -6.7 |  |
| money_level+pin_value | close | 40k+ bets | 39-28 | 58.2 | 5.4 | 9.4 |  |
| rlm+rlm_quiet | close | 40k+ bets | 45-73-1 | 38.1 | -2.3 | -17.7 |  |
| rlm+rlm_ratio | close | 40k+ bets | 21-38 | 35.6 | -3.6 | -24.5 |  |
| rlm+sharp_gap | close | 40k+ bets | 30-49 | 38.0 | -3.8 | -21.5 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 16-31 | 34.0 | -4.2 | -27.6 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 25-40 | 38.5 | -2.8 | -20.8 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 21-38 | 35.6 | -3.6 | -24.5 |  |
| money_level+sharp_gap | close | 40k+ bets | 99-73-2 | 57.6 | 1.9 | 4.3 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.5 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 6-11 | 35.3 | -5.7 | -21.5 |  |
| follow_move+money_level | close | 40k+ bets | 84-48-1 | 63.6 | 4.4 | 6.8 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -13.0 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.7 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | 0.1 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 30-22 | 57.7 | 10.2 | 13.0 |  |
| pin_value+rlm | close | 40k+ bets | 8-14 | 36.4 | -3.3 | -19.5 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 8-14 | 36.4 | -3.3 | -19.5 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.6 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 32-36 | 47.1 | 1.6 | -5.8 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 2.3 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -0.2 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -2.1 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | -1.0 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 48.2 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 55.5 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.8 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -3.0 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 28-35 | 44.4 | -1.4 | -5.6 |  |
| money_moving+pre_move | close | 40k+ bets | 3-5 | 37.5 | -3.6 | -29.6 |  |
| money_moving+sharp_gap | close | 40k+ bets | 96-112-1 | 46.2 | -2.0 | -8.1 |  |
| follow_move+money_moving | close | 40k+ bets | 60-78-2 | 43.5 | -6.1 | -18.5 |  |
| money_moving+rlm | close | 40k+ bets | 26-48-1 | 35.1 | -6.3 | -26.9 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 21-40-1 | 34.4 | -6.5 | -28.6 |  |
| money_level+money_moving | close | 40k+ bets | 83-67-1 | 55.3 | -1.4 | -1.6 |  |
| money_level+pin_move | close | 40k+ bets | 73-42 | 63.5 | 5.7 | 8.9 |  |
| money_moving+pin_move | close | 40k+ bets | 64-70 | 47.8 | -1.1 | -11.5 |  |
| pin_move+pin_value | close | 40k+ bets | 33-36 | 47.8 | 1.9 | -4.5 |  |
| pin_move+sharp_gap | close | 40k+ bets | 72-71 | 50.3 | 2.3 | -5.2 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 0.3 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 13.4 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -3.5 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -0.2 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 19-35 | 35.2 | -7.0 | -27.8 |  |
| follow_move+pin_rlm | close | 40k+ bets | 20-30 | 40.0 | 1.1 | -16.7 |  |
| money_delta+money_level | close | 40k+ bets | 9-9 | 50.0 | 9.5 | 12.7 |  |
| money_delta+money_moving | close | 40k+ bets | 43-59 | 42.2 | -0.4 | -6.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 16-21 | 43.2 | 4.5 | -0.9 |  |
| money_delta+rlm | close | 40k+ bets | 18-31 | 36.7 | -4.9 | -24.5 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 15-22 | 40.5 | 0.9 | -15.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 39-52 | 42.9 | 0.9 | -4.2 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 21-29 | 42.0 | 3.1 | -4.7 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 20-30 | 40.0 | 0.5 | -15.5 |  |
| pin_rlm+rlm | close | 40k+ bets | 20-30 | 40.0 | 1.1 | -16.7 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 20-30 | 40.0 | 1.1 | -16.7 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 22-37 | 37.3 | -0.7 | -15.3 |  |
| follow_move+pin_move | close | 40k+ bets | 112-98 | 53.3 | 3.0 | -0.7 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 38-56 | 40.4 | -0.8 | -13.7 |  |
| money_delta+pin_move | close | 40k+ bets | 23-33 | 41.1 | -1.9 | -18.7 |  |
| money_delta+pin_value | close | 40k+ bets | 6-15 | 28.6 | -13.0 | -25.7 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 13-24 | 35.1 | -5.8 | -28.6 |  |
| pin_move+pin_rlm | close | 40k+ bets | 20-34 | 37.0 | -1.7 | -25.5 |  |
| pin_move+rlm | close | 40k+ bets | 42-61 | 40.8 | -0.9 | -13.8 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 19-28 | 40.4 | 0.9 | -18.7 |  |
| pin_rlm+pin_value | close | 40k+ bets | 5-13 | 27.8 | -8.5 | -23.6 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 16-24 | 40.0 | 2.4 | -15.0 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 4-8 | 33.3 | -5.1 | -38.0 |  |
| money_delta+pre_move | close | 40k+ bets | 3-4 | 42.9 | 2.5 | -19.6 |  |
| money_level+pre_move | close | 40k+ bets | 2-1 | 66.7 | 22.1 | 23.4 |  |
| pin_move+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.1 | -38.9 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.4 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -55.5 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 6.9 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 54.2 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 15-14 | 51.7 | 2.7 | -2.8 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -2.5 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-9 | 62.5 | 8.7 | 17.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.4 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 20.4 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 27-18 | 60.0 | 10.3 | 11.6 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -7.0 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 33-29 | 53.2 | 3.1 | 0.6 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.4 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.7 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 22-16 | 57.9 | 8.6 | 7.3 |  |
| follow_move+rlm | close | pin $10-50k | 20-19 | 51.3 | 6.5 | -2.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 17-17 | 50.0 | 5.4 | -5.2 |  |
| money_moving+rlm | close | pin $10-50k | 14-8 | 63.6 | 18.9 | 20.2 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 11-6 | 64.7 | 20.3 | 22.3 |  |
| rlm+rlm_quiet | close | pin $10-50k | 17-17 | 50.0 | 5.4 | -5.2 |  |
| money_level+money_moving | close | pin $10-50k | 29-19 | 60.4 | 5.4 | 11.6 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 16.0 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 28-18 | 60.9 | 10.3 | 13.2 |  |
| money_moving+pin_value | close | pin $10-50k | 13-14 | 48.1 | -2.0 | -9.6 |  |
| pin_move+pin_value | close | pin $10-50k | 18-11 | 62.1 | 12.5 | 17.0 |  |
| pin_move+sharp_gap | close | pin $10-50k | 31-21 | 59.6 | 9.5 | 12.5 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 13-17 | 43.3 | -3.1 | -17.6 |  |
| money_delta+sharp_gap | close | pin $10-50k | 12-13 | 48.0 | 1.8 | -8.9 |  |
| follow_move+money_delta | close | pin $10-50k | 10-6 | 62.5 | 17.7 | 18.3 |  |
| follow_move+pin_move | close | pin $10-50k | 40-23 | 63.5 | 13.3 | 18.4 |  |
| follow_move+pin_rlm | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| follow_move+pin_value | close | pin $10-50k | 12-7 | 63.2 | 14.7 | 19.2 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 10-6 | 62.5 | 17.7 | 17.7 |  |
| money_delta+pin_move | close | pin $10-50k | 10-8 | 55.6 | 10.2 | 5.2 |  |
| money_delta+pin_rlm | close | pin $10-50k | 7-2 | 77.8 | 33.8 | 46.7 |  |
| money_delta+pin_value | close | pin $10-50k | 3-9 | 25.0 | -20.9 | -53.2 |  |
| money_delta+rlm | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 26.2 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 7-4 | 63.6 | 19.3 | 20.7 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 7-3 | 70.0 | 25.8 | 32.0 |  |
| money_moving+pin_rlm | close | pin $10-50k | 10-3 | 76.9 | 32.4 | 44.9 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 10-4 | 71.4 | 26.8 | 34.6 |  |
| pin_move+pin_rlm | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_move+rlm | close | pin $10-50k | 18-14 | 56.2 | 10.7 | 6.6 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 15-12 | 55.6 | 10.0 | 5.4 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_rlm+pin_value | close | pin $10-50k | 4-2 | 66.7 | 23.6 | 24.1 |  |
| pin_rlm+rlm | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 7-4 | 63.6 | 19.3 | 19.9 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 10-5 | 66.7 | 21.9 | 25.6 |  |
| pin_value+rlm | close | pin $10-50k | 6-5 | 54.5 | 9.4 | 2.1 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 6-5 | 54.5 | 9.4 | 2.1 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.6 | 24.1 |  |
| rlm+rlm_ratio | close | pin $10-50k | 10-6 | 62.5 | 17.7 | 17.7 |  |
| rlm+sharp_gap | close | pin $10-50k | 14-10 | 58.3 | 13.2 | 10.1 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 7-5 | 58.3 | 13.9 | 9.9 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 11-8 | 57.9 | 12.9 | 9.4 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 10-6 | 62.5 | 17.7 | 17.7 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 54.2 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 54.2 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 54.2 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 54.2 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 30-63-1 | 32.3 | -6.9 | -24.8 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 28-58-1 | 32.6 | -6.4 | -24.4 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.6 | -40.2 |  |
| follow_move+sharp_gap | close | pin $50k+ | 48-59-1 | 44.9 | -3.9 | -14.3 |  |
| money_level+pin_value | close | pin $50k+ | 24-19 | 55.8 | 3.6 | 4.7 |  |
| rlm+rlm_quiet | close | pin $50k+ | 28-56-1 | 33.3 | -5.4 | -22.7 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.6 | -40.2 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-39 | 29.1 | -11.2 | -35.3 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-26 | 25.7 | -10.4 | -40.5 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-32 | 30.4 | -9.2 | -33.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-32 | 25.6 | -11.6 | -40.2 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.9 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 4-8 | 33.3 | -7.1 | -20.3 |  |
| follow_move+money_level | close | pin $50k+ | 59-40-1 | 59.6 | -1.0 | -3.3 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -13.0 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.4 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 0.9 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 14-15 | 48.3 | 1.7 | -1.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -16.0 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -16.0 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 61-49-2 | 55.5 | -0.9 | -1.3 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 3.6 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 1.1 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -0.8 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 1.2 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.4 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 17-22 | 43.6 | 0.8 | -8.0 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 48.2 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 55.5 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.8 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -1.6 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 15-21 | 41.7 | -1.0 | -2.7 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 0.9 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 36-52 | 40.9 | -7.0 | -24.5 |  |
| pin_move+pin_value | close | pin $50k+ | 14-24 | 36.8 | -6.0 | -20.8 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 15.0 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -2.5 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 1.0 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-29 | 23.7 | -17.3 | -47.2 |  |
| follow_move+money_moving | close | pin $50k+ | 38-62-2 | 38.0 | -11.7 | -28.1 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-25 | 28.6 | -7.9 | -34.8 |  |
| money_delta+money_level | close | pin $50k+ | 7-9 | 43.8 | 4.5 | 3.2 |  |
| money_delta+money_moving | close | pin $50k+ | 30-42 | 41.7 | 0.8 | -2.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 9-19 | 32.1 | -5.0 | -16.2 |  |
| money_delta+rlm | close | pin $50k+ | 8-26 | 23.5 | -16.7 | -46.9 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-19 | 29.6 | -8.3 | -33.1 |  |
| money_delta+sharp_gap | close | pin $50k+ | 27-39 | 40.9 | 0.6 | -2.4 |  |
| money_level+money_moving | close | pin $50k+ | 54-48-1 | 52.9 | -4.7 | -7.8 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.7 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 11-26 | 29.7 | -7.1 | -22.1 |  |
| money_moving+rlm | close | pin $50k+ | 12-40-1 | 23.1 | -17.0 | -46.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -9.7 | -35.0 |  |
| money_moving+sharp_gap | close | pin $50k+ | 63-83-1 | 43.2 | -4.2 | -11.8 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-25 | 28.6 | -7.9 | -34.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -7.9 | -34.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 12-32 | 27.3 | -8.4 | -29.2 |  |
| follow_move+pin_move | close | pin $50k+ | 69-74 | 48.3 | -2.1 | -10.2 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 23-44 | 34.3 | -5.2 | -21.5 |  |
| money_delta+pin_move | close | pin $50k+ | 13-25 | 34.2 | -7.6 | -30.0 |  |
| money_delta+pin_value | close | pin $50k+ | 3-6 | 33.3 | -2.5 | 11.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-20 | 23.1 | -16.4 | -49.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-34-1 | 22.7 | -16.8 | -47.9 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-29 | 25.6 | -10.8 | -45.2 |  |
| pin_move+rlm | close | pin $50k+ | 24-47 | 33.8 | -6.1 | -23.1 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-23 | 28.1 | -9.0 | -39.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 41-50 | 45.1 | -1.8 | -15.3 |  |
| pin_rlm+pin_value | close | pin $50k+ | 1-11 | 8.3 | -24.5 | -47.5 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-20 | 31.0 | -4.0 | -28.2 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -33.8 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 2-4 | 33.3 | -6.2 | -38.3 |  |
| money_level+pre_move | close | pin $50k+ | 2-1 | 66.7 | 22.1 | 23.4 |  |
| money_moving+pre_move | close | pin $50k+ | 2-3 | 40.0 | -1.5 | -25.9 |  |
| money_level+pin_move | close | pin $50k+ | 44-30 | 59.5 | 0.1 | -3.1 |  |
| pin_move+pre_move | close | pin $50k+ | 1-2 | 33.3 | -1.1 | -38.9 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.4 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -55.5 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 24.6 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 4-0 | 100.0 | 49.8 | 86.4 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.0 | -28.5 | 0.31 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.5 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 61-64 | 48.8 | -3.6 | -7.5 | 0.68 |
| pin_move | early | pin $10-50k | 20-26 | 43.5 | -8.1 | -22.6 | 0.21 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.6 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 41-37 | 52.6 | -0.1 | 2.5 | 0.89 |
| pin_rlm | early | <10k bets | 8-13 | 38.1 | 7.1 | 8.9 | 0.11 |
| pin_rlm | early | pin $10-50k | 2-6 | 25.0 | -4.4 | -34.0 | 0.5 |
| pin_rlm | early | pin limit <$10k | 6-7 | 46.2 | 14.2 | 35.2 | -0.12 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.6 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.8 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 31-55-1 | 36.0 | 0.4 | -9.8 | -0.17 |
| pre_move | early | pin $10-50k | 9-17 | 34.6 | 1.4 | -13.9 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.4 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 21-32-1 | 39.6 | 3.0 | 0.5 | 0.15 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 5.5 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-38-1 | 48.6 | -2.2 | -6.8 | -0.14 |
| follow_move | early | pin $10-50k | 21-22 | 48.8 | -2.3 | -6.6 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.5 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.0 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -9.1 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.9 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.3 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.3 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.5 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.9 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.6 | -19.9 | -0.06 |
| money_level | early | <10k bets | 195-122-2 | 61.5 | 4.0 | 6.1 | -0.27 |
| money_level | early | pin $10-50k | 59-52 | 53.2 | -2.9 | -6.3 | -0.1 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.8 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 114-66-2 | 63.3 | 5.2 | 8.0 | -0.53 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.7 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.3 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 161-135-1 | 54.4 | 6.6 | 7.0 | -0.01 |
| sharp_gap | early | pin $10-50k | 51-54 | 48.6 | 0.8 | -5.3 | -0.36 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.8 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 95-71-1 | 57.2 | 9.5 | 13.8 | 0.13 |
| money_moving | early | <10k bets | 38-33 | 53.5 | 3.3 | 2.1 | -0.46 |
| money_moving | early | pin $10-50k | 18-13 | 58.1 | 8.4 | 15.0 | -0.06 |
| money_moving | early | pin limit <$10k | 16-17 | 48.5 | -2.9 | -11.5 | -0.8 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.5 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.9 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 92-95 | 49.2 | 1.0 | -3.9 | 0.23 |
| pin_value | early | pin $10-50k | 19-16 | 54.3 | 3.7 | 9.8 | 0.09 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 51.8 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 75-83 | 47.5 | -0.2 | -8.2 | 0.25 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.3 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 10.2 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.0 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 16.8 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 1.3 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 1.0 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.1 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 0.8 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -4.8 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.6 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.6 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 5.5 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -54.2 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.3 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.6 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.5 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.8 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -45.8 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.5 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 2.6 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.3 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.6 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 18-14 | 56.2 | 3.5 | 8.4 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-17 | 56.4 | 1.2 | 2.2 | -0.83 |
| money_level+pin_value | early | <10k bets | 25-19 | 56.8 | 4.3 | 7.3 | -0.19 |
| money_level+sharp_gap | early | <10k bets | 109-62 | 63.7 | 9.2 | 16.4 | -0.21 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.8 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-15 | 58.3 | 9.7 | 15.5 | -0.41 |
| pin_value+sharp_gap | early | <10k bets | 27-28 | 49.1 | 2.8 | -1.3 | 0.38 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -23.9 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.4 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -9.1 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.0 | -28.5 | 0.31 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.5 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-16 | 44.8 | -3.4 | 0.7 | 0.75 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.5 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 6.2 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 34-24 | 58.6 | 7.8 | 18.7 | 0.3 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.5 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.1 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-5 | 50.0 | 10.8 | 5.3 | -1.21 |
| pre_move+sharp_gap | early | <10k bets | 31-55-1 | 36.0 | 0.4 | -9.8 | -0.17 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -7.9 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-28 | 59.4 | -0.2 | 0.2 | 0.38 |
| money_moving+pin_move | early | <10k bets | 5-7 | 41.7 | -13.5 | -26.6 | -0.3 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 3.9 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 0.8 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 8-13 | 38.1 | 7.1 | 8.9 | 0.11 |
| pin_rlm+sharp_gap | early | <10k bets | 8-13 | 38.1 | 7.1 | 8.9 | 0.11 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 2.5 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.7 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.3 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 27.7 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -5.5 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.5 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 15.0 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 7.7 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.4 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.6 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.2 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.6 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.3 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.3 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 1.8 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.3 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -11.1 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 22.1 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 6-5 | 54.5 | 22.1 | 59.8 | 0.57 |
| pin_move+pre_move | early | <10k bets | 6-5 | 54.5 | 22.1 | 59.8 | 0.57 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 27.2 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.7 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 55.5 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.5 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.5 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -55.5 | -100.0 | 0.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 5.0 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 34-32 | 51.5 | -1.4 | -4.4 | -0.35 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.9 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.2 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-17 | 34.6 | 1.4 | -13.9 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 7.4 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 6.4 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -4.0 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.8 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 20.9 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 11-9 | 55.0 | 1.7 | 4.9 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-8 | 42.9 | -12.4 | -22.9 | -0.29 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.5 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 11.5 | 22.4 | 0.16 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.4 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.3 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -0.8 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.9 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.5 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.9 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -2.2 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 26.1 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 12.4 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 51.8 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -5.5 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.3 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.0 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.6 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.1 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 25.4 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -0.8 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.6 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 20.6 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-6 | 25.0 | -4.4 | -34.0 | 0.5 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-6 | 25.0 | -4.4 | -34.0 | 0.5 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -8.6 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -0.7 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.6 | -17.6 | -0.86 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -5.5 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 6.2 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 51.1 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.6 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-3 | 0.0 | -29.4 | -100.0 | -0.43 |
| pin_move+pre_move | early | pin $10-50k | 0-3 | 0.0 | -29.4 | -100.0 | -0.43 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -34.5 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 55.5 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.4 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.5 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 55.5 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -55.5 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.5 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.5 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.5 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.4 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 44.5 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.4 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.4 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.6 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.6 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 14-12 | 53.8 | 1.5 | 1.7 | -0.37 |
| money_level+sharp_gap | early | pin limit <$10k | 63-29 | 68.5 | 13.1 | 24.1 | -0.32 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.5 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.4 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.4 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.3 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.7 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-11 | 42.1 | -4.9 | 5.3 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.1 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 4.3 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 13-9 | 59.1 | 3.8 | 6.3 | -1.35 |
| pin_move+sharp_gap | early | pin limit <$10k | 25-12 | 67.6 | 16.6 | 41.5 | 0.79 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.9 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.0 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.9 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.5 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 21-32-1 | 39.6 | 3.0 | 0.5 | 0.15 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.8 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-9 | 50.0 | -0.0 | -6.7 | -0.91 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.0 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | 0.6 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 6-7 | 46.2 | 14.2 | 35.2 | -0.12 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 6-7 | 46.2 | 14.2 | 35.2 | -0.12 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -8.2 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.3 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 32.2 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -16.7 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.7 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.4 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-13 | 67.5 | 6.6 | 11.9 | 0.44 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.4 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -16.6 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -55.5 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -27.7 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -27.7 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 6-2 | 75.0 | 41.5 | 119.8 | 0.95 |
| pin_move+pre_move | early | pin limit <$10k | 6-2 | 75.0 | 41.5 | 119.8 | 0.95 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 1.1 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 48.2 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 44.5 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.6 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-3 | 0.0 | -51.4 | -100.0 | -1.0 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.6 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.6 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.5 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.5 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.5 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.5 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 55.5 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 55.5 | 92.6 | 0.5 |
