# NFL scorecard

Generated 2026-12-26 02:35 UTC. 119 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 76 on or after it (forward).**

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
this sample ran **55.1% favourites** (n=118)
**54.6% overs** (n=119) and **70.3% moneyline favourites** (n=118) and **50.0% team-total overs** (n=238).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=76 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | both | 47-48 | 49.5 | 50.5 | -1.1 | -2.84 | -3.0 | 0.57 | 46.3 | no edge shown yet |
| pin_rlm | both | 7-8 | 46.7 | 36.0 | 10.7 | +5.78 | 38.5 | 0.46 | 53.3 | keep collecting (15/30) |
| pre_move | both | 24-40-1 | 37.5 | 38.3 | -0.8 | -1.44 | -2.2 | -0.11 | 43.1 | no edge shown yet |
| follow_move | both | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 50.4 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 131-94-2 | 58.2 | 55.5 | 2.7 | +1.06 | 0.5 | -0.23 | 37.4 | no edge shown yet |
| sharp_gap | both | 108-99-1 | 52.2 | 47.7 | 4.5 | +10.28 | 4.9 | -0.01 | 41.3 | no edge shown yet |
| money_moving | both | 23-22 | 51.1 | 49.9 | 1.2 | +0.1 | 0.2 | -0.66 | 31.1 | no edge shown yet |
| pin_value | both | 61-73 | 45.5 | 48.0 | -2.5 | -12.36 | -9.2 | 0.24 | 39.6 | no edge shown yet |
| book_lag | both | 12-8 | 60.0 | 48.2 | 11.8 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 37.8 | -0.3 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 44.9 | 13.0 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 39.6 | -6.3 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 37.5 | 1.5 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 50.4 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 15-17 | 46.9 | 50.9 | -4.1 | -3.78 | -11.8 | -0.25 | 34.4 | no edge shown yet |
| money_level+sharp_gap | both | 67-45 | 59.8 | 53.0 | 6.9 | +11.0 | 9.8 | -0.17 | 39.3 | no edge shown yet |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 45.8 | -7.3 | -7.47 | -19.1 | 0.26 | 43.6 | no edge shown yet |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 50.4 | -6.7 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 28-25 | 52.8 | 55.7 | -2.8 | -5.41 | -10.2 | 0.07 | 41.5 | no edge shown yet |
| pre_move+sharp_gap | both | 24-40-1 | 37.5 | 38.3 | -0.8 | -1.44 | -2.2 | -0.11 | 43.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 34.7 | -3.0 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.4 | -18.0 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 49.6 | 4.6 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 49.7 | -6.8 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 9-9 | 50.0 | 49.7 | 0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 25-20 | 55.6 | 49.4 | 6.1 | +7.64 | 17.0 | 0.18 | 46.7 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 51.1 | 8.9 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 52.8 | 27.2 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 49.3 | -16.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 49.6 | 0.4 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 50.4 | -10.4 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.7 | -0.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 50.2 | -16.9 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 6-3 | 66.7 | 36.9 | 29.8 | +8.58 | 95.3 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 6-3 | 66.7 | 36.9 | 29.8 | +8.58 | 95.3 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_rlm+pre_move | both | 7-8 | 46.7 | 36.0 | 10.7 | +5.78 | 38.5 | 0.46 | 53.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-8 | 46.7 | 36.0 | 10.7 | +5.78 | 38.5 | 0.46 | 53.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 34.7 | 3.8 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 34.7 | -9.7 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 36.8 | 34.7 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 37.6 | 62.4 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.0 | 28.7 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 45.7 | 54.3 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-13 | 43.5 | 46.8 | -3.3 | +0.55 | 2.4 | 0.73 | 47.8 | keep collecting (23/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 38.8 | 5.6 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 49.3 | 50.7 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-12 | 50.0 | 52.8 | -2.8 | -1.71 | -7.1 | -1.01 | 33.3 | keep collecting (24/30) |
| money_moving+sharp_gap | both | 14-10 | 58.3 | 48.4 | 9.9 | +4.42 | 18.4 | -0.54 | 45.8 | keep collecting (24/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 49.8 | 12.7 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-7 | 36.4 | 53.0 | -16.7 | -4.14 | -37.7 | -0.15 | 36.4 | keep collecting (11/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 49.1 | -11.6 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 39.0 | 3.8 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-2 | 60.0 | 37.6 | 22.4 | +1.75 | 35.0 | -0.5 | 20.0 | keep collecting (5/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.7 | -6.4 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 34.7 | 65.3 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | moneyline | 19-18 | 51.4 | 51.2 | 0.1 | +1.58 | 4.3 | 1.27 | 62.2 | no edge shown yet |
| pin_move | spread | 14-16 | 46.7 | 49.8 | -3.2 | -3.21 | -10.7 | 0.08 | 30.0 | no edge shown yet |
| pin_move | total | 14-14 | 50.0 | 50.4 | -0.4 | -1.21 | -4.3 | 0.18 | 42.9 | keep collecting (28/30) |
| pin_rlm | moneyline | 5-8 | 38.5 | 34.7 | 3.8 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 14-28-1 | 33.3 | 34.7 | -1.3 | +1.42 | 3.3 | -0.44 | 37.2 | no edge shown yet |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 9-11 | 45.0 | 44.7 | 0.3 | -2.73 | -13.6 | 0.65 | 60.0 | keep collecting (20/30) |
| follow_move | spread | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | spread | 8-10 | 44.4 | 50.4 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 51-24-1 | 68.0 | 62.5 | 5.5 | -1.88 | -2.5 | -0.27 | 46.1 | no edge shown yet |
| money_level | spread | 39-35-1 | 52.7 | 49.7 | 3.0 | -0.04 | -0.0 | -0.09 | 30.7 | no edge shown yet |
| money_level | total | 41-35 | 53.9 | 54.4 | -0.5 | +2.97 | 3.9 | -0.34 | 35.5 | no edge shown yet |
| sharp_gap | moneyline | 30-38-1 | 44.1 | 43.2 | 0.9 | +0.66 | 1.0 | -0.4 | 40.6 | no edge shown yet |
| sharp_gap | spread | 36-30 | 54.5 | 49.9 | 4.7 | +2.11 | 3.2 | -0.08 | 34.8 | no edge shown yet |
| sharp_gap | total | 42-31 | 57.5 | 49.9 | 7.6 | +7.51 | 10.3 | 0.41 | 47.9 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.2 | -8.7 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 13-7 | 65.0 | 49.9 | 15.1 | +4.93 | 24.7 | -0.17 | 30.0 | keep collecting (20/30) |
| money_moving | total | 7-10 | 41.2 | 51.5 | -10.4 | -3.58 | -21.0 | -0.71 | 29.4 | keep collecting (17/30) |
| pin_value | moneyline | 4-12 | 25.0 | 36.6 | -11.6 | -1.02 | -6.3 | 1.59 | 56.2 | keep collecting (16/30) |
| pin_value | spread | 12-10 | 54.5 | 49.6 | 4.9 | +0.48 | 2.2 | 0.11 | 31.8 | keep collecting (22/30) |
| pin_value | total | 13-21 | 38.2 | 48.8 | -10.5 | -9.41 | -27.7 | 0.0 | 41.2 | DROP: below break-even |
| pin_value | tt_away | 16-12 | 57.1 | 50.0 | 7.2 | +1.62 | 5.8 | -0.04 | 32.1 | keep collecting (28/30) |
| pin_value | tt_home | 16-18 | 47.1 | 50.0 | -3.0 | -4.03 | -11.9 | 0.15 | 41.2 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 47.4 | 10.9 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 49.3 | 13.2 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 35.1 | -1.8 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 49.8 | 6.4 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 34.7 | -13.2 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 34.7 | -3.0 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 34.7 | -1.3 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 34.7 | -22.2 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 34.7 | -23.6 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 14-28-1 | 33.3 | 34.7 | -1.3 | +1.42 | 3.3 | -0.44 | 37.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.1 | 11.6 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 55.1 | 11.6 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 63.6 | -2.5 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 34.7 | 3.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 34.7 | -9.7 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-8 | 38.5 | 34.7 | 3.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-8 | 38.5 | 34.7 | 3.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 34.7 | 32.0 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 34.7 | 65.3 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 34.7 | 65.3 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 17-9 | 65.4 | 57.1 | 8.3 | +1.64 | 6.3 | -0.74 | 42.3 | keep collecting (26/30) |
| pin_move+sharp_gap | moneyline | 9-7 | 56.2 | 48.1 | 8.2 | +6.04 | 37.7 | 0.03 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 36.7 | 10.0 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 34.7 | 22.5 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 34.7 | 22.5 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 34.7 | 65.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 38.5 | 11.5 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 39.0 | 3.8 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 34.7 | 5.3 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 34.7 | 65.3 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 55.1 | 11.6 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 65.3 | -15.3 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 2-2 | 50.0 | 34.7 | 15.3 | +0.88 | 22.0 | -0.63 | 25.0 | keep collecting (4/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 34.7 | -1.3 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 34.7 | 15.3 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 49.6 | 14.1 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 49.9 | 13.7 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 50.4 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 49.6 | 9.3 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-20 | 55.6 | 49.6 | 5.9 | +2.4 | 5.3 | -0.07 | 35.6 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-8 | 50.0 | 49.7 | 0.3 | -1.0 | -6.2 | 0.0 | 31.2 | keep collecting (16/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 50.4 | -6.7 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 49.6 | 4.6 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 49.7 | -6.8 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 9-9 | 50.0 | 49.7 | 0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 49.5 | -7.4 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 7-8 | 46.7 | 49.7 | -3.0 | -1.59 | -10.6 | -0.3 | 26.7 | keep collecting (15/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 49.3 | -16.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 49.6 | 0.4 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 50.4 | -10.4 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 50.7 | -0.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 50.2 | -16.9 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-3 | 57.1 | 49.3 | 7.8 | +0.47 | 6.7 | 0.29 | 42.9 | keep collecting (7/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 49.3 | 50.7 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 49.3 | 50.7 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-3 | 57.1 | 49.3 | 7.8 | +0.52 | 7.4 | -0.07 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | spread | 3-4 | 42.9 | 49.5 | -6.7 | -1.4 | -20.0 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.3 | -16.0 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 49.3 | 50.7 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 5-5 | 50.0 | 49.5 | 0.5 | -0.46 | -4.6 | -0.1 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 7-2 | 77.8 | 49.6 | 28.1 | +4.29 | 47.7 | -0.11 | 44.4 | keep collecting (9/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 49.8 | 12.7 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 49.6 | 0.4 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 49.3 | 17.3 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-7 | 56.2 | 53.9 | 2.3 | +1.24 | 7.8 | -0.12 | 43.8 | keep collecting (16/30) |
| pre_move+sharp_gap | total | 9-11 | 45.0 | 44.7 | 0.3 | -2.73 | -13.6 | 0.65 | 60.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-16 | 61.0 | 54.0 | 7.0 | +6.96 | 17.0 | 0.07 | 41.5 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 44.7 | -4.7 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 48.5 | -5.6 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 9-5 | 64.3 | 50.8 | 13.5 | +3.19 | 22.8 | 0.86 | 64.3 | keep collecting (14/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.6 | -6.1 | -1.44 | -15.9 | -0.11 | 22.2 | keep collecting (9/30) |
| money_level+pin_value | total | 5-9 | 35.7 | 53.8 | -18.0 | -4.48 | -32.0 | -0.64 | 35.7 | keep collecting (14/30) |
| money_level+money_moving | total | 5-6 | 45.5 | 55.3 | -9.8 | -1.4 | -12.7 | -1.0 | 27.3 | keep collecting (11/30) |
| money_moving+pin_move | total | 0-3 | 0.0 | 51.8 | -51.8 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.9 | -28.9 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-6 | 45.5 | 52.4 | -6.9 | -1.49 | -13.5 | -0.18 | 45.5 | keep collecting (11/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 44.7 | -11.4 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 38-47-1 | 44.7 | 43.5 | 1.2 | -2.3 | -2.7 |  |  | no edge shown yet |
| pin_move | both | 95-91 | 51.1 | 49.5 | 1.6 | -4.34 | -2.3 |  |  | no edge shown yet |
| money_delta | both | 34-44 | 43.6 | 45.1 | -1.5 | -2.22 | -2.9 |  |  | no edge shown yet |
| pin_rlm | both | 16-26 | 38.1 | 42.0 | -3.9 | -3.83 | -9.1 |  |  | no edge shown yet |
| pre_move | both | 3-3 | 50.0 | 41.7 | 8.3 | -0.28 | -4.7 |  |  | keep collecting (6/30) |
| follow_move | both | 147-136-2 | 51.9 | 50.4 | 1.6 | -5.64 | -2.0 |  |  | no edge shown yet |
| rlm | both | 40-50-1 | 44.4 | 43.7 | 0.8 | -3.56 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | both | 14-24 | 36.8 | 42.6 | -5.7 | -8.13 | -21.4 |  |  | no edge shown yet |
| money_level | both | 126-99-2 | 56.0 | 55.1 | 0.9 | -6.55 | -2.9 |  |  | no edge shown yet |
| sharp_gap | both | 102-104-2 | 49.5 | 48.6 | 1.0 | -1.44 | -0.7 |  |  | no edge shown yet |
| money_moving | both | 99-113-2 | 46.7 | 50.7 | -4.0 | -17.83 | -8.3 |  |  | DROP: below break-even |
| pin_value | both | 95-99 | 49.0 | 48.2 | 0.8 | -2.95 | -1.5 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 37.7 | 0.1 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 52-33-1 | 61.2 | 56.6 | 4.5 | +1.87 | 2.2 |  |  | no edge shown yet |
| follow_move+money_moving | both | 42-49-2 | 46.2 | 51.0 | -4.9 | -12.82 | -13.8 |  |  | no edge shown yet |
| money_level+money_moving | both | 56-52-1 | 51.9 | 55.5 | -3.7 | -8.61 | -7.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 13-24 | 35.1 | 44.1 | -8.9 | -8.07 | -21.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 43-46 | 48.3 | 50.1 | -1.8 | -8.98 | -10.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 67-72-1 | 48.2 | 49.5 | -1.3 | -3.06 | -2.2 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 50-49 | 50.5 | 48.6 | 1.9 | -4.03 | -4.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 35.7 | 3.1 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 34.7 | 1.0 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 34.7 | 2.4 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 34.7 | -8.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 35.9 | -5.3 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 40-50-1 | 44.4 | 43.7 | 0.8 | -3.56 | -3.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 38-47-1 | 44.7 | 43.5 | 1.2 | -2.3 | -2.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 14-24 | 36.8 | 42.6 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 49-48-1 | 50.5 | 49.1 | 1.4 | -3.75 | -3.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 38-46-1 | 45.2 | 43.4 | 1.8 | -1.3 | -1.5 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 14-24 | 36.8 | 42.6 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 22-30 | 42.3 | 44.2 | -1.9 | -6.56 | -12.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 12-21 | 36.4 | 41.9 | -5.6 | -6.87 | -20.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 20-26 | 43.5 | 43.8 | -0.3 | -4.29 | -9.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 14-24 | 36.8 | 42.6 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 79-70 | 53.0 | 49.8 | 3.2 | +1.37 | 0.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 14-20 | 41.2 | 42.7 | -1.6 | -4.13 | -12.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 15-18 | 45.5 | 43.3 | 2.1 | +2.85 | 8.6 |  |  | no edge shown yet |
| money_moving+rlm | both | 19-26-1 | 42.2 | 45.2 | -3.0 | -5.9 | -12.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 17-23-1 | 42.5 | 45.0 | -2.5 | -4.64 | -11.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 13-18 | 41.9 | 43.7 | -1.8 | -3.45 | -11.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 14-25 | 35.9 | 42.5 | -6.6 | -10.58 | -27.1 |  |  | no edge shown yet |
| pin_move+rlm | both | 34-41 | 45.3 | 44.0 | 1.4 | -2.59 | -3.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 32-38 | 45.7 | 43.8 | 1.9 | -1.33 | -1.9 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 13-20 | 39.4 | 43.0 | -3.6 | -6.58 | -19.9 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 14-20 | 41.2 | 42.7 | -1.6 | -4.13 | -12.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 12-17 | 41.4 | 42.0 | -0.6 | -2.87 | -9.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_ratio | both | 14-20 | 41.2 | 42.7 | -1.6 | -4.13 | -12.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 16-26 | 38.1 | 42.0 | -3.9 | -3.83 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 47-32 | 59.5 | 55.1 | 4.4 | +2.54 | 3.2 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 56-47-2 | 54.4 | 53.7 | 0.7 | +0.87 | 0.8 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 36.0 | -5.7 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 20-26 | 43.5 | 45.9 | -2.4 | -4.22 | -9.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 12-22 | 35.3 | 45.4 | -10.1 | -9.84 | -29.0 |  |  | no edge shown yet |
| money_delta+pin_move | both | 16-22 | 42.1 | 45.4 | -3.3 | -6.24 | -16.4 |  |  | no edge shown yet |
| money_delta+rlm | both | 12-20 | 37.5 | 45.1 | -7.6 | -7.84 | -24.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 10-18 | 35.7 | 44.8 | -9.1 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | both | 28-30 | 48.3 | 44.1 | 4.1 | +6.3 | 10.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 34.7 | 7.4 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 37.3 | -9.5 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 34.7 | -8.4 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.5 | -4.1 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 34.7 | -34.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 31-36 | 46.3 | 45.1 | 1.1 | +3.09 | 4.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-13 | 45.8 | 42.7 | 3.2 | +2.73 | 11.4 |  |  | keep collecting (24/30) |
| money_delta+pin_value | both | 4-10 | 28.6 | 42.2 | -13.6 | -2.1 | -15.0 |  |  | keep collecting (14/30) |
| money_delta+pre_move | both | 2-2 | 50.0 | 41.2 | 8.8 | -0.24 | -6.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | both | 15-25 | 37.5 | 46.3 | -8.8 | -4.54 | -11.4 |  |  | no edge shown yet |
| money_moving+pre_move | both | 2-2 | 50.0 | 41.2 | 8.8 | -0.24 | -6.0 |  |  | keep collecting (4/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 40.0 | -6.7 | -1.17 | -38.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | both | 3-10 | 23.1 | 38.6 | -15.5 | -3.0 | -23.1 |  |  | keep collecting (13/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 34.7 | -34.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 3-3 | 50.0 | 41.7 | 8.3 | -0.28 | -4.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 22-22 | 50.0 | 50.9 | -0.9 | -2.47 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 43.4 | 2.4 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 17-15 | 53.1 | 46.3 | 6.8 | +2.62 | 8.2 |  |  | no edge shown yet |
| pin_value+rlm | both | 5-8 | 38.5 | 39.7 | -1.2 | -0.91 | -7.0 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | both | 5-8 | 38.5 | 39.7 | -1.2 | -0.91 | -7.0 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | both | 9-13 | 40.9 | 43.8 | -2.9 | -3.57 | -16.2 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 39.6 | -11.1 | -3.3 | -47.1 |  |  | keep collecting (7/30) |
| money_delta+money_level | both | 6-4 | 60.0 | 41.9 | 18.1 | +4.05 | 40.5 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.7 | 10.3 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.7 | 10.3 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.7 | 10.3 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_level+pre_move | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-20 | 33.3 | 35.7 | -2.4 | -1.23 | -4.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 17-10 | 63.0 | 45.1 | 17.8 | +5.37 | 19.9 |  |  | keep collecting (27/30) |
| pin_move | moneyline | 25-35 | 41.7 | 48.5 | -6.8 | -12.08 | -20.1 |  |  | no edge shown yet |
| pin_move | spread | 24-35 | 40.7 | 50.0 | -9.3 | -12.77 | -21.6 |  |  | DROP: below break-even |
| pin_move | total | 45-19 | 70.3 | 50.0 | 20.3 | +21.63 | 33.8 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 49.3 | 50.7 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-14 | 36.4 | 37.5 | -1.1 | +4.09 | 18.6 |  |  | keep collecting (22/30) |
| money_delta | spread | 14-15 | 48.3 | 50.4 | -2.1 | -2.16 | -7.5 |  |  | keep collecting (29/30) |
| money_delta | total | 12-15 | 44.4 | 45.5 | -1.1 | -4.15 | -15.4 |  |  | keep collecting (27/30) |
| pin_rlm | moneyline | 5-16 | 23.8 | 36.1 | -12.3 | -3.83 | -18.2 |  |  | keep collecting (21/30) |
| pin_rlm | spread | 4-7 | 36.4 | 50.5 | -14.2 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | keep collecting (10/30) |
| pre_move | moneyline | 0-3 | 0.0 | 34.7 | -34.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 2-0 | 100.0 | 50.7 | 49.3 | +1.79 | 89.8 |  |  | keep collecting (2/30) |
| pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 35-37-1 | 48.6 | 52.1 | -3.5 | -8.37 | -11.5 |  |  | no edge shown yet |
| follow_move | spread | 27-34-1 | 44.3 | 49.9 | -5.7 | -8.84 | -14.3 |  |  | no edge shown yet |
| follow_move | total | 38-18 | 67.9 | 49.2 | 18.6 | +16.42 | 29.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 25-20 | 55.6 | 49.9 | 5.7 | +2.37 | 5.3 |  |  | no edge shown yet |
| follow_move | tt_home | 22-27 | 44.9 | 50.0 | -5.1 | -7.23 | -14.7 |  |  | no edge shown yet |
| rlm | moneyline | 10-22 | 31.2 | 36.6 | -5.3 | -3.23 | -10.1 |  |  | no edge shown yet |
| rlm | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm | total | 19-11 | 63.3 | 45.1 | 18.2 | +6.11 | 20.4 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 4-13 | 23.5 | 36.5 | -12.9 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 7-4 | 63.6 | 44.7 | 18.9 | +2.19 | 19.9 |  |  | keep collecting (11/30) |
| money_level | moneyline | 51-24-1 | 68.0 | 61.2 | 6.8 | +0.79 | 1.0 |  |  | no edge shown yet |
| money_level | spread | 32-42-1 | 43.2 | 49.7 | -6.5 | -13.35 | -17.8 |  |  | DROP: below break-even |
| money_level | total | 43-33 | 56.6 | 54.3 | 2.3 | +6.01 | 7.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 27-43-1 | 38.6 | 45.2 | -6.6 | -9.34 | -13.1 |  |  | no edge shown yet |
| sharp_gap | spread | 34-32-1 | 51.5 | 50.0 | 1.6 | -0.51 | -0.8 |  |  | no edge shown yet |
| sharp_gap | total | 41-29 | 58.6 | 50.6 | 8.0 | +8.4 | 12.0 |  |  | no edge shown yet |
| money_moving | moneyline | 32-37-1 | 46.4 | 51.6 | -5.2 | -2.8 | -4.0 |  |  | no edge shown yet |
| money_moving | spread | 27-43-1 | 38.6 | 50.1 | -11.6 | -18.08 | -25.5 |  |  | DROP: below break-even |
| money_moving | total | 40-33 | 54.8 | 50.4 | 4.4 | +3.05 | 4.2 |  |  | no edge shown yet |
| pin_value | moneyline | 6-18 | 25.0 | 34.7 | -9.7 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| pin_value | spread | 16-18 | 47.1 | 49.8 | -2.7 | -3.83 | -11.3 |  |  | no edge shown yet |
| pin_value | total | 18-14 | 56.2 | 50.7 | 5.6 | +1.79 | 5.6 |  |  | no edge shown yet |
| pin_value | tt_away | 27-25 | 51.9 | 50.0 | 1.9 | -1.27 | -2.4 |  |  | no edge shown yet |
| pin_value | tt_home | 28-24 | 53.8 | 50.1 | 3.7 | -0.2 | -0.4 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 34.7 | 1.4 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 49.9 | -5.4 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 34.7 | -0.2 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 34.7 | 1.0 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 34.7 | 2.4 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 34.7 | -8.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 34.7 | -3.6 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 10-22 | 31.2 | 36.6 | -5.3 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-20 | 33.3 | 35.7 | -2.4 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-13 | 23.5 | 36.5 | -12.9 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 12-18-1 | 40.0 | 48.0 | -8.0 | -7.62 | -24.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 24-16-1 | 60.0 | 60.7 | -0.7 | -1.43 | -3.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-20 | 33.3 | 35.7 | -2.4 | -1.23 | -4.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-13 | 23.5 | 36.5 | -12.9 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-14 | 22.2 | 38.1 | -15.9 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-11 | 26.7 | 34.7 | -8.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 4-12 | 25.0 | 36.6 | -11.6 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 4-13 | 23.5 | 36.5 | -12.9 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 34.7 | -4.7 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 23-27 | 46.0 | 50.0 | -4.0 | -6.79 | -13.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 17-13-1 | 56.7 | 57.2 | -0.5 | -0.57 | -1.8 |  |  | no edge shown yet |
| money_moving+sharp_gap | moneyline | 19-30-1 | 38.8 | 47.8 | -9.0 | -4.71 | -9.4 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 8-18 | 30.8 | 37.0 | -6.3 | -3.44 | -13.2 |  |  | keep collecting (26/30) |
| pin_move+rlm_quiet | moneyline | 8-16 | 33.3 | 35.9 | -2.6 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 34.7 | 7.4 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 34.7 | -1.3 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 34.7 | -8.4 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 34.7 | -9.7 | +0.57 | 2.4 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 34.7 | -34.7 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 8-12 | 40.0 | 37.7 | 2.3 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| money_delta+pin_move | moneyline | 2-10 | 16.7 | 39.8 | -23.1 | -6.9 | -57.5 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | moneyline | 3-9 | 25.0 | 37.2 | -12.2 | -0.6 | -5.0 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 1-4 | 20.0 | 34.7 | -14.7 | +1.3 | 26.0 |  |  | keep collecting (5/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 34.7 | -34.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 8-13 | 38.1 | 37.6 | 0.5 | +5.09 | 24.2 |  |  | keep collecting (21/30) |
| money_moving+pin_move | moneyline | 9-17 | 34.6 | 50.0 | -15.4 | -10.85 | -41.7 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | moneyline | 4-10 | 28.6 | 36.9 | -8.3 | +0.85 | 6.1 |  |  | keep collecting (14/30) |
| money_moving+pin_value | moneyline | 2-9 | 18.2 | 34.7 | -16.5 | +0.1 | 0.9 |  |  | keep collecting (11/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 34.7 | -34.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-15 | 16.7 | 36.4 | -19.7 | -10.58 | -58.8 |  |  | keep collecting (18/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 34.7 | -19.3 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 34.7 | -34.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-19 | 26.9 | 44.1 | -17.2 | -13.2 | -50.8 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 34.7 | -23.6 | -2.7 | -30.0 |  |  | keep collecting (9/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 34.7 | -34.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 5-16 | 23.8 | 36.1 | -12.3 | -3.83 | -18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 1-13 | 7.1 | 34.7 | -27.5 | -7.7 | -55.0 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 34.7 | -34.7 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 23-12-1 | 65.7 | 63.6 | 2.1 | -3.49 | -9.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-19-1 | 42.4 | 53.3 | -10.8 | -8.33 | -24.5 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 62.5 | 1.1 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 34.7 | 25.3 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 34.7 | -22.2 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 34.7 | 15.3 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 34.7 | -20.4 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 34.7 | -20.4 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-11 | 26.7 | 36.7 | -10.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_move+rlm_ratio | moneyline | 3-11 | 21.4 | 36.9 | -15.4 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm | moneyline | 4-11 | 26.7 | 36.7 | -10.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | moneyline | 4-9 | 30.8 | 34.7 | -3.9 | -2.13 | -16.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 4-11 | 26.7 | 36.7 | -10.0 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| money_moving+rlm | moneyline | 3-11 | 21.4 | 39.0 | -17.6 | -5.45 | -38.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | moneyline | 3-9 | 25.0 | 37.2 | -12.2 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 3-9 | 25.0 | 37.2 | -12.2 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 34.7 | -34.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-9 | 18.2 | 40.2 | -22.1 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm | moneyline | 2-9 | 18.2 | 40.2 | -22.1 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | moneyline | 2-7 | 22.2 | 38.1 | -15.9 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 34.7 | 25.3 | +3.48 | 69.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-7 | 22.2 | 38.1 | -15.9 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 34.7 | -34.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-14 | 39.1 | 49.5 | -10.4 | -5.82 | -25.3 |  |  | keep collecting (23/30) |
| follow_move+money_moving | spread | 10-23-1 | 30.3 | 50.1 | -19.8 | -13.66 | -40.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 9-22 | 29.0 | 49.8 | -20.8 | -13.96 | -45.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_value+sharp_gap | spread | 6-5 | 54.5 | 49.6 | 5.0 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| follow_move+pin_move | spread | 20-27 | 42.6 | 49.9 | -7.4 | -8.46 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-19 | 44.1 | 49.9 | -5.8 | -5.01 | -14.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 12-22 | 35.3 | 50.2 | -14.9 | -10.81 | -31.8 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 50.5 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-1 | 27.8 | 50.3 | -22.5 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 50.4 | -22.6 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 21-27 | 43.8 | 50.1 | -6.3 | -7.78 | -16.2 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 50.5 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-15 | 37.5 | 50.2 | -12.7 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | spread | 9-15 | 37.5 | 50.3 | -12.8 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 17-18 | 48.6 | 50.0 | -1.4 | -2.24 | -6.4 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 50.5 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-1 | 40.7 | 50.3 | -9.6 | -5.44 | -19.4 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10 | 41.2 | 50.2 | -9.0 | -3.28 | -19.3 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9 | 43.8 | 50.3 | -6.5 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 13-19-1 | 40.6 | 49.7 | -9.0 | -7.28 | -22.1 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 4-10 | 28.6 | 49.8 | -21.2 | -6.46 | -46.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | spread | 11-14 | 44.0 | 49.7 | -5.7 | -4.37 | -17.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | spread | 2-7 | 22.2 | 49.8 | -27.6 | -5.3 | -58.9 |  |  | keep collecting (9/30) |
| money_level+pin_move | spread | 9-15 | 37.5 | 49.7 | -12.2 | -6.88 | -28.7 |  |  | keep collecting (24/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 49.6 | -13.9 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 50.2 | -50.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 2-0 | 100.0 | 50.7 | 49.3 | +1.79 | 89.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 49.8 | 12.7 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 49.7 | -24.7 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 12-14 | 46.2 | 50.4 | -4.2 | -2.94 | -11.3 |  |  | keep collecting (26/30) |
| money_delta+sharp_gap | spread | 10-9 | 52.6 | 50.2 | 2.4 | +0.13 | 0.7 |  |  | keep collecting (19/30) |
| follow_move+money_delta | spread | 2-11 | 15.4 | 50.3 | -34.9 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 5-10 | 33.3 | 50.3 | -17.0 | -5.35 | -35.7 |  |  | keep collecting (15/30) |
| money_delta+rlm | spread | 2-9 | 18.2 | 50.3 | -32.1 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 50.4 | -32.2 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 50.5 | -7.6 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 50.5 | -21.9 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.46 | -5.7 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.8 | -16.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 2-2 | 50.0 | 50.3 | -0.3 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 22-7 | 75.9 | 50.2 | 25.7 | +12.68 | 43.7 |  |  | keep collecting (29/30) |
| money_moving+sharp_gap | total | 27-15 | 64.3 | 50.8 | 13.5 | +9.44 | 22.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | total | 26-12 | 68.4 | 50.3 | 18.1 | +11.41 | 30.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 20-7 | 74.1 | 53.7 | 20.4 | +11.18 | 41.4 |  |  | keep collecting (27/30) |
| follow_move+pin_move | total | 35-15 | 70.0 | 49.6 | 20.4 | +16.73 | 33.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 22-11 | 66.7 | 49.2 | 17.5 | +8.88 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 24-9 | 72.7 | 54.0 | 18.7 | +12.7 | 38.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-15 | 63.4 | 54.2 | 9.2 | +8.72 | 21.3 |  |  | no edge shown yet |
| follow_move+money_delta | total | 8-2 | 80.0 | 44.7 | 35.3 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| follow_move+rlm | total | 19-11 | 63.3 | 45.1 | 18.2 | +6.11 | 20.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 17-10 | 63.0 | 45.1 | 17.8 | +5.37 | 19.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 9-2 | 81.8 | 44.7 | 37.1 | +6.01 | 54.7 |  |  | keep collecting (11/30) |
| money_delta+rlm | total | 8-2 | 80.0 | 44.7 | 35.3 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | total | 6-2 | 75.0 | 44.7 | 30.3 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | total | 10-8 | 55.6 | 45.3 | 10.2 | +1.08 | 6.0 |  |  | keep collecting (18/30) |
| money_level+money_moving | total | 23-14 | 62.2 | 54.7 | 7.5 | +6.78 | 18.3 |  |  | no edge shown yet |
| pin_move+rlm | total | 17-8 | 68.0 | 45.2 | 22.8 | +7.33 | 29.3 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | total | 15-7 | 68.2 | 45.2 | 23.0 | +6.6 | 30.0 |  |  | keep collecting (22/30) |
| rlm+rlm_quiet | total | 17-10 | 63.0 | 45.1 | 17.8 | +5.37 | 19.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 11-6 | 64.7 | 44.7 | 20.0 | +3.86 | 22.7 |  |  | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 9-5 | 64.3 | 44.7 | 19.5 | +3.12 | 22.3 |  |  | keep collecting (14/30) |
| money_level+pin_value | total | 10-7 | 58.8 | 54.6 | 4.2 | +1.78 | 10.5 |  |  | keep collecting (17/30) |
| money_moving+pin_value | total | 11-9 | 55.0 | 51.1 | 3.9 | +0.66 | 3.3 |  |  | keep collecting (20/30) |
| pin_move+pin_value | total | 14-4 | 77.8 | 50.6 | 27.2 | +8.34 | 46.3 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | total | 6-6 | 50.0 | 50.0 | 0.0 | -0.7 | -5.8 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 18-7 | 72.0 | 49.4 | 22.6 | +9.16 | 36.7 |  |  | keep collecting (25/30) |
| money_delta+money_moving | total | 11-10 | 52.4 | 45.7 | 6.6 | -0.06 | -0.3 |  |  | keep collecting (21/30) |
| money_moving+rlm | total | 11-2 | 84.6 | 44.7 | 39.9 | +7.79 | 59.9 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | total | 9-1 | 90.0 | 44.7 | 45.3 | +7.04 | 70.5 |  |  | keep collecting (10/30) |
| follow_move+pin_value | total | 10-4 | 71.4 | 50.8 | 20.7 | +4.82 | 34.5 |  |  | keep collecting (14/30) |
| pin_value+rlm | total | 4-1 | 80.0 | 44.7 | 35.3 | +2.49 | 49.8 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | total | 4-1 | 80.0 | 44.7 | 35.3 | +2.49 | 49.8 |  |  | keep collecting (5/30) |
| money_delta+pin_value | total | 3-5 | 37.5 | 46.1 | -8.6 | -2.4 | -29.9 |  |  | keep collecting (8/30) |
| follow_move+pin_rlm | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-4 | 63.6 | 44.7 | 18.9 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 7-1 | 87.5 | 44.7 | 42.8 | +5.19 | 64.8 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | total | 7-2 | 77.8 | 44.7 | 33.0 | +4.19 | 46.5 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.7 | 85.1 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 44.7 | 26.7 | +2.45 | 35.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-3 | 70.0 | 44.7 | 25.3 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 44.7 | 55.3 | +1.7 | 85.1 |  |  | keep collecting (2/30) |
| rlm+rlm_ratio | total | 7-4 | 63.6 | 44.7 | 18.9 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 44.7 | 17.8 | +1.45 | 18.1 |  |  | keep collecting (8/30) |
| rlm_ratio+sharp_gap | total | 7-4 | 63.6 | 44.7 | 18.9 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 5-0 | 100.0 | 44.7 | 55.3 | +4.42 | 88.5 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | total | 5-1 | 83.3 | 44.7 | 38.6 | +3.42 | 57.1 |  |  | keep collecting (6/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 44.7 | 55.3 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 49.3 | 50.7 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 49.3 | 50.7 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 50.7 | 49.3 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 50.7 | -50.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-16 | 36.0 | 47.6 | -11.6 | -7.85 | -31.4 | 0.3 | 36.0 | keep collecting (25/30) |
| pin_move | both | 61-63 | 49.2 | 52.5 | -3.3 | -8.41 | -6.8 | 0.68 | 48.4 | no edge shown yet |
| pin_rlm | both | 8-12 | 40.0 | 31.2 | 8.8 | +2.86 | 14.3 | 0.15 | 60.0 | keep collecting (20/30) |
| pre_move | both | 32-56-1 | 36.4 | 35.7 | 0.7 | -8.04 | -9.0 | -0.15 | 43.8 | no edge shown yet |
| follow_move | both | 38-39-1 | 49.4 | 50.7 | -1.4 | -4.42 | -5.7 | -0.14 | 26.9 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.7 | -10.7 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 201-127-2 | 61.3 | 57.6 | 3.7 | +18.57 | 5.6 | -0.27 | 33.9 | no edge shown yet |
| sharp_gap | both | 168-140-1 | 54.5 | 48.1 | 6.5 | +21.26 | 6.9 | 0.01 | 39.2 | PROMOTE: beats break-even and its own base rate |
| money_moving | both | 38-31 | 55.1 | 50.3 | 4.8 | +3.48 | 5.0 | -0.44 | 31.9 | no edge shown yet |
| pin_value | both | 95-98 | 49.2 | 48.1 | 1.1 | -7.84 | -4.1 | 0.22 | 36.8 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.6 | 7.4 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 35.0 | 1.8 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.7 | -10.7 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-16 | 36.0 | 47.6 | -11.6 | -7.85 | -31.4 | 0.3 | 36.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-15 | 57.1 | 52.2 | 5.0 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.9 | -12.1 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.8 | -5.0 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 47.5 | 2.5 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 49.0 | -9.0 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 26-20 | 56.5 | 52.6 | 3.9 | +3.03 | 6.6 | -0.18 | 30.4 | no edge shown yet |
| money_level+sharp_gap | both | 113-65 | 63.5 | 54.8 | 8.7 | +27.38 | 15.4 | -0.19 | 34.3 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-29 | 50.0 | 46.5 | 3.5 | -0.04 | -0.1 | 0.36 | 41.4 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.7 | -4.3 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-6 | 45.5 | 39.9 | 5.6 | -0.47 | -4.3 | -1.1 | 18.2 | keep collecting (11/30) |
| pre_move+sharp_gap | both | 32-56-1 | 36.4 | 35.7 | 0.7 | -8.04 | -9.0 | -0.15 | 43.8 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 53.4 | 13.3 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.0 | -10.0 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.2 | 19.5 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 34.6 | 6.1 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 23-17-1 | 57.5 | 53.7 | 3.8 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 29.7 | 1.2 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.1 | 8.4 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-15 | 59.5 | 55.6 | 3.9 | +2.86 | 7.7 | -0.82 | 32.4 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.4 | 3.9 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-13 | 61.8 | 48.6 | 13.2 | +7.58 | 22.3 | -0.37 | 41.2 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-16 | 44.8 | 48.2 | -3.4 | +0.2 | 0.7 | 0.75 | 51.7 | keep collecting (29/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.4 | 6.4 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 34-23 | 59.6 | 51.1 | 8.5 | +11.85 | 20.8 | 0.32 | 49.1 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.7 | 28.0 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-28 | 59.4 | 59.5 | -0.1 | +0.15 | 0.2 | 0.38 | 44.9 | no edge shown yet |
| money_moving+pin_move | both | 5-7 | 41.7 | 55.0 | -13.4 | -3.19 | -26.6 | -0.3 | 33.3 | keep collecting (12/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 29.7 | 3.7 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 8-12 | 40.0 | 31.2 | 8.8 | +2.86 | 14.3 | 0.15 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 8-12 | 40.0 | 31.2 | 8.8 | +2.86 | 14.3 | 0.15 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 55.5 | 2.8 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.0 | 30.0 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.0 | 25.4 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 47.5 | 27.5 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 55.1 | -5.1 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.7 | -13.5 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 35.3 | 14.7 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.6 | 7.8 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 29.7 | -9.7 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 29.7 | 70.3 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.9 | 66.1 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 29.7 | 70.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.1 | -10.8 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 44.9 | 21.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 6-4 | 60.0 | 32.8 | 27.2 | +7.58 | 75.8 | 0.68 | 70.0 | keep collecting (10/30) |
| pin_move+pre_move | both | 6-4 | 60.0 | 32.8 | 27.2 | +7.58 | 75.8 | 0.68 | 70.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 55.9 | 27.4 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.0 | 50.0 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 44.9 | 55.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 44.9 | 55.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 44.9 | 55.1 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 48.3 | -10.8 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| pin_move | moneyline | 26-24 | 52.0 | 54.9 | -2.9 | -1.36 | -2.7 | 1.39 | 62.0 | no edge shown yet |
| pin_move | spread | 18-19 | 48.6 | 51.8 | -3.1 | -2.53 | -6.8 | 0.04 | 29.7 | no edge shown yet |
| pin_move | total | 17-20 | 45.9 | 50.1 | -4.2 | -4.52 | -12.2 | 0.38 | 48.6 | no edge shown yet |
| pin_rlm | moneyline | 6-12 | 33.3 | 29.7 | 3.7 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| pin_rlm | total | 2-0 | 100.0 | 45.4 | 54.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 18-38-1 | 32.1 | 29.7 | 2.5 | -2.82 | -4.9 | -0.41 | 43.9 | no edge shown yet |
| pre_move | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 12-15 | 44.4 | 45.7 | -1.3 | -4.0 | -14.8 | 0.44 | 48.1 | keep collecting (27/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-37-1 | 50.0 | 50.7 | -0.7 | -2.98 | -4.0 | -0.07 | 26.7 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 54.6 | -54.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 47.5 | -10.0 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 78-31-1 | 71.6 | 67.0 | 4.6 | +2.31 | 2.1 | -0.39 | 42.7 | no edge shown yet |
| money_level | spread | 63-45-1 | 58.3 | 52.3 | 6.1 | +12.11 | 11.1 | -0.1 | 26.6 | no edge shown yet |
| money_level | total | 60-51 | 54.1 | 53.5 | 0.6 | +4.14 | 3.7 | -0.31 | 32.4 | no edge shown yet |
| sharp_gap | moneyline | 47-54-1 | 46.5 | 42.5 | 4.0 | -2.39 | -2.3 | -0.18 | 44.1 | no edge shown yet |
| sharp_gap | spread | 58-43 | 57.4 | 51.3 | 6.2 | +9.15 | 9.1 | -0.02 | 31.7 | no edge shown yet |
| sharp_gap | total | 63-43 | 59.4 | 50.3 | 9.1 | +14.5 | 13.7 | 0.22 | 41.5 | no edge shown yet |
| money_moving | moneyline | 8-7 | 53.3 | 48.6 | 4.7 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 18-12 | 60.0 | 50.7 | 9.3 | +4.52 | 15.1 | -0.12 | 30.0 | no edge shown yet |
| money_moving | total | 12-12 | 50.0 | 50.8 | -0.8 | -0.88 | -3.6 | -0.62 | 25.0 | keep collecting (24/30) |
| pin_value | moneyline | 4-18 | 18.2 | 31.5 | -13.3 | -7.02 | -31.9 | 1.61 | 63.6 | keep collecting (22/30) |
| pin_value | spread | 25-14 | 64.1 | 52.2 | 11.9 | +7.9 | 20.3 | 0.1 | 30.8 | no edge shown yet |
| pin_value | total | 19-27 | 41.3 | 49.2 | -7.9 | -10.02 | -21.8 | 0.0 | 34.8 | DROP: below break-even |
| pin_value | tt_away | 24-16 | 60.0 | 50.0 | 10.0 | +4.5 | 11.2 | -0.03 | 30.0 | no edge shown yet |
| pin_value | tt_home | 23-23 | 50.0 | 50.0 | 0.0 | -3.2 | -7.0 | 0.09 | 37.0 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 44.2 | 13.0 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 54.2 | 0.4 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 30.8 | 1.0 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.5 | 4.6 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 29-12 | 70.7 | 61.4 | 9.3 | +3.99 | 9.7 | -0.67 | 39.0 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 29.7 | 1.2 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 30.8 | 3.5 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 18-38-1 | 32.1 | 29.7 | 2.5 | -2.82 | -4.9 | -0.41 | 43.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 32.1 | 9.1 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.5 | 21.2 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-10 | 54.5 | 50.0 | 4.5 | +4.82 | 21.9 | 0.25 | 50.0 | keep collecting (22/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 70.3 | 29.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 70.3 | 29.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.8 | 18.5 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 29.7 | -13.9 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 29.7 | 3.7 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 29.7 | 10.3 | -0.12 | -2.4 | -2.62 | 20.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-12 | 33.3 | 29.7 | 3.7 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-12 | 33.3 | 29.7 | 3.7 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 35.5 | 21.7 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 29.7 | -20.6 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 29.7 | -21.3 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 29.7 | 13.2 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 29.7 | 10.3 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 29.7 | -9.7 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 68.8 | -2.2 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 29.7 | 32.8 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 29.7 | 70.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 29.7 | 70.3 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 29.7 | 70.3 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 29.7 | 70.3 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 29.7 | 70.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 29.7 | 20.3 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 29.7 | 20.3 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.8 | 9.9 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.8 | 9.9 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 29.7 | 70.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 35.5 | 7.4 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 70.3 | -20.3 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 29.7 | -29.7 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 47.5 | -10.0 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 48.3 | -10.8 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-15 | 57.1 | 52.2 | 5.0 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.7 | -11.3 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.8 | -5.0 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 47.5 | 2.5 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.0 | 9.6 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-28 | 61.1 | 52.5 | 8.6 | +11.82 | 16.4 | -0.05 | 30.6 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 53.4 | 13.3 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-8 | 68.0 | 52.2 | 15.8 | +6.94 | 27.8 | 0.06 | 32.0 | keep collecting (25/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 55.1 | -5.1 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.1 | 20.3 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.3 | 17.5 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 53.2 | 4.7 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 53.1 | 16.1 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 51.7 | 6.6 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-7 | 53.3 | 53.1 | 0.3 | +0.35 | 2.3 | -0.27 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.5 | 22.5 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-4 | 69.2 | 52.7 | 16.5 | +4.15 | 31.9 | -0.15 | 38.5 | keep collecting (13/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 51.7 | 15.0 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 48.3 | 18.4 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 53.4 | -3.4 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.2 | 5.0 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 55.1 | 0.5 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 55.1 | 19.9 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 55.1 | 0.5 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 47.5 | 27.5 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.1 | -5.1 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.1 | -10.8 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 54.1 | -4.1 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 10-8 | 55.6 | 52.8 | 2.7 | +1.15 | 6.4 | -0.14 | 33.3 | keep collecting (18/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 44.9 | 21.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 55.1 | 44.9 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 55.1 | 44.9 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 55.1 | -5.1 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 48.3 | 18.4 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 44.9 | -44.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 55.1 | 44.9 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 44.9 | 55.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 44.9 | 55.1 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 44.9 | 55.1 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-11 | 42.1 | 53.2 | -11.1 | -3.77 | -19.9 | -0.58 | 26.3 | keep collecting (19/30) |
| money_level+sharp_gap | total | 40-25 | 61.5 | 53.2 | 8.3 | +11.57 | 17.8 | -0.05 | 35.4 | no edge shown yet |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.3 | 3.0 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.5 | -15.1 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 12-15 | 44.4 | 45.7 | -1.3 | -4.0 | -14.8 | 0.44 | 48.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.8 | -9.1 | -2.56 | -21.4 | 0.17 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 54.6 | -54.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-7 | 53.3 | 54.0 | -0.7 | +0.35 | 2.3 | -0.73 | 26.7 | keep collecting (15/30) |
| money_moving+sharp_gap | total | 8-6 | 57.1 | 51.3 | 5.8 | +1.34 | 9.6 | -0.29 | 35.7 | keep collecting (14/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.5 | -15.1 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-7 | 61.1 | 53.6 | 7.5 | +3.06 | 17.0 | -0.06 | 44.4 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 12-5 | 70.6 | 50.8 | 19.8 | +5.88 | 34.6 | 0.88 | 64.7 | keep collecting (17/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 45.4 | 4.6 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 45.4 | 4.6 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 45.4 | 54.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 45.4 | 54.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 45.4 | 54.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 45.4 | 54.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-3 | 0.0 | 51.5 | -51.5 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 44-75-1 | 37.0 | 40.5 | -3.6 | -23.88 | -19.9 |  |  | DROP: below break-even |
| pin_move | both | 134-125 | 51.7 | 49.8 | 2.0 | -7.75 | -3.0 |  |  | no edge shown yet |
| money_delta | both | 45-70 | 39.1 | 42.6 | -3.5 | -16.24 | -14.1 |  |  | DROP: below break-even |
| pin_rlm | both | 21-36 | 36.8 | 38.1 | -1.2 | -8.9 | -15.6 |  |  | no edge shown yet |
| pre_move | both | 6-11 | 35.3 | 41.1 | -5.8 | -3.66 | -21.5 |  |  | keep collecting (17/30) |
| follow_move | both | 208-201-2 | 50.9 | 50.4 | 0.5 | -20.02 | -4.9 |  |  | no edge shown yet |
| rlm | both | 49-82-1 | 37.4 | 40.8 | -3.4 | -25.33 | -19.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 20-38 | 34.5 | 39.2 | -4.7 | -15.3 | -26.4 |  |  | no edge shown yet |
| money_level | both | 209-142-2 | 59.5 | 57.3 | 2.2 | +10.6 | 3.0 |  |  | no edge shown yet |
| sharp_gap | both | 161-170-2 | 48.6 | 48.7 | -0.1 | -17.12 | -5.1 |  |  | no edge shown yet |
| money_moving | both | 138-171-2 | 44.7 | 49.3 | -4.6 | -42.45 | -13.6 |  |  | DROP: below break-even |
| pin_value | both | 156-144 | 52.0 | 48.3 | 3.7 | +4.53 | 1.5 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.0 | 13.4 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 34.7 | 2.2 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 49-82-1 | 37.4 | 40.8 | -3.4 | -25.33 | -19.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 44-75-1 | 37.0 | 40.5 | -3.6 | -23.88 | -19.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 20-38 | 34.5 | 39.2 | -4.7 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 74-77-1 | 49.0 | 49.0 | -0.0 | -11.1 | -7.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 38-28 | 57.6 | 52.8 | 4.7 | +5.4 | 8.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 44-73-1 | 37.6 | 40.4 | -2.8 | -21.88 | -18.5 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 20-38 | 34.5 | 39.2 | -4.7 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 29-49 | 37.2 | 41.7 | -4.5 | -17.86 | -22.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 15-31 | 32.6 | 38.2 | -5.6 | -13.85 | -30.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-40 | 37.5 | 41.2 | -3.7 | -14.41 | -22.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 20-38 | 34.5 | 39.2 | -4.7 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 98-73-2 | 57.3 | 55.7 | 1.6 | +6.55 | 3.8 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.7 | 10.5 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 6-11 | 35.3 | 41.1 | -5.8 | -3.66 | -21.5 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 83-48-1 | 63.4 | 59.1 | 4.3 | +8.54 | 6.5 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 62.7 | -12.7 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 29.7 | -13.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 33.0 | -0.1 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 29-22 | 56.9 | 47.5 | 9.4 | +5.89 | 11.5 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-14 | 33.3 | 39.3 | -5.9 | -5.17 | -24.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_quiet | both | 7-14 | 33.3 | 39.3 | -5.9 | -5.17 | -24.6 |  |  | keep collecting (21/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.9 | -1.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 30-36 | 45.5 | 45.3 | 0.1 | -5.7 | -8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 32.5 | 2.1 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 30.2 | -0.4 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 30.3 | -2.3 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 34.5 | -1.2 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 51.7 | 48.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 44.9 | 55.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 51.7 | 15.0 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 32.6 | -3.2 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 26-35 | 42.6 | 45.8 | -3.2 | -5.29 | -8.7 |  |  | no edge shown yet |
| money_moving+pre_move | both | 3-5 | 37.5 | 41.2 | -3.7 | -2.37 | -29.6 |  |  | keep collecting (8/30) |
| money_moving+sharp_gap | both | 94-111-1 | 45.9 | 48.3 | -2.4 | -17.63 | -8.6 |  |  | no edge shown yet |
| follow_move+money_moving | both | 59-78-2 | 43.1 | 49.6 | -6.6 | -26.79 | -19.3 |  |  | DROP: below break-even |
| money_moving+rlm | both | 25-48-1 | 34.2 | 41.4 | -7.2 | -21.07 | -28.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 20-40-1 | 33.3 | 40.9 | -7.5 | -18.62 | -30.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 82-67-1 | 55.0 | 56.8 | -1.8 | -3.36 | -2.2 |  |  | no edge shown yet |
| money_level+pin_move | both | 73-42 | 63.5 | 57.8 | 5.7 | +10.28 | 8.9 |  |  | no edge shown yet |
| money_moving+pin_move | both | 63-69 | 47.7 | 49.0 | -1.3 | -15.34 | -11.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-36 | 47.1 | 45.9 | 1.1 | -3.95 | -5.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 71-70 | 50.4 | 48.3 | 2.1 | -7.27 | -5.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 32.5 | 0.1 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 29.7 | 13.2 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 29.7 | -3.7 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 29.7 | -0.5 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 18-35 | 34.0 | 42.1 | -8.1 | -15.89 | -30.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 19-30 | 38.8 | 38.8 | -0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| money_delta+money_level | both | 9-9 | 50.0 | 40.7 | 9.3 | +2.29 | 12.7 |  |  | keep collecting (18/30) |
| money_delta+money_moving | both | 42-59 | 41.6 | 42.6 | -1.0 | -7.93 | -7.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 15-21 | 41.7 | 38.7 | 3.0 | -1.21 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm | both | 17-31 | 35.4 | 41.6 | -6.1 | -12.89 | -26.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-22 | 38.9 | 39.5 | -0.6 | -6.61 | -18.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-52 | 42.2 | 42.0 | 0.3 | -4.67 | -5.2 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 40.9 | -20.9 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 20-28 | 41.7 | 39.0 | 2.7 | -2.22 | -4.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 19-30 | 38.8 | 39.4 | -0.7 | -8.62 | -17.6 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 19-30 | 38.8 | 38.8 | -0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 19-30 | 38.8 | 38.8 | -0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 21-36 | 36.8 | 38.1 | -1.2 | -8.9 | -15.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 111-98 | 53.1 | 50.3 | 2.8 | -2.28 | -1.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 37-56 | 39.8 | 41.2 | -1.4 | -13.78 | -14.8 |  |  | no edge shown yet |
| money_delta+pin_move | both | 22-33 | 40.0 | 42.9 | -2.9 | -11.35 | -20.6 |  |  | no edge shown yet |
| money_delta+pin_value | both | 5-15 | 25.0 | 41.3 | -16.3 | -6.26 | -31.3 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | both | 12-24 | 33.3 | 40.8 | -7.5 | -11.44 | -31.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 19-33 | 36.5 | 38.9 | -2.3 | -13.65 | -26.3 |  |  | no edge shown yet |
| pin_move+rlm | both | 41-61 | 40.2 | 41.6 | -1.4 | -15.13 | -14.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 18-28 | 39.1 | 39.4 | -0.3 | -9.65 | -21.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 4-13 | 23.5 | 35.8 | -12.2 | -5.13 | -30.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_quiet | both | 15-24 | 38.5 | 37.5 | 1.0 | -6.85 | -17.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 3-8 | 27.3 | 37.7 | -10.4 | -5.43 | -49.3 |  |  | keep collecting (11/30) |
| money_delta+pre_move | both | 3-4 | 42.9 | 40.6 | 2.2 | -1.37 | -19.6 |  |  | keep collecting (7/30) |
| money_level+pre_move | both | 2-1 | 66.7 | 44.9 | 21.8 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 34.7 | -1.4 | -1.17 | -38.9 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-35 | 25.5 | 30.5 | -5.0 | -13.33 | -28.4 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-1 | 31.6 | 48.1 | -16.5 | -14.57 | -37.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 20-14 | 58.8 | 45.9 | 12.9 | +4.02 | 11.8 |  |  | no edge shown yet |
| pin_move | moneyline | 40-46 | 46.5 | 48.6 | -2.1 | -14.16 | -16.5 |  |  | no edge shown yet |
| pin_move | spread | 32-45 | 41.6 | 50.5 | -8.9 | -15.52 | -20.2 |  |  | DROP: below break-even |
| pin_move | total | 59-32 | 64.8 | 50.3 | 14.6 | +21.32 | 23.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 50.0 | -16.7 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 12-19 | 38.7 | 32.3 | 6.4 | +4.69 | 15.1 |  |  | no edge shown yet |
| money_delta | spread | 17-29 | 37.0 | 46.5 | -9.5 | -13.46 | -29.3 |  |  | DROP: below break-even |
| money_delta | total | 16-22 | 42.1 | 46.4 | -4.2 | -7.47 | -19.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 7-23 | 23.3 | 31.0 | -7.7 | -8.59 | -28.6 |  |  | no edge shown yet |
| pin_rlm | spread | 4-9 | 30.8 | 46.5 | -15.7 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.5 | -21.2 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.33 | -5.6 |  |  | keep collecting (6/30) |
| pre_move | total | 2-2 | 50.0 | 45.4 | 4.6 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 52-55-1 | 48.6 | 51.0 | -2.4 | -15.5 | -14.3 |  |  | no edge shown yet |
| follow_move | spread | 43-55-1 | 43.9 | 50.9 | -7.1 | -15.16 | -15.3 |  |  | DROP: below break-even |
| follow_move | total | 48-27 | 64.0 | 49.6 | 14.4 | +16.57 | 22.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 34-27 | 55.7 | 50.0 | 5.7 | +3.33 | 5.5 |  |  | no edge shown yet |
| follow_move | tt_home | 31-37 | 45.6 | 50.0 | -4.4 | -9.27 | -13.6 |  |  | no edge shown yet |
| rlm | moneyline | 14-38 | 26.9 | 31.2 | -4.3 | -13.43 | -25.8 |  |  | no edge shown yet |
| rlm | spread | 12-28-1 | 30.0 | 48.2 | -18.2 | -16.57 | -40.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 23-16 | 59.0 | 45.9 | 13.1 | +4.67 | 12.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-20 | 25.9 | 31.2 | -5.2 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.1 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 10-5 | 66.7 | 45.4 | 21.3 | +3.88 | 25.8 |  |  | keep collecting (15/30) |
| money_level | moneyline | 86-31-1 | 73.5 | 65.8 | 7.7 | +10.16 | 8.6 |  |  | no edge shown yet |
| money_level | spread | 57-59-1 | 49.1 | 52.3 | -3.1 | -7.72 | -6.6 |  |  | no edge shown yet |
| money_level | total | 66-52 | 55.9 | 53.8 | 2.1 | +8.17 | 6.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 48-62-1 | 43.6 | 45.9 | -2.3 | -12.13 | -10.9 |  |  | no edge shown yet |
| sharp_gap | spread | 51-57-1 | 47.2 | 49.5 | -2.3 | -10.42 | -9.6 |  |  | no edge shown yet |
| sharp_gap | total | 62-51 | 54.9 | 50.6 | 4.3 | +5.43 | 4.8 |  |  | no edge shown yet |
| money_moving | moneyline | 46-56-1 | 45.1 | 48.8 | -3.7 | -11.0 | -10.7 |  |  | no edge shown yet |
| money_moving | spread | 37-64-1 | 36.6 | 48.6 | -12.0 | -30.17 | -29.6 |  |  | DROP: below break-even |
| money_moving | total | 55-51 | 51.9 | 50.3 | 1.5 | -1.28 | -1.2 |  |  | no edge shown yet |
| pin_value | moneyline | 8-25 | 24.2 | 30.9 | -6.7 | -5.02 | -15.2 |  |  | no edge shown yet |
| pin_value | spread | 32-21 | 60.4 | 51.6 | 8.7 | +7.11 | 13.4 |  |  | no edge shown yet |
| pin_value | total | 30-25 | 54.5 | 50.4 | 4.1 | +1.27 | 2.3 |  |  | no edge shown yet |
| pin_value | tt_away | 41-37 | 52.6 | 50.0 | 2.6 | -1.13 | -1.4 |  |  | no edge shown yet |
| pin_value | tt_home | 45-36 | 55.6 | 50.0 | 5.6 | +2.3 | 2.8 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 70.3 | -20.3 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.1 | 26.9 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 31.1 | 2.8 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 50.8 | -0.8 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 39.2 | 31.4 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.5 | -21.2 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 70.3 | -20.3 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 29.7 | -13.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 31.5 | 1.4 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 34-17-1 | 66.7 | 62.4 | 4.3 | +4.6 | 8.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 31.3 | 1.3 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 29.7 | 0.8 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 29.7 | -1.1 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 14-38 | 26.9 | 31.2 | -4.3 | -13.43 | -25.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-35 | 25.5 | 30.5 | -5.0 | -13.33 | -28.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-35 | 25.5 | 30.5 | -5.0 | -13.33 | -28.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 29.7 | -7.8 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 2-18 | 10.0 | 31.7 | -21.7 | -12.26 | -61.3 |  |  | keep collecting (20/30) |
| follow_move+money_level | moneyline | 36-14-1 | 72.0 | 67.9 | 4.1 | -0.41 | -0.8 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 21-26-1 | 44.7 | 47.0 | -2.3 | -8.51 | -17.7 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-31-1 | 41.5 | 49.6 | -8.1 | -13.66 | -25.3 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-22 | 21.4 | 32.6 | -11.1 | -12.31 | -44.0 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | moneyline | 4-19 | 17.4 | 31.4 | -14.0 | -12.21 | -53.1 |  |  | keep collecting (23/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 30.5 | 0.9 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 30.6 | 2.7 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-23 | 41.0 | 47.4 | -6.4 | -12.05 | -30.9 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 4-13 | 23.5 | 32.1 | -8.5 | -2.49 | -14.7 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 31.9 | -9.7 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 29.7 | 13.2 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 29.7 | -3.7 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 29.7 | -0.5 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-14 | 26.3 | 33.9 | -7.6 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | moneyline | 6-18 | 25.0 | 31.4 | -6.4 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| follow_move+rlm_ratio | moneyline | 7-20 | 25.9 | 31.2 | -5.2 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 4-3 | 57.1 | 29.7 | 27.5 | +3.94 | 56.3 |  |  | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 12-17 | 41.4 | 32.5 | 8.9 | +6.69 | 23.1 |  |  | keep collecting (29/30) |
| money_delta+pin_rlm | moneyline | 5-14 | 26.3 | 31.8 | -5.5 | -3.36 | -17.7 |  |  | keep collecting (19/30) |
| money_delta+rlm | moneyline | 5-14 | 26.3 | 33.9 | -7.6 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| money_delta+rlm_ratio | moneyline | 5-12 | 29.4 | 32.1 | -2.6 | -4.76 | -28.0 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | moneyline | 12-18 | 40.0 | 32.4 | 7.6 | +5.69 | 19.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 34-18-1 | 65.4 | 64.1 | 1.3 | +2.27 | 4.3 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 6-17 | 26.1 | 31.4 | -5.3 | -3.91 | -17.0 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | moneyline | 6-16 | 27.3 | 31.5 | -4.2 | -6.31 | -28.7 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | moneyline | 29-42-1 | 40.8 | 45.7 | -4.9 | -7.68 | -10.7 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 6-18 | 25.0 | 31.4 | -6.4 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | moneyline | 6-18 | 25.0 | 31.4 | -6.4 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+sharp_gap | moneyline | 7-23 | 23.3 | 31.0 | -7.7 | -8.59 | -28.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-20 | 25.9 | 31.2 | -5.2 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-21 | 25.0 | 32.6 | -7.6 | -9.99 | -35.7 |  |  | keep collecting (28/30) |
| rlm_ratio+sharp_gap | moneyline | 7-20 | 25.9 | 31.2 | -5.2 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-36 | 50.7 | 50.3 | 0.4 | -7.83 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 33.1 | -16.4 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-13 | 23.5 | 34.4 | -10.9 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+pin_value | moneyline | 1-6 | 14.3 | 29.7 | -15.4 | -0.7 | -10.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-11 | 21.4 | 32.6 | -11.1 | -6.66 | -47.6 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | moneyline | 5-20 | 20.0 | 31.3 | -11.3 | -13.34 | -53.4 |  |  | keep collecting (25/30) |
| pin_move+rlm | moneyline | 11-26 | 29.7 | 31.9 | -2.1 | -7.54 | -20.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-24 | 29.4 | 30.9 | -1.4 | -6.54 | -19.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 5-16 | 23.8 | 31.6 | -7.8 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_move+sharp_gap | moneyline | 13-24 | 35.1 | 42.9 | -7.7 | -14.01 | -37.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 1-10 | 9.1 | 29.7 | -20.6 | -4.7 | -42.7 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | moneyline | 5-15 | 25.0 | 29.7 | -4.7 | -6.89 | -34.5 |  |  | keep collecting (20/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 29.7 | -19.7 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 29.7 | -19.7 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 29.7 | -29.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-17 | 22.7 | 29.7 | -6.9 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | moneyline | 5-18 | 21.7 | 31.4 | -9.7 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 67.9 | 5.6 | -0.23 | -0.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.2 | 23.4 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 29.7 | -29.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 12-28-1 | 30.0 | 48.2 | -18.2 | -16.57 | -40.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-1 | 31.6 | 48.1 | -16.5 | -14.57 | -37.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.1 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-33 | 42.1 | 50.4 | -8.3 | -10.84 | -19.0 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 20-16 | 55.6 | 52.5 | 3.0 | +1.73 | 4.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-1 | 33.3 | 48.0 | -14.7 | -12.57 | -34.0 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.1 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19 | 26.9 | 48.0 | -21.1 | -12.28 | -47.2 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 46.5 | -23.4 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15 | 31.8 | 47.7 | -15.9 | -8.28 | -37.7 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.8 | -28.1 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-24 | 46.7 | 53.7 | -7.1 | -4.82 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-5 | 68.8 | 54.4 | 14.3 | +4.74 | 29.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 55.1 | -5.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.1 | -5.1 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 24-29-1 | 45.3 | 51.8 | -6.5 | -7.52 | -13.9 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 14-6 | 70.0 | 52.0 | 18.0 | +6.25 | 31.2 |  |  | keep collecting (20/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 44.9 | 55.1 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 51.7 | 15.0 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.8 | -33.5 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 7-7 | 50.0 | 51.5 | -1.5 | -0.96 | -6.8 |  |  | keep collecting (14/30) |
| follow_move+pin_move | spread | 26-37 | 41.3 | 50.9 | -9.6 | -12.95 | -20.6 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 16-28 | 36.4 | 51.4 | -15.0 | -13.66 | -31.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+sharp_gap | spread | 28-42 | 40.0 | 48.8 | -8.8 | -16.43 | -23.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21 | 30.0 | 48.3 | -18.3 | -12.48 | -41.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 15-26 | 36.6 | 46.7 | -10.1 | -12.24 | -29.9 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 13-21 | 38.2 | 47.0 | -8.8 | -9.17 | -27.0 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 3-6 | 33.3 | 47.2 | -13.8 | -3.43 | -38.1 |  |  | keep collecting (9/30) |
| money_delta+pre_move | spread | 2-2 | 50.0 | 44.9 | 5.1 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 44.9 | 21.8 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | spread | 2-2 | 50.0 | 44.9 | 5.1 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 3-3 | 50.0 | 44.9 | 5.1 | -0.33 | -5.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-33-1 | 28.3 | 49.8 | -21.5 | -20.84 | -44.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 15-29 | 34.1 | 49.1 | -15.0 | -15.07 | -34.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 5-20-1 | 20.0 | 47.8 | -27.8 | -15.23 | -58.6 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-1 | 22.7 | 47.2 | -24.5 | -12.23 | -53.2 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-22 | 29.0 | 48.5 | -19.5 | -13.48 | -43.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 22-25 | 46.8 | 49.9 | -3.1 | -4.72 | -10.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-16 | 15.8 | 47.6 | -31.8 | -13.1 | -68.9 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.8 | -19.5 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 7-13 | 35.0 | 47.5 | -12.5 | -6.52 | -32.6 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 47.2 | -13.8 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13 | 13.3 | 47.6 | -34.3 | -11.1 | -74.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.9 | -26.9 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 15-19 | 44.1 | 53.0 | -8.9 | -5.46 | -16.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 46.5 | -15.7 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 46.4 | -24.9 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 46.5 | -15.7 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.8 | -19.5 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.8 | -19.5 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.8 | -19.5 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 46.5 | -15.7 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10 | 16.7 | 46.6 | -29.9 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 51.7 | 15.0 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 52.5 | -27.5 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 8-10 | 44.4 | 51.7 | -7.3 | -2.94 | -16.3 |  |  | keep collecting (18/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 55.1 | -5.1 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.1 | -13.1 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 46.0 | -12.7 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 55.1 | -55.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 44.9 | 55.1 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-27 | 59.7 | 53.8 | 5.9 | +9.47 | 14.1 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 45.4 | 54.6 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 14-12 | 53.8 | 50.7 | 3.1 | +0.31 | 1.2 |  |  | keep collecting (26/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 45.4 | 4.6 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-11 | 59.3 | 54.3 | 5.0 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 45.4 | 4.6 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 37-27 | 57.8 | 50.6 | 7.2 | +6.47 | 10.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 32-21 | 60.4 | 54.3 | 6.1 | +8.04 | 15.2 |  |  | no edge shown yet |
| money_level+pin_move | total | 33-14 | 70.2 | 53.8 | 16.4 | +15.97 | 34.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 32-17 | 65.3 | 50.3 | 15.0 | +11.77 | 24.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 15-15 | 50.0 | 50.9 | -0.9 | -1.84 | -6.1 |  |  | no edge shown yet |
| pin_move+pin_value | total | 19-11 | 63.3 | 50.6 | 12.7 | +5.79 | 19.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 36-21 | 63.2 | 50.4 | 12.8 | +11.45 | 20.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 15-16 | 48.4 | 46.6 | 1.8 | -2.38 | -7.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 13-13 | 50.0 | 46.4 | 3.6 | -1.19 | -4.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | total | 10-5 | 66.7 | 45.4 | 21.3 | +3.97 | 26.5 |  |  | keep collecting (15/30) |
| follow_move+money_moving | total | 24-14 | 63.2 | 49.5 | 13.6 | +7.71 | 20.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 45-24 | 65.2 | 49.8 | 15.4 | +16.88 | 24.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 12-7 | 63.2 | 50.2 | 12.9 | +3.65 | 19.2 |  |  | keep collecting (19/30) |
| follow_move+rlm | total | 23-16 | 59.0 | 45.9 | 13.1 | +4.67 | 12.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 20-14 | 58.8 | 45.9 | 12.9 | +4.02 | 11.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 10-5 | 66.7 | 45.4 | 21.3 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 29-18 | 61.7 | 49.3 | 12.4 | +8.25 | 17.6 |  |  | no edge shown yet |
| money_delta+pin_move | total | 11-7 | 61.1 | 45.9 | 15.2 | +2.83 | 15.7 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | total | 7-1 | 87.5 | 45.4 | 42.1 | +5.24 | 65.5 |  |  | keep collecting (8/30) |
| money_delta+pin_value | total | 3-8 | 27.3 | 47.1 | -19.8 | -5.4 | -49.1 |  |  | keep collecting (11/30) |
| money_delta+rlm | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.97 | 35.5 |  |  | keep collecting (14/30) |
| money_delta+rlm_quiet | total | 7-3 | 70.0 | 45.4 | 24.6 | +3.32 | 33.2 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | total | 7-2 | 77.8 | 45.4 | 32.4 | +4.24 | 47.1 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 10-2 | 83.3 | 45.4 | 38.0 | +6.88 | 57.3 |  |  | keep collecting (12/30) |
| money_moving+rlm | total | 14-6 | 70.0 | 45.8 | 24.2 | +6.47 | 32.4 |  |  | keep collecting (20/30) |
| money_moving+rlm_quiet | total | 11-4 | 73.3 | 46.0 | 27.3 | +5.82 | 38.8 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | total | 10-3 | 76.9 | 45.4 | 31.5 | +5.88 | 45.2 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 21-13 | 61.8 | 45.9 | 15.8 | +5.89 | 17.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 18-11 | 62.1 | 46.0 | 16.1 | +5.24 | 18.1 |  |  | keep collecting (29/30) |
| pin_move+rlm_ratio | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| pin_rlm+pin_value | total | 3-1 | 75.0 | 45.4 | 29.6 | +1.57 | 39.3 |  |  | keep collecting (4/30) |
| pin_rlm+rlm | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 7-3 | 70.0 | 45.4 | 24.6 | +3.23 | 32.3 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_ratio | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 10-4 | 71.4 | 45.4 | 26.1 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 5-4 | 55.6 | 46.4 | 9.2 | +0.36 | 4.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | total | 5-4 | 55.6 | 46.4 | 9.2 | +0.36 | 4.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 45.4 | 29.6 | +1.57 | 39.3 |  |  | keep collecting (4/30) |
| rlm+rlm_quiet | total | 20-14 | 58.8 | 45.9 | 12.9 | +4.02 | 11.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 10-5 | 66.7 | 45.4 | 21.3 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 15-9 | 62.5 | 45.4 | 17.1 | +4.42 | 18.4 |  |  | keep collecting (24/30) |
| rlm_quiet+rlm_ratio | total | 7-4 | 63.6 | 45.4 | 18.3 | +2.23 | 20.2 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | total | 12-7 | 63.2 | 45.4 | 17.8 | +3.77 | 19.8 |  |  | keep collecting (19/30) |
| rlm_ratio+sharp_gap | total | 10-5 | 66.7 | 45.4 | 21.3 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 26-10 | 72.2 | 53.6 | 18.6 | +13.77 | 38.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 45.4 | 54.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 45.4 | 54.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 45.4 | 54.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 45.4 | 54.6 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 50.0 | 50.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.0 | 50.0 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 44-75-1 | 37.0 | -3.6 | -19.9 |  |
| rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 4.3 | -8.0 |  |
| rlm_quiet | close | pin $50k+ | 28-58-1 | 32.6 | -6.6 | -24.4 |  |
| pin_move | close | 40k+ bets | 134-125 | 51.7 | 2.0 | -3.0 |  |
| pin_move | close | pin $10-50k | 50-31 | 61.7 | 11.2 | 15.4 |  |
| pin_move | close | pin $50k+ | 81-92 | 46.8 | -2.6 | -12.0 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 10.0 | 12.3 |  |
| money_delta | close | 40k+ bets | 45-70 | 39.1 | -3.5 | -14.1 |  |
| money_delta | close | pin $10-50k | 13-21 | 38.2 | -7.8 | -27.2 |  |
| money_delta | close | pin $50k+ | 32-49 | 39.5 | -1.7 | -8.6 |  |
| pin_rlm | close | 40k+ bets | 21-36 | 36.8 | -1.2 | -15.6 |  |
| pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_rlm | close | pin $50k+ | 12-31 | 27.9 | -8.2 | -27.6 |  |
| pre_move | close | 40k+ bets | 6-11 | 35.3 | -5.8 | -21.5 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -2.2 | -24.5 |  |
| pre_move | close | pin $50k+ | 4-8 | 33.3 | -7.3 | -20.3 |  |
| follow_move | close | 40k+ bets | 208-201-2 | 50.9 | 0.5 | -4.9 |  |
| follow_move | close | pin $10-50k | 43-28 | 60.6 | 10.9 | 11.9 |  |
| follow_move | close | pin $50k+ | 100-109-2 | 47.8 | -3.0 | -10.7 |  |
| follow_move | close | pin limit <$10k | 65-64 | 50.4 | 0.4 | -4.6 |  |
| rlm | close | 40k+ bets | 49-82-1 | 37.4 | -3.4 | -19.2 |  |
| rlm | close | pin $10-50k | 19-19 | 50.0 | 5.6 | -5.2 |  |
| rlm | close | pin $50k+ | 30-63-1 | 32.3 | -7.0 | -24.8 |  |
| rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.7 | -26.4 |  |
| rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 15.7 | 13.1 |  |
| rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.8 | -40.2 |  |
| money_level | close | 40k+ bets | 209-142-2 | 59.5 | 2.2 | 3.0 |  |
| money_level | close | pin $10-50k | 66-45 | 59.5 | 4.4 | 8.8 |  |
| money_level | close | pin $50k+ | 143-97-2 | 59.6 | 1.2 | 0.3 |  |
| sharp_gap | close | 40k+ bets | 161-170-2 | 48.6 | -0.1 | -5.1 |  |
| sharp_gap | close | pin $10-50k | 57-49 | 53.8 | 3.1 | 0.9 |  |
| sharp_gap | close | pin $50k+ | 104-121-2 | 46.2 | -1.5 | -8.0 |  |
| money_moving | close | 40k+ bets | 138-171-2 | 44.7 | -4.6 | -13.6 |  |
| money_moving | close | pin $10-50k | 48-51 | 48.5 | -1.7 | -9.5 |  |
| money_moving | close | pin $50k+ | 90-120-2 | 42.9 | -6.0 | -15.6 |  |
| pin_value | close | 40k+ bets | 156-144 | 52.0 | 3.7 | 1.5 |  |
| pin_value | close | pin $10-50k | 27-25 | 51.9 | 2.7 | -2.6 |  |
| pin_value | close | pin $50k+ | 43-46 | 48.3 | 3.7 | 5.3 |  |
| pin_value | close | pin limit <$10k | 86-73 | 54.1 | 4.1 | 0.7 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 13.4 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 13.4 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 2.2 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.2 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 3.6 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 49-82-1 | 37.4 | -3.4 | -19.2 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 44-75-1 | 37.0 | -3.6 | -19.9 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.7 | -26.4 |  |
| follow_move+sharp_gap | close | 40k+ bets | 74-77-1 | 49.0 | -0.0 | -7.3 |  |
| money_level+pin_value | close | 40k+ bets | 38-28 | 57.6 | 4.7 | 8.2 |  |
| rlm+rlm_quiet | close | 40k+ bets | 44-73-1 | 37.6 | -2.8 | -18.5 |  |
| rlm+rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.7 | -26.4 |  |
| rlm+sharp_gap | close | 40k+ bets | 29-49 | 37.2 | -4.5 | -22.9 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 15-31 | 32.6 | -5.6 | -30.1 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 24-40 | 37.5 | -3.7 | -22.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 20-38 | 34.5 | -4.7 | -26.4 |  |
| money_level+sharp_gap | close | 40k+ bets | 98-73-2 | 57.3 | 1.6 | 3.8 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.5 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 6-11 | 35.3 | -5.8 | -21.5 |  |
| follow_move+money_level | close | 40k+ bets | 83-48-1 | 63.4 | 4.3 | 6.5 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -12.7 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -13.0 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | -0.1 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 29-22 | 56.9 | 9.4 | 11.5 |  |
| pin_value+rlm | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -24.6 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -24.6 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.6 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 30-36 | 45.5 | 0.1 | -8.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 2.1 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -0.4 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -2.3 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | -1.2 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 48.3 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 55.1 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 15.0 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -3.2 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 26-35 | 42.6 | -3.2 | -8.7 |  |
| money_moving+pre_move | close | 40k+ bets | 3-5 | 37.5 | -3.7 | -29.6 |  |
| money_moving+sharp_gap | close | 40k+ bets | 94-111-1 | 45.9 | -2.4 | -8.6 |  |
| follow_move+money_moving | close | 40k+ bets | 59-78-2 | 43.1 | -6.6 | -19.3 |  |
| money_moving+rlm | close | 40k+ bets | 25-48-1 | 34.2 | -7.2 | -28.5 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 20-40-1 | 33.3 | -7.5 | -30.5 |  |
| money_level+money_moving | close | 40k+ bets | 82-67-1 | 55.0 | -1.8 | -2.2 |  |
| money_level+pin_move | close | 40k+ bets | 73-42 | 63.5 | 5.7 | 8.9 |  |
| money_moving+pin_move | close | 40k+ bets | 63-69 | 47.7 | -1.3 | -11.6 |  |
| pin_move+pin_value | close | 40k+ bets | 32-36 | 47.1 | 1.1 | -5.8 |  |
| pin_move+sharp_gap | close | 40k+ bets | 71-70 | 50.4 | 2.1 | -5.2 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 0.1 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 13.2 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -3.7 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -0.5 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 18-35 | 34.0 | -8.1 | -30.0 |  |
| follow_move+pin_rlm | close | 40k+ bets | 19-30 | 38.8 | -0.0 | -18.8 |  |
| money_delta+money_level | close | 40k+ bets | 9-9 | 50.0 | 9.3 | 12.7 |  |
| money_delta+money_moving | close | 40k+ bets | 42-59 | 41.6 | -1.0 | -7.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 15-21 | 41.7 | 3.0 | -3.4 |  |
| money_delta+rlm | close | 40k+ bets | 17-31 | 35.4 | -6.1 | -26.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 14-22 | 38.9 | -0.6 | -18.4 |  |
| money_delta+sharp_gap | close | 40k+ bets | 38-52 | 42.2 | 0.3 | -5.2 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -20.9 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 20-28 | 41.7 | 2.7 | -4.6 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 19-30 | 38.8 | -0.7 | -17.6 |  |
| pin_rlm+rlm | close | 40k+ bets | 19-30 | 38.8 | -0.0 | -18.8 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 19-30 | 38.8 | -0.0 | -18.8 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 21-36 | 36.8 | -1.2 | -15.6 |  |
| follow_move+pin_move | close | 40k+ bets | 111-98 | 53.1 | 2.8 | -1.1 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 37-56 | 39.8 | -1.4 | -14.8 |  |
| money_delta+pin_move | close | 40k+ bets | 22-33 | 40.0 | -2.9 | -20.6 |  |
| money_delta+pin_value | close | 40k+ bets | 5-15 | 25.0 | -16.3 | -31.3 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 12-24 | 33.3 | -7.5 | -31.8 |  |
| pin_move+pin_rlm | close | 40k+ bets | 19-33 | 36.5 | -2.3 | -26.3 |  |
| pin_move+rlm | close | 40k+ bets | 41-61 | 40.2 | -1.4 | -14.8 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 18-28 | 39.1 | -0.3 | -21.0 |  |
| pin_rlm+pin_value | close | 40k+ bets | 4-13 | 23.5 | -12.2 | -30.2 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 15-24 | 38.5 | 1.0 | -17.6 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 3-8 | 27.3 | -10.4 | -49.3 |  |
| money_delta+pre_move | close | 40k+ bets | 3-4 | 42.9 | 2.2 | -19.6 |  |
| money_level+pre_move | close | 40k+ bets | 2-1 | 66.7 | 21.8 | 23.4 |  |
| pin_move+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.4 | -38.9 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -29.7 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -55.1 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 6.5 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 54.6 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 14-14 | 50.0 | 0.8 | -6.1 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -2.2 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-9 | 62.5 | 8.3 | 17.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -29.7 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 20.1 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 26-18 | 59.1 | 9.4 | 9.9 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -6.8 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 32-29 | 52.5 | 2.2 | -0.8 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 29.7 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.8 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 21-16 | 56.8 | 7.4 | 5.2 |  |
| follow_move+rlm | close | pin $10-50k | 19-19 | 50.0 | 5.6 | -5.2 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 4.3 | -8.0 |  |
| money_moving+rlm | close | pin $10-50k | 13-8 | 61.9 | 17.6 | 17.0 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 10-6 | 62.5 | 18.5 | 18.2 |  |
| rlm+rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 4.3 | -8.0 |  |
| money_level+money_moving | close | pin $10-50k | 29-19 | 60.4 | 5.0 | 11.6 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 15.6 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 27-18 | 60.0 | 9.3 | 11.6 |  |
| money_moving+pin_value | close | pin $10-50k | 12-14 | 46.2 | -4.3 | -13.3 |  |
| pin_move+pin_value | close | pin $10-50k | 17-11 | 60.7 | 10.9 | 14.5 |  |
| pin_move+sharp_gap | close | pin $10-50k | 30-21 | 58.8 | 8.6 | 11.1 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 12-17 | 41.4 | -4.7 | -21.2 |  |
| money_delta+sharp_gap | close | pin $10-50k | 11-13 | 45.8 | -0.0 | -12.9 |  |
| follow_move+money_delta | close | pin $10-50k | 9-6 | 60.0 | 15.7 | 13.7 |  |
| follow_move+pin_move | close | pin $10-50k | 39-23 | 62.9 | 12.7 | 17.3 |  |
| follow_move+pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| follow_move+pin_value | close | pin $10-50k | 11-7 | 61.1 | 12.5 | 15.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 15.7 | 13.1 |  |
| money_delta+pin_move | close | pin $10-50k | 9-8 | 52.9 | 7.9 | 0.4 |  |
| money_delta+pin_rlm | close | pin $10-50k | 6-2 | 75.0 | 31.6 | 41.7 |  |
| money_delta+pin_value | close | pin $10-50k | 2-9 | 18.2 | -27.4 | -66.0 |  |
| money_delta+rlm | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.9 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 6-4 | 60.0 | 16.2 | 14.1 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 23.0 | 25.9 |  |
| money_moving+pin_rlm | close | pin $10-50k | 9-3 | 75.0 | 30.9 | 41.4 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 9-4 | 69.2 | 25.1 | 30.5 |  |
| pin_move+pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_move+rlm | close | pin $10-50k | 17-14 | 54.8 | 9.7 | 4.0 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 14-12 | 53.8 | 8.7 | 2.3 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_rlm+pin_value | close | pin $10-50k | 3-2 | 60.0 | 17.8 | 11.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 6-4 | 60.0 | 16.2 | 13.2 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 9-5 | 64.3 | 20.0 | 21.2 |  |
| pin_value+rlm | close | pin $10-50k | 5-5 | 50.0 | 5.3 | -6.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 5-5 | 50.0 | 5.3 | -6.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.8 | 11.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 15.7 | 13.1 |  |
| rlm+sharp_gap | close | pin $10-50k | 13-10 | 56.5 | 11.8 | 6.8 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 6-5 | 54.5 | 10.6 | 2.9 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 10-8 | 55.6 | 11.1 | 5.1 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 9-6 | 60.0 | 15.7 | 13.1 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 54.6 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 54.6 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 54.6 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 54.6 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 30-63-1 | 32.3 | -7.0 | -24.8 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 28-58-1 | 32.6 | -6.6 | -24.4 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.8 | -40.2 |  |
| follow_move+sharp_gap | close | pin $50k+ | 48-59-1 | 44.9 | -3.9 | -14.3 |  |
| money_level+pin_value | close | pin $50k+ | 23-19 | 54.8 | 2.7 | 2.8 |  |
| rlm+rlm_quiet | close | pin $50k+ | 28-56-1 | 33.3 | -5.5 | -22.7 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -11.8 | -40.2 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-39 | 29.1 | -11.3 | -35.3 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-26 | 25.7 | -10.6 | -40.5 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-32 | 30.4 | -9.4 | -33.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-32 | 25.6 | -11.8 | -40.2 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.9 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 4-8 | 33.3 | -7.3 | -20.3 |  |
| follow_move+money_level | close | pin $50k+ | 58-40-1 | 59.2 | -1.1 | -3.8 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -12.7 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -9.7 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 0.7 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 14-15 | 48.3 | 1.8 | -1.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -16.1 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -16.1 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 60-49-2 | 55.0 | -1.2 | -2.1 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 3.4 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 0.9 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -1.0 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 1.0 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.7 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 16-22 | 42.1 | -0.4 | -10.5 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 48.3 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 55.1 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 15.0 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -1.8 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 14-21 | 40.0 | -2.3 | -5.2 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 0.7 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 36-51 | 41.4 | -6.8 | -23.6 |  |
| pin_move+pin_value | close | pin $50k+ | 14-24 | 36.8 | -6.1 | -20.8 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 14.8 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -2.7 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 0.8 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-29 | 23.7 | -17.5 | -47.2 |  |
| follow_move+money_moving | close | pin $50k+ | 38-62-2 | 38.0 | -11.7 | -28.1 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-25 | 28.6 | -8.1 | -34.8 |  |
| money_delta+money_level | close | pin $50k+ | 7-9 | 43.8 | 4.2 | 3.2 |  |
| money_delta+money_moving | close | pin $50k+ | 30-42 | 41.7 | 0.5 | -2.5 |  |
| money_delta+pin_rlm | close | pin $50k+ | 9-19 | 32.1 | -5.2 | -16.2 |  |
| money_delta+rlm | close | pin $50k+ | 8-26 | 23.5 | -16.9 | -46.9 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-19 | 29.6 | -8.5 | -33.1 |  |
| money_delta+sharp_gap | close | pin $50k+ | 27-39 | 40.9 | 0.4 | -2.4 |  |
| money_level+money_moving | close | pin $50k+ | 53-48-1 | 52.5 | -5.0 | -8.7 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -39.8 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 11-25 | 30.6 | -6.7 | -20.0 |  |
| money_moving+rlm | close | pin $50k+ | 12-40-1 | 23.1 | -17.2 | -46.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -9.9 | -35.0 |  |
| money_moving+sharp_gap | close | pin $50k+ | 62-82-1 | 43.1 | -4.4 | -11.8 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-25 | 28.6 | -8.1 | -34.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -8.1 | -34.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 12-31 | 27.9 | -8.2 | -27.6 |  |
| follow_move+pin_move | close | pin $50k+ | 69-74 | 48.3 | -2.1 | -10.2 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 23-44 | 34.3 | -5.4 | -21.5 |  |
| money_delta+pin_move | close | pin $50k+ | 13-25 | 34.2 | -7.8 | -30.0 |  |
| money_delta+pin_value | close | pin $50k+ | 3-6 | 33.3 | -2.6 | 11.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-20 | 23.1 | -16.6 | -49.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-34-1 | 22.7 | -17.0 | -47.9 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-28 | 26.3 | -10.6 | -43.7 |  |
| pin_move+rlm | close | pin $50k+ | 24-47 | 33.8 | -6.3 | -23.1 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-23 | 28.1 | -9.2 | -39.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 41-49 | 45.6 | -1.6 | -14.3 |  |
| pin_rlm+pin_value | close | pin $50k+ | 1-11 | 8.3 | -24.7 | -47.5 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-20 | 31.0 | -4.3 | -28.2 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -33.9 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 2-4 | 33.3 | -6.5 | -38.3 |  |
| money_level+pre_move | close | pin $50k+ | 2-1 | 66.7 | 21.8 | 23.4 |  |
| money_moving+pre_move | close | pin $50k+ | 2-3 | 40.0 | -1.9 | -25.9 |  |
| money_level+pin_move | close | pin $50k+ | 44-30 | 59.5 | 0.2 | -3.1 |  |
| pin_move+pre_move | close | pin $50k+ | 1-2 | 33.3 | -1.4 | -38.9 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -29.7 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -55.1 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 25.0 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 4-0 | 100.0 | 50.0 | 86.4 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.2 | -28.5 | 0.31 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.6 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 61-63 | 49.2 | -3.3 | -6.8 | 0.68 |
| pin_move | early | pin $10-50k | 20-25 | 44.4 | -7.6 | -20.9 | 0.22 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.3 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 41-37 | 52.6 | -0.0 | 2.5 | 0.89 |
| pin_rlm | early | <10k bets | 8-12 | 40.0 | 8.8 | 14.3 | 0.15 |
| pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.1 | -24.6 | 0.64 |
| pin_rlm | early | pin limit <$10k | 6-7 | 46.2 | 14.1 | 35.2 | -0.12 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.3 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.4 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 31-54-1 | 36.5 | 0.8 | -8.7 | -0.17 |
| pre_move | early | pin $10-50k | 9-16 | 36.0 | 2.5 | -10.4 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.7 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 21-32-1 | 39.6 | 3.0 | 0.5 | 0.15 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 5.1 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-38-1 | 48.6 | -2.2 | -6.8 | -0.14 |
| follow_move | early | pin $10-50k | 21-22 | 48.8 | -2.2 | -6.6 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.4 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.0 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -9.3 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.4 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.1 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.8 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.5 | -19.9 | -0.06 |
| money_level | early | <10k bets | 194-120-2 | 61.8 | 4.3 | 6.6 | -0.27 |
| money_level | early | pin $10-50k | 58-51 | 53.2 | -2.7 | -5.9 | -0.1 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 1.1 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 114-65-2 | 63.7 | 5.4 | 8.6 | -0.52 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.5 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.3 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 161-132-1 | 54.9 | 7.1 | 8.1 | 0.0 |
| sharp_gap | early | pin $10-50k | 51-52 | 49.5 | 1.5 | -3.4 | -0.36 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.8 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 95-70-1 | 57.6 | 9.8 | 14.5 | 0.14 |
| money_moving | early | <10k bets | 38-31 | 55.1 | 4.8 | 5.0 | -0.44 |
| money_moving | early | pin $10-50k | 18-12 | 60.0 | 10.2 | 18.8 | -0.07 |
| money_moving | early | pin limit <$10k | 16-16 | 50.0 | -1.4 | -8.7 | -0.76 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.4 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.6 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 90-94 | 48.9 | 0.9 | -4.4 | 0.23 |
| pin_value | early | pin $10-50k | 18-16 | 52.9 | 2.7 | 7.4 | 0.09 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 51.7 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 74-82 | 47.4 | -0.2 | -8.2 | 0.25 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.4 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 10.3 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.1 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 16.5 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 1.1 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 0.9 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.0 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 0.6 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -4.9 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 20.3 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 20.3 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 5.1 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -54.6 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.2 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 0.2 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.1 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -45.4 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -45.4 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.1 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 2.8 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.4 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.9 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 18-14 | 56.2 | 3.7 | 8.4 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-15 | 59.5 | 3.9 | 7.7 | -0.82 |
| money_level+pin_value | early | <10k bets | 25-19 | 56.8 | 4.3 | 7.3 | -0.19 |
| money_level+sharp_gap | early | <10k bets | 109-60 | 64.5 | 9.9 | 17.8 | -0.2 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 3.9 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-13 | 61.8 | 13.2 | 22.3 | -0.37 |
| pin_value+sharp_gap | early | <10k bets | 27-28 | 49.1 | 2.8 | -1.3 | 0.38 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -23.7 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -29.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -29.7 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -9.3 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.2 | -28.5 | 0.31 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.6 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-16 | 44.8 | -3.4 | 0.7 | 0.75 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.4 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 6.0 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 34-23 | 59.6 | 8.5 | 20.8 | 0.32 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.5 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.0 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-5 | 50.0 | 10.7 | 5.3 | -1.21 |
| pre_move+sharp_gap | early | <10k bets | 31-54-1 | 36.5 | 0.8 | -8.7 | -0.17 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -8.0 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-28 | 59.4 | -0.1 | 0.2 | 0.38 |
| money_moving+pin_move | early | <10k bets | 5-7 | 41.7 | -13.4 | -26.6 | -0.3 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 3.7 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 0.5 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -29.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 8-12 | 40.0 | 8.8 | 14.3 | 0.15 |
| pin_rlm+sharp_gap | early | <10k bets | 8-12 | 40.0 | 8.8 | 14.3 | 0.15 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 2.8 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 30.0 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.4 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 27.5 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -5.1 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.5 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 14.7 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 7.8 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -9.7 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 70.3 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.1 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 70.3 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 1.7 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -10.8 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 21.8 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 6-4 | 60.0 | 27.2 | 75.8 | 0.68 |
| pin_move+pre_move | early | <10k bets | 6-4 | 60.0 | 27.2 | 75.8 | 0.68 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 27.4 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 50.0 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 55.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.1 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.1 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -55.1 | -100.0 | 0.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 5.2 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 34-31 | 52.3 | -0.6 | -2.9 | -0.36 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.7 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.1 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-16 | 36.0 | 2.5 | -10.4 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 7.2 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 6.2 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -3.7 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 15.0 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 21.2 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 11-9 | 55.0 | 1.9 | 4.9 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-7 | 46.2 | -9.7 | -17.0 | -0.32 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.8 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-5 | 61.5 | 15.8 | 31.9 | 0.17 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.2 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.1 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -0.7 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.6 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -1.9 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 26.3 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 12.5 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 51.7 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -5.1 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.4 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.0 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.0 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 25.3 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.1 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 70.3 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 20.3 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-5 | 28.6 | -1.1 | -24.6 | 0.64 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-5 | 28.6 | -1.1 | -24.6 | 0.64 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -8.4 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -0.5 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 9-10 | 47.4 | -3.2 | -13.2 | -0.88 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -5.1 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 6.5 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 51.3 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.6 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -29.7 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -29.7 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -34.7 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 55.1 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -29.7 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 55.1 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -55.1 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.4 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.2 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.3 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 44.9 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -29.7 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -29.7 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -70.3 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -70.3 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 14-12 | 53.8 | 1.3 | 1.7 | -0.37 |
| money_level+sharp_gap | early | pin limit <$10k | 63-28 | 69.2 | 13.7 | 25.5 | -0.3 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.5 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.4 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -29.7 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.4 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.8 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-11 | 42.1 | -4.9 | 5.3 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.0 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 4.1 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 13-8 | 61.9 | 6.4 | 11.4 | -1.32 |
| pin_move+sharp_gap | early | pin limit <$10k | 25-12 | 67.6 | 16.6 | 41.5 | 0.79 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 9.1 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -12.7 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.9 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.4 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 21-32-1 | 39.6 | 3.0 | 0.5 | 0.15 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -12.0 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-8 | 52.9 | 3.1 | -1.2 | -0.84 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 6.7 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | 0.3 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -29.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 6-7 | 46.2 | 14.1 | 35.2 | -0.12 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 6-7 | 46.2 | 14.1 | 35.2 | -0.12 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -8.2 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.3 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 31.9 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -16.4 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.9 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -4.7 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-13 | 67.5 | 6.6 | 11.9 | 0.44 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.3 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -16.3 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -55.1 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -27.5 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -27.5 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 6-2 | 75.0 | 41.4 | 119.8 | 0.95 |
| pin_move+pre_move | early | pin limit <$10k | 6-2 | 75.0 | 41.4 | 119.8 | 0.95 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 1.4 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 48.3 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 44.9 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.6 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-3 | 0.0 | -51.5 | -100.0 | -1.0 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 70.3 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 70.3 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.1 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.1 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.1 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.1 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 55.1 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 55.1 | 92.6 | 0.5 |
