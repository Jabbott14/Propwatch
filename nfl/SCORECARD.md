# NFL scorecard

Generated 2026-12-25 21:08 UTC. 117 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 74 on or after it (forward).**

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
this sample ran **55.2% favourites** (n=116)
**55.6% overs** (n=117) and **69.8% moneyline favourites** (n=116) and **50.9% team-total overs** (n=234).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=74 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | both | 46-43 | 51.7 | 50.7 | 1.0 | +1.22 | 1.4 | 0.58 | 47.2 | no edge shown yet |
| pin_rlm | both | 7-8 | 46.7 | 36.6 | 10.0 | +5.78 | 38.5 | 0.46 | 53.3 | keep collecting (15/30) |
| pre_move | both | 23-40-1 | 36.5 | 38.4 | -1.9 | -2.38 | -3.7 | -0.14 | 42.2 | no edge shown yet |
| follow_move | both | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 50.5 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 128-91-2 | 58.4 | 55.7 | 2.8 | +2.09 | 0.9 | -0.23 | 37.6 | no edge shown yet |
| sharp_gap | both | 105-97-1 | 52.0 | 47.7 | 4.3 | +9.8 | 4.8 | -0.04 | 40.9 | no edge shown yet |
| money_moving | both | 23-21 | 52.3 | 49.9 | 2.3 | +1.1 | 2.5 | -0.72 | 29.5 | no edge shown yet |
| pin_value | both | 58-72 | 44.6 | 48.0 | -3.4 | -13.77 | -10.6 | 0.26 | 40.0 | no edge shown yet |
| book_lag | both | 12-8 | 60.0 | 48.3 | 11.7 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 38.5 | -1.0 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.2 | 12.7 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 40.2 | -6.9 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 38.3 | 0.7 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 50.5 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 15-16 | 48.4 | 51.3 | -2.9 | -2.78 | -9.0 | -0.19 | 35.5 | no edge shown yet |
| money_level+sharp_gap | both | 66-44 | 60.0 | 53.1 | 6.9 | +11.4 | 10.4 | -0.2 | 38.2 | no edge shown yet |
| pin_value+sharp_gap | both | 15-24 | 38.5 | 45.8 | -7.4 | -7.47 | -19.1 | 0.26 | 43.6 | no edge shown yet |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 50.4 | -6.7 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 28-23 | 54.9 | 55.7 | -0.8 | -3.41 | -6.7 | 0.07 | 41.2 | no edge shown yet |
| pre_move+sharp_gap | both | 23-40-1 | 36.5 | 38.4 | -1.9 | -2.38 | -3.7 | -0.14 | 42.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 35.6 | -3.9 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.4 | -18.0 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 13-11-1 | 54.2 | 49.6 | 4.6 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 49.6 | -6.8 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 9-9 | 50.0 | 49.7 | 0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| pin_move+sharp_gap | both | 24-18 | 57.1 | 49.3 | 7.8 | +8.7 | 20.7 | 0.14 | 47.6 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 51.0 | 9.0 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 52.6 | 27.4 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 49.3 | -16.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 49.5 | 0.5 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 50.4 | -10.4 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 50.7 | -0.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 50.2 | -16.9 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 6-3 | 66.7 | 37.3 | 29.4 | +8.58 | 95.3 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_move+pre_move | both | 6-3 | 66.7 | 37.3 | 29.4 | +8.58 | 95.3 | 0.64 | 66.7 | keep collecting (9/30) |
| pin_rlm+pre_move | both | 7-8 | 46.7 | 36.6 | 10.0 | +5.78 | 38.5 | 0.46 | 53.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 7-8 | 46.7 | 36.6 | 10.0 | +5.78 | 38.5 | 0.46 | 53.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 35.6 | 2.8 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 35.6 | -10.6 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 37.6 | 33.9 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 38.4 | 61.6 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.3 | 28.4 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 45.9 | 54.1 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-12 | 45.5 | 46.6 | -1.1 | +1.55 | 7.1 | 0.85 | 50.0 | keep collecting (22/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 39.5 | 4.9 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 49.3 | 50.7 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 12-11 | 52.2 | 53.3 | -1.2 | -0.71 | -3.1 | -1.14 | 30.4 | keep collecting (23/30) |
| money_moving+sharp_gap | both | 14-9 | 60.9 | 48.5 | 12.3 | +5.42 | 23.6 | -0.65 | 43.5 | keep collecting (23/30) |
| follow_move+money_moving | both | 5-3 | 62.5 | 49.8 | 12.7 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 4-6 | 40.0 | 52.6 | -12.6 | -3.14 | -31.4 | -0.36 | 30.0 | keep collecting (10/30) |
| money_moving+pin_value | both | 3-5 | 37.5 | 48.9 | -11.4 | -2.36 | -29.5 | -0.5 | 50.0 | keep collecting (8/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 39.7 | 3.1 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 50.7 | 49.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-2 | 60.0 | 38.4 | 21.6 | +1.75 | 35.0 | -0.5 | 20.0 | keep collecting (5/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 50.1 | 9.9 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-4 | 33.3 | 39.4 | -6.1 | -0.53 | -8.8 | 0.63 | 66.7 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 35.6 | 64.4 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 50.7 | 49.3 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| pin_move | moneyline | 19-16 | 54.3 | 52.1 | 2.2 | +3.58 | 10.2 | 1.27 | 62.9 | no edge shown yet |
| pin_move | spread | 13-15 | 46.4 | 49.8 | -3.3 | -3.16 | -11.3 | 0.09 | 32.1 | keep collecting (28/30) |
| pin_move | total | 14-12 | 53.8 | 50.0 | 3.8 | +0.79 | 3.0 | 0.19 | 42.3 | keep collecting (26/30) |
| pin_rlm | moneyline | 5-8 | 38.5 | 35.6 | 2.8 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 14-28-1 | 33.3 | 35.6 | -2.3 | +1.42 | 3.3 | -0.44 | 37.2 | no edge shown yet |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 8-11 | 42.1 | 43.2 | -1.1 | -3.67 | -19.3 | 0.58 | 57.9 | keep collecting (19/30) |
| follow_move | spread | 25-26-1 | 49.0 | 50.0 | -1.0 | -2.87 | -5.5 | -0.17 | 28.8 | no edge shown yet |
| rlm | spread | 8-10 | 44.4 | 50.5 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 50.7 | -0.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 49-24-1 | 67.1 | 61.6 | 5.5 | -2.97 | -4.0 | -0.24 | 45.9 | no edge shown yet |
| money_level | spread | 38-34-1 | 52.8 | 49.7 | 3.1 | +0.09 | 0.1 | -0.1 | 31.5 | no edge shown yet |
| money_level | total | 41-33 | 55.4 | 55.7 | -0.3 | +4.97 | 6.7 | -0.35 | 35.1 | no edge shown yet |
| sharp_gap | moneyline | 29-38-1 | 43.3 | 43.3 | -0.1 | +0.07 | 0.1 | -0.42 | 39.7 | no edge shown yet |
| sharp_gap | spread | 35-29 | 54.7 | 49.8 | 4.9 | +2.16 | 3.4 | -0.08 | 35.9 | no edge shown yet |
| sharp_gap | total | 41-30 | 57.7 | 49.9 | 7.8 | +7.57 | 10.7 | 0.37 | 46.5 | no edge shown yet |
| money_moving | moneyline | 3-5 | 37.5 | 46.4 | -8.9 | -1.25 | -15.7 | -1.8 | 37.5 | keep collecting (8/30) |
| money_moving | spread | 13-7 | 65.0 | 49.9 | 15.1 | +4.93 | 24.7 | -0.17 | 30.0 | keep collecting (20/30) |
| money_moving | total | 7-9 | 43.8 | 51.7 | -7.9 | -2.58 | -16.1 | -0.88 | 25.0 | keep collecting (16/30) |
| pin_value | moneyline | 4-12 | 25.0 | 37.4 | -12.4 | -1.02 | -6.3 | 1.59 | 56.2 | keep collecting (16/30) |
| pin_value | spread | 12-10 | 54.5 | 49.6 | 4.9 | +0.48 | 2.2 | 0.11 | 31.8 | keep collecting (22/30) |
| pin_value | total | 13-20 | 39.4 | 48.2 | -8.8 | -8.41 | -25.5 | 0.06 | 42.4 | DROP: below break-even |
| pin_value | tt_away | 14-12 | 53.8 | 50.0 | 3.8 | +0.0 | 0.0 | -0.08 | 30.8 | keep collecting (26/30) |
| pin_value | tt_home | 15-18 | 45.5 | 50.2 | -4.7 | -4.83 | -14.6 | 0.18 | 42.4 | no edge shown yet |
| book_lag | moneyline | 7-5 | 58.3 | 47.6 | 10.7 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 49.3 | 13.2 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 36.0 | -2.7 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 49.8 | 6.4 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 35.6 | -14.2 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 35.6 | -3.9 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 35.6 | -2.3 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 35.6 | -23.1 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 35.6 | -24.5 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 14-28-1 | 33.3 | 35.6 | -2.3 | +1.42 | 3.3 | -0.44 | 37.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 54.8 | 11.9 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 54.8 | 11.9 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 11-7 | 61.1 | 62.8 | -1.7 | -2.99 | -16.6 | 0.57 | 55.6 | keep collecting (18/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 35.6 | 2.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 35.6 | -10.6 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 5-8 | 38.5 | 35.6 | 2.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 5-8 | 38.5 | 35.6 | 2.8 | +3.92 | 30.2 | 0.38 | 46.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 35.6 | 31.1 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 35.6 | 64.4 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 35.6 | 64.4 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 16-9 | 64.0 | 56.3 | 7.7 | +1.05 | 4.2 | -0.8 | 40.0 | keep collecting (25/30) |
| pin_move+sharp_gap | moneyline | 9-7 | 56.2 | 48.2 | 8.0 | +6.04 | 37.7 | 0.03 | 50.0 | keep collecting (16/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 37.5 | 9.1 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-3 | 57.1 | 35.6 | 21.5 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| pin_move+pre_move | moneyline | 4-3 | 57.1 | 35.6 | 21.5 | +6.72 | 96.0 | 0.54 | 57.1 | keep collecting (7/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 35.6 | 64.4 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 39.2 | 10.8 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 39.7 | 3.1 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 35.6 | 4.4 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 35.6 | 64.4 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 2-1 | 66.7 | 54.8 | 11.9 | +0.15 | 4.8 | -4.1 | 33.3 | keep collecting (3/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 64.4 | -14.4 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pre_move | moneyline | 2-2 | 50.0 | 35.6 | 14.4 | +0.88 | 22.0 | -0.63 | 25.0 | keep collecting (4/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 35.6 | -2.3 | +0.6 | 20.0 | 0.93 | 66.7 | keep collecting (3/30) |
| money_moving+sharp_gap | moneyline | 2-2 | 50.0 | 35.6 | 14.4 | +1.62 | 40.5 | -2.47 | 50.0 | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 49.6 | 14.1 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 49.5 | 7.6 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 49.9 | 13.7 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 50.5 | -6.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 50.4 | -9.2 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-7 | 58.8 | 49.6 | 9.3 | +1.7 | 10.0 | 0.21 | 35.3 | keep collecting (17/30) |
| money_level+sharp_gap | spread | 25-20 | 55.6 | 49.6 | 5.9 | +2.4 | 5.3 | -0.07 | 35.6 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-8 | 50.0 | 49.7 | 0.3 | -1.0 | -6.2 | 0.0 | 31.2 | keep collecting (16/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 50.4 | -6.7 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 13-11-1 | 54.2 | 49.6 | 4.6 | +1.08 | 4.3 | -0.44 | 28.0 | keep collecting (24/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 49.6 | -6.8 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 9-9 | 50.0 | 49.7 | 0.3 | -0.7 | -3.9 | -0.28 | 38.9 | keep collecting (18/30) |
| money_level+pin_move | spread | 8-11 | 42.1 | 49.5 | -7.4 | -3.67 | -19.3 | -0.24 | 26.3 | keep collecting (19/30) |
| pin_move+sharp_gap | spread | 6-7 | 46.2 | 49.5 | -3.4 | -1.53 | -11.8 | -0.35 | 30.8 | keep collecting (13/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 49.3 | -16.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 49.5 | 0.5 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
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
| money_moving+sharp_gap | spread | 7-2 | 77.8 | 49.6 | 28.2 | +4.29 | 47.7 | -0.11 | 44.4 | keep collecting (9/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 49.8 | 12.7 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 49.3 | 50.7 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 49.5 | 0.5 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 2-1 | 66.7 | 49.3 | 17.4 | +0.77 | 25.7 | 0.67 | 66.7 | keep collecting (3/30) |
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
| money_level+pin_move | total | 9-5 | 64.3 | 54.8 | 9.5 | +3.24 | 23.2 | -0.14 | 42.9 | keep collecting (14/30) |
| pre_move+sharp_gap | total | 8-11 | 42.1 | 43.2 | -1.1 | -3.67 | -19.3 | 0.58 | 57.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 25-15 | 62.5 | 55.1 | 7.4 | +7.96 | 19.9 | 0.03 | 40.0 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 43.2 | -3.2 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 6-8 | 42.9 | 48.1 | -5.2 | -2.77 | -19.8 | 0.29 | 57.1 | keep collecting (14/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 9-4 | 69.2 | 50.5 | 18.7 | +4.19 | 32.2 | 0.77 | 61.5 | keep collecting (13/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.4 | 0.12 | 25.0 | keep collecting (8/30) |
| money_level+pin_value | total | 5-8 | 38.5 | 54.7 | -16.2 | -3.48 | -26.7 | -0.54 | 38.5 | keep collecting (13/30) |
| money_level+money_moving | total | 5-5 | 50.0 | 56.8 | -6.8 | -0.4 | -4.0 | -1.3 | 20.0 | keep collecting (10/30) |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 48.6 | -28.6 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-5 | 50.0 | 52.7 | -2.7 | -0.49 | -4.9 | -0.4 | 40.0 | keep collecting (10/30) |
| money_moving+pre_move | total | 1-2 | 33.3 | 43.2 | -9.9 | -1.13 | -37.7 | 0.33 | 66.7 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 37-46-1 | 44.6 | 43.5 | 1.1 | -2.17 | -2.6 |  |  | no edge shown yet |
| pin_move | both | 93-88 | 51.4 | 49.7 | 1.7 | -3.05 | -1.7 |  |  | no edge shown yet |
| money_delta | both | 33-43 | 43.4 | 44.7 | -1.3 | -2.06 | -2.7 |  |  | no edge shown yet |
| pin_rlm | both | 16-26 | 38.1 | 42.0 | -3.9 | -3.83 | -9.1 |  |  | no edge shown yet |
| pre_move | both | 2-3 | 40.0 | 40.2 | -0.2 | -1.11 | -22.2 |  |  | keep collecting (5/30) |
| follow_move | both | 143-133-2 | 51.8 | 50.2 | 1.6 | -5.82 | -2.1 |  |  | no edge shown yet |
| rlm | both | 39-49-1 | 44.3 | 43.6 | 0.7 | -3.43 | -3.9 |  |  | no edge shown yet |
| rlm_ratio | both | 14-24 | 36.8 | 42.5 | -5.7 | -8.13 | -21.4 |  |  | no edge shown yet |
| money_level | both | 123-96-2 | 56.2 | 55.2 | 0.9 | -5.54 | -2.5 |  |  | no edge shown yet |
| sharp_gap | both | 99-102-2 | 49.3 | 48.5 | 0.8 | -1.42 | -0.7 |  |  | no edge shown yet |
| money_moving | both | 96-111-2 | 46.4 | 50.6 | -4.2 | -18.12 | -8.7 |  |  | DROP: below break-even |
| pin_value | both | 90-98 | 47.9 | 48.4 | -0.6 | -6.42 | -3.4 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 38.5 | -0.7 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 51-32-1 | 61.4 | 56.5 | 4.9 | +2.3 | 2.7 |  |  | no edge shown yet |
| follow_move+money_moving | both | 42-49-2 | 46.2 | 50.9 | -4.8 | -12.82 | -13.8 |  |  | no edge shown yet |
| money_level+money_moving | both | 54-50-1 | 51.9 | 55.7 | -3.8 | -8.02 | -7.6 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 13-24 | 35.1 | 44.4 | -9.3 | -8.07 | -21.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 42-46 | 47.7 | 50.1 | -2.4 | -9.81 | -11.2 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 65-71-1 | 47.8 | 49.5 | -1.7 | -3.47 | -2.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 49-48 | 50.5 | 48.6 | 1.9 | -3.86 | -4.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 36.5 | 2.2 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 35.6 | 0.1 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 35.6 | 1.4 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 35.6 | -8.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 36.8 | -6.2 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 39-49-1 | 44.3 | 43.6 | 0.7 | -3.43 | -3.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 37-46-1 | 44.6 | 43.5 | 1.1 | -2.17 | -2.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 14-24 | 36.8 | 42.5 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 48-47-1 | 50.5 | 48.8 | 1.7 | -3.33 | -3.5 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 37-45-1 | 45.1 | 43.4 | 1.7 | -1.17 | -1.4 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 14-24 | 36.8 | 42.5 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 22-30 | 42.3 | 44.0 | -1.7 | -6.56 | -12.6 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 12-21 | 36.4 | 42.0 | -5.6 | -6.87 | -20.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 20-26 | 43.5 | 43.7 | -0.2 | -4.29 | -9.3 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 14-24 | 36.8 | 42.5 | -5.7 | -8.13 | -21.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 78-68 | 53.4 | 49.9 | 3.6 | +2.5 | 1.7 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 14-20 | 41.2 | 42.7 | -1.5 | -4.13 | -12.1 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 15-18 | 45.5 | 43.3 | 2.1 | +2.85 | 8.6 |  |  | no edge shown yet |
| money_moving+rlm | both | 19-26-1 | 42.2 | 45.0 | -2.8 | -5.9 | -12.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 17-23-1 | 42.5 | 44.9 | -2.4 | -4.64 | -11.3 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 13-18 | 41.9 | 43.6 | -1.6 | -3.45 | -11.1 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 14-25 | 35.9 | 42.5 | -6.6 | -10.58 | -27.1 |  |  | no edge shown yet |
| pin_move+rlm | both | 33-40 | 45.2 | 43.9 | 1.3 | -2.46 | -3.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 31-37 | 45.6 | 43.8 | 1.8 | -1.2 | -1.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 13-20 | 39.4 | 42.9 | -3.5 | -6.58 | -19.9 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 14-20 | 41.2 | 42.7 | -1.5 | -4.13 | -12.1 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 12-17 | 41.4 | 42.1 | -0.7 | -2.87 | -9.9 |  |  | keep collecting (29/30) |
| pin_rlm+rlm_ratio | both | 14-20 | 41.2 | 42.7 | -1.5 | -4.13 | -12.1 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 16-26 | 38.1 | 42.0 | -3.9 | -3.83 | -9.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 46-31 | 59.7 | 55.4 | 4.4 | +2.7 | 3.5 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 53-45-2 | 54.1 | 53.8 | 0.2 | +0.89 | 0.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 36.9 | -6.6 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 20-26 | 43.5 | 46.2 | -2.7 | -4.22 | -9.2 |  |  | no edge shown yet |
| follow_move+money_delta | both | 12-22 | 35.3 | 45.2 | -9.9 | -9.84 | -29.0 |  |  | no edge shown yet |
| money_delta+pin_move | both | 15-22 | 40.5 | 45.0 | -4.5 | -7.07 | -19.1 |  |  | no edge shown yet |
| money_delta+rlm | both | 12-20 | 37.5 | 44.8 | -7.3 | -7.84 | -24.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 10-18 | 35.7 | 44.6 | -8.9 | -7.58 | -27.1 |  |  | keep collecting (28/30) |
| money_delta+sharp_gap | both | 27-29 | 48.2 | 43.8 | 4.5 | +6.47 | 11.5 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 35.6 | 6.5 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 38.1 | -10.3 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 35.6 | -9.3 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 39.2 | -4.8 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 35.6 | -35.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 30-35 | 46.2 | 44.8 | 1.3 | +3.25 | 5.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 11-13 | 45.8 | 42.7 | 3.1 | +2.73 | 11.4 |  |  | keep collecting (24/30) |
| money_delta+pin_value | both | 4-10 | 28.6 | 41.9 | -13.3 | -2.1 | -15.0 |  |  | keep collecting (14/30) |
| money_delta+pre_move | both | 1-2 | 33.3 | 38.2 | -4.8 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| money_moving+pin_value | both | 14-25 | 35.9 | 46.8 | -10.9 | -5.42 | -13.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-2 | 33.3 | 38.2 | -4.8 | -1.07 | -35.8 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 3-10 | 23.1 | 39.0 | -15.9 | -3.0 | -23.1 |  |  | keep collecting (13/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 2-3 | 40.0 | 40.2 | -0.2 | -1.11 | -22.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 22-22 | 50.0 | 51.5 | -1.5 | -2.47 | -5.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 43.8 | 2.1 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 16-15 | 51.6 | 46.6 | 5.0 | +1.77 | 5.7 |  |  | no edge shown yet |
| pin_value+rlm | both | 5-8 | 38.5 | 39.6 | -1.1 | -0.91 | -7.0 |  |  | keep collecting (13/30) |
| pin_value+rlm_quiet | both | 5-8 | 38.5 | 39.6 | -1.1 | -0.91 | -7.0 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | both | 9-13 | 40.9 | 43.7 | -2.8 | -3.57 | -16.2 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 39.8 | -11.2 | -3.3 | -47.1 |  |  | keep collecting (7/30) |
| money_delta+money_level | both | 5-3 | 62.5 | 40.2 | 22.3 | +4.22 | 52.8 |  |  | keep collecting (8/30) |
| money_level+pin_rlm | both | 1-1 | 50.0 | 39.4 | 10.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm | both | 1-1 | 50.0 | 39.4 | 10.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | both | 1-1 | 50.0 | 39.4 | 10.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| rlm_quiet | moneyline | 10-19 | 34.5 | 36.6 | -2.1 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| rlm_quiet | spread | 11-17-1 | 39.3 | 50.3 | -11.1 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 16-10 | 61.5 | 43.8 | 17.8 | +4.5 | 17.3 |  |  | keep collecting (26/30) |
| pin_move | moneyline | 25-33 | 43.1 | 49.0 | -5.9 | -10.08 | -17.4 |  |  | no edge shown yet |
| pin_move | spread | 23-35 | 39.7 | 50.0 | -10.3 | -13.6 | -23.5 |  |  | DROP: below break-even |
| pin_move | total | 44-18 | 71.0 | 50.0 | 21.0 | +21.76 | 35.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 48.0 | 52.0 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-14 | 36.4 | 38.2 | -1.9 | +4.09 | 18.6 |  |  | keep collecting (22/30) |
| money_delta | spread | 13-14 | 48.1 | 50.4 | -2.2 | -2.0 | -7.4 |  |  | keep collecting (27/30) |
| money_delta | total | 12-15 | 44.4 | 44.2 | 0.2 | -4.15 | -15.4 |  |  | keep collecting (27/30) |
| pin_rlm | moneyline | 5-16 | 23.8 | 37.0 | -13.2 | -3.83 | -18.2 |  |  | keep collecting (21/30) |
| pin_rlm | spread | 4-7 | 36.4 | 50.6 | -14.2 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | keep collecting (10/30) |
| pre_move | moneyline | 0-3 | 0.0 | 35.6 | -35.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| pre_move | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 34-36-1 | 48.6 | 52.1 | -3.5 | -7.95 | -11.2 |  |  | no edge shown yet |
| follow_move | spread | 27-34-1 | 44.3 | 49.9 | -5.7 | -8.84 | -14.3 |  |  | no edge shown yet |
| follow_move | total | 37-17 | 68.5 | 49.0 | 19.5 | +16.55 | 30.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 24-20 | 54.5 | 49.7 | 4.8 | +1.53 | 3.5 |  |  | no edge shown yet |
| follow_move | tt_home | 21-26 | 44.7 | 49.9 | -5.2 | -7.11 | -15.1 |  |  | no edge shown yet |
| rlm | moneyline | 10-21 | 32.3 | 37.5 | -5.2 | -2.23 | -7.2 |  |  | no edge shown yet |
| rlm | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | keep collecting (28/30) |
| rlm | total | 18-11 | 62.1 | 43.7 | 18.4 | +5.24 | 18.1 |  |  | keep collecting (29/30) |
| rlm_ratio | moneyline | 4-13 | 23.5 | 37.3 | -13.8 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 7-4 | 63.6 | 43.2 | 20.4 | +2.19 | 19.9 |  |  | keep collecting (11/30) |
| money_level | moneyline | 49-24-1 | 67.1 | 60.4 | 6.7 | -0.36 | -0.5 |  |  | no edge shown yet |
| money_level | spread | 31-41-1 | 43.1 | 49.7 | -6.6 | -13.19 | -18.1 |  |  | DROP: below break-even |
| money_level | total | 43-31 | 58.1 | 55.5 | 2.6 | +8.01 | 10.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 25-43-1 | 36.8 | 44.9 | -8.2 | -10.48 | -15.2 |  |  | no edge shown yet |
| sharp_gap | spread | 33-31-1 | 51.6 | 49.9 | 1.6 | -0.34 | -0.5 |  |  | no edge shown yet |
| sharp_gap | total | 41-28 | 59.4 | 50.7 | 8.7 | +9.4 | 13.6 |  |  | no edge shown yet |
| money_moving | moneyline | 31-37-1 | 45.6 | 51.3 | -5.7 | -3.37 | -4.9 |  |  | no edge shown yet |
| money_moving | spread | 26-42-1 | 38.2 | 50.1 | -11.9 | -17.92 | -26.0 |  |  | DROP: below break-even |
| money_moving | total | 39-32 | 54.9 | 50.5 | 4.5 | +3.17 | 4.5 |  |  | no edge shown yet |
| pin_value | moneyline | 6-18 | 25.0 | 35.6 | -10.6 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| pin_value | spread | 15-18 | 45.5 | 49.8 | -4.4 | -4.73 | -14.3 |  |  | no edge shown yet |
| pin_value | total | 17-14 | 54.8 | 51.1 | 3.7 | +0.91 | 2.9 |  |  | no edge shown yet |
| pin_value | tt_away | 25-25 | 50.0 | 50.2 | -0.2 | -3.1 | -6.2 |  |  | no edge shown yet |
| pin_value | tt_home | 27-23 | 54.0 | 50.3 | 3.7 | -0.07 | -0.1 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 35.6 | 0.5 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 49.8 | -5.4 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 35.6 | -1.1 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 35.6 | 0.1 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 35.6 | 1.4 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 35.6 | -8.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 35.6 | -4.5 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 10-21 | 32.3 | 37.5 | -5.2 | -2.23 | -7.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-19 | 34.5 | 36.6 | -2.1 | -0.23 | -0.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 4-13 | 23.5 | 37.3 | -13.8 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 11-18-1 | 37.9 | 47.5 | -9.6 | -8.2 | -27.3 |  |  | keep collecting (29/30) |
| money_level+money_moving | moneyline | 23-16-1 | 59.0 | 60.0 | -1.0 | -2.0 | -5.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-19 | 34.5 | 36.6 | -2.1 | -0.23 | -0.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-13 | 23.5 | 37.3 | -13.8 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-14 | 22.2 | 38.8 | -16.6 | -7.13 | -39.6 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-11 | 26.7 | 35.6 | -8.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 4-12 | 25.0 | 37.4 | -12.4 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 4-13 | 23.5 | 37.3 | -13.8 | -6.13 | -36.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 35.6 | -5.6 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 23-26 | 46.9 | 50.3 | -3.4 | -5.79 | -11.8 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 15-13-1 | 53.6 | 56.2 | -2.6 | -1.72 | -5.9 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | moneyline | 18-30-1 | 37.5 | 47.6 | -10.1 | -5.29 | -10.8 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 8-17 | 32.0 | 37.9 | -5.9 | -2.44 | -9.8 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | moneyline | 8-15 | 34.8 | 36.9 | -2.1 | -0.44 | -1.9 |  |  | keep collecting (23/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 35.6 | 6.5 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 35.6 | -2.3 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 35.6 | -9.3 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 35.6 | -10.6 | +0.57 | 2.4 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 35.6 | -35.6 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 8-12 | 40.0 | 38.5 | 1.5 | +6.09 | 30.4 |  |  | keep collecting (20/30) |
| money_delta+pin_move | moneyline | 2-10 | 16.7 | 40.4 | -23.7 | -6.9 | -57.5 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | moneyline | 3-9 | 25.0 | 38.0 | -13.0 | -0.6 | -5.0 |  |  | keep collecting (12/30) |
| money_delta+pin_value | moneyline | 1-4 | 20.0 | 35.6 | -15.6 | +1.3 | 26.0 |  |  | keep collecting (5/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 8-13 | 38.1 | 38.4 | -0.3 | +5.09 | 24.2 |  |  | keep collecting (21/30) |
| money_moving+pin_move | moneyline | 9-17 | 34.6 | 50.0 | -15.4 | -10.85 | -41.7 |  |  | keep collecting (26/30) |
| money_moving+pin_rlm | moneyline | 4-10 | 28.6 | 37.7 | -9.1 | +0.85 | 6.1 |  |  | keep collecting (14/30) |
| money_moving+pin_value | moneyline | 2-9 | 18.2 | 35.6 | -17.4 | +0.1 | 0.9 |  |  | keep collecting (11/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 3-15 | 16.7 | 37.2 | -20.5 | -10.58 | -58.8 |  |  | keep collecting (18/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 35.6 | -20.2 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 7-19 | 26.9 | 44.5 | -17.5 | -13.2 | -50.8 |  |  | keep collecting (26/30) |
| pin_rlm+pin_value | moneyline | 1-8 | 11.1 | 35.6 | -24.5 | -2.7 | -30.0 |  |  | keep collecting (9/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 35.6 | -35.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 5-16 | 23.8 | 37.0 | -13.2 | -3.83 | -18.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 1-13 | 7.1 | 35.6 | -28.5 | -7.7 | -55.0 |  |  | keep collecting (14/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 35.6 | -35.6 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 22-12-1 | 64.7 | 62.7 | 2.0 | -4.06 | -11.6 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 14-19-1 | 42.4 | 53.1 | -10.6 | -8.33 | -24.5 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 14-8 | 63.6 | 61.8 | 1.9 | -3.29 | -14.9 |  |  | keep collecting (22/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 35.6 | 24.4 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 35.6 | -23.1 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 35.6 | 14.4 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 35.6 | -21.3 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 35.6 | -21.3 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 4-11 | 26.7 | 37.5 | -10.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_move+rlm_ratio | moneyline | 3-11 | 21.4 | 37.7 | -16.2 | -6.58 | -47.0 |  |  | keep collecting (14/30) |
| pin_rlm+rlm | moneyline | 4-11 | 26.7 | 37.5 | -10.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | moneyline | 4-9 | 30.8 | 35.6 | -4.8 | -2.13 | -16.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 4-11 | 26.7 | 37.5 | -10.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| money_moving+rlm | moneyline | 3-11 | 21.4 | 39.7 | -18.3 | -5.45 | -38.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | moneyline | 3-9 | 25.0 | 38.0 | -13.0 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 3-9 | 25.0 | 38.0 | -13.0 | -3.45 | -28.8 |  |  | keep collecting (12/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 35.6 | -35.6 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 2-9 | 18.2 | 40.8 | -22.7 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm | moneyline | 2-9 | 18.2 | 40.8 | -22.7 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | moneyline | 2-7 | 22.2 | 38.8 | -16.6 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_delta+money_level | moneyline | 3-2 | 60.0 | 35.6 | 24.4 | +3.48 | 69.6 |  |  | keep collecting (5/30) |
| money_delta+rlm_quiet | moneyline | 2-7 | 22.2 | 38.8 | -16.6 | -3.9 | -43.3 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 35.6 | -35.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+money_level | spread | 9-14 | 39.1 | 49.5 | -10.4 | -5.82 | -25.3 |  |  | keep collecting (23/30) |
| follow_move+money_moving | spread | 10-23-1 | 30.3 | 50.1 | -19.8 | -13.66 | -40.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 8-21 | 27.6 | 49.7 | -22.2 | -13.8 | -47.6 |  |  | keep collecting (29/30) |
| pin_value+sharp_gap | spread | 6-5 | 54.5 | 49.6 | 5.0 | +0.33 | 3.0 |  |  | keep collecting (11/30) |
| follow_move+pin_move | spread | 20-27 | 42.6 | 49.9 | -7.4 | -8.46 | -18.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 11-17-1 | 39.3 | 50.3 | -11.0 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-1 | 39.3 | 50.3 | -11.1 | -6.44 | -22.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 15-19 | 44.1 | 49.9 | -5.8 | -5.01 | -14.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 11-22 | 33.3 | 50.1 | -16.8 | -11.64 | -35.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 50.6 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-1 | 27.8 | 50.3 | -22.5 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-1 | 27.8 | 50.4 | -22.6 | -8.23 | -43.3 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 20-26 | 43.5 | 50.0 | -6.6 | -7.61 | -16.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 50.6 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-15 | 37.5 | 50.2 | -12.7 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | spread | 9-15 | 37.5 | 50.3 | -12.8 | -6.48 | -27.0 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 16-18 | 47.1 | 50.0 | -2.9 | -3.07 | -9.0 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 50.5 | -17.2 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 50.6 | -14.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-1 | 40.7 | 50.3 | -9.6 | -5.44 | -19.4 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10 | 41.2 | 50.2 | -9.0 | -3.28 | -19.3 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9 | 43.8 | 50.3 | -6.5 | -2.28 | -14.3 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 50.5 | -20.5 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 12-18-1 | 40.0 | 49.6 | -9.6 | -7.12 | -23.0 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 4-10 | 28.6 | 49.8 | -21.2 | -6.46 | -46.1 |  |  | keep collecting (14/30) |
| money_level+pin_value | spread | 11-14 | 44.0 | 49.7 | -5.7 | -4.37 | -17.5 |  |  | keep collecting (25/30) |
| money_moving+pin_value | spread | 2-7 | 22.2 | 49.8 | -27.5 | -5.3 | -58.9 |  |  | keep collecting (9/30) |
| money_level+pin_move | spread | 8-15 | 34.8 | 49.6 | -14.8 | -7.71 | -33.5 |  |  | keep collecting (23/30) |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 49.6 | -13.9 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 50.2 | -50.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 50.7 | 49.3 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 49.8 | 12.7 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 49.7 | -24.7 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 11-13 | 45.8 | 50.3 | -4.5 | -2.78 | -11.6 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | spread | 9-8 | 52.9 | 50.2 | 2.7 | +0.3 | 1.8 |  |  | keep collecting (17/30) |
| follow_move+money_delta | spread | 2-11 | 15.4 | 50.3 | -34.9 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| money_delta+pin_move | spread | 4-10 | 28.6 | 50.3 | -21.7 | -6.19 | -44.2 |  |  | keep collecting (14/30) |
| money_delta+rlm | spread | 2-9 | 18.2 | 50.3 | -32.1 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9 | 18.2 | 50.4 | -32.3 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 50.5 | -7.6 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 50.5 | -21.9 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 4-4 | 50.0 | 49.3 | 0.7 | -0.46 | -5.7 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 49.8 | -16.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 49.3 | -49.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 22-7 | 75.9 | 50.2 | 25.6 | +12.68 | 43.7 |  |  | keep collecting (29/30) |
| money_moving+sharp_gap | total | 27-15 | 64.3 | 51.0 | 13.3 | +9.44 | 22.5 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | total | 26-11 | 70.3 | 50.2 | 20.1 | +12.41 | 33.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 20-6 | 76.9 | 54.7 | 22.2 | +12.18 | 46.8 |  |  | keep collecting (26/30) |
| follow_move+pin_move | total | 34-14 | 70.8 | 49.4 | 21.4 | +16.86 | 35.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 22-10 | 68.8 | 48.7 | 20.0 | +9.88 | 30.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 24-8 | 75.0 | 55.1 | 19.9 | +13.7 | 42.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 26-14 | 65.0 | 55.4 | 9.6 | +9.72 | 24.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_delta | total | 8-2 | 80.0 | 43.2 | 36.8 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| follow_move+rlm | total | 18-11 | 62.1 | 43.7 | 18.4 | +5.24 | 18.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 16-10 | 61.5 | 43.8 | 17.8 | +4.5 | 17.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 9-2 | 81.8 | 43.2 | 38.6 | +6.01 | 54.7 |  |  | keep collecting (11/30) |
| money_delta+rlm | total | 8-2 | 80.0 | 43.2 | 36.8 | +5.15 | 51.5 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | total | 6-2 | 75.0 | 43.2 | 31.8 | +3.41 | 42.6 |  |  | keep collecting (8/30) |
| money_delta+sharp_gap | total | 10-8 | 55.6 | 44.0 | 11.6 | +1.08 | 6.0 |  |  | keep collecting (18/30) |
| money_level+money_moving | total | 23-13 | 63.9 | 56.0 | 7.9 | +7.78 | 21.6 |  |  | no edge shown yet |
| pin_move+rlm | total | 16-8 | 66.7 | 43.8 | 22.9 | +6.46 | 26.9 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | total | 14-7 | 66.7 | 43.9 | 22.8 | +5.73 | 27.3 |  |  | keep collecting (21/30) |
| rlm+rlm_quiet | total | 16-10 | 61.5 | 43.8 | 17.8 | +4.5 | 17.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 11-6 | 64.7 | 43.2 | 21.5 | +3.86 | 22.7 |  |  | keep collecting (17/30) |
| rlm_quiet+sharp_gap | total | 9-5 | 64.3 | 43.2 | 21.0 | +3.12 | 22.3 |  |  | keep collecting (14/30) |
| money_level+pin_value | total | 10-7 | 58.8 | 56.0 | 2.9 | +1.78 | 10.5 |  |  | keep collecting (17/30) |
| money_moving+pin_value | total | 10-9 | 52.6 | 51.8 | 0.9 | -0.22 | -1.2 |  |  | keep collecting (19/30) |
| pin_move+pin_value | total | 14-4 | 77.8 | 50.8 | 27.0 | +8.34 | 46.3 |  |  | keep collecting (18/30) |
| pin_value+sharp_gap | total | 6-6 | 50.0 | 50.0 | 0.0 | -0.7 | -5.8 |  |  | keep collecting (12/30) |
| follow_move+money_moving | total | 18-7 | 72.0 | 49.2 | 22.8 | +9.16 | 36.7 |  |  | keep collecting (25/30) |
| money_delta+money_moving | total | 11-10 | 52.4 | 44.5 | 7.9 | -0.06 | -0.3 |  |  | keep collecting (21/30) |
| money_moving+rlm | total | 11-2 | 84.6 | 43.2 | 41.4 | +7.79 | 59.9 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | total | 9-1 | 90.0 | 43.2 | 46.8 | +7.04 | 70.5 |  |  | keep collecting (10/30) |
| follow_move+pin_value | total | 10-4 | 71.4 | 51.0 | 20.5 | +4.82 | 34.5 |  |  | keep collecting (14/30) |
| pin_value+rlm | total | 4-1 | 80.0 | 43.2 | 36.8 | +2.49 | 49.8 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | total | 4-1 | 80.0 | 43.2 | 36.8 | +2.49 | 49.8 |  |  | keep collecting (5/30) |
| money_delta+pin_value | total | 3-5 | 37.5 | 44.9 | -7.4 | -2.4 | -29.9 |  |  | keep collecting (8/30) |
| follow_move+pin_rlm | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-4 | 63.6 | 43.2 | 20.4 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 7-1 | 87.5 | 43.2 | 44.3 | +5.19 | 64.8 |  |  | keep collecting (8/30) |
| money_moving+rlm_ratio | total | 7-2 | 77.8 | 43.2 | 34.5 | +4.19 | 46.5 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | keep collecting (10/30) |
| pin_rlm+pin_value | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.7 | 85.1 |  |  | keep collecting (2/30) |
| pin_rlm+rlm | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 5-2 | 71.4 | 43.2 | 28.2 | +2.45 | 35.0 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-3 | 70.0 | 43.2 | 26.8 | +3.19 | 31.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 2-0 | 100.0 | 43.2 | 56.8 | +1.7 | 85.1 |  |  | keep collecting (2/30) |
| rlm+rlm_ratio | total | 7-4 | 63.6 | 43.2 | 20.4 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 5-3 | 62.5 | 43.2 | 19.3 | +1.45 | 18.1 |  |  | keep collecting (8/30) |
| rlm_ratio+sharp_gap | total | 7-4 | 63.6 | 43.2 | 20.4 | +2.19 | 19.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 5-0 | 100.0 | 43.2 | 56.8 | +4.42 | 88.5 |  |  | keep collecting (5/30) |
| money_delta+rlm_ratio | total | 5-1 | 83.3 | 43.2 | 40.1 | +3.42 | 57.1 |  |  | keep collecting (6/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 43.2 | 56.8 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 48.0 | 52.0 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 48.0 | -48.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 52.0 | 48.0 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 52.0 | -52.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| pin_move | both | 60-58 | 50.8 | 53.0 | -2.1 | -4.35 | -3.7 | 0.7 | 49.2 | no edge shown yet |
| pin_rlm | both | 8-12 | 40.0 | 31.6 | 8.4 | +2.86 | 14.3 | 0.15 | 60.0 | keep collecting (20/30) |
| pre_move | both | 31-56-1 | 35.6 | 35.6 | -0.0 | -8.98 | -10.2 | -0.18 | 43.2 | no edge shown yet |
| follow_move | both | 38-39-1 | 49.4 | 50.7 | -1.4 | -4.42 | -5.7 | -0.14 | 26.9 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.7 | -10.7 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 198-124-2 | 61.5 | 57.6 | 3.9 | +19.6 | 6.0 | -0.26 | 34.0 | no edge shown yet |
| sharp_gap | both | 165-138-1 | 54.5 | 48.1 | 6.3 | +20.78 | 6.8 | -0.01 | 38.8 | PROMOTE: beats break-even and its own base rate |
| money_moving | both | 38-30 | 55.9 | 50.3 | 5.6 | +4.48 | 6.6 | -0.48 | 30.9 | no edge shown yet |
| pin_value | both | 92-97 | 48.7 | 48.1 | 0.6 | -9.25 | -4.9 | 0.24 | 37.0 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.7 | 7.3 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 35.4 | 1.4 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.7 | -10.7 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-16 | 36.0 | 47.6 | -11.6 | -7.85 | -31.4 | 0.3 | 36.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 20-15 | 57.1 | 52.2 | 4.9 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.9 | -12.1 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.8 | -4.9 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 47.4 | 2.6 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 49.0 | -9.0 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 26-19 | 57.8 | 52.9 | 4.9 | +4.03 | 9.0 | -0.14 | 31.1 | no edge shown yet |
| money_level+sharp_gap | both | 112-64 | 63.6 | 54.9 | 8.7 | +27.79 | 15.8 | -0.21 | 33.5 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 29-29 | 50.0 | 46.6 | 3.4 | -0.04 | -0.1 | 0.36 | 41.4 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 39.0 | -4.7 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-6 | 45.5 | 40.0 | 5.4 | -0.47 | -4.3 | -1.1 | 18.2 | keep collecting (11/30) |
| pre_move+sharp_gap | both | 31-56-1 | 35.6 | 35.6 | -0.0 | -8.98 | -10.2 | -0.18 | 43.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 53.4 | 13.2 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.2 | -10.2 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.3 | 19.3 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 35.0 | 5.7 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 23-17-1 | 57.5 | 53.7 | 3.8 | +4.03 | 9.8 | -0.32 | 26.8 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 30.2 | 0.7 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.1 | 8.4 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 22-14 | 61.1 | 55.9 | 5.2 | +3.86 | 10.7 | -0.9 | 30.6 | no edge shown yet |
| money_moving+pin_value | both | 8-7 | 53.3 | 49.3 | 4.0 | +0.2 | 1.3 | 0.2 | 46.7 | keep collecting (15/30) |
| money_moving+sharp_gap | both | 21-12 | 63.6 | 48.6 | 15.0 | +8.58 | 26.0 | -0.44 | 39.4 | PROMOTE: beats break-even and its own base rate |
| consensus_gap+rlm | both | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-15 | 46.4 | 48.1 | -1.7 | +1.2 | 4.3 | 0.85 | 53.6 | keep collecting (28/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.8 | 6.0 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 33-21 | 61.1 | 51.4 | 9.8 | +12.9 | 23.9 | 0.3 | 50.0 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 36.1 | 27.6 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 41-26 | 61.2 | 59.6 | 1.6 | +2.15 | 3.2 | 0.39 | 44.8 | no edge shown yet |
| money_moving+pin_move | both | 5-6 | 45.5 | 55.0 | -9.6 | -2.19 | -19.9 | -0.51 | 27.3 | keep collecting (11/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 30.2 | 3.2 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 8-12 | 40.0 | 31.6 | 8.4 | +2.86 | 14.3 | 0.15 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 8-12 | 40.0 | 31.6 | 8.4 | +2.86 | 14.3 | 0.15 | 60.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 55.5 | 2.8 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.2 | 29.8 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.2 | 25.2 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 47.4 | 27.6 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.7 | -13.5 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 35.6 | 14.4 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-5 | 44.4 | 36.5 | 7.9 | +0.5 | 5.6 | 0.97 | 66.7 | keep collecting (9/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 30.2 | -10.2 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 30.2 | 69.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 34.3 | 65.7 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 30.2 | 69.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.2 | -10.9 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 44.8 | 21.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 6-4 | 60.0 | 33.0 | 27.0 | +7.58 | 75.8 | 0.68 | 70.0 | keep collecting (10/30) |
| pin_move+pre_move | both | 6-4 | 60.0 | 33.0 | 27.0 | +7.58 | 75.8 | 0.68 | 70.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 55.9 | 27.4 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.2 | 49.8 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 44.8 | 55.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 44.8 | 55.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 44.8 | 55.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 48.3 | -10.8 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| pin_move | moneyline | 26-22 | 54.2 | 55.8 | -1.6 | +0.64 | 1.3 | 1.39 | 62.5 | no edge shown yet |
| pin_move | spread | 17-18 | 48.6 | 52.2 | -3.6 | -2.47 | -7.1 | 0.04 | 31.4 | no edge shown yet |
| pin_move | total | 17-18 | 48.6 | 49.8 | -1.3 | -2.52 | -7.2 | 0.4 | 48.6 | no edge shown yet |
| pin_rlm | moneyline | 6-12 | 33.3 | 30.2 | 3.2 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| pin_rlm | total | 2-0 | 100.0 | 44.4 | 55.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 18-38-1 | 32.1 | 30.2 | 2.0 | -2.82 | -4.9 | -0.41 | 43.9 | no edge shown yet |
| pre_move | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 11-15 | 42.3 | 44.9 | -2.6 | -4.94 | -19.0 | 0.38 | 46.2 | keep collecting (26/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 37-37-1 | 50.0 | 50.7 | -0.7 | -2.98 | -4.0 | -0.07 | 26.7 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 47.4 | -9.9 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 76-31-1 | 71.0 | 66.5 | 4.5 | +1.22 | 1.1 | -0.38 | 42.6 | no edge shown yet |
| money_level | spread | 62-44-1 | 58.5 | 52.2 | 6.2 | +12.24 | 11.4 | -0.1 | 27.1 | no edge shown yet |
| money_level | total | 60-49 | 55.0 | 54.1 | 0.9 | +6.14 | 5.6 | -0.31 | 32.1 | no edge shown yet |
| sharp_gap | moneyline | 46-54-1 | 46.0 | 42.5 | 3.5 | -2.99 | -3.0 | -0.19 | 43.6 | no edge shown yet |
| sharp_gap | spread | 57-42 | 57.6 | 51.4 | 6.2 | +9.21 | 9.3 | -0.03 | 32.3 | no edge shown yet |
| sharp_gap | total | 62-42 | 59.6 | 50.4 | 9.2 | +14.56 | 14.0 | 0.18 | 40.4 | no edge shown yet |
| money_moving | moneyline | 8-7 | 53.3 | 48.7 | 4.7 | -0.16 | -1.1 | -0.81 | 46.7 | keep collecting (15/30) |
| money_moving | spread | 18-12 | 60.0 | 50.7 | 9.3 | +4.52 | 15.1 | -0.12 | 30.0 | no edge shown yet |
| money_moving | total | 12-11 | 52.2 | 50.7 | 1.4 | +0.12 | 0.5 | -0.74 | 21.7 | keep collecting (23/30) |
| pin_value | moneyline | 4-18 | 18.2 | 32.0 | -13.8 | -7.02 | -31.9 | 1.61 | 63.6 | keep collecting (22/30) |
| pin_value | spread | 25-14 | 64.1 | 52.3 | 11.8 | +7.9 | 20.3 | 0.1 | 30.8 | no edge shown yet |
| pin_value | total | 19-26 | 42.2 | 48.9 | -6.7 | -9.02 | -20.0 | 0.04 | 35.6 | no edge shown yet |
| pin_value | tt_away | 22-16 | 57.9 | 50.0 | 7.9 | +2.88 | 7.6 | -0.05 | 28.9 | no edge shown yet |
| pin_value | tt_home | 22-23 | 48.9 | 50.0 | -1.1 | -4.0 | -8.9 | 0.11 | 37.8 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 44.3 | 12.8 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 54.2 | 0.3 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 31.3 | 0.5 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.5 | 4.6 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 28-12 | 70.0 | 60.9 | 9.1 | +3.39 | 8.5 | -0.7 | 37.5 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 30.2 | 0.7 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 31.3 | 3.0 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 18-38-1 | 32.1 | 30.2 | 2.0 | -2.82 | -4.9 | -0.41 | 43.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 32.5 | 8.7 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 6-1 | 85.7 | 64.2 | 21.6 | +2.16 | 30.9 | -2.2 | 42.9 | keep collecting (7/30) |
| pin_move+sharp_gap | moneyline | 12-10 | 54.5 | 50.0 | 4.5 | +4.82 | 21.9 | 0.25 | 50.0 | keep collecting (22/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 69.8 | 30.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 69.8 | 30.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 40.1 | 18.2 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 30.2 | -14.4 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 30.2 | 3.2 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 30.2 | 9.8 | -0.12 | -2.4 | -2.62 | 20.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-12 | 33.3 | 30.2 | 3.2 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-12 | 33.3 | 30.2 | 3.2 | +1.0 | 5.6 | 0.05 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-3 | 57.1 | 35.8 | 21.3 | +2.09 | 29.9 | -0.94 | 57.1 | keep collecting (7/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 30.2 | -21.1 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 30.2 | -21.8 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 30.2 | 12.7 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-3 | 40.0 | 30.2 | 9.8 | +0.68 | 13.6 | 1.94 | 80.0 | keep collecting (5/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 30.2 | -10.2 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 18-9 | 66.7 | 68.4 | -1.7 | -1.93 | -7.1 | 1.17 | 59.3 | keep collecting (27/30) |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 30.2 | 32.3 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 30.2 | 69.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 30.2 | 69.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 30.2 | 69.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 30.2 | 69.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 30.2 | 69.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 30.2 | 19.8 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 30.2 | 19.8 | +5.72 | 71.5 | 0.6 | 62.5 | keep collecting (8/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.6 | 10.1 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.6 | 10.1 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 30.2 | 69.8 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 35.8 | 7.0 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 1-1 | 50.0 | 69.8 | -19.8 | -0.88 | -43.8 | 0.2 | 50.0 | keep collecting (2/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 30.2 | -30.2 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 47.4 | -9.9 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 48.3 | -10.8 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 20-15 | 57.1 | 52.2 | 4.9 | +3.36 | 9.6 | -0.03 | 31.4 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.6 | -11.3 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.8 | -4.9 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 47.4 | 2.6 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 46.6 | 3.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.0 | 9.5 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 44-28 | 61.1 | 52.6 | 8.5 | +11.82 | 16.4 | -0.05 | 30.6 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 53.4 | 13.2 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-8 | 68.0 | 52.3 | 15.7 | +6.94 | 27.8 | 0.06 | 32.0 | keep collecting (25/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 55.2 | -5.2 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.1 | 20.2 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.3 | 17.5 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 22-16-1 | 57.9 | 53.3 | 4.6 | +4.46 | 11.4 | -0.18 | 28.2 | no edge shown yet |
| money_level+pin_value | spread | 18-8 | 69.2 | 53.2 | 16.0 | +7.81 | 30.0 | 0.19 | 34.6 | keep collecting (26/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 51.7 | 6.6 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-7 | 53.3 | 53.1 | 0.2 | +0.35 | 2.3 | -0.27 | 33.3 | keep collecting (15/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.6 | 22.4 | +3.41 | 42.6 | 0.5 | 50.0 | keep collecting (8/30) |
| money_moving+sharp_gap | spread | 9-4 | 69.2 | 52.8 | 16.4 | +4.15 | 31.9 | -0.15 | 38.5 | keep collecting (13/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 48.3 | 18.4 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 12-12 | 50.0 | 53.4 | -3.4 | -0.98 | -4.1 | -0.19 | 29.2 | keep collecting (24/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.2 | 4.9 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 55.2 | 0.4 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 55.2 | 19.8 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 55.2 | 0.4 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 47.4 | 27.6 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.2 | -10.9 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 54.1 | -4.1 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 9-7 | 56.2 | 53.9 | 2.4 | +1.2 | 7.5 | -0.16 | 37.5 | keep collecting (16/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 44.8 | 21.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.7 | -7.9 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 55.2 | 44.8 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 55.2 | 44.8 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 55.2 | -5.2 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 48.3 | 18.4 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 44.8 | -44.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 55.2 | 44.8 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 8-10 | 44.4 | 53.7 | -9.3 | -2.77 | -15.4 | -0.5 | 27.8 | keep collecting (18/30) |
| money_level+sharp_gap | total | 40-24 | 62.5 | 53.8 | 8.7 | +12.57 | 19.6 | -0.08 | 34.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | total | 11-10 | 52.4 | 49.2 | 3.2 | -0.28 | -1.4 | 0.19 | 42.9 | keep collecting (21/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.1 | -14.8 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 11-15 | 42.3 | 44.9 | -2.6 | -4.94 | -19.0 | 0.38 | 46.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-6 | 45.5 | 50.5 | -5.1 | -1.56 | -14.2 | 0.36 | 36.4 | keep collecting (11/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 8-6 | 57.1 | 54.8 | 2.4 | +1.35 | 9.6 | -0.93 | 21.4 | keep collecting (14/30) |
| money_moving+sharp_gap | total | 8-5 | 61.5 | 51.3 | 10.3 | +2.34 | 18.0 | -0.46 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 48.1 | -14.8 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-5 | 68.8 | 54.2 | 14.6 | +5.06 | 31.6 | -0.06 | 43.8 | keep collecting (16/30) |
| pin_move+sharp_gap | total | 12-4 | 75.0 | 50.7 | 24.3 | +6.88 | 43.0 | 0.81 | 62.5 | keep collecting (16/30) |
| money_moving+pre_move | total | 2-2 | 50.0 | 44.4 | 5.6 | -0.18 | -4.5 | -0.25 | 50.0 | keep collecting (4/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 44.4 | 5.6 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 44.4 | 55.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 44.4 | 55.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 44.4 | 55.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 44.4 | 55.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.5 | 0.0 | keep collecting (2/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 43-74-1 | 36.8 | 40.5 | -3.8 | -23.75 | -20.1 |  |  | DROP: below break-even |
| pin_move | both | 132-122 | 52.0 | 49.9 | 2.0 | -6.45 | -2.5 |  |  | no edge shown yet |
| money_delta | both | 44-69 | 38.9 | 42.4 | -3.5 | -16.08 | -14.2 |  |  | DROP: below break-even |
| pin_rlm | both | 21-36 | 36.8 | 38.1 | -1.2 | -8.9 | -15.6 |  |  | no edge shown yet |
| pre_move | both | 5-11 | 31.2 | 40.8 | -9.5 | -4.5 | -28.1 |  |  | keep collecting (16/30) |
| follow_move | both | 204-198-2 | 50.7 | 50.3 | 0.4 | -20.2 | -5.0 |  |  | no edge shown yet |
| rlm | both | 48-81-1 | 37.2 | 40.8 | -3.5 | -25.2 | -19.4 |  |  | DROP: below break-even |
| rlm_ratio | both | 20-38 | 34.5 | 39.1 | -4.6 | -15.3 | -26.4 |  |  | no edge shown yet |
| money_level | both | 206-139-2 | 59.7 | 57.5 | 2.2 | +11.62 | 3.3 |  |  | no edge shown yet |
| sharp_gap | both | 158-168-2 | 48.5 | 48.7 | -0.2 | -17.1 | -5.2 |  |  | no edge shown yet |
| money_moving | both | 135-169-2 | 44.4 | 49.3 | -4.9 | -42.73 | -14.0 |  |  | DROP: below break-even |
| pin_value | both | 151-143 | 51.4 | 48.3 | 3.0 | +1.06 | 0.4 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 57.9 | 13.5 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 35.1 | 1.8 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 48-81-1 | 37.2 | 40.8 | -3.5 | -25.2 | -19.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 43-74-1 | 36.8 | 40.5 | -3.8 | -23.75 | -20.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 20-38 | 34.5 | 39.1 | -4.6 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 73-76-1 | 49.0 | 48.8 | 0.2 | -10.68 | -7.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 38-28 | 57.6 | 53.2 | 4.4 | +5.4 | 8.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 43-72-1 | 37.4 | 40.4 | -3.0 | -21.75 | -18.7 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 20-38 | 34.5 | 39.1 | -4.6 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 29-49 | 37.2 | 41.5 | -4.3 | -17.86 | -22.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 15-31 | 32.6 | 38.2 | -5.6 | -13.85 | -30.1 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 24-40 | 37.5 | 41.0 | -3.5 | -14.41 | -22.5 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 20-38 | 34.5 | 39.1 | -4.6 | -15.3 | -26.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 95-71-2 | 57.2 | 55.9 | 1.3 | +6.57 | 3.9 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.9 | 10.4 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 5-11 | 31.2 | 40.8 | -9.5 | -4.5 | -28.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 82-47-1 | 63.6 | 59.1 | 4.5 | +8.96 | 6.9 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 62.5 | -12.5 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 30.2 | -13.5 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 33.4 | -0.6 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 28-22 | 56.0 | 47.6 | 8.4 | +5.04 | 10.1 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-14 | 33.3 | 39.2 | -5.9 | -5.17 | -24.6 |  |  | keep collecting (21/30) |
| pin_value+rlm_quiet | both | 7-14 | 33.3 | 39.2 | -5.9 | -5.17 | -24.6 |  |  | keep collecting (21/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.9 | -1.6 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 30-36 | 45.5 | 45.6 | -0.1 | -5.7 | -8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 32.9 | 1.7 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 30.7 | -0.9 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 30.8 | -2.8 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 34.9 | -1.6 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 51.7 | 48.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 44.8 | 55.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 51.7 | 14.9 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 33.0 | -3.7 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 25-35 | 41.7 | 46.0 | -4.4 | -6.17 | -10.3 |  |  | no edge shown yet |
| money_moving+pre_move | both | 2-5 | 28.6 | 40.5 | -12.0 | -3.2 | -45.8 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | both | 92-110-1 | 45.5 | 48.3 | -2.7 | -18.04 | -8.9 |  |  | no edge shown yet |
| follow_move+money_moving | both | 59-78-2 | 43.1 | 49.6 | -6.6 | -26.79 | -19.3 |  |  | DROP: below break-even |
| money_moving+rlm | both | 25-48-1 | 34.2 | 41.3 | -7.1 | -21.07 | -28.5 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 20-40-1 | 33.3 | 40.8 | -7.5 | -18.62 | -30.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 80-65-1 | 55.2 | 57.1 | -2.0 | -2.77 | -1.9 |  |  | no edge shown yet |
| money_level+pin_move | both | 72-41 | 63.7 | 58.1 | 5.6 | +10.44 | 9.2 |  |  | no edge shown yet |
| money_moving+pin_move | both | 62-69 | 47.3 | 49.1 | -1.8 | -16.18 | -12.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 32-36 | 47.1 | 46.1 | 0.9 | -3.95 | -5.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 70-69 | 50.4 | 48.3 | 2.1 | -7.11 | -5.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 33.0 | -0.4 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 30.2 | 12.7 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 30.2 | -4.2 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 30.2 | -1.0 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 18-35 | 34.0 | 41.9 | -8.0 | -15.89 | -30.0 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 19-30 | 38.8 | 38.8 | 0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| money_delta+money_level | both | 8-8 | 50.0 | 40.4 | 9.6 | +2.46 | 15.4 |  |  | keep collecting (16/30) |
| money_delta+money_moving | both | 41-58 | 41.4 | 42.4 | -1.0 | -7.76 | -7.8 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 15-21 | 41.7 | 38.7 | 3.0 | -1.21 | -3.4 |  |  | no edge shown yet |
| money_delta+rlm | both | 17-31 | 35.4 | 41.4 | -6.0 | -12.89 | -26.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 14-22 | 38.9 | 39.5 | -0.6 | -6.61 | -18.4 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 37-51 | 42.0 | 41.8 | 0.2 | -4.5 | -5.1 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+rlm_ratio | both | 1-4 | 20.0 | 41.0 | -21.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | both | 20-28 | 41.7 | 39.0 | 2.7 | -2.22 | -4.6 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 19-30 | 38.8 | 39.4 | -0.6 | -8.62 | -17.6 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 19-30 | 38.8 | 38.8 | 0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 19-30 | 38.8 | 38.8 | 0.0 | -9.2 | -18.8 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 21-36 | 36.8 | 38.1 | -1.2 | -8.9 | -15.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 110-96 | 53.4 | 50.4 | 3.0 | -1.15 | -0.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 36-55 | 39.6 | 41.2 | -1.7 | -13.65 | -15.0 |  |  | no edge shown yet |
| money_delta+pin_move | both | 21-33 | 38.9 | 42.7 | -3.8 | -12.18 | -22.6 |  |  | no edge shown yet |
| money_delta+pin_value | both | 5-15 | 25.0 | 41.1 | -16.1 | -6.26 | -31.3 |  |  | keep collecting (20/30) |
| money_delta+rlm_quiet | both | 12-24 | 33.3 | 40.7 | -7.4 | -11.44 | -31.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 19-33 | 36.5 | 38.8 | -2.3 | -13.65 | -26.3 |  |  | no edge shown yet |
| pin_move+rlm | both | 40-60 | 40.0 | 41.6 | -1.6 | -15.0 | -15.0 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 18-28 | 39.1 | 39.3 | -0.2 | -9.65 | -21.0 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 4-13 | 23.5 | 35.9 | -12.3 | -5.13 | -30.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_quiet | both | 15-24 | 38.5 | 37.5 | 1.0 | -6.85 | -17.6 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 3-8 | 27.3 | 37.6 | -10.4 | -5.43 | -49.3 |  |  | keep collecting (11/30) |
| money_delta+pre_move | both | 2-4 | 33.3 | 39.9 | -6.5 | -2.2 | -36.7 |  |  | keep collecting (6/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 44.8 | 5.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-34 | 26.1 | 31.0 | -4.9 | -12.33 | -26.8 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-1 | 31.6 | 48.1 | -16.5 | -14.57 | -37.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 19-14 | 57.6 | 45.1 | 12.5 | +3.15 | 9.6 |  |  | no edge shown yet |
| pin_move | moneyline | 40-44 | 47.6 | 49.1 | -1.4 | -12.16 | -14.5 |  |  | no edge shown yet |
| pin_move | spread | 31-45 | 40.8 | 50.5 | -9.8 | -16.36 | -21.5 |  |  | DROP: below break-even |
| pin_move | total | 58-31 | 65.2 | 50.3 | 14.9 | +21.45 | 24.1 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 49.1 | 50.9 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 49.7 | -16.4 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 12-19 | 38.7 | 32.7 | 6.0 | +4.69 | 15.1 |  |  | no edge shown yet |
| money_delta | spread | 16-28 | 36.4 | 46.5 | -10.1 | -13.29 | -30.2 |  |  | DROP: below break-even |
| money_delta | total | 16-22 | 42.1 | 45.6 | -3.5 | -7.47 | -19.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 7-23 | 23.3 | 31.5 | -8.2 | -8.59 | -28.6 |  |  | no edge shown yet |
| pin_rlm | spread | 4-9 | 30.8 | 46.4 | -15.6 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| pre_move | moneyline | 1-6 | 14.3 | 35.8 | -21.6 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 44.8 | -4.8 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 2-2 | 50.0 | 44.4 | 5.6 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 51-54-1 | 48.6 | 50.9 | -2.4 | -15.07 | -14.2 |  |  | no edge shown yet |
| follow_move | spread | 43-55-1 | 43.9 | 51.0 | -7.1 | -15.16 | -15.3 |  |  | DROP: below break-even |
| follow_move | total | 47-26 | 64.4 | 49.5 | 14.9 | +16.7 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 33-27 | 55.0 | 49.9 | 5.1 | +2.49 | 4.1 |  |  | no edge shown yet |
| follow_move | tt_home | 30-36 | 45.5 | 49.9 | -4.4 | -9.15 | -13.9 |  |  | no edge shown yet |
| rlm | moneyline | 14-37 | 27.5 | 31.7 | -4.3 | -12.43 | -24.4 |  |  | no edge shown yet |
| rlm | spread | 12-28-1 | 30.0 | 48.2 | -18.2 | -16.57 | -40.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 22-16 | 57.9 | 45.0 | 12.9 | +3.8 | 10.0 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 7-20 | 25.9 | 31.6 | -5.7 | -8.99 | -33.3 |  |  | keep collecting (27/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.0 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 10-5 | 66.7 | 44.4 | 22.2 | +3.88 | 25.8 |  |  | keep collecting (15/30) |
| money_level | moneyline | 84-31-1 | 73.0 | 65.3 | 7.7 | +9.01 | 7.8 |  |  | no edge shown yet |
| money_level | spread | 56-58-1 | 49.1 | 52.5 | -3.3 | -7.56 | -6.6 |  |  | no edge shown yet |
| money_level | total | 66-50 | 56.9 | 54.6 | 2.3 | +10.17 | 8.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 46-62-1 | 42.6 | 45.6 | -3.0 | -13.28 | -12.2 |  |  | no edge shown yet |
| sharp_gap | spread | 50-56-1 | 47.2 | 49.6 | -2.4 | -10.25 | -9.6 |  |  | no edge shown yet |
| sharp_gap | total | 62-50 | 55.4 | 50.7 | 4.7 | +6.43 | 5.7 |  |  | no edge shown yet |
| money_moving | moneyline | 45-56-1 | 44.6 | 48.6 | -4.1 | -11.58 | -11.4 |  |  | no edge shown yet |
| money_moving | spread | 36-63-1 | 36.4 | 48.7 | -12.3 | -30.0 | -30.0 |  |  | DROP: below break-even |
| money_moving | total | 54-50 | 51.9 | 50.4 | 1.5 | -1.15 | -1.1 |  |  | no edge shown yet |
| pin_value | moneyline | 8-25 | 24.2 | 31.4 | -7.1 | -5.02 | -15.2 |  |  | no edge shown yet |
| pin_value | spread | 31-21 | 59.6 | 51.6 | 8.0 | +6.22 | 12.0 |  |  | no edge shown yet |
| pin_value | total | 29-25 | 53.7 | 50.6 | 3.1 | +0.4 | 0.7 |  |  | no edge shown yet |
| pin_value | tt_away | 39-37 | 51.3 | 50.1 | 1.2 | -2.96 | -3.9 |  |  | no edge shown yet |
| pin_value | tt_home | 44-35 | 55.7 | 50.0 | 5.7 | +2.43 | 3.1 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 69.8 | -19.8 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.1 | 26.9 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 31.6 | 2.4 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 50.8 | -0.8 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 39.5 | 31.1 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 35.8 | -21.6 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 69.8 | -19.8 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 30.2 | -13.5 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 31.9 | 0.9 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 32-17-1 | 65.3 | 61.7 | 3.6 | +3.45 | 6.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 31.8 | 0.9 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 30.2 | 0.3 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 30.2 | -1.6 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 14-37 | 27.5 | 31.7 | -4.3 | -12.43 | -24.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-34 | 26.1 | 31.0 | -4.9 | -12.33 | -26.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-34 | 26.1 | 31.0 | -4.9 | -12.33 | -26.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 30.2 | -8.3 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 2-18 | 10.0 | 32.2 | -22.2 | -12.26 | -61.3 |  |  | keep collecting (20/30) |
| follow_move+money_level | moneyline | 35-14-1 | 71.4 | 67.4 | 4.0 | -0.99 | -2.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 20-26-1 | 43.5 | 46.6 | -3.1 | -9.09 | -19.3 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 22-31-1 | 41.5 | 49.6 | -8.1 | -13.66 | -25.3 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 6-22 | 21.4 | 33.0 | -11.6 | -12.31 | -44.0 |  |  | keep collecting (28/30) |
| money_moving+rlm_quiet | moneyline | 4-19 | 17.4 | 31.9 | -14.5 | -12.21 | -53.1 |  |  | keep collecting (23/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 30.9 | 0.4 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 31.1 | 2.2 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 16-23 | 41.0 | 47.5 | -6.4 | -12.05 | -30.9 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 4-13 | 23.5 | 32.5 | -9.0 | -2.49 | -14.7 |  |  | keep collecting (17/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 32.4 | -10.2 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 30.2 | 12.7 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 30.2 | -4.2 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 30.2 | -1.0 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 5-14 | 26.3 | 34.3 | -8.0 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | moneyline | 6-18 | 25.0 | 31.8 | -6.8 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| follow_move+rlm_ratio | moneyline | 7-20 | 25.9 | 31.6 | -5.7 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 4-3 | 57.1 | 30.2 | 27.0 | +3.94 | 56.3 |  |  | keep collecting (7/30) |
| money_delta+money_moving | moneyline | 12-17 | 41.4 | 32.9 | 8.5 | +6.69 | 23.1 |  |  | keep collecting (29/30) |
| money_delta+pin_rlm | moneyline | 5-14 | 26.3 | 32.3 | -5.9 | -3.36 | -17.7 |  |  | keep collecting (19/30) |
| money_delta+rlm | moneyline | 5-14 | 26.3 | 34.3 | -8.0 | -6.76 | -35.6 |  |  | keep collecting (19/30) |
| money_delta+rlm_ratio | moneyline | 5-12 | 29.4 | 32.5 | -3.1 | -4.76 | -28.0 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | moneyline | 12-18 | 40.0 | 32.8 | 7.2 | +5.69 | 19.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 33-18-1 | 64.7 | 63.6 | 1.1 | +1.69 | 3.3 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | moneyline | 6-17 | 26.1 | 31.9 | -5.8 | -3.91 | -17.0 |  |  | keep collecting (23/30) |
| money_moving+rlm_ratio | moneyline | 6-16 | 27.3 | 32.0 | -4.7 | -6.31 | -28.7 |  |  | keep collecting (22/30) |
| money_moving+sharp_gap | moneyline | 28-42-1 | 40.0 | 45.5 | -5.5 | -8.26 | -11.6 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 6-18 | 25.0 | 31.8 | -6.8 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+rlm_ratio | moneyline | 6-18 | 25.0 | 31.8 | -6.8 | -8.89 | -37.0 |  |  | keep collecting (24/30) |
| pin_rlm+sharp_gap | moneyline | 7-23 | 23.3 | 31.5 | -8.2 | -8.59 | -28.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 7-20 | 25.9 | 31.6 | -5.7 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 7-21 | 25.0 | 33.0 | -8.0 | -9.99 | -35.7 |  |  | keep collecting (28/30) |
| rlm_ratio+sharp_gap | moneyline | 7-20 | 25.9 | 31.6 | -5.7 | -8.99 | -33.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 37-35 | 51.4 | 50.6 | 0.8 | -6.83 | -9.5 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 33.5 | -16.8 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 4-13 | 23.5 | 34.8 | -11.3 | -7.66 | -45.1 |  |  | keep collecting (17/30) |
| money_delta+pin_value | moneyline | 1-6 | 14.3 | 30.2 | -15.9 | -0.7 | -10.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-11 | 21.4 | 33.0 | -11.6 | -6.66 | -47.6 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | moneyline | 5-20 | 20.0 | 31.8 | -11.8 | -13.34 | -53.4 |  |  | keep collecting (25/30) |
| pin_move+rlm | moneyline | 11-25 | 30.6 | 32.4 | -1.8 | -6.54 | -18.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-23 | 30.3 | 31.4 | -1.1 | -5.54 | -16.8 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 5-16 | 23.8 | 32.1 | -8.3 | -9.34 | -44.5 |  |  | keep collecting (21/30) |
| pin_move+sharp_gap | moneyline | 13-24 | 35.1 | 43.0 | -7.9 | -14.01 | -37.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 1-10 | 9.1 | 30.2 | -21.1 | -4.7 | -42.7 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_quiet | moneyline | 5-15 | 25.0 | 30.2 | -5.2 | -6.89 | -34.5 |  |  | keep collecting (20/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 30.2 | -20.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 30.2 | -30.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-17 | 22.7 | 30.2 | -7.4 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | moneyline | 5-18 | 21.7 | 31.9 | -10.2 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| money_level+pin_move | moneyline | 25-9 | 73.5 | 67.5 | 6.0 | -0.23 | -0.7 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 43.4 | 23.3 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 30.2 | -30.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 12-28-1 | 30.0 | 48.2 | -18.2 | -16.57 | -40.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-1 | 31.6 | 48.1 | -16.5 | -14.57 | -37.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.0 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 24-33 | 42.1 | 50.5 | -8.3 | -10.84 | -19.0 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 20-16 | 55.6 | 52.6 | 3.0 | +1.73 | 4.8 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-1 | 33.3 | 48.0 | -14.7 | -12.57 | -34.0 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.8 | -28.0 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19 | 26.9 | 48.0 | -21.1 | -12.28 | -47.2 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 46.4 | -23.3 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15 | 31.8 | 47.6 | -15.8 | -8.28 | -37.7 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.8 | -28.0 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 21-24 | 46.7 | 53.8 | -7.1 | -4.82 | -10.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 11-5 | 68.8 | 54.5 | 14.2 | +4.74 | 29.6 |  |  | keep collecting (16/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 23-28-1 | 45.1 | 52.1 | -7.0 | -7.35 | -14.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 14-6 | 70.0 | 52.1 | 17.9 | +6.25 | 31.2 |  |  | keep collecting (20/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 44.8 | 55.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.8 | -33.5 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 7-7 | 50.0 | 51.5 | -1.5 | -0.96 | -6.8 |  |  | keep collecting (14/30) |
| follow_move+pin_move | spread | 26-37 | 41.3 | 50.9 | -9.6 | -12.95 | -20.6 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 15-27 | 35.7 | 51.7 | -16.0 | -13.5 | -32.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+sharp_gap | spread | 27-41 | 39.7 | 48.9 | -9.2 | -16.26 | -23.9 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21 | 30.0 | 48.3 | -18.3 | -12.48 | -41.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 14-25 | 35.9 | 46.7 | -10.8 | -12.07 | -31.0 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 12-20 | 37.5 | 47.1 | -9.6 | -9.0 | -28.1 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 2-5 | 28.6 | 47.8 | -19.2 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 44.8 | -11.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 44.8 | 5.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 44.8 | -11.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 44.8 | -4.8 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 13-33-1 | 28.3 | 49.8 | -21.5 | -20.84 | -44.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 14-29 | 32.6 | 49.2 | -16.6 | -15.9 | -37.0 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+rlm | spread | 5-20-1 | 20.0 | 47.7 | -27.7 | -15.23 | -58.6 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-1 | 22.7 | 47.2 | -24.5 | -12.23 | -53.2 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-22 | 29.0 | 48.5 | -19.5 | -13.48 | -43.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 21-25 | 45.7 | 50.0 | -4.3 | -5.55 | -12.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 3-16 | 15.8 | 47.5 | -31.8 | -13.1 | -68.9 |  |  | keep collecting (19/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.7 | -19.4 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 6-13 | 31.6 | 47.5 | -16.0 | -7.35 | -38.7 |  |  | keep collecting (19/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 47.1 | -13.8 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13 | 13.3 | 47.6 | -34.3 | -11.1 | -74.0 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.9 | -26.9 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-19 | 42.4 | 53.3 | -10.9 | -6.3 | -19.1 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 46.4 | -15.6 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 46.3 | -24.9 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 46.4 | -15.6 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.7 | -19.4 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.7 | -19.4 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.7 | -19.4 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 46.4 | -15.6 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10 | 16.7 | 46.6 | -29.9 | -8.1 | -67.5 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 51.7 | 14.9 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 52.6 | -27.6 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 8-10 | 44.4 | 51.7 | -7.3 | -2.94 | -16.3 |  |  | keep collecting (18/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 55.2 | -5.2 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.1 | -13.1 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 46.0 | -12.6 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 55.2 | -55.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 40-26 | 60.6 | 54.5 | 6.1 | +10.47 | 15.9 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 44.4 | 55.6 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 14-12 | 53.8 | 50.9 | 3.0 | +0.31 | 1.2 |  |  | keep collecting (26/30) |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 44.4 | 5.6 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-11 | 59.3 | 55.1 | 4.1 | +3.11 | 11.5 |  |  | keep collecting (27/30) |
| money_moving+pre_move | total | 1-1 | 50.0 | 44.4 | 5.6 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 37-27 | 57.8 | 50.7 | 7.1 | +6.47 | 10.1 |  |  | no edge shown yet |
| money_level+money_moving | total | 32-20 | 61.5 | 55.1 | 6.4 | +9.04 | 17.4 |  |  | no edge shown yet |
| money_level+pin_move | total | 33-13 | 71.7 | 54.6 | 17.1 | +16.97 | 36.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 32-17 | 65.3 | 50.3 | 15.0 | +11.77 | 24.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 14-15 | 48.3 | 51.3 | -3.1 | -2.72 | -9.4 |  |  | keep collecting (29/30) |
| pin_move+pin_value | total | 19-11 | 63.3 | 50.7 | 12.6 | +5.79 | 19.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 36-20 | 64.3 | 50.4 | 13.9 | +12.45 | 22.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 15-16 | 48.4 | 45.9 | 2.5 | -2.38 | -7.7 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 13-13 | 50.0 | 45.7 | 4.3 | -1.19 | -4.6 |  |  | keep collecting (26/30) |
| follow_move+money_delta | total | 10-5 | 66.7 | 44.4 | 22.2 | +3.97 | 26.5 |  |  | keep collecting (15/30) |
| follow_move+money_moving | total | 24-14 | 63.2 | 49.4 | 13.7 | +7.71 | 20.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 44-23 | 65.7 | 49.8 | 15.9 | +17.01 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 12-7 | 63.2 | 50.3 | 12.9 | +3.65 | 19.2 |  |  | keep collecting (19/30) |
| follow_move+rlm | total | 22-16 | 57.9 | 45.0 | 12.9 | +3.8 | 10.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 19-14 | 57.6 | 45.1 | 12.5 | +3.15 | 9.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 10-5 | 66.7 | 44.4 | 22.2 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 29-17 | 63.0 | 49.0 | 14.0 | +9.25 | 20.1 |  |  | no edge shown yet |
| money_delta+pin_move | total | 11-7 | 61.1 | 45.1 | 16.0 | +2.83 | 15.7 |  |  | keep collecting (18/30) |
| money_delta+pin_rlm | total | 7-1 | 87.5 | 44.4 | 43.1 | +5.24 | 65.5 |  |  | keep collecting (8/30) |
| money_delta+pin_value | total | 3-8 | 27.3 | 46.5 | -19.2 | -5.4 | -49.1 |  |  | keep collecting (11/30) |
| money_delta+rlm | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.97 | 35.5 |  |  | keep collecting (14/30) |
| money_delta+rlm_quiet | total | 7-3 | 70.0 | 44.4 | 25.6 | +3.32 | 33.2 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | total | 7-2 | 77.8 | 44.4 | 33.3 | +4.24 | 47.1 |  |  | keep collecting (9/30) |
| money_moving+pin_rlm | total | 10-2 | 83.3 | 44.4 | 38.9 | +6.88 | 57.3 |  |  | keep collecting (12/30) |
| money_moving+rlm | total | 14-6 | 70.0 | 45.0 | 25.0 | +6.47 | 32.4 |  |  | keep collecting (20/30) |
| money_moving+rlm_quiet | total | 11-4 | 73.3 | 45.2 | 28.1 | +5.82 | 38.8 |  |  | keep collecting (15/30) |
| money_moving+rlm_ratio | total | 10-3 | 76.9 | 44.4 | 32.5 | +5.88 | 45.2 |  |  | keep collecting (13/30) |
| pin_move+pin_rlm | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 20-13 | 60.6 | 45.1 | 15.5 | +5.02 | 15.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 17-11 | 60.7 | 45.2 | 15.5 | +4.37 | 15.6 |  |  | keep collecting (28/30) |
| pin_move+rlm_ratio | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| pin_rlm+pin_value | total | 3-1 | 75.0 | 44.4 | 30.6 | +1.57 | 39.3 |  |  | keep collecting (4/30) |
| pin_rlm+rlm | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 7-3 | 70.0 | 44.4 | 25.6 | +3.23 | 32.3 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_ratio | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 10-4 | 71.4 | 44.4 | 27.0 | +4.88 | 34.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 5-4 | 55.6 | 45.7 | 9.9 | +0.36 | 4.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | total | 5-4 | 55.6 | 45.7 | 9.9 | +0.36 | 4.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_ratio | total | 3-1 | 75.0 | 44.4 | 30.6 | +1.57 | 39.3 |  |  | keep collecting (4/30) |
| rlm+rlm_quiet | total | 19-14 | 57.6 | 45.1 | 12.5 | +3.15 | 9.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 10-5 | 66.7 | 44.4 | 22.2 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 15-9 | 62.5 | 44.4 | 18.1 | +4.42 | 18.4 |  |  | keep collecting (24/30) |
| rlm_quiet+rlm_ratio | total | 7-4 | 63.6 | 44.4 | 19.2 | +2.23 | 20.2 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | total | 12-7 | 63.2 | 44.4 | 18.7 | +3.77 | 19.8 |  |  | keep collecting (19/30) |
| rlm_ratio+sharp_gap | total | 10-5 | 66.7 | 44.4 | 22.2 | +3.88 | 25.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 26-9 | 74.3 | 54.3 | 20.0 | +14.77 | 42.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 44.4 | 55.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 44.4 | 55.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 44.4 | 55.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 44.4 | 55.6 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 49.1 | 50.9 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 49.1 | 0.9 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.7 | 50.3 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 43-74-1 | 36.8 | -3.8 | -20.1 |  |
| rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 5.0 | -8.0 |  |
| rlm_quiet | close | pin $50k+ | 27-57-1 | 32.1 | -7.3 | -24.9 |  |
| pin_move | close | 40k+ bets | 132-122 | 52.0 | 2.0 | -2.5 |  |
| pin_move | close | pin $10-50k | 50-31 | 61.7 | 11.2 | 15.4 |  |
| pin_move | close | pin $50k+ | 79-89 | 47.0 | -2.6 | -11.6 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 10.5 | 12.3 |  |
| money_delta | close | 40k+ bets | 44-69 | 38.9 | -3.5 | -14.2 |  |
| money_delta | close | pin $10-50k | 13-21 | 38.2 | -7.1 | -27.2 |  |
| money_delta | close | pin $50k+ | 31-48 | 39.2 | -1.9 | -8.6 |  |
| pin_rlm | close | 40k+ bets | 21-36 | 36.8 | -1.2 | -15.6 |  |
| pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_rlm | close | pin $50k+ | 12-31 | 27.9 | -8.4 | -27.6 |  |
| pre_move | close | 40k+ bets | 5-11 | 31.2 | -9.5 | -28.1 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -1.6 | -24.5 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -13.2 | -29.7 |  |
| follow_move | close | 40k+ bets | 204-198-2 | 50.7 | 0.4 | -5.0 |  |
| follow_move | close | pin $10-50k | 43-28 | 60.6 | 11.1 | 11.9 |  |
| follow_move | close | pin $50k+ | 98-107-2 | 47.8 | -3.1 | -10.6 |  |
| follow_move | close | pin limit <$10k | 63-63 | 50.0 | 0.1 | -5.3 |  |
| rlm | close | 40k+ bets | 48-81-1 | 37.2 | -3.5 | -19.4 |  |
| rlm | close | pin $10-50k | 19-19 | 50.0 | 6.4 | -5.2 |  |
| rlm | close | pin $50k+ | 29-62-1 | 31.9 | -7.7 | -25.2 |  |
| rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.6 | -26.4 |  |
| rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 16.5 | 13.1 |  |
| rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -12.0 | -40.2 |  |
| money_level | close | 40k+ bets | 206-139-2 | 59.7 | 2.2 | 3.3 |  |
| money_level | close | pin $10-50k | 66-45 | 59.5 | 3.7 | 8.8 |  |
| money_level | close | pin $50k+ | 140-94-2 | 59.8 | 1.6 | 0.8 |  |
| sharp_gap | close | 40k+ bets | 158-168-2 | 48.5 | -0.2 | -5.2 |  |
| sharp_gap | close | pin $10-50k | 57-49 | 53.8 | 2.9 | 0.9 |  |
| sharp_gap | close | pin $50k+ | 101-119-2 | 45.9 | -1.7 | -8.1 |  |
| money_moving | close | 40k+ bets | 135-169-2 | 44.4 | -4.9 | -14.0 |  |
| money_moving | close | pin $10-50k | 48-51 | 48.5 | -1.8 | -9.5 |  |
| money_moving | close | pin $50k+ | 87-118-2 | 42.4 | -6.3 | -16.1 |  |
| pin_value | close | 40k+ bets | 151-143 | 51.4 | 3.0 | 0.4 |  |
| pin_value | close | pin $10-50k | 27-25 | 51.9 | 2.5 | -2.6 |  |
| pin_value | close | pin $50k+ | 41-46 | 47.1 | 2.5 | 3.4 |  |
| pin_value | close | pin limit <$10k | 83-72 | 53.5 | 3.5 | -0.3 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 13.5 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 13.5 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 1.8 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -22.6 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 3.2 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 48-81-1 | 37.2 | -3.5 | -19.4 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 43-74-1 | 36.8 | -3.8 | -20.1 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.6 | -26.4 |  |
| follow_move+sharp_gap | close | 40k+ bets | 73-76-1 | 49.0 | 0.2 | -7.1 |  |
| money_level+pin_value | close | 40k+ bets | 38-28 | 57.6 | 4.4 | 8.2 |  |
| rlm+rlm_quiet | close | 40k+ bets | 43-72-1 | 37.4 | -3.0 | -18.7 |  |
| rlm+rlm_ratio | close | 40k+ bets | 20-38 | 34.5 | -4.6 | -26.4 |  |
| rlm+sharp_gap | close | 40k+ bets | 29-49 | 37.2 | -4.3 | -22.9 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 15-31 | 32.6 | -5.6 | -30.1 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 24-40 | 37.5 | -3.5 | -22.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 20-38 | 34.5 | -4.6 | -26.4 |  |
| money_level+sharp_gap | close | 40k+ bets | 95-71-2 | 57.2 | 1.3 | 3.9 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.4 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 5-11 | 31.2 | -9.5 | -28.1 |  |
| follow_move+money_level | close | 40k+ bets | 82-47-1 | 63.6 | 4.5 | 6.9 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -12.5 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -13.5 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | -0.6 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 28-22 | 56.0 | 8.4 | 10.1 |  |
| pin_value+rlm | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -24.6 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 7-14 | 33.3 | -5.9 | -24.6 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.6 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 30-36 | 45.5 | -0.1 | -8.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 1.7 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | -0.9 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -2.8 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | -1.6 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 48.3 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 55.2 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.9 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -3.7 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 25-35 | 41.7 | -4.4 | -10.3 |  |
| money_moving+pre_move | close | 40k+ bets | 2-5 | 28.6 | -12.0 | -45.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 92-110-1 | 45.5 | -2.7 | -8.9 |  |
| follow_move+money_moving | close | 40k+ bets | 59-78-2 | 43.1 | -6.6 | -19.3 |  |
| money_moving+rlm | close | 40k+ bets | 25-48-1 | 34.2 | -7.1 | -28.5 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 20-40-1 | 33.3 | -7.5 | -30.5 |  |
| money_level+money_moving | close | 40k+ bets | 80-65-1 | 55.2 | -2.0 | -1.9 |  |
| money_level+pin_move | close | 40k+ bets | 72-41 | 63.7 | 5.6 | 9.2 |  |
| money_moving+pin_move | close | 40k+ bets | 62-69 | 47.3 | -1.8 | -12.3 |  |
| pin_move+pin_value | close | 40k+ bets | 32-36 | 47.1 | 0.9 | -5.8 |  |
| pin_move+sharp_gap | close | 40k+ bets | 70-69 | 50.4 | 2.1 | -5.1 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | -0.4 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 12.7 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -4.2 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -1.0 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 18-35 | 34.0 | -8.0 | -30.0 |  |
| follow_move+pin_rlm | close | 40k+ bets | 19-30 | 38.8 | 0.0 | -18.8 |  |
| money_delta+money_level | close | 40k+ bets | 8-8 | 50.0 | 9.6 | 15.4 |  |
| money_delta+money_moving | close | 40k+ bets | 41-58 | 41.4 | -1.0 | -7.8 |  |
| money_delta+pin_rlm | close | 40k+ bets | 15-21 | 41.7 | 3.0 | -3.4 |  |
| money_delta+rlm | close | 40k+ bets | 17-31 | 35.4 | -6.0 | -26.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 14-22 | 38.9 | -0.6 | -18.4 |  |
| money_delta+sharp_gap | close | 40k+ bets | 37-51 | 42.0 | 0.2 | -5.1 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_level+rlm | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-4 | 20.0 | -21.0 | -62.6 |  |
| money_moving+pin_rlm | close | 40k+ bets | 20-28 | 41.7 | 2.7 | -4.6 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 19-30 | 38.8 | -0.6 | -17.6 |  |
| pin_rlm+rlm | close | 40k+ bets | 19-30 | 38.8 | 0.0 | -18.8 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 19-30 | 38.8 | 0.0 | -18.8 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 21-36 | 36.8 | -1.2 | -15.6 |  |
| follow_move+pin_move | close | 40k+ bets | 110-96 | 53.4 | 3.0 | -0.6 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 36-55 | 39.6 | -1.7 | -15.0 |  |
| money_delta+pin_move | close | 40k+ bets | 21-33 | 38.9 | -3.8 | -22.6 |  |
| money_delta+pin_value | close | 40k+ bets | 5-15 | 25.0 | -16.1 | -31.3 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 12-24 | 33.3 | -7.4 | -31.8 |  |
| pin_move+pin_rlm | close | 40k+ bets | 19-33 | 36.5 | -2.3 | -26.3 |  |
| pin_move+rlm | close | 40k+ bets | 40-60 | 40.0 | -1.6 | -15.0 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 18-28 | 39.1 | -0.2 | -21.0 |  |
| pin_rlm+pin_value | close | 40k+ bets | 4-13 | 23.5 | -12.3 | -30.2 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 15-24 | 38.5 | 1.0 | -17.6 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 3-8 | 27.3 | -10.4 | -49.3 |  |
| money_delta+pre_move | close | 40k+ bets | 2-4 | 33.3 | -6.5 | -36.7 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 5.2 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -30.2 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -30.2 | -100.0 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -55.2 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 38-24 | 61.3 | 5.8 | 14.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.6 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 14-14 | 50.0 | 0.6 | -6.1 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -1.6 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-9 | 62.5 | 7.4 | 17.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -30.2 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-8 | 75.8 | 19.5 | 37.3 |  |
| follow_move+sharp_gap | close | pin $10-50k | 26-18 | 59.1 | 9.5 | 9.9 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -6.4 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 32-29 | 52.5 | 2.1 | -0.8 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 30.2 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -15.1 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 21-16 | 56.8 | 7.5 | 5.2 |  |
| follow_move+rlm | close | pin $10-50k | 19-19 | 50.0 | 6.4 | -5.2 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 5.0 | -8.0 |  |
| money_moving+rlm | close | pin $10-50k | 13-8 | 61.9 | 18.3 | 17.0 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 10-6 | 62.5 | 19.1 | 18.2 |  |
| rlm+rlm_quiet | close | pin $10-50k | 16-17 | 48.5 | 5.0 | -8.0 |  |
| money_level+money_moving | close | pin $10-50k | 29-19 | 60.4 | 4.2 | 11.6 |  |
| money_level+pin_move | close | pin $10-50k | 29-12 | 70.7 | 14.9 | 30.7 |  |
| money_moving+pin_move | close | pin $10-50k | 27-18 | 60.0 | 9.3 | 11.6 |  |
| money_moving+pin_value | close | pin $10-50k | 12-14 | 46.2 | -4.6 | -13.3 |  |
| pin_move+pin_value | close | pin $10-50k | 17-11 | 60.7 | 10.8 | 14.5 |  |
| pin_move+sharp_gap | close | pin $10-50k | 30-21 | 58.8 | 8.5 | 11.1 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 12-17 | 41.4 | -4.1 | -21.2 |  |
| money_delta+sharp_gap | close | pin $10-50k | 11-13 | 45.8 | 0.6 | -12.9 |  |
| follow_move+money_delta | close | pin $10-50k | 9-6 | 60.0 | 16.5 | 13.7 |  |
| follow_move+pin_move | close | pin $10-50k | 39-23 | 62.9 | 12.8 | 17.3 |  |
| follow_move+pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| follow_move+pin_value | close | pin $10-50k | 11-7 | 61.1 | 12.5 | 15.4 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 16.5 | 13.1 |  |
| money_delta+pin_move | close | pin $10-50k | 9-8 | 52.9 | 8.7 | 0.4 |  |
| money_delta+pin_rlm | close | pin $10-50k | 6-2 | 75.0 | 32.3 | 41.7 |  |
| money_delta+pin_value | close | pin $10-50k | 2-9 | 18.2 | -27.0 | -66.0 |  |
| money_delta+rlm | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.9 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 6-4 | 60.0 | 17.0 | 14.1 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 6-3 | 66.7 | 23.8 | 25.9 |  |
| money_moving+pin_rlm | close | pin $10-50k | 9-3 | 75.0 | 31.7 | 41.4 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 9-4 | 69.2 | 25.9 | 30.5 |  |
| pin_move+pin_rlm | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_move+rlm | close | pin $10-50k | 17-14 | 54.8 | 10.5 | 4.0 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 14-12 | 53.8 | 9.5 | 2.3 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_rlm+pin_value | close | pin $10-50k | 3-2 | 60.0 | 18.4 | 11.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 6-4 | 60.0 | 17.0 | 13.2 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 9-5 | 64.3 | 20.9 | 21.2 |  |
| pin_value+rlm | close | pin $10-50k | 5-5 | 50.0 | 5.9 | -6.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 5-5 | 50.0 | 5.9 | -6.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 18.4 | 11.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 9-6 | 60.0 | 16.5 | 13.1 |  |
| rlm+sharp_gap | close | pin $10-50k | 13-10 | 56.5 | 12.7 | 6.8 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 6-5 | 54.5 | 11.4 | 2.9 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 10-8 | 55.6 | 11.9 | 5.1 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 9-6 | 60.0 | 16.5 | 13.1 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 55.6 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 55.6 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 55.6 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 55.6 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 29-62-1 | 31.9 | -7.7 | -25.2 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 27-57-1 | 32.1 | -7.3 | -24.9 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -12.0 | -40.2 |  |
| follow_move+sharp_gap | close | pin $50k+ | 47-58-1 | 44.8 | -3.7 | -14.2 |  |
| money_level+pin_value | close | pin $50k+ | 23-19 | 54.8 | 2.6 | 2.8 |  |
| rlm+rlm_quiet | close | pin $50k+ | 27-55-1 | 32.9 | -6.2 | -23.0 |  |
| rlm+rlm_ratio | close | pin $50k+ | 11-32 | 25.6 | -12.0 | -40.2 |  |
| rlm+sharp_gap | close | pin $50k+ | 16-39 | 29.1 | -11.5 | -35.3 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-26 | 25.7 | -10.9 | -40.5 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-32 | 30.4 | -9.6 | -33.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 11-32 | 25.6 | -12.0 | -40.2 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.7 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -13.2 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 57-39-1 | 59.4 | -0.7 | -3.5 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -12.5 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -10.2 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 0.3 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 14-15 | 48.3 | 1.5 | -1.2 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -16.5 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -16.5 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 57-47-2 | 54.8 | -1.4 | -2.2 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 2.9 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 0.4 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -1.5 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 0.6 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.2 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 16-22 | 42.1 | -0.6 | -10.5 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 48.3 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 55.2 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.9 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -2.2 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 13-21 | 38.2 | -4.2 | -8.0 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 0.3 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 35-51 | 40.7 | -7.6 | -24.9 |  |
| pin_move+pin_value | close | pin $50k+ | 14-24 | 36.8 | -6.3 | -20.8 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 14.3 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -3.2 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 0.3 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 9-29 | 23.7 | -17.6 | -47.2 |  |
| follow_move+money_moving | close | pin $50k+ | 38-62-2 | 38.0 | -11.8 | -28.1 |  |
| follow_move+pin_rlm | close | pin $50k+ | 10-25 | 28.6 | -8.3 | -34.8 |  |
| money_delta+money_level | close | pin $50k+ | 6-8 | 42.9 | 3.9 | 4.9 |  |
| money_delta+money_moving | close | pin $50k+ | 29-41 | 41.4 | 0.3 | -2.3 |  |
| money_delta+pin_rlm | close | pin $50k+ | 9-19 | 32.1 | -5.4 | -16.2 |  |
| money_delta+rlm | close | pin $50k+ | 8-26 | 23.5 | -17.1 | -46.9 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 8-19 | 29.6 | -8.7 | -33.1 |  |
| money_delta+sharp_gap | close | pin $50k+ | 26-38 | 40.6 | 0.1 | -2.2 |  |
| money_level+money_moving | close | pin $50k+ | 51-46-1 | 52.6 | -5.0 | -8.5 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-4 | 0.0 | -40.1 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-4 | 0.0 | -40.1 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-4 | 0.0 | -40.1 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 11-25 | 30.6 | -7.0 | -20.0 |  |
| money_moving+rlm | close | pin $50k+ | 12-40-1 | 23.1 | -17.3 | -46.5 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 10-26 | 27.8 | -10.2 | -35.0 |  |
| money_moving+sharp_gap | close | pin $50k+ | 60-81-1 | 42.6 | -4.8 | -12.4 |  |
| pin_rlm+rlm | close | pin $50k+ | 10-25 | 28.6 | -8.3 | -34.8 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -8.3 | -34.8 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 12-31 | 27.9 | -8.4 | -27.6 |  |
| follow_move+pin_move | close | pin $50k+ | 68-72 | 48.6 | -2.0 | -9.6 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 22-43 | 33.8 | -6.1 | -21.9 |  |
| money_delta+pin_move | close | pin $50k+ | 12-25 | 32.4 | -9.6 | -33.1 |  |
| money_delta+pin_value | close | pin $50k+ | 3-6 | 33.3 | -2.8 | 11.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-20 | 23.1 | -16.7 | -49.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-34-1 | 22.7 | -17.2 | -47.9 |  |
| pin_move+pin_rlm | close | pin $50k+ | 10-28 | 26.3 | -10.8 | -43.7 |  |
| pin_move+rlm | close | pin $50k+ | 23-46 | 33.3 | -7.0 | -23.5 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 9-23 | 28.1 | -9.4 | -39.4 |  |
| pin_move+sharp_gap | close | pin $50k+ | 40-48 | 45.5 | -1.7 | -14.5 |  |
| pin_rlm+pin_value | close | pin $50k+ | 1-11 | 8.3 | -25.1 | -47.5 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-20 | 31.0 | -4.5 | -28.2 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -34.3 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -19.0 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 5.2 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -16.2 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 43-29 | 59.7 | 0.3 | -3.0 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.2 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -30.2 | -100.0 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -55.2 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 25.9 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.3 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.2 | -28.5 | 0.31 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.6 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.9 | -52.1 | 0.19 |
| pin_move | early | <10k bets | 60-58 | 50.8 | -2.1 | -3.7 | 0.7 |
| pin_move | early | pin $10-50k | 19-22 | 46.3 | -7.1 | -17.9 | 0.18 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -69.8 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 41-35 | 53.9 | 1.5 | 5.2 | 0.91 |
| pin_rlm | early | <10k bets | 8-12 | 40.0 | 8.4 | 14.3 | 0.15 |
| pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.6 | -24.6 | 0.64 |
| pin_rlm | early | pin limit <$10k | 6-7 | 46.2 | 13.8 | 35.2 | -0.12 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 19.8 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.4 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 30-54-1 | 35.7 | 0.0 | -9.9 | -0.2 |
| pre_move | early | pin $10-50k | 9-16 | 36.0 | 2.1 | -10.4 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -30.2 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 20-32-1 | 38.5 | 2.0 | -1.3 | 0.12 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 5.2 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 36-38-1 | 48.6 | -2.2 | -6.8 | -0.14 |
| follow_move | early | pin $10-50k | 21-22 | 48.8 | -2.2 | -6.6 | 0.05 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.4 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-12-1 | 45.5 | -5.0 | -12.8 | -0.46 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -9.3 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.5 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.2 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -6.6 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.4 | -19.9 | -0.06 |
| money_level | early | <10k bets | 191-117-2 | 62.0 | 4.4 | 7.1 | -0.27 |
| money_level | early | pin $10-50k | 55-50 | 52.4 | -3.2 | -7.1 | -0.09 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 1.3 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 114-63-2 | 64.4 | 5.9 | 9.8 | -0.53 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.0 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.2 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 158-130-1 | 54.9 | 7.0 | 8.0 | -0.01 |
| sharp_gap | early | pin $10-50k | 49-51 | 49.0 | 1.0 | -4.1 | -0.38 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -21.6 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 94-69-1 | 57.7 | 9.9 | 14.7 | 0.12 |
| money_moving | early | <10k bets | 38-30 | 55.9 | 5.6 | 6.6 | -0.48 |
| money_moving | early | pin $10-50k | 18-12 | 60.0 | 10.1 | 18.8 | -0.07 |
| money_moving | early | pin limit <$10k | 16-15 | 51.6 | 0.3 | -5.8 | -0.85 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.4 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 17.3 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 87-93 | 48.3 | 0.3 | -5.2 | 0.25 |
| pin_value | early | pin $10-50k | 18-16 | 52.9 | 2.5 | 7.4 | 0.09 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 51.7 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 71-81 | 46.7 | -0.9 | -9.4 | 0.27 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.3 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 10.2 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -2.2 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.3 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 16.2 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 0.7 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 0.6 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 17.7 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 0.2 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.3 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -5.4 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 19.8 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 19.8 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 5.2 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -55.6 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.2 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | -0.2 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.2 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -44.4 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -44.4 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 55.2 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 22-17-1 | 56.4 | 2.7 | 8.0 | -0.33 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.4 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.9 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 18-14 | 56.2 | 3.7 | 8.4 | -0.03 |
| money_level+money_moving | early | <10k bets | 22-14 | 61.1 | 5.2 | 10.7 | -0.9 |
| money_level+pin_value | early | <10k bets | 25-18 | 58.1 | 5.4 | 9.8 | -0.15 |
| money_level+sharp_gap | early | <10k bets | 108-59 | 64.7 | 10.0 | 18.2 | -0.22 |
| money_moving+pin_value | early | <10k bets | 8-7 | 53.3 | 4.0 | 1.3 | 0.2 |
| money_moving+sharp_gap | early | <10k bets | 21-12 | 63.6 | 15.0 | 26.0 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 27-28 | 49.1 | 2.8 | -1.3 | 0.38 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -23.9 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -30.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -30.2 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -9.3 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-15 | 37.5 | -10.2 | -28.5 | 0.31 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.6 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-15 | 46.4 | -1.7 | 4.3 | 0.85 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.0 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 5.6 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 33-21 | 61.1 | 9.8 | 23.9 | 0.3 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.4 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 27.6 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-5 | 50.0 | 10.4 | 5.3 | -1.21 |
| pre_move+sharp_gap | early | <10k bets | 30-54-1 | 35.7 | 0.0 | -9.9 | -0.2 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -8.3 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 41-26 | 61.2 | 1.6 | 3.2 | 0.39 |
| money_moving+pin_move | early | <10k bets | 5-6 | 45.5 | -9.6 | -19.9 | -0.51 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 3.2 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 0.0 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -30.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 8-12 | 40.0 | 8.4 | 14.3 | 0.15 |
| pin_rlm+sharp_gap | early | <10k bets | 8-12 | 40.0 | 8.4 | 14.3 | 0.15 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 2.8 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.8 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.2 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 27.6 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -5.2 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.5 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 14.4 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-5 | 44.4 | 7.9 | 5.6 | 0.97 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -10.2 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 69.8 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 65.7 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 69.8 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 1.7 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.1 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -10.9 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 21.8 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -7.9 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 6-4 | 60.0 | 27.0 | 75.8 | 0.68 |
| pin_move+pre_move | early | <10k bets | 6-4 | 60.0 | 27.0 | 75.8 | 0.68 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 27.4 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.8 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 55.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.2 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 55.2 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -55.2 | -100.0 | 0.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 5.1 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 33-31 | 51.6 | -1.2 | -3.9 | -0.38 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.9 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.0 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-16 | 36.0 | 2.1 | -10.4 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 6.7 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 5.8 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 11-11 | 50.0 | -3.8 | -3.9 | -0.09 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.9 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 21.1 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 11-9 | 55.0 | 1.9 | 4.9 | 0.03 |
| money_level+money_moving | early | pin $10-50k | 6-7 | 46.2 | -9.7 | -17.0 | -0.32 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.7 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-5 | 61.5 | 15.6 | 31.9 | 0.17 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 41.9 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.0 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -0.6 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.6 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -1.1 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -2.0 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 26.1 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 12.3 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 51.7 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -5.2 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.3 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.2 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 69.8 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 63.6 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 24.8 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -1.6 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 69.8 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 19.8 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-5 | 28.6 | -1.6 | -24.6 | 0.64 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-5 | 28.6 | -1.6 | -24.6 | 0.64 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -8.4 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -0.6 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 8-9 | 47.1 | -4.2 | -14.4 | -0.99 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -5.2 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 6.6 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 51.1 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.9 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-2 | 0.0 | -30.2 | -100.0 | -0.4 |
| pin_move+pre_move | early | pin $10-50k | 0-2 | 0.0 | -30.2 | -100.0 | -0.4 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -35.1 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 55.2 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -30.2 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.4 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 55.2 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -55.2 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.4 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -44.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -24.0 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.5 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 44.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -30.2 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -30.2 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -69.8 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -69.8 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 14-11 | 56.0 | 3.1 | 5.8 | -0.3 |
| money_level+sharp_gap | early | pin limit <$10k | 63-27 | 70.0 | 14.2 | 26.9 | -0.33 |
| pin_value+sharp_gap | early | pin limit <$10k | 18-18 | 50.0 | 5.4 | 3.4 | 0.53 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.7 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -30.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -30.2 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.5 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.9 | -52.1 | 0.19 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.9 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-10 | 44.4 | -2.3 | 11.1 | 1.08 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 27.5 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 3.7 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 13-7 | 65.0 | 9.0 | 16.9 | -1.49 |
| pin_move+sharp_gap | early | pin limit <$10k | 25-11 | 69.4 | 18.6 | 45.4 | 0.76 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 9.0 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -12.5 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.8 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.2 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 20-32-1 | 38.5 | 2.0 | -1.3 | 0.12 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -12.4 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-7 | 56.2 | 6.4 | 5.0 | -1.02 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 6.2 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | -0.2 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -30.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 6-7 | 46.2 | 13.8 | 35.2 | -0.12 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 6-7 | 46.2 | 13.8 | 35.2 | -0.12 |
| money_moving+pin_value | early | pin limit <$10k | 3-5 | 37.5 | -8.0 | -29.2 | 0.0 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.2 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 31.6 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-3 | 25.0 | -15.9 | -53.2 | 1.5 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.8 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -5.2 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 27-11 | 71.1 | 9.7 | 17.8 | 0.47 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 4.8 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -16.4 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -55.2 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -27.6 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -27.6 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 6-2 | 75.0 | 41.3 | 119.8 | 0.95 |
| pin_move+pre_move | early | pin limit <$10k | 6-2 | 75.0 | 41.3 | 119.8 | 0.95 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 1.7 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 48.3 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 44.8 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.3 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 0-2 | 0.0 | -50.0 | -100.0 | -2.5 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 69.8 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 69.8 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.2 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 5.2 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.2 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 5.2 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 55.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 55.2 | 92.6 | 0.5 |
