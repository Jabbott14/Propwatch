# NFL scorecard

Generated 2026-12-30 14:27 UTC. 132 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 89 on or after it (forward).**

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
this sample ran **56.6% favourites** (n=129)
**51.5% overs** (n=132) and **71.8% moneyline favourites** (n=131) and **48.5% team-total overs** (n=264).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=89 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-11 | 38.9 | 48.8 | -9.9 | -4.51 | -25.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_move | both | 52-50 | 51.0 | 51.1 | -0.1 | -1.69 | -1.7 | 0.55 | 46.1 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 8-11 | 42.1 | 33.7 | 8.4 | +5.58 | 29.4 | 0.32 | 47.4 | keep collecting (19/30) |
| pre_move | both | 29-49-1 | 37.2 | 37.9 | -0.7 | -3.54 | -4.5 | -0.11 | 40.5 | no edge shown yet |
| follow_move | both | 26-27-1 | 49.1 | 50.1 | -1.0 | -2.87 | -5.3 | -0.15 | 29.6 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 48.4 | -4.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 149-115-2 | 56.4 | 55.3 | 1.1 | -7.4 | -2.8 | -0.14 | 39.1 | no edge shown yet |
| sharp_gap | both | 124-121-1 | 50.6 | 47.4 | 3.2 | +4.16 | 1.7 | 0.02 | 40.2 | no edge shown yet |
| money_moving | both | 29-31 | 48.3 | 49.4 | -1.0 | -3.97 | -6.6 | -0.56 | 33.3 | no edge shown yet |
| pin_value | both | 68-85 | 44.4 | 48.4 | -3.9 | -18.26 | -11.9 | 0.2 | 38.6 | DROP: below break-even |
| book_lag | both | 12-8 | 60.0 | 49.1 | 10.9 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 35.6 | 1.9 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.1 | 12.8 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 38.4 | -5.1 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 35.2 | 3.7 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 48.4 | -4.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-11 | 38.9 | 48.8 | -9.9 | -4.51 | -25.1 | 0.33 | 38.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 16-20 | 44.4 | 50.5 | -6.0 | -5.87 | -16.3 | -0.11 | 38.9 | no edge shown yet |
| money_level+sharp_gap | both | 77-59 | 56.6 | 52.3 | 4.3 | +5.04 | 3.7 | -0.06 | 39.7 | no edge shown yet |
| pin_value+sharp_gap | both | 16-28 | 36.4 | 46.3 | -9.9 | -10.56 | -24.0 | 0.23 | 45.5 | no edge shown yet |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 48.5 | -4.8 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 33-25 | 56.9 | 56.9 | -0.1 | -2.26 | -3.9 | 0.22 | 43.1 | no edge shown yet |
| pre_move+sharp_gap | both | 29-49-1 | 37.2 | 37.9 | -0.7 | -3.54 | -4.5 | -0.11 | 40.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 31.8 | -0.1 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-12 | 20.0 | 38.7 | -18.7 | -6.0 | -40.0 | 0.58 | 53.3 | keep collecting (15/30) |
| follow_move+money_level | both | 14-11-1 | 56.0 | 51.4 | 4.6 | +2.08 | 8.0 | -0.35 | 30.8 | keep collecting (25/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 51.2 | -8.4 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 10-9 | 52.6 | 51.1 | 1.5 | +0.3 | 1.6 | -0.16 | 42.1 | keep collecting (19/30) |
| pin_move+sharp_gap | both | 28-21 | 57.1 | 50.0 | 7.1 | +8.82 | 18.0 | 0.18 | 44.9 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 53.4 | 6.6 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 54.6 | 25.4 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 52.3 | -19.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 51.6 | -1.6 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 48.6 | -8.6 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 47.7 | 2.3 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 49.2 | -15.9 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 6-4 | 60.0 | 35.3 | 24.7 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_move+pre_move | both | 6-4 | 60.0 | 35.3 | 24.7 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_rlm+pre_move | both | 8-11 | 42.1 | 33.7 | 8.4 | +5.58 | 29.4 | 0.32 | 47.4 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 8-11 | 42.1 | 33.7 | 8.4 | +5.58 | 29.4 | 0.32 | 47.4 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 31.8 | 6.6 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 31.8 | -11.8 | +0.3 | 6.0 | 0.6 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 34.7 | 36.7 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 35.9 | 64.1 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.9 | 27.9 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.2 | 52.8 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-13 | 43.5 | 46.6 | -3.1 | +0.55 | 2.4 | 0.73 | 47.8 | keep collecting (23/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 37.3 | 7.2 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 52.3 | 47.7 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 14-16 | 46.7 | 51.9 | -5.2 | -4.15 | -13.8 | -0.82 | 36.7 | no edge shown yet |
| money_moving+sharp_gap | both | 15-17 | 46.9 | 47.4 | -0.5 | -1.62 | -5.1 | -0.59 | 40.6 | no edge shown yet |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.6 | 11.9 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 5-7 | 41.7 | 55.4 | -13.7 | -3.54 | -29.5 | -0.04 | 41.7 | keep collecting (12/30) |
| money_moving+pin_value | both | 4-6 | 40.0 | 50.2 | -10.2 | -2.49 | -24.9 | -0.6 | 40.0 | keep collecting (10/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 37.0 | 5.8 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 47.7 | 52.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 47.7 | 52.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-4 | 42.9 | 37.0 | 5.8 | -0.25 | -3.6 | -0.29 | 28.6 | keep collecting (7/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-7 | 22.2 | 41.4 | -19.2 | -3.53 | -39.2 | 0.2 | 55.6 | keep collecting (9/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 31.8 | 68.2 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 48.8 | -7.6 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_quiet | total | 0-1 | 0.0 | 49.4 | -49.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 23-20 | 53.5 | 52.1 | 1.4 | +1.82 | 4.2 | 1.12 | 60.5 | no edge shown yet |
| pin_move | spread | 15-16 | 48.4 | 50.7 | -2.3 | -2.3 | -7.4 | 0.08 | 29.0 | no edge shown yet |
| pin_move | total | 14-14 | 50.0 | 50.0 | -0.0 | -1.21 | -4.3 | 0.18 | 42.9 | keep collecting (28/30) |
| money_delta | spread | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 6-11 | 35.3 | 31.8 | 3.5 | +3.72 | 21.9 | 0.24 | 41.2 | keep collecting (17/30) |
| pin_rlm | total | 2-0 | 100.0 | 49.4 | 50.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 16-35-1 | 31.4 | 31.8 | -0.4 | -1.34 | -2.6 | -0.37 | 34.6 | no edge shown yet |
| pre_move | spread | 1-2 | 33.3 | 49.2 | -15.9 | -1.13 | -37.7 | -0.17 | 33.3 | keep collecting (3/30) |
| pre_move | total | 12-12 | 50.0 | 49.4 | 0.6 | -1.07 | -4.5 | 0.46 | 54.2 | keep collecting (24/30) |
| follow_move | spread | 26-26-1 | 50.0 | 50.1 | -0.1 | -1.87 | -3.5 | -0.13 | 30.2 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 49.4 | -49.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| rlm | spread | 8-10 | 44.4 | 48.4 | -4.0 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 60-28-1 | 68.2 | 64.5 | 3.7 | -1.54 | -1.7 | -0.13 | 48.3 | no edge shown yet |
| money_level | spread | 44-43-1 | 50.6 | 51.1 | -0.5 | -3.47 | -3.9 | -0.04 | 31.8 | no edge shown yet |
| money_level | total | 45-44 | 50.6 | 50.5 | 0.1 | -2.38 | -2.7 | -0.25 | 37.1 | no edge shown yet |
| sharp_gap | moneyline | 35-46-1 | 43.2 | 41.7 | 1.5 | -1.52 | -1.9 | -0.25 | 39.0 | no edge shown yet |
| sharp_gap | spread | 40-38 | 51.3 | 50.4 | 0.9 | -2.2 | -2.8 | -0.07 | 34.6 | no edge shown yet |
| sharp_gap | total | 49-37 | 57.0 | 50.0 | 7.0 | +7.89 | 9.2 | 0.35 | 46.5 | no edge shown yet |
| money_moving | moneyline | 5-7 | 41.7 | 47.0 | -5.3 | -1.93 | -16.1 | -0.94 | 50.0 | keep collecting (12/30) |
| money_moving | spread | 16-12 | 57.1 | 49.8 | 7.3 | +2.66 | 9.5 | -0.23 | 32.1 | keep collecting (28/30) |
| money_moving | total | 8-12 | 40.0 | 50.1 | -10.1 | -4.71 | -23.5 | -0.8 | 25.0 | keep collecting (20/30) |
| pin_value | moneyline | 4-13 | 23.5 | 34.0 | -10.4 | -2.02 | -11.9 | 1.38 | 52.9 | keep collecting (17/30) |
| pin_value | spread | 14-13 | 51.9 | 50.9 | 0.9 | -0.74 | -2.7 | 0.06 | 29.6 | keep collecting (27/30) |
| pin_value | total | 15-23 | 39.5 | 49.9 | -10.4 | -9.64 | -25.4 | 0.03 | 42.1 | DROP: below break-even |
| pin_value | tt_away | 19-13 | 59.4 | 50.1 | 9.3 | +3.16 | 9.9 | 0.06 | 34.4 | no edge shown yet |
| pin_value | tt_home | 16-23 | 41.0 | 49.9 | -8.8 | -9.03 | -23.2 | 0.05 | 38.5 | DROP: below break-even |
| book_lag | moneyline | 7-5 | 58.3 | 47.0 | 11.4 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 52.3 | 10.2 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 32.3 | 1.0 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.6 | 5.7 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 31.8 | -10.4 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 31.8 | -0.1 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 31.8 | 1.5 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-8 | 11.1 | 31.8 | -20.7 | -3.7 | -41.1 | 0.74 | 44.4 | keep collecting (9/30) |
| pin_value+sharp_gap | moneyline | 1-9 | 10.0 | 31.8 | -21.8 | -4.7 | -47.0 | 0.43 | 40.0 | keep collecting (10/30) |
| pre_move+sharp_gap | moneyline | 16-35-1 | 31.4 | 31.8 | -0.4 | -1.34 | -2.6 | -0.37 | 34.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.1 | 10.6 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.1 | 10.6 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 15-7 | 68.2 | 66.5 | 1.7 | -0.75 | -3.4 | 0.87 | 59.1 | keep collecting (22/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 31.8 | 6.6 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 31.8 | -11.8 | +0.3 | 6.0 | 0.6 | 40.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-11 | 35.3 | 31.8 | 3.5 | +3.72 | 21.9 | 0.24 | 41.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-11 | 35.3 | 31.8 | 3.5 | +3.72 | 21.9 | 0.24 | 41.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 31.8 | 34.8 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 31.8 | 68.2 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 31.8 | 68.2 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 20-11 | 64.5 | 57.6 | 6.9 | +1.22 | 3.9 | -0.37 | 41.9 | no edge shown yet |
| pin_move+sharp_gap | moneyline | 11-8 | 57.9 | 49.0 | 8.9 | +6.31 | 33.2 | 0.08 | 47.4 | keep collecting (19/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 34.2 | 12.4 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 31.8 | 18.2 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 31.8 | 18.2 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 31.8 | 68.2 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 36.4 | 13.6 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 37.0 | 5.8 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 31.8 | 8.2 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 31.8 | 68.2 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 3-1 | 75.0 | 59.1 | 15.9 | +0.75 | 18.7 | -2.8 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 68.2 | -1.5 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 31.8 | 8.2 | -0.12 | -2.4 | -0.5 | 20.0 | keep collecting (5/30) |
| money_moving+pre_move | moneyline | 1-3 | 25.0 | 31.8 | -6.8 | -0.4 | -10.0 | 0.57 | 50.0 | keep collecting (4/30) |
| money_moving+sharp_gap | moneyline | 2-3 | 40.0 | 31.8 | 8.2 | +0.62 | 12.4 | -2.08 | 40.0 | keep collecting (5/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 31.8 | -31.8 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 51.5 | 12.2 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 51.7 | 5.5 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.2 | 13.4 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 48.4 | -4.0 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 48.8 | -7.6 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-8 | 55.6 | 51.6 | 4.0 | +0.7 | 3.9 | 0.25 | 38.9 | keep collecting (18/30) |
| money_level+sharp_gap | spread | 29-27 | 51.8 | 51.1 | 0.7 | -0.91 | -1.6 | -0.03 | 35.7 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-10 | 44.4 | 51.0 | -6.6 | -3.0 | -16.7 | -0.06 | 33.3 | keep collecting (18/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 48.5 | -4.8 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 14-11-1 | 56.0 | 51.4 | 4.6 | +2.08 | 8.0 | -0.35 | 30.8 | keep collecting (25/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 51.2 | -8.4 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 10-9 | 52.6 | 51.1 | 1.5 | +0.3 | 1.6 | -0.16 | 42.1 | keep collecting (19/30) |
| money_level+pin_move | spread | 9-11 | 45.0 | 51.6 | -6.6 | -2.76 | -13.8 | -0.23 | 25.0 | keep collecting (20/30) |
| pin_move+sharp_gap | spread | 8-8 | 50.0 | 51.2 | -1.2 | -0.68 | -4.2 | -0.28 | 25.0 | keep collecting (16/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 52.3 | -19.0 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 48.6 | -8.6 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 47.7 | 2.3 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 49.2 | -15.9 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 47.7 | 2.3 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-3 | 57.1 | 52.3 | 4.8 | +0.47 | 6.7 | 0.29 | 42.9 | keep collecting (7/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 52.3 | 47.7 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 52.3 | 47.7 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-3 | 57.1 | 52.3 | 4.8 | +0.52 | 7.4 | -0.07 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | spread | 3-4 | 42.9 | 51.7 | -8.8 | -1.4 | -20.0 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 52.3 | -19.0 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 52.3 | 47.7 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 6-8 | 42.9 | 51.0 | -8.1 | -2.5 | -17.9 | -0.04 | 42.9 | keep collecting (14/30) |
| money_moving+sharp_gap | spread | 8-6 | 57.1 | 50.3 | 6.8 | +1.25 | 8.9 | -0.18 | 42.9 | keep collecting (14/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.6 | 11.9 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 51.6 | -1.6 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 3-2 | 60.0 | 50.5 | 9.5 | +0.64 | 12.8 | 0.0 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 49.2 | -15.9 | -1.13 | -37.7 | -0.17 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 47.7 | 52.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 47.7 | 52.3 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 52.3 | 47.7 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 49.5 | 10.5 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 47.7 | 2.3 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_moving+pre_move | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-7 | 56.2 | 50.4 | 5.8 | +1.24 | 7.8 | -0.12 | 43.8 | keep collecting (16/30) |
| pre_move+sharp_gap | total | 12-12 | 50.0 | 49.4 | 0.6 | -1.07 | -4.5 | 0.46 | 54.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 28-21 | 57.1 | 50.4 | 6.7 | +4.73 | 9.7 | 0.1 | 42.9 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 49.4 | -9.4 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 7-9 | 43.8 | 49.9 | -6.2 | -2.86 | -17.9 | 0.44 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 49.4 | 50.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 49.4 | 50.6 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 9-5 | 64.3 | 50.1 | 14.2 | +3.19 | 22.8 | 0.86 | 64.3 | keep collecting (14/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 49.4 | 50.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 49.4 | 50.6 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.1 | -5.6 | -1.44 | -15.9 | -0.11 | 22.2 | keep collecting (9/30) |
| money_level+pin_value | total | 6-11 | 35.3 | 50.4 | -15.1 | -5.57 | -32.8 | -0.35 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | total | 5-7 | 41.7 | 50.6 | -8.9 | -2.4 | -20.0 | -1.08 | 25.0 | keep collecting (12/30) |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.2 | -50.2 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 49.9 | -29.9 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-8 | 38.5 | 50.2 | -11.8 | -3.49 | -26.8 | -0.46 | 38.5 | keep collecting (13/30) |
| money_moving+pre_move | total | 1-3 | 25.0 | 49.4 | -24.4 | -2.13 | -53.2 | -0.25 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 49.4 | -49.4 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-49-2 | 45.6 | 43.4 | 2.2 | -1.61 | -1.7 |  |  | no edge shown yet |
| pin_move | both | 110-101-2 | 52.1 | 49.8 | 2.3 | -3.47 | -1.6 |  |  | no edge shown yet |
| money_delta | both | 47-52-2 | 47.5 | 45.4 | 2.0 | +1.19 | 1.2 |  |  | no edge shown yet |
| pin_rlm | both | 21-29 | 42.0 | 41.4 | 0.6 | -0.15 | -0.3 |  |  | no edge shown yet |
| pre_move | both | 5-3 | 62.5 | 45.1 | 17.4 | +1.42 | 17.8 |  |  | keep collecting (8/30) |
| follow_move | both | 173-154-4 | 52.9 | 50.9 | 2.0 | -4.02 | -1.2 |  |  | no edge shown yet |
| rlm | both | 44-53-2 | 45.4 | 43.7 | 1.7 | -2.85 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | both | 18-26 | 40.9 | 42.3 | -1.4 | -6.42 | -14.6 |  |  | no edge shown yet |
| money_level | both | 145-117-4 | 55.3 | 54.8 | 0.6 | -11.34 | -4.3 |  |  | no edge shown yet |
| sharp_gap | both | 119-121-4 | 49.6 | 47.6 | 1.9 | -0.98 | -0.4 |  |  | no edge shown yet |
| money_moving | both | 119-129-4 | 48.0 | 50.1 | -2.2 | -15.27 | -6.1 |  |  | no edge shown yet |
| pin_value | both | 111-115-1 | 49.1 | 48.0 | 1.1 | -2.91 | -1.3 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 35.6 | 2.2 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 65-40-2 | 61.9 | 57.1 | 4.8 | +3.26 | 3.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 52-53-3 | 49.5 | 51.3 | -1.8 | -9.2 | -8.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 65-58-1 | 52.8 | 54.8 | -1.9 | -7.68 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 19-27-1 | 41.3 | 44.1 | -2.8 | -3.59 | -7.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 52-50-1 | 51.0 | 49.8 | 1.2 | -5.73 | -5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 80-83-2 | 49.1 | 48.5 | 0.6 | -0.17 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 59-55-2 | 51.8 | 48.1 | 3.6 | -1.89 | -1.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 33.0 | 5.7 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 31.8 | 3.9 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 31.8 | 5.2 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 31.8 | -5.2 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 33.4 | -2.8 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 44-53-2 | 45.4 | 43.7 | 1.7 | -2.85 | -2.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-49-2 | 45.6 | 43.4 | 2.2 | -1.61 | -1.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 18-26 | 40.9 | 42.3 | -1.4 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 58-53-3 | 52.3 | 49.1 | 3.2 | -0.48 | -0.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-48-2 | 46.1 | 43.4 | 2.7 | -0.61 | -0.7 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 18-26 | 40.9 | 42.3 | -1.4 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 26-32-1 | 44.8 | 44.6 | 0.3 | -4.85 | -8.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 15-22 | 40.5 | 41.5 | -0.9 | -5.18 | -14.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 23-27-1 | 46.0 | 44.1 | 1.9 | -2.61 | -5.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 18-26 | 40.9 | 42.3 | -1.4 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 92-77-2 | 54.4 | 50.4 | 4.0 | +3.62 | 2.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 17-22 | 43.6 | 42.4 | 1.2 | -3.31 | -8.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 20-20 | 50.0 | 42.5 | 7.5 | +7.53 | 18.8 |  |  | no edge shown yet |
| money_moving+rlm | both | 22-28-2 | 44.0 | 44.7 | -0.7 | -5.08 | -9.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 19-25-2 | 43.2 | 44.4 | -1.2 | -4.84 | -10.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 16-19 | 45.7 | 43.1 | 2.7 | -1.63 | -4.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 18-28 | 39.1 | 42.2 | -3.1 | -10.01 | -21.8 |  |  | no edge shown yet |
| pin_move+rlm | both | 37-43-1 | 46.2 | 44.1 | 2.1 | -1.77 | -2.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-39-1 | 46.6 | 43.8 | 2.8 | -0.53 | -0.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 16-22 | 42.1 | 42.6 | -0.5 | -5.76 | -15.2 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 17-22 | 43.6 | 42.4 | 1.2 | -3.31 | -8.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 14-18 | 43.8 | 41.4 | 2.4 | -2.07 | -6.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 17-22 | 43.6 | 42.4 | 1.2 | -3.31 | -8.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 21-29 | 42.0 | 41.4 | 0.6 | -0.15 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 59-39-1 | 60.2 | 54.6 | 5.6 | +3.85 | 3.9 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 65-55-3 | 54.2 | 52.3 | 1.8 | +1.16 | 0.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 33.5 | -3.2 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 22-27-1 | 44.9 | 45.4 | -0.5 | -3.48 | -7.0 |  |  | no edge shown yet |
| follow_move+money_delta | both | 18-24-1 | 42.9 | 45.6 | -2.7 | -6.56 | -15.2 |  |  | no edge shown yet |
| money_delta+pin_move | both | 21-23-1 | 47.7 | 45.7 | 2.0 | -2.77 | -6.2 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-22-1 | 42.1 | 44.7 | -2.6 | -6.13 | -15.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 13-20-1 | 39.4 | 44.4 | -5.0 | -6.89 | -20.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 36-35-1 | 50.7 | 44.4 | 6.3 | +8.34 | 11.6 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 31.8 | 10.3 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 34.7 | -6.9 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 31.8 | -5.5 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 36.5 | -2.1 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 31.8 | -31.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 41-44-2 | 48.2 | 45.2 | 3.0 | +3.72 | 4.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 15-14 | 51.7 | 42.6 | 9.2 | +5.3 | 18.3 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 7-10 | 41.2 | 44.5 | -3.3 | +0.54 | 3.2 |  |  | keep collecting (17/30) |
| money_delta+pre_move | both | 3-2 | 60.0 | 45.8 | 14.2 | +0.52 | 10.3 |  |  | keep collecting (5/30) |
| money_moving+pin_value | both | 19-28 | 40.4 | 45.2 | -4.8 | -1.83 | -3.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 4-2 | 66.7 | 46.9 | 19.8 | +1.46 | 24.3 |  |  | keep collecting (6/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 44.9 | 5.1 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pin_value | both | 5-10 | 33.3 | 37.8 | -4.4 | +0.97 | 6.5 |  |  | keep collecting (15/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 43.9 | -10.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 31.8 | -31.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 5-3 | 62.5 | 45.1 | 17.4 | +1.42 | 17.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 24-26-1 | 48.0 | 50.1 | -2.1 | -4.73 | -9.3 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 43.2 | 2.6 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 20-16-1 | 55.6 | 46.6 | 9.0 | +4.25 | 11.5 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-8 | 46.7 | 41.4 | 5.3 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 7-8 | 46.7 | 41.4 | 5.3 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | both | 13-14 | 48.1 | 43.3 | 4.8 | -0.86 | -3.2 |  |  | keep collecting (27/30) |
| pin_value+rlm_ratio | both | 4-5 | 44.4 | 41.9 | 2.5 | -1.53 | -17.0 |  |  | keep collecting (9/30) |
| money_delta+money_level | both | 8-5 | 61.5 | 40.8 | 20.7 | +4.97 | 38.2 |  |  | keep collecting (13/30) |
| money_level+pin_rlm | both | 2-2 | 50.0 | 40.2 | 9.8 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| money_level+rlm | both | 2-2 | 50.0 | 40.2 | 9.8 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | both | 2-2 | 50.0 | 40.2 | 9.8 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_level+pre_move | both | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-22 | 31.2 | 33.0 | -1.7 | -3.23 | -10.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 11-17-2 | 39.3 | 48.8 | -9.6 | -6.44 | -21.5 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 20-10 | 66.7 | 49.5 | 17.2 | +8.06 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | moneyline | 32-37 | 46.4 | 49.2 | -2.8 | -10.44 | -15.1 |  |  | no edge shown yet |
| pin_move | spread | 29-39-2 | 42.6 | 50.1 | -7.5 | -12.25 | -17.5 |  |  | DROP: below break-even |
| pin_move | total | 48-23 | 67.6 | 50.0 | 17.6 | +20.33 | 28.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 51.7 | 48.3 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 11-18 | 37.9 | 36.8 | 1.1 | +2.55 | 8.8 |  |  | keep collecting (29/30) |
| money_delta | spread | 17-18-2 | 48.6 | 48.5 | 0.1 | -2.59 | -7.0 |  |  | no edge shown yet |
| money_delta | total | 19-16 | 54.3 | 49.5 | 4.8 | +1.22 | 3.5 |  |  | no edge shown yet |
| pin_rlm | moneyline | 8-18 | 30.8 | 34.6 | -3.8 | -0.95 | -3.7 |  |  | keep collecting (26/30) |
| pin_rlm | spread | 4-8 | 33.3 | 48.1 | -14.7 | -4.19 | -34.9 |  |  | keep collecting (12/30) |
| pin_rlm | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pre_move | moneyline | 1-3 | 25.0 | 40.9 | -15.9 | -2.24 | -56.0 |  |  | keep collecting (4/30) |
| pre_move | spread | 3-0 | 100.0 | 49.2 | 50.8 | +2.74 | 91.3 |  |  | keep collecting (3/30) |
| pre_move | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 44-40-1 | 52.4 | 53.5 | -1.1 | -6.87 | -8.1 |  |  | no edge shown yet |
| follow_move | spread | 31-36-3 | 46.3 | 50.2 | -4.0 | -7.18 | -10.3 |  |  | no edge shown yet |
| follow_move | total | 42-22 | 65.6 | 49.9 | 15.7 | +16.02 | 25.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 29-24 | 54.7 | 50.2 | 4.6 | +1.77 | 3.3 |  |  | no edge shown yet |
| follow_move | tt_home | 27-32 | 45.8 | 50.0 | -4.2 | -7.76 | -13.2 |  |  | no edge shown yet |
| rlm | moneyline | 11-24 | 31.4 | 33.9 | -2.5 | -4.21 | -12.0 |  |  | no edge shown yet |
| rlm | spread | 11-18-2 | 37.9 | 49.0 | -11.0 | -7.44 | -24.0 |  |  | keep collecting (29/30) |
| rlm | total | 22-11 | 66.7 | 49.5 | 17.2 | +8.8 | 26.7 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.11 | -32.2 |  |  | keep collecting (19/30) |
| rlm_ratio | spread | 3-8 | 27.3 | 48.1 | -20.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 10-4 | 71.4 | 49.4 | 22.0 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| money_level | moneyline | 61-27-1 | 69.3 | 62.8 | 6.5 | +2.87 | 3.2 |  |  | no edge shown yet |
| money_level | spread | 38-47-3 | 44.7 | 51.0 | -6.3 | -12.96 | -14.7 |  |  | no edge shown yet |
| money_level | total | 46-43 | 51.7 | 50.5 | 1.2 | -1.25 | -1.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 30-52-1 | 36.6 | 42.9 | -6.3 | -13.46 | -16.2 |  |  | no edge shown yet |
| sharp_gap | spread | 41-35-3 | 53.9 | 50.1 | 3.8 | +2.77 | 3.5 |  |  | no edge shown yet |
| sharp_gap | total | 48-34 | 58.5 | 50.1 | 8.5 | +9.71 | 11.8 |  |  | no edge shown yet |
| money_moving | moneyline | 39-43-1 | 47.6 | 50.9 | -3.3 | -1.92 | -2.3 |  |  | no edge shown yet |
| money_moving | spread | 34-47-3 | 42.0 | 49.5 | -7.5 | -15.82 | -18.8 |  |  | DROP: below break-even |
| money_moving | total | 46-39 | 54.1 | 50.0 | 4.1 | +2.47 | 2.9 |  |  | no edge shown yet |
| pin_value | moneyline | 7-19 | 26.9 | 31.8 | -4.9 | +2.67 | 10.3 |  |  | keep collecting (26/30) |
| pin_value | spread | 18-19-1 | 48.6 | 50.8 | -2.2 | -3.09 | -8.1 |  |  | no edge shown yet |
| pin_value | total | 21-19 | 52.5 | 50.1 | 2.4 | -0.58 | -1.5 |  |  | no edge shown yet |
| pin_value | tt_away | 32-28 | 53.3 | 50.0 | 3.3 | -0.17 | -0.3 |  |  | no edge shown yet |
| pin_value | tt_home | 33-30 | 52.4 | 49.8 | 2.6 | -1.74 | -2.8 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 31.8 | 4.3 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 50.5 | -6.1 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 31.8 | 2.7 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 31.8 | 3.9 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 31.8 | 5.2 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 31.8 | -5.2 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 31.8 | -0.7 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 11-24 | 31.4 | 33.9 | -2.5 | -4.21 | -12.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-22 | 31.2 | 33.0 | -1.7 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 13-19-1 | 40.6 | 46.6 | -6.0 | -7.6 | -23.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 28-16-1 | 63.6 | 62.4 | 1.2 | +0.91 | 2.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-22 | 31.2 | 33.0 | -1.7 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 5-15 | 25.0 | 35.5 | -10.5 | -7.11 | -35.5 |  |  | keep collecting (20/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-12 | 25.0 | 31.8 | -6.8 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_quiet+sharp_gap | moneyline | 4-13 | 23.5 | 34.0 | -10.4 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_ratio+sharp_gap | moneyline | 5-14 | 26.3 | 33.7 | -7.4 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 31.8 | -1.8 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 29-28 | 50.9 | 51.0 | -0.1 | -4.9 | -8.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 18-14-1 | 56.2 | 56.8 | -0.6 | -0.55 | -1.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-35-1 | 38.6 | 45.9 | -7.3 | -4.84 | -8.3 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 9-19 | 32.1 | 34.4 | -2.3 | -3.42 | -12.2 |  |  | keep collecting (28/30) |
| pin_move+rlm_quiet | moneyline | 8-17 | 32.0 | 33.3 | -1.3 | -2.44 | -9.8 |  |  | keep collecting (25/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 31.8 | 10.3 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 31.8 | 1.5 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 31.8 | -5.5 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 31.8 | -6.8 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 31.8 | -31.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | moneyline | 11-16 | 40.7 | 37.2 | 3.5 | +4.55 | 16.9 |  |  | keep collecting (27/30) |
| money_delta+pin_move | moneyline | 4-11 | 26.7 | 39.1 | -12.4 | -6.12 | -40.8 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | moneyline | 5-10 | 33.3 | 36.7 | -3.3 | +0.18 | 1.2 |  |  | keep collecting (15/30) |
| money_delta+pin_value | moneyline | 1-4 | 20.0 | 31.8 | -11.8 | +1.3 | 26.0 |  |  | keep collecting (5/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 43.9 | -10.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_delta+sharp_gap | moneyline | 10-16 | 38.5 | 36.0 | 2.4 | +3.87 | 14.9 |  |  | keep collecting (26/30) |
| money_moving+pin_move | moneyline | 13-19 | 40.6 | 50.0 | -9.4 | -10.21 | -31.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 7-12 | 36.8 | 35.6 | 1.2 | +3.73 | 19.6 |  |  | keep collecting (19/30) |
| money_moving+pin_value | moneyline | 3-10 | 23.1 | 31.8 | -8.7 | +2.2 | 16.9 |  |  | keep collecting (13/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 43.9 | -10.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 5-17 | 22.7 | 35.1 | -12.4 | -10.8 | -49.1 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 31.8 | -16.4 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 43.9 | -10.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 9-21 | 30.0 | 42.7 | -12.7 | -13.42 | -44.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-8 | 20.0 | 31.8 | -11.8 | +0.4 | 4.0 |  |  | keep collecting (10/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 43.9 | -10.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 8-18 | 30.8 | 34.6 | -3.8 | -0.95 | -3.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 31.8 | -31.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 2-14 | 12.5 | 31.8 | -19.3 | -5.6 | -35.0 |  |  | keep collecting (16/30) |
| pre_move+sharp_gap | moneyline | 1-3 | 25.0 | 40.9 | -15.9 | -2.24 | -56.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 31-13-1 | 70.5 | 65.7 | 4.8 | -0.67 | -1.5 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21-1 | 47.5 | 53.6 | -6.1 | -7.31 | -17.8 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 20-8 | 71.4 | 64.3 | 7.1 | -0.4 | -1.4 |  |  | keep collecting (28/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 31.8 | 28.2 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 31.8 | -19.3 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 31.8 | 18.2 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 31.8 | -17.5 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 31.8 | -17.5 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 5-12 | 29.4 | 34.0 | -4.5 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| pin_move+rlm_ratio | moneyline | 4-12 | 25.0 | 34.1 | -9.1 | -6.56 | -41.0 |  |  | keep collecting (16/30) |
| pin_rlm+rlm | moneyline | 5-12 | 29.4 | 34.0 | -4.5 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_quiet | moneyline | 4-10 | 28.6 | 31.8 | -3.2 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | moneyline | 5-12 | 29.4 | 34.0 | -4.5 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| money_moving+rlm | moneyline | 4-13 | 23.5 | 36.1 | -12.6 | -6.43 | -37.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | moneyline | 3-11 | 21.4 | 34.4 | -13.0 | -5.45 | -38.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | moneyline | 4-10 | 28.6 | 34.4 | -5.8 | -3.43 | -24.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 31.8 | -31.8 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 4-11 | 26.7 | 39.1 | -12.4 | -6.2 | -41.3 |  |  | keep collecting (15/30) |
| money_delta+rlm | moneyline | 3-11 | 21.4 | 37.0 | -15.6 | -6.88 | -49.1 |  |  | keep collecting (14/30) |
| money_delta+rlm_ratio | moneyline | 3-8 | 27.3 | 35.1 | -7.9 | -3.88 | -35.3 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 4-2 | 66.7 | 31.8 | 34.8 | +4.5 | 75.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 2-9 | 18.2 | 35.1 | -16.9 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-1 | 50.0 | 31.8 | 18.2 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 1-1 | 50.0 | 31.8 | 18.2 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-1 | 50.0 | 31.8 | 18.2 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| follow_move+money_level | spread | 13-16-1 | 44.8 | 51.5 | -6.7 | -4.16 | -13.9 |  |  | keep collecting (29/30) |
| follow_move+money_moving | spread | 12-23-2 | 34.3 | 49.8 | -15.5 | -11.77 | -31.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 12-23 | 34.3 | 50.6 | -16.3 | -12.2 | -34.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_value+sharp_gap | spread | 8-5-1 | 61.5 | 51.6 | 9.9 | +2.07 | 14.8 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 24-29-2 | 45.3 | 50.3 | -5.0 | -6.8 | -12.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| follow_move+rlm | spread | 11-18-2 | 37.9 | 49.0 | -11.0 | -7.44 | -24.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-2 | 39.3 | 48.8 | -9.6 | -6.44 | -21.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-8 | 27.3 | 48.1 | -20.8 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-20-2 | 48.7 | 50.3 | -1.6 | -2.36 | -5.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 14-22-1 | 38.9 | 49.5 | -10.6 | -8.91 | -24.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 48.1 | -11.7 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| money_moving+rlm | spread | 5-13-2 | 27.8 | 49.0 | -21.2 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-2 | 27.8 | 48.7 | -20.9 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 26-29-1 | 47.3 | 49.8 | -2.5 | -5.27 | -9.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-8 | 33.3 | 48.1 | -14.7 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-16-1 | 36.0 | 49.2 | -13.2 | -7.48 | -28.8 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | spread | 9-15-1 | 37.5 | 49.0 | -11.5 | -6.48 | -25.9 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 21-19-2 | 52.5 | 50.0 | 2.5 | +0.42 | 1.0 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 48.2 | -14.9 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | spread | 4-8 | 33.3 | 48.1 | -14.7 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-2 | 40.7 | 48.9 | -8.1 | -5.44 | -18.8 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-8 | 27.3 | 48.1 | -20.8 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-11-1 | 38.9 | 49.2 | -10.3 | -4.28 | -22.5 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 48.1 | -18.1 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 7-9-1 | 43.8 | 49.1 | -5.4 | -2.28 | -13.4 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-8 | 27.3 | 48.1 | -20.8 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 18-21-2 | 46.2 | 51.0 | -4.9 | -4.76 | -11.6 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 5-10-1 | 33.3 | 50.8 | -17.4 | -5.59 | -34.9 |  |  | keep collecting (15/30) |
| money_level+pin_value | spread | 13-14-1 | 48.1 | 51.1 | -3.0 | -2.63 | -9.4 |  |  | keep collecting (27/30) |
| money_moving+pin_value | spread | 3-7 | 30.0 | 50.9 | -20.9 | -4.43 | -44.3 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-18-1 | 43.8 | 51.2 | -7.4 | -5.36 | -16.2 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 51.3 | -15.6 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 49.2 | -49.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 3-0 | 100.0 | 49.2 | 50.8 | +2.74 | 91.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 50.6 | 11.9 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 51.2 | -26.2 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 15-17-2 | 46.9 | 48.5 | -1.7 | -3.37 | -9.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 12-11-1 | 52.2 | 48.9 | 3.3 | -0.17 | -0.7 |  |  | keep collecting (23/30) |
| follow_move+money_delta | spread | 3-11-1 | 21.4 | 49.0 | -27.6 | -8.2 | -54.7 |  |  | keep collecting (14/30) |
| money_delta+pin_move | spread | 6-10-1 | 37.5 | 48.8 | -11.3 | -4.46 | -26.2 |  |  | keep collecting (16/30) |
| money_delta+rlm | spread | 2-9-1 | 18.2 | 48.9 | -30.8 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9-1 | 18.2 | 48.5 | -30.3 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 48.3 | -5.5 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 48.3 | -19.8 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 5-4-1 | 55.6 | 52.3 | 3.2 | +0.41 | 4.1 |  |  | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.8 | -17.4 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 3-3 | 50.0 | 48.4 | 1.6 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pre_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.8 |  |  | keep collecting (2/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 47.7 | 52.3 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 25-9 | 73.5 | 50.0 | 23.5 | +13.39 | 39.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | total | 32-19 | 62.7 | 50.1 | 12.6 | +9.94 | 19.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 29-15 | 65.9 | 50.1 | 15.9 | +11.11 | 25.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 21-11 | 65.6 | 50.4 | 15.2 | +8.09 | 25.3 |  |  | no edge shown yet |
| follow_move+pin_move | total | 38-19 | 66.7 | 50.0 | 16.7 | +15.44 | 27.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 26-14 | 65.0 | 49.9 | 15.1 | +9.48 | 23.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 25-13 | 65.8 | 50.4 | 15.3 | +9.61 | 25.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 29-20 | 59.2 | 50.5 | 8.7 | +6.46 | 13.2 |  |  | no edge shown yet |
| follow_move+money_delta | total | 11-2 | 84.6 | 49.4 | 35.2 | +7.84 | 60.3 |  |  | keep collecting (13/30) |
| follow_move+rlm | total | 22-11 | 66.7 | 49.5 | 17.2 | +8.8 | 26.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 20-10 | 66.7 | 49.5 | 17.2 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 11-2 | 84.6 | 49.4 | 35.2 | +7.81 | 60.1 |  |  | keep collecting (13/30) |
| money_delta+rlm | total | 11-2 | 84.6 | 49.4 | 35.2 | +7.84 | 60.3 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 9-2 | 81.8 | 49.4 | 32.4 | +6.1 | 55.5 |  |  | keep collecting (11/30) |
| money_delta+sharp_gap | total | 14-8 | 63.6 | 49.5 | 14.1 | +4.64 | 21.1 |  |  | keep collecting (22/30) |
| money_level+money_moving | total | 25-19 | 56.8 | 50.5 | 6.3 | +3.61 | 8.2 |  |  | no edge shown yet |
| pin_move+rlm | total | 19-8 | 70.4 | 49.5 | 20.9 | +9.13 | 33.8 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | total | 17-7 | 70.8 | 49.5 | 21.3 | +8.39 | 35.0 |  |  | keep collecting (24/30) |
| rlm+rlm_quiet | total | 20-10 | 66.7 | 49.5 | 17.2 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 14-6 | 70.0 | 49.4 | 20.6 | +6.55 | 32.7 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | total | 12-5 | 70.6 | 49.4 | 21.2 | +5.81 | 34.2 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-11 | 47.6 | 50.5 | -2.9 | -2.22 | -10.6 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 13-11 | 54.2 | 50.1 | 4.1 | +0.4 | 1.6 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 15-5 | 75.0 | 50.1 | 24.9 | +8.21 | 41.0 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | total | 9-8 | 52.9 | 50.0 | 3.0 | -0.07 | -0.4 |  |  | keep collecting (17/30) |
| follow_move+money_moving | total | 21-9 | 70.0 | 50.0 | 20.0 | +9.87 | 32.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_moving | total | 15-11 | 57.7 | 49.5 | 8.2 | +2.53 | 9.7 |  |  | keep collecting (26/30) |
| money_moving+rlm | total | 13-2 | 86.7 | 49.4 | 37.2 | +9.58 | 63.9 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | total | 11-1 | 91.7 | 49.4 | 42.2 | +8.84 | 73.7 |  |  | keep collecting (12/30) |
| follow_move+pin_value | total | 12-5 | 70.6 | 50.0 | 20.6 | +5.59 | 32.9 |  |  | keep collecting (17/30) |
| pin_value+rlm | total | 6-1 | 85.7 | 49.4 | 36.3 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 6-1 | 85.7 | 49.4 | 36.3 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 6-5 | 54.5 | 49.5 | 5.0 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 10-4 | 71.4 | 49.4 | 22.0 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 9-1 | 90.0 | 49.4 | 40.6 | +6.98 | 69.8 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 9-2 | 81.8 | 49.4 | 32.4 | +5.98 | 54.4 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.57 | 85.8 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 7-2 | 77.8 | 49.4 | 28.3 | +4.24 | 47.2 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-3 | 75.0 | 49.4 | 25.6 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 4-0 | 100.0 | 49.4 | 50.6 | +3.47 | 86.7 |  |  | keep collecting (4/30) |
| rlm+rlm_ratio | total | 10-4 | 71.4 | 49.4 | 22.0 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-3 | 72.7 | 49.4 | 23.3 | +4.14 | 37.6 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 10-4 | 71.4 | 49.4 | 22.0 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 7-0 | 100.0 | 49.4 | 50.6 | +6.22 | 88.9 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 8-1 | 88.9 | 49.4 | 39.5 | +6.11 | 67.9 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 49.4 | 50.6 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 51.7 | 48.3 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 51.7 | 48.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 48.3 | 51.7 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-17 | 34.6 | 47.1 | -12.5 | -8.85 | -34.0 | 0.25 | 34.6 | keep collecting (26/30) |
| pin_move | both | 66-65 | 50.4 | 53.0 | -2.7 | -7.26 | -5.5 | 0.66 | 48.1 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 9-15 | 37.5 | 29.9 | 7.6 | +2.66 | 11.1 | 0.08 | 54.2 | keep collecting (24/30) |
| pre_move | both | 37-65-1 | 36.3 | 35.6 | 0.7 | -10.14 | -9.8 | -0.15 | 41.7 | no edge shown yet |
| follow_move | both | 39-40-1 | 49.4 | 50.9 | -1.6 | -4.42 | -5.5 | -0.12 | 27.5 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.0 | -10.0 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 219-148-2 | 59.7 | 57.2 | 2.4 | +10.11 | 2.7 | -0.19 | 35.5 | no edge shown yet |
| sharp_gap | both | 184-162-1 | 53.2 | 47.8 | 5.4 | +15.15 | 4.4 | 0.03 | 38.6 | no edge shown yet |
| money_moving | both | 44-40 | 52.4 | 49.8 | 2.6 | -0.59 | -0.7 | -0.41 | 33.3 | no edge shown yet |
| pin_value | both | 102-110 | 48.1 | 48.3 | -0.2 | -13.74 | -6.5 | 0.19 | 36.3 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.9 | 7.1 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 34.0 | 2.8 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.0 | -10.0 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-17 | 34.6 | 47.1 | -12.5 | -8.85 | -34.0 | 0.25 | 34.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 21-15 | 58.3 | 52.9 | 5.4 | +4.36 | 12.1 | 0.03 | 33.3 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.2 | -11.4 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.2 | -4.3 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.7 | -8.7 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 27-23 | 54.0 | 52.3 | 1.7 | +0.94 | 1.9 | -0.09 | 34.0 | no edge shown yet |
| money_level+sharp_gap | both | 123-79 | 60.9 | 54.2 | 6.7 | +21.42 | 10.6 | -0.11 | 35.1 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 30-33 | 47.6 | 46.6 | 1.0 | -3.13 | -5.0 | 0.33 | 42.9 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.1 | -3.7 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-8 | 38.5 | 38.8 | -0.4 | -2.47 | -19.0 | -0.89 | 23.1 | keep collecting (13/30) |
| pre_move+sharp_gap | both | 37-65-1 | 36.3 | 35.6 | 0.7 | -10.14 | -9.8 | -0.15 | 41.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 54.4 | 12.3 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.9 | -10.9 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.4 | 19.3 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 33.6 | 7.1 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 24-17-1 | 58.5 | 54.6 | 4.0 | +5.03 | 12.0 | -0.26 | 28.6 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 28.2 | 2.7 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.7 | 7.8 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 24-19 | 55.8 | 54.6 | 1.2 | +0.41 | 1.0 | -0.72 | 34.9 | no edge shown yet |
| money_moving+pin_value | both | 9-8 | 52.9 | 49.3 | 3.6 | +0.07 | 0.4 | 0.06 | 41.2 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 22-20 | 52.4 | 47.7 | 4.7 | +1.53 | 3.6 | -0.44 | 38.1 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-16 | 44.8 | 48.2 | -3.3 | +0.2 | 0.7 | 0.75 | 51.7 | keep collecting (29/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 35.7 | 7.1 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 37-24 | 60.7 | 51.6 | 9.0 | +13.03 | 21.4 | 0.31 | 47.5 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 34.8 | 28.9 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 46-28 | 62.2 | 60.3 | 1.8 | +3.3 | 4.5 | 0.47 | 45.9 | no edge shown yet |
| money_moving+pin_move | both | 6-7 | 46.2 | 56.7 | -10.5 | -2.59 | -19.9 | -0.19 | 38.5 | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 28.2 | 5.1 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 9-15 | 37.5 | 29.9 | 7.6 | +2.66 | 11.1 | 0.08 | 54.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 9-15 | 37.5 | 29.9 | 7.6 | +2.66 | 11.1 | 0.08 | 54.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 56.8 | 1.6 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.9 | 29.1 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.5 | 25.0 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.7 | 28.3 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 56.6 | -6.6 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-15 | 21.1 | 35.4 | -14.4 | -8.09 | -42.6 | 0.94 | 57.9 | keep collecting (19/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 34.1 | 15.9 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-8 | 33.3 | 37.9 | -4.6 | -2.5 | -20.8 | 0.56 | 58.3 | keep collecting (12/30) |
| pin_rlm+pin_value | both | 1-5 | 16.7 | 28.2 | -11.6 | -0.7 | -11.7 | 0.8 | 50.0 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 28.2 | 71.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.0 | 67.0 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 28.2 | 71.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 54.1 | -11.7 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.4 | 23.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.9 | -8.1 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.9 | -8.1 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 6-5 | 54.5 | 31.9 | 22.6 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| pin_move+pre_move | both | 6-5 | 54.5 | 31.9 | 22.6 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.9 | 26.4 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.9 | 49.1 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 47.8 | -10.3 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| rlm_quiet | total | 0-1 | 0.0 | 48.5 | -48.5 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 30-26 | 53.6 | 55.4 | -1.9 | -1.12 | -2.0 | 1.26 | 60.7 | no edge shown yet |
| pin_move | spread | 19-19 | 50.0 | 52.4 | -2.4 | -1.62 | -4.3 | 0.04 | 28.9 | no edge shown yet |
| pin_move | total | 17-20 | 45.9 | 50.0 | -4.1 | -4.52 | -12.2 | 0.38 | 48.6 | no edge shown yet |
| money_delta | spread | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 7-15 | 31.8 | 28.2 | 3.6 | +0.8 | 3.6 | 0.0 | 50.0 | keep collecting (22/30) |
| pin_rlm | total | 2-0 | 100.0 | 48.5 | 51.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 20-45-1 | 30.8 | 28.2 | 2.5 | -5.58 | -8.5 | -0.35 | 40.9 | no edge shown yet |
| pre_move | spread | 2-4 | 33.3 | 47.8 | -14.5 | -2.22 | -37.0 | -0.33 | 33.3 | keep collecting (6/30) |
| pre_move | total | 15-16 | 48.4 | 48.6 | -0.2 | -2.34 | -7.6 | 0.32 | 45.2 | no edge shown yet |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 38-37-1 | 50.7 | 51.0 | -0.3 | -1.98 | -2.6 | -0.04 | 27.6 | no edge shown yet |
| follow_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.0 | 0.0 | keep collecting (2/30) |
| rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 46.7 | -9.2 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 87-35-1 | 71.3 | 67.8 | 3.5 | +2.65 | 2.2 | -0.28 | 44.7 | no edge shown yet |
| money_level | spread | 68-53-1 | 56.2 | 52.8 | 3.4 | +8.67 | 7.1 | -0.06 | 27.9 | no edge shown yet |
| money_level | total | 64-60 | 51.6 | 51.2 | 0.4 | -1.21 | -1.0 | -0.24 | 33.9 | no edge shown yet |
| sharp_gap | moneyline | 52-62-1 | 45.6 | 41.6 | 4.0 | -4.58 | -4.0 | -0.1 | 42.6 | no edge shown yet |
| sharp_gap | spread | 62-51 | 54.9 | 51.5 | 3.4 | +4.85 | 4.3 | -0.03 | 31.9 | no edge shown yet |
| sharp_gap | total | 70-49 | 58.8 | 50.1 | 8.7 | +14.88 | 12.5 | 0.19 | 41.2 | no edge shown yet |
| money_moving | moneyline | 10-9 | 52.6 | 48.9 | 3.8 | -0.83 | -4.4 | -0.47 | 52.6 | keep collecting (19/30) |
| money_moving | spread | 21-17 | 55.3 | 50.0 | 5.3 | +2.25 | 5.9 | -0.17 | 31.6 | no edge shown yet |
| money_moving | total | 13-14 | 48.1 | 50.2 | -2.0 | -2.01 | -7.4 | -0.7 | 22.2 | keep collecting (27/30) |
| pin_value | moneyline | 4-19 | 17.4 | 30.1 | -12.7 | -8.02 | -34.8 | 1.46 | 60.9 | keep collecting (23/30) |
| pin_value | spread | 27-17 | 61.4 | 52.4 | 9.0 | +6.68 | 15.2 | 0.07 | 29.5 | no edge shown yet |
| pin_value | total | 21-29 | 42.0 | 49.8 | -7.8 | -10.24 | -20.5 | 0.02 | 36.0 | DROP: below break-even |
| pin_value | tt_away | 27-17 | 61.4 | 50.1 | 11.3 | +6.04 | 13.7 | 0.05 | 31.8 | no edge shown yet |
| pin_value | tt_home | 23-28 | 45.1 | 50.0 | -4.9 | -8.2 | -16.1 | 0.02 | 35.3 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 43.8 | 13.4 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 55.4 | -0.8 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 29.5 | 2.3 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.7 | 4.5 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 32-14 | 69.6 | 61.4 | 8.2 | +3.56 | 7.7 | -0.42 | 39.1 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 28.2 | 2.7 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 29.5 | 4.8 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 20-45-1 | 30.8 | 28.2 | 2.5 | -5.58 | -8.5 | -0.35 | 40.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 30.8 | 10.4 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 7-1 | 87.5 | 66.3 | 21.2 | +2.76 | 34.5 | -1.79 | 50.0 | keep collecting (8/30) |
| pin_move+sharp_gap | moneyline | 14-11 | 56.0 | 50.9 | 5.1 | +5.1 | 20.4 | 0.26 | 48.0 | keep collecting (25/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 71.8 | 28.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 71.8 | 28.2 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.1 | 19.2 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 28.2 | -12.5 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 28.2 | 5.1 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-4 | 33.3 | 28.2 | 5.1 | -1.12 | -18.7 | -2.18 | 16.7 | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 7-15 | 31.8 | 28.2 | 3.6 | +0.8 | 3.6 | 0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 7-15 | 31.8 | 28.2 | 3.6 | +0.8 | 3.6 | 0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-4 | 50.0 | 33.7 | 16.3 | +1.09 | 13.7 | -0.89 | 50.0 | keep collecting (8/30) |
| pin_value+pre_move | moneyline | 1-11 | 8.3 | 28.2 | -19.9 | -6.7 | -55.8 | 1.32 | 58.3 | keep collecting (12/30) |
| pin_value+sharp_gap | moneyline | 1-12 | 7.7 | 28.2 | -20.6 | -7.7 | -59.2 | 1.03 | 53.8 | keep collecting (13/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 28.2 | 14.6 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-4 | 33.3 | 28.2 | 5.1 | -0.32 | -5.3 | 1.53 | 66.7 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 1-5 | 16.7 | 28.2 | -11.6 | -0.7 | -11.7 | 0.8 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 22-9 | 71.0 | 70.4 | 0.6 | +0.31 | 1.0 | 1.31 | 61.3 | no edge shown yet |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 28.2 | 34.3 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 28.2 | 71.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 28.2 | 71.8 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 28.2 | 71.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 28.2 | 71.8 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 28.2 | 71.8 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-5 | 44.4 | 28.2 | 16.2 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| pin_move+pre_move | moneyline | 4-5 | 44.4 | 28.2 | 16.2 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.3 | 9.4 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 57.3 | 9.4 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 28.2 | 71.8 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 34.5 | 8.4 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 71.8 | -5.1 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 28.2 | -28.2 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 46.7 | -9.2 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 47.8 | -10.3 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 21-15 | 58.3 | 52.9 | 5.4 | +4.36 | 12.1 | 0.03 | 33.3 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.0 | -10.6 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.2 | -4.3 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.7 | 3.3 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.7 | -8.7 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.6 | 4.4 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.5 | 9.0 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 48-35 | 57.8 | 52.9 | 4.9 | +8.52 | 10.3 | -0.02 | 31.3 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 54.4 | 12.3 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-10 | 63.0 | 52.7 | 10.3 | +4.94 | 18.3 | 0.02 | 33.3 | keep collecting (27/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 56.6 | -6.6 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 54.0 | 19.4 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.6 | 17.1 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 23-16-1 | 59.0 | 54.2 | 4.8 | +5.46 | 13.7 | -0.12 | 30.0 | no edge shown yet |
| money_level+pin_value | spread | 18-9 | 66.7 | 54.1 | 12.5 | +6.81 | 25.2 | 0.22 | 37.0 | keep collecting (27/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 52.2 | 6.1 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 9-10 | 47.4 | 52.4 | -5.1 | -1.7 | -9.0 | -0.18 | 36.8 | keep collecting (19/30) |
| money_moving+pin_value | spread | 7-3 | 70.0 | 51.3 | 18.7 | +3.28 | 32.8 | 0.2 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 10-8 | 55.6 | 51.5 | 4.1 | +1.1 | 6.1 | -0.19 | 38.9 | keep collecting (18/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-2 | 50.0 | 46.7 | 3.3 | -0.22 | -5.5 | -0.38 | 25.0 | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 2-4 | 33.3 | 47.8 | -14.5 | -2.22 | -37.0 | -0.33 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 13-12 | 52.0 | 54.5 | -2.5 | -0.07 | -0.3 | -0.18 | 28.0 | keep collecting (25/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.8 | 4.3 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 56.6 | -1.0 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.6 | 18.4 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 56.6 | -1.0 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.7 | 28.3 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.6 | -6.6 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 54.1 | -11.7 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 55.3 | -5.3 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 11-8 | 57.9 | 53.8 | 4.1 | +2.05 | 10.8 | -0.13 | 31.6 | keep collecting (19/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.4 | 23.3 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.9 | -8.1 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.9 | -8.1 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.6 | 43.4 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.6 | 43.4 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 56.6 | -6.6 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.8 | 18.9 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.6 | 43.4 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 43.4 | 6.6 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_moving+pre_move | spread | 0-1 | 0.0 | 43.4 | -43.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 9-13 | 40.9 | 51.1 | -10.2 | -4.86 | -22.1 | -0.36 | 31.8 | keep collecting (22/30) |
| money_level+sharp_gap | total | 43-30 | 58.9 | 51.1 | 7.8 | +9.34 | 12.8 | -0.01 | 37.0 | no edge shown yet |
| pin_value+sharp_gap | total | 12-11 | 52.2 | 49.9 | 2.2 | -0.38 | -1.6 | 0.3 | 47.8 | keep collecting (23/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.5 | -16.2 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 15-16 | 48.4 | 48.6 | -0.2 | -2.34 | -7.6 | 0.32 | 45.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.3 | -8.6 | -2.56 | -21.4 | 0.17 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 51.5 | -51.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | total | 8-8 | 50.0 | 51.3 | -1.3 | -0.65 | -4.1 | -0.81 | 25.0 | keep collecting (16/30) |
| money_moving+sharp_gap | total | 8-8 | 50.0 | 50.4 | -0.4 | -0.66 | -4.1 | -0.5 | 31.2 | keep collecting (16/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 49.5 | -16.2 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-7 | 61.1 | 51.2 | 9.9 | +3.06 | 17.0 | -0.06 | 44.4 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 12-5 | 70.6 | 50.3 | 20.3 | +5.88 | 34.6 | 0.88 | 64.7 | keep collecting (17/30) |
| money_moving+pre_move | total | 2-3 | 40.0 | 48.5 | -8.5 | -1.18 | -23.6 | -0.6 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 48.5 | 1.5 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 48.5 | 51.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 48.5 | 51.5 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 48.5 | 51.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 48.5 | 51.5 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.5 | -50.5 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 48.5 | -48.5 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 47-77-2 | 37.9 | 40.6 | -2.7 | -23.19 | -18.4 |  |  | DROP: below break-even |
| pin_move | both | 149-135-2 | 52.5 | 50.1 | 2.4 | -6.88 | -2.4 |  |  | no edge shown yet |
| money_delta | both | 58-78-2 | 42.6 | 42.9 | -0.3 | -12.83 | -9.3 |  |  | no edge shown yet |
| pin_rlm | both | 26-39 | 40.0 | 38.2 | 1.8 | -5.23 | -8.0 |  |  | no edge shown yet |
| pre_move | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | keep collecting (19/30) |
| follow_move | both | 234-219-4 | 51.7 | 50.8 | 0.8 | -18.4 | -4.0 |  |  | no edge shown yet |
| rlm | both | 53-85-2 | 38.4 | 40.8 | -2.4 | -24.62 | -17.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 24-40 | 37.5 | 39.3 | -1.8 | -13.59 | -21.2 |  |  | no edge shown yet |
| money_level | both | 228-160-4 | 58.8 | 56.9 | 1.9 | +5.81 | 1.5 |  |  | no edge shown yet |
| sharp_gap | both | 178-187-4 | 48.8 | 48.0 | 0.8 | -16.66 | -4.5 |  |  | no edge shown yet |
| money_moving | both | 158-187-4 | 45.8 | 48.9 | -3.1 | -39.89 | -11.4 |  |  | DROP: below break-even |
| pin_value | both | 172-160-1 | 51.8 | 48.2 | 3.6 | +4.57 | 1.4 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 59.0 | 12.4 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 33.7 | 3.2 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 53-85-2 | 38.4 | 40.8 | -2.4 | -24.62 | -17.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 47-77-2 | 37.9 | 40.6 | -2.7 | -23.19 | -18.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 24-40 | 37.5 | 39.3 | -1.8 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 83-82-3 | 50.3 | 49.0 | 1.3 | -7.83 | -4.7 |  |  | no edge shown yet |
| money_level+pin_value | both | 40-32-1 | 55.6 | 52.1 | 3.4 | +3.14 | 4.3 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 47-75-2 | 38.5 | 40.5 | -1.9 | -21.19 | -17.1 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 24-40 | 37.5 | 39.3 | -1.8 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 33-51-1 | 39.3 | 41.9 | -2.6 | -16.15 | -19.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 18-32 | 36.0 | 38.4 | -2.4 | -12.16 | -24.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 27-41-1 | 39.7 | 41.5 | -1.8 | -12.72 | -18.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 24-40 | 37.5 | 39.3 | -1.8 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 107-81-3 | 56.9 | 54.6 | 2.4 | +6.84 | 3.6 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.7 | 10.5 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 96-55-2 | 63.6 | 59.2 | 4.4 | +9.92 | 6.5 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 64.2 | -14.2 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 28.2 | -11.6 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 31.8 | 1.1 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 32-23-1 | 58.2 | 47.9 | 10.3 | +7.52 | 13.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm | both | 9-14 | 39.1 | 40.5 | -1.4 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+rlm_quiet | both | 9-14 | 39.1 | 40.5 | -1.4 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 35.0 | -1.7 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 36-39-1 | 48.0 | 45.1 | 2.9 | -1.23 | -1.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 31.3 | 3.3 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 28.8 | 0.9 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 28.9 | -1.0 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 33.4 | -0.1 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.4 | 56.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.2 | 14.5 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 31.3 | -2.0 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 30-38 | 44.1 | 45.2 | -1.1 | -2.58 | -3.8 |  |  | no edge shown yet |
| money_moving+pre_move | both | 5-5 | 50.0 | 45.5 | 4.5 | -0.67 | -6.7 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | both | 107-122-2 | 46.7 | 47.6 | -0.9 | -14.74 | -6.4 |  |  | no edge shown yet |
| follow_move+money_moving | both | 69-82-3 | 45.7 | 49.9 | -4.2 | -23.17 | -15.0 |  |  | no edge shown yet |
| money_moving+rlm | both | 28-50-2 | 35.9 | 41.2 | -5.3 | -20.26 | -25.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 22-42-2 | 34.4 | 40.6 | -6.2 | -18.83 | -28.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 91-73-1 | 55.5 | 56.0 | -0.6 | -2.43 | -1.5 |  |  | no edge shown yet |
| money_level+pin_move | both | 85-49-1 | 63.4 | 57.2 | 6.2 | +11.59 | 8.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 72-73-1 | 49.7 | 48.9 | 0.7 | -12.1 | -8.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 34-37-1 | 47.9 | 45.8 | 2.1 | -3.21 | -4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 80-76-2 | 51.3 | 48.0 | 3.3 | -5.13 | -3.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 31.4 | 1.2 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 28.2 | 14.6 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 28.2 | -2.3 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 28.2 | 0.9 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 24-37-1 | 39.3 | 42.4 | -3.1 | -12.6 | -20.3 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 22-32 | 40.7 | 38.9 | 1.8 | -8.38 | -15.5 |  |  | no edge shown yet |
| money_delta+money_level | both | 11-10 | 52.4 | 39.5 | 12.9 | +3.21 | 15.3 |  |  | keep collecting (21/30) |
| money_delta+money_moving | both | 52-67-2 | 43.7 | 42.7 | 1.0 | -7.3 | -6.0 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 19-22 | 46.3 | 39.3 | 7.1 | +1.36 | 3.3 |  |  | no edge shown yet |
| money_delta+rlm | both | 21-33-1 | 38.9 | 41.4 | -2.5 | -11.18 | -20.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 18-23 | 43.9 | 39.6 | 4.3 | -3.9 | -9.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 46-57-1 | 44.7 | 42.0 | 2.7 | -2.63 | -2.5 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 2-5 | 28.6 | 39.5 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_level+rlm | both | 2-5 | 28.6 | 39.5 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | both | 2-5 | 28.6 | 39.5 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | both | 25-30 | 45.5 | 39.0 | 6.4 | +2.45 | 4.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 22-31 | 41.5 | 39.3 | 2.2 | -6.8 | -12.8 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 22-32 | 40.7 | 38.9 | 1.8 | -8.38 | -15.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 22-32 | 40.7 | 38.9 | 1.8 | -8.38 | -15.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 26-39 | 40.0 | 38.2 | 1.8 | -5.23 | -8.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 124-105-2 | 54.1 | 50.8 | 3.4 | -0.03 | -0.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 39-57-1 | 40.6 | 41.4 | -0.8 | -12.98 | -13.4 |  |  | no edge shown yet |
| money_delta+pin_move | both | 27-34-1 | 44.3 | 43.4 | 0.9 | -7.88 | -12.7 |  |  | no edge shown yet |
| money_delta+pin_value | both | 8-15 | 34.8 | 42.7 | -7.9 | -3.63 | -15.8 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | both | 15-26-1 | 36.6 | 40.8 | -4.2 | -10.75 | -25.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 23-36 | 39.0 | 39.3 | -0.3 | -13.08 | -22.2 |  |  | no edge shown yet |
| pin_move+rlm | both | 44-63-1 | 41.1 | 41.8 | -0.7 | -14.31 | -13.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 21-30 | 41.2 | 39.5 | 1.6 | -8.83 | -17.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 6-13 | 31.6 | 35.9 | -4.3 | -1.16 | -6.1 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_quiet | both | 17-25 | 40.5 | 37.6 | 2.9 | -6.05 | -14.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 5-8 | 38.5 | 39.8 | -1.3 | -3.66 | -28.2 |  |  | keep collecting (13/30) |
| money_delta+pre_move | both | 4-4 | 50.0 | 43.8 | 6.2 | -0.61 | -7.7 |  |  | keep collecting (8/30) |
| money_level+pre_move | both | 2-1 | 66.7 | 43.4 | 23.3 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 42.9 | 7.1 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 42.7 | -9.4 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-37 | 24.5 | 29.1 | -4.6 | -15.33 | -31.3 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-2 | 31.6 | 47.6 | -16.0 | -14.57 | -36.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 23-14 | 62.2 | 48.6 | 13.5 | +6.71 | 18.1 |  |  | no edge shown yet |
| pin_move | moneyline | 47-48 | 49.5 | 49.3 | 0.2 | -12.52 | -13.2 |  |  | no edge shown yet |
| pin_move | spread | 37-49-2 | 43.0 | 50.8 | -7.7 | -15.0 | -17.1 |  |  | DROP: below break-even |
| pin_move | total | 62-36 | 63.3 | 50.1 | 13.1 | +20.02 | 20.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 51.5 | 48.5 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 50.5 | -17.2 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 15-23 | 39.5 | 32.8 | 6.6 | +3.15 | 8.3 |  |  | no edge shown yet |
| money_delta | spread | 20-32-2 | 38.5 | 45.2 | -6.7 | -13.88 | -25.7 |  |  | DROP: below break-even |
| money_delta | total | 23-23 | 50.0 | 48.7 | 1.3 | -2.1 | -4.6 |  |  | no edge shown yet |
| pin_rlm | moneyline | 10-25 | 28.6 | 30.7 | -2.2 | -5.71 | -16.3 |  |  | no edge shown yet |
| pin_rlm | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.19 | -44.2 |  |  | keep collecting (14/30) |
| pin_rlm | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pre_move | moneyline | 2-6 | 25.0 | 39.1 | -14.1 | -2.34 | -29.3 |  |  | keep collecting (8/30) |
| pre_move | spread | 4-3 | 57.1 | 45.3 | 11.8 | +0.61 | 8.7 |  |  | keep collecting (7/30) |
| pre_move | total | 2-2 | 50.0 | 48.5 | 1.5 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 61-58-1 | 51.3 | 52.0 | -0.8 | -13.99 | -11.7 |  |  | no edge shown yet |
| follow_move | spread | 47-57-3 | 45.2 | 51.3 | -6.1 | -13.51 | -12.6 |  |  | no edge shown yet |
| follow_move | total | 52-31 | 62.7 | 49.9 | 12.7 | +16.17 | 19.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 38-31 | 55.1 | 50.2 | 4.9 | +2.73 | 4.0 |  |  | no edge shown yet |
| follow_move | tt_home | 36-42 | 46.2 | 50.1 | -3.9 | -9.8 | -12.6 |  |  | no edge shown yet |
| rlm | moneyline | 15-40 | 27.3 | 29.8 | -2.6 | -14.41 | -26.2 |  |  | no edge shown yet |
| rlm | spread | 12-29-2 | 29.3 | 47.6 | -18.3 | -17.57 | -40.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 26-16 | 61.9 | 48.6 | 13.3 | +7.36 | 17.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 8-21 | 27.6 | 29.7 | -2.2 | -8.97 | -30.9 |  |  | keep collecting (29/30) |
| rlm_ratio | spread | 3-14 | 17.6 | 45.7 | -28.1 | -11.19 | -65.8 |  |  | keep collecting (17/30) |
| rlm_ratio | total | 13-5 | 72.2 | 48.5 | 23.7 | +6.57 | 36.5 |  |  | keep collecting (18/30) |
| money_level | moneyline | 96-34-1 | 73.8 | 66.4 | 7.4 | +12.23 | 9.3 |  |  | no edge shown yet |
| money_level | spread | 63-64-3 | 49.6 | 52.9 | -3.2 | -7.34 | -5.6 |  |  | no edge shown yet |
| money_level | total | 69-62 | 52.7 | 51.3 | 1.4 | +0.91 | 0.7 |  |  | no edge shown yet |
| sharp_gap | moneyline | 51-71-1 | 41.8 | 44.3 | -2.5 | -16.25 | -13.2 |  |  | no edge shown yet |
| sharp_gap | spread | 58-60-3 | 49.2 | 49.4 | -0.3 | -7.14 | -5.9 |  |  | no edge shown yet |
| sharp_gap | total | 69-56 | 55.2 | 50.2 | 5.0 | +6.73 | 5.4 |  |  | no edge shown yet |
| money_moving | moneyline | 53-62-1 | 46.1 | 48.3 | -2.2 | -10.13 | -8.7 |  |  | no edge shown yet |
| money_moving | spread | 44-68-3 | 39.3 | 48.2 | -8.9 | -27.91 | -24.3 |  |  | DROP: below break-even |
| money_moving | total | 61-57 | 51.7 | 50.1 | 1.6 | -1.85 | -1.6 |  |  | no edge shown yet |
| pin_value | moneyline | 9-26 | 25.7 | 29.5 | -3.8 | -2.92 | -8.4 |  |  | no edge shown yet |
| pin_value | spread | 34-22-1 | 60.7 | 52.4 | 8.4 | +7.85 | 13.8 |  |  | no edge shown yet |
| pin_value | total | 33-30 | 52.4 | 50.1 | 2.3 | -1.09 | -1.7 |  |  | no edge shown yet |
| pin_value | tt_away | 46-40 | 53.5 | 50.0 | 3.5 | -0.03 | -0.0 |  |  | no edge shown yet |
| pin_value | tt_home | 50-42 | 54.3 | 50.0 | 4.4 | +0.76 | 0.8 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 71.8 | -21.8 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 54.0 | 26.0 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 29.8 | 4.2 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 51.0 | -1.0 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 38.5 | 32.1 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 2-6 | 25.0 | 39.1 | -14.1 | -2.34 | -29.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 71.8 | -21.8 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 28.2 | -11.6 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 30.2 | 2.6 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 35-18-1 | 66.0 | 61.9 | 4.1 | +4.62 | 8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 30.0 | 2.6 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 28.2 | 2.2 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 28.2 | 0.3 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 15-40 | 27.3 | 29.8 | -2.6 | -14.41 | -26.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-37 | 24.5 | 29.1 | -4.6 | -15.33 | -31.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-37 | 24.5 | 29.1 | -4.6 | -15.33 | -31.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 28.2 | -6.4 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 28.2 | -28.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 3-19 | 13.6 | 30.2 | -16.6 | -10.16 | -46.2 |  |  | keep collecting (22/30) |
| follow_move+money_level | moneyline | 44-15-1 | 74.6 | 68.8 | 5.8 | +2.41 | 4.0 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 22-27-1 | 44.9 | 46.0 | -1.1 | -8.49 | -17.0 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 27-33-1 | 45.0 | 50.0 | -5.0 | -12.64 | -20.7 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 7-24 | 22.6 | 31.1 | -8.5 | -13.29 | -42.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 4-21 | 16.0 | 30.0 | -14.0 | -14.21 | -56.8 |  |  | keep collecting (25/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 29.1 | 2.3 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 29.3 | 4.1 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 20-25 | 44.4 | 47.6 | -3.1 | -11.4 | -25.3 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 5-14 | 26.3 | 30.5 | -4.2 | -0.39 | -2.1 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 30.7 | -8.4 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 28.2 | 14.6 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 28.2 | -2.3 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 28.2 | 0.9 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 7-16 | 30.4 | 33.9 | -3.5 | -7.05 | -30.7 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | moneyline | 7-19 | 26.9 | 29.9 | -3.0 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| follow_move+rlm_ratio | moneyline | 8-21 | 27.6 | 29.7 | -2.2 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 5-3 | 62.5 | 28.2 | 34.3 | +4.96 | 62.0 |  |  | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 15-21 | 41.7 | 33.1 | 8.6 | +5.15 | 14.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 7-15 | 31.8 | 32.2 | -0.4 | -2.58 | -11.7 |  |  | keep collecting (22/30) |
| money_delta+rlm | moneyline | 6-16 | 27.3 | 32.2 | -4.9 | -7.74 | -35.2 |  |  | keep collecting (22/30) |
| money_delta+rlm_ratio | moneyline | 6-13 | 31.6 | 30.5 | 1.0 | -4.74 | -24.9 |  |  | keep collecting (19/30) |
| money_delta+sharp_gap | moneyline | 14-21 | 40.0 | 32.0 | 8.0 | +4.47 | 12.8 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 38-18-1 | 67.9 | 64.8 | 3.1 | +4.6 | 8.1 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 1-2 | 33.3 | 28.2 | 5.1 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 9-19 | 32.1 | 31.4 | 0.8 | -1.03 | -3.7 |  |  | keep collecting (28/30) |
| money_moving+rlm_ratio | moneyline | 7-17 | 29.2 | 30.1 | -0.9 | -6.29 | -26.2 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 32-47-1 | 40.5 | 44.2 | -3.7 | -7.8 | -9.8 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 7-19 | 26.9 | 29.9 | -3.0 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_ratio | moneyline | 7-19 | 26.9 | 29.9 | -3.0 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | moneyline | 10-25 | 28.6 | 30.7 | -2.2 | -5.71 | -16.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 8-21 | 27.6 | 29.7 | -2.2 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 8-22 | 26.7 | 31.1 | -4.5 | -9.97 | -33.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 8-21 | 27.6 | 29.7 | -2.2 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 43-37 | 53.8 | 51.1 | 2.7 | -5.94 | -7.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 31.9 | -15.2 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 6-14 | 30.0 | 34.8 | -4.8 | -6.88 | -34.4 |  |  | keep collecting (20/30) |
| money_delta+pin_value | moneyline | 1-6 | 14.3 | 28.2 | -14.0 | -0.7 | -10.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-13 | 18.8 | 31.0 | -12.2 | -8.66 | -54.1 |  |  | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 7-22 | 24.1 | 31.2 | -7.1 | -13.56 | -46.8 |  |  | keep collecting (29/30) |
| pin_move+rlm | moneyline | 12-27 | 30.8 | 30.5 | 0.3 | -7.52 | -19.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-25 | 28.6 | 29.5 | -0.9 | -7.54 | -21.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 6-17 | 26.1 | 30.1 | -4.0 | -9.32 | -40.5 |  |  | keep collecting (23/30) |
| pin_move+sharp_gap | moneyline | 15-26 | 36.6 | 42.0 | -5.5 | -14.23 | -34.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 2-10 | 16.7 | 28.2 | -11.6 | -1.6 | -13.3 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | moneyline | 5-16 | 23.8 | 28.2 | -4.4 | -7.89 | -37.6 |  |  | keep collecting (21/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 28.2 | -18.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 28.2 | -18.2 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 28.2 | -28.2 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-18 | 21.7 | 28.2 | -6.5 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| rlm_quiet+sharp_gap | moneyline | 5-19 | 20.8 | 30.1 | -9.2 | -10.89 | -45.4 |  |  | keep collecting (24/30) |
| money_level+pin_move | moneyline | 31-9 | 77.5 | 68.5 | 9.0 | +2.66 | 6.6 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.7 | 23.9 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.4 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| follow_move+rlm | spread | 12-29-2 | 29.3 | 47.6 | -18.3 | -17.57 | -40.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-2 | 31.6 | 47.6 | -16.0 | -14.57 | -36.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-14 | 17.6 | 45.7 | -28.1 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-34-2 | 45.2 | 50.6 | -5.5 | -8.18 | -12.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 22-16-1 | 57.9 | 53.5 | 4.4 | +3.47 | 8.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-2 | 33.3 | 47.4 | -14.1 | -12.57 | -33.1 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-14 | 17.6 | 45.7 | -28.1 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-20-1 | 25.9 | 47.3 | -21.4 | -13.28 | -47.4 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 45.4 | -22.4 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15-1 | 31.8 | 47.0 | -15.2 | -8.28 | -36.0 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-14 | 17.6 | 45.7 | -28.1 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 25-26-1 | 49.0 | 54.5 | -5.5 | -3.17 | -6.1 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-5-1 | 70.6 | 55.8 | 14.8 | +5.61 | 31.1 |  |  | keep collecting (17/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 56.6 | -6.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.6 | -6.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 29-31-2 | 48.3 | 52.2 | -3.9 | -4.99 | -8.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.2 | 47.8 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 16-6-1 | 72.7 | 53.0 | 19.7 | +7.99 | 34.7 |  |  | keep collecting (22/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.2 | -32.9 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 8-7 | 53.3 | 52.2 | 1.1 | -0.09 | -0.6 |  |  | keep collecting (15/30) |
| follow_move+pin_move | spread | 30-39-2 | 43.5 | 51.2 | -7.8 | -11.29 | -15.9 |  |  | no edge shown yet |
| money_level+money_moving | spread | 19-29 | 39.6 | 51.6 | -12.1 | -11.9 | -24.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 33-44-1 | 42.9 | 48.5 | -5.7 | -13.91 | -17.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21-1 | 30.0 | 47.8 | -17.8 | -12.48 | -40.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 18-29-2 | 38.3 | 45.4 | -7.1 | -12.66 | -25.8 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 15-23-1 | 39.5 | 45.8 | -6.4 | -9.47 | -24.3 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 4-7 | 36.4 | 45.8 | -9.4 | -3.53 | -32.1 |  |  | keep collecting (11/30) |
| money_delta+pre_move | spread | 2-2 | 50.0 | 43.4 | 6.6 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 43.4 | 23.3 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | spread | 3-2 | 60.0 | 46.0 | 14.0 | +0.65 | 12.9 |  |  | keep collecting (5/30) |
| pre_move+sharp_gap | spread | 4-3 | 57.1 | 45.3 | 11.8 | +0.61 | 8.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 15-33-2 | 31.2 | 49.7 | -18.5 | -18.95 | -37.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 17-29-1 | 37.0 | 48.9 | -11.9 | -13.17 | -28.0 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-20-2 | 20.0 | 47.1 | -27.1 | -15.23 | -56.4 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-2 | 22.7 | 46.4 | -23.7 | -12.23 | -51.0 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-23-1 | 28.1 | 47.9 | -19.8 | -14.48 | -43.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 26-26-2 | 50.0 | 50.0 | 0.0 | -2.06 | -3.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 4-16-1 | 20.0 | 46.7 | -26.7 | -12.2 | -58.1 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 3-9 | 25.0 | 45.6 | -20.6 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 8-13-1 | 38.1 | 46.5 | -8.5 | -5.63 | -25.6 |  |  | keep collecting (21/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 46.3 | -13.0 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13-1 | 13.3 | 46.9 | -33.6 | -11.1 | -69.3 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.0 | -26.0 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 20-22-1 | 47.6 | 53.8 | -6.1 | -3.95 | -9.2 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-3 | 0.0 | 47.8 | -47.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | spread | 0-3 | 0.0 | 47.8 | -47.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | spread | 0-3 | 0.0 | 47.8 | -47.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 45.4 | -14.7 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 45.3 | -23.9 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.19 | -44.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-9 | 25.0 | 45.6 | -20.6 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+rlm | spread | 3-9 | 25.0 | 45.6 | -20.6 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | spread | 3-9 | 25.0 | 45.6 | -20.6 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.19 | -44.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10-1 | 16.7 | 45.6 | -28.9 | -8.1 | -62.3 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.2 | 14.5 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.3 | -28.3 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 9-10-1 | 47.4 | 52.4 | -5.1 | -2.06 | -10.3 |  |  | keep collecting (19/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 56.6 | -6.6 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 54.0 | -14.0 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 44.9 | -11.5 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 56.6 | -56.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 43.4 | 56.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 43-32 | 57.3 | 51.3 | 6.1 | +7.21 | 9.6 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 48.5 | 51.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 17-14 | 54.8 | 50.1 | 4.7 | +0.94 | 3.0 |  |  | no edge shown yet |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 48.5 | 1.5 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-15 | 51.6 | 51.4 | 0.2 | -0.89 | -2.9 |  |  | no edge shown yet |
| money_moving+pre_move | total | 1-1 | 50.0 | 48.5 | 1.5 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 42-31 | 57.5 | 50.2 | 7.3 | +6.97 | 9.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 34-26 | 56.7 | 51.4 | 5.3 | +4.87 | 8.1 |  |  | no edge shown yet |
| money_level+pin_move | total | 34-18 | 65.4 | 51.3 | 14.1 | +12.88 | 24.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 35-19 | 64.8 | 50.1 | 14.7 | +12.48 | 23.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 17-17 | 50.0 | 50.3 | -0.3 | -2.1 | -6.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 20-12 | 62.5 | 50.2 | 12.3 | +5.66 | 17.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 39-24 | 61.9 | 50.2 | 11.7 | +11.16 | 17.7 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 19-17 | 52.8 | 48.8 | 4.0 | +0.21 | 0.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 17-13 | 56.7 | 48.8 | 7.9 | +2.36 | 7.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 13-5 | 72.2 | 48.5 | 23.7 | +6.66 | 37.0 |  |  | keep collecting (18/30) |
| follow_move+money_moving | total | 27-16 | 62.8 | 49.9 | 12.9 | +8.42 | 19.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 48-28 | 63.2 | 50.0 | 13.2 | +15.59 | 20.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 14-8 | 63.6 | 50.0 | 13.6 | +4.41 | 20.0 |  |  | keep collecting (22/30) |
| follow_move+rlm | total | 26-16 | 61.9 | 48.6 | 13.3 | +7.36 | 17.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 23-14 | 62.2 | 48.6 | 13.5 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-5 | 72.2 | 48.5 | 23.7 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 33-21 | 61.1 | 49.8 | 11.3 | +8.85 | 16.4 |  |  | no edge shown yet |
| money_delta+pin_move | total | 13-7 | 65.0 | 48.6 | 16.4 | +4.63 | 23.1 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | total | 9-1 | 90.0 | 48.5 | 41.5 | +7.04 | 70.4 |  |  | keep collecting (10/30) |
| money_delta+pin_value | total | 6-8 | 42.9 | 48.9 | -6.1 | -2.76 | -19.7 |  |  | keep collecting (14/30) |
| money_delta+rlm | total | 13-4 | 76.5 | 48.5 | 28.0 | +7.66 | 45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | total | 10-3 | 76.9 | 48.5 | 28.4 | +6.01 | 46.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | total | 10-2 | 83.3 | 48.5 | 34.8 | +6.93 | 57.8 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | total | 12-2 | 85.7 | 48.5 | 37.2 | +8.67 | 61.9 |  |  | keep collecting (14/30) |
| money_moving+rlm | total | 16-6 | 72.7 | 48.6 | 24.1 | +8.27 | 37.6 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | total | 13-4 | 76.5 | 48.7 | 27.8 | +7.62 | 44.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | total | 12-3 | 80.0 | 48.5 | 31.5 | +7.67 | 51.1 |  |  | keep collecting (15/30) |
| pin_move+pin_rlm | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 23-13 | 63.9 | 48.7 | 15.2 | +7.69 | 21.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 20-11 | 64.5 | 48.7 | 15.8 | +7.04 | 22.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 4-1 | 80.0 | 48.5 | 31.5 | +2.44 | 48.9 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 9-3 | 75.0 | 48.5 | 26.5 | +5.02 | 41.9 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 12-4 | 75.0 | 48.5 | 26.5 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 7-4 | 63.6 | 48.8 | 14.9 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | total | 7-4 | 63.6 | 48.8 | 14.9 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 5-1 | 83.3 | 48.5 | 34.8 | +3.34 | 55.6 |  |  | keep collecting (6/30) |
| rlm+rlm_quiet | total | 23-14 | 62.2 | 48.6 | 13.5 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 13-5 | 72.2 | 48.5 | 23.7 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 18-9 | 66.7 | 48.5 | 18.2 | +7.11 | 26.3 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | total | 10-4 | 71.4 | 48.5 | 22.9 | +4.92 | 35.1 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | total | 15-7 | 68.2 | 48.5 | 19.7 | +6.46 | 29.3 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | total | 13-5 | 72.2 | 48.5 | 23.7 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 27-14 | 65.9 | 51.2 | 14.6 | +10.68 | 26.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 48.5 | 51.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 48.5 | 51.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 48.5 | 51.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 48.5 | 51.5 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 51.5 | 48.5 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 51.5 | 48.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 51.5 | -1.5 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.5 | 49.5 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 47-77-2 | 37.9 | -2.7 | -18.4 |  |
| rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 5.9 | 0.2 |  |
| rlm_quiet | close | pin $50k+ | 28-60-2 | 31.8 | -6.2 | -25.8 |  |
| pin_move | close | 40k+ bets | 149-135-2 | 52.5 | 2.4 | -2.4 |  |
| pin_move | close | pin $10-50k | 52-34 | 60.5 | 9.9 | 13.1 |  |
| pin_move | close | pin $50k+ | 94-99-2 | 48.7 | -1.1 | -9.6 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 9.1 | 12.3 |  |
| money_delta | close | 40k+ bets | 58-78-2 | 42.6 | -0.3 | -9.3 |  |
| money_delta | close | pin $10-50k | 20-21 | 48.8 | 0.5 | -7.0 |  |
| money_delta | close | pin $50k+ | 38-57-2 | 40.0 | -0.6 | -10.3 |  |
| pin_rlm | close | 40k+ bets | 26-39 | 40.0 | 1.8 | -8.0 |  |
| pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_rlm | close | pin $50k+ | 15-34 | 30.6 | -4.7 | -20.4 |  |
| pre_move | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -4.4 | -24.5 |  |
| pre_move | close | pin $50k+ | 6-8 | 42.9 | -0.1 | -5.2 |  |
| follow_move | close | 40k+ bets | 234-219-4 | 51.7 | 0.8 | -4.0 |  |
| follow_move | close | pin $10-50k | 46-31 | 59.7 | 9.7 | 10.6 |  |
| follow_move | close | pin $50k+ | 114-115-4 | 49.8 | -1.8 | -8.4 |  |
| follow_move | close | pin limit <$10k | 74-73 | 50.3 | 0.2 | -4.8 |  |
| rlm | close | 40k+ bets | 53-85-2 | 38.4 | -2.4 | -17.6 |  |
| rlm | close | pin $10-50k | 22-19 | 53.7 | 6.6 | 1.7 |  |
| rlm | close | pin $50k+ | 31-66-2 | 32.0 | -6.2 | -25.6 |  |
| rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.8 | -21.2 |  |
| rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.3 | 25.9 |  |
| rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| money_level | close | 40k+ bets | 228-160-4 | 58.8 | 1.9 | 1.5 |  |
| money_level | close | pin $10-50k | 67-54 | 55.4 | 2.7 | 1.4 |  |
| money_level | close | pin $50k+ | 161-106-4 | 60.3 | 1.5 | 1.5 |  |
| sharp_gap | close | 40k+ bets | 178-187-4 | 48.8 | 0.8 | -4.5 |  |
| sharp_gap | close | pin $10-50k | 62-53 | 53.9 | 3.7 | 1.3 |  |
| sharp_gap | close | pin $50k+ | 116-134-4 | 46.4 | -0.6 | -7.1 |  |
| money_moving | close | 40k+ bets | 158-187-4 | 45.8 | -3.1 | -11.4 |  |
| money_moving | close | pin $10-50k | 53-55 | 49.1 | -0.9 | -8.2 |  |
| money_moving | close | pin $50k+ | 105-132-4 | 44.3 | -4.1 | -12.9 |  |
| pin_value | close | 40k+ bets | 172-160-1 | 51.8 | 3.6 | 1.4 |  |
| pin_value | close | pin $10-50k | 30-29 | 50.8 | 1.8 | -4.6 |  |
| pin_value | close | pin $50k+ | 46-49-1 | 48.4 | 3.9 | 6.8 |  |
| pin_value | close | pin limit <$10k | 96-82 | 53.9 | 4.0 | 0.4 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 12.4 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 12.4 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 3.2 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.2 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 4.7 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 53-85-2 | 38.4 | -2.4 | -17.6 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 47-77-2 | 37.9 | -2.7 | -18.4 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.8 | -21.2 |  |
| follow_move+sharp_gap | close | 40k+ bets | 83-82-3 | 50.3 | 1.3 | -4.7 |  |
| money_level+pin_value | close | 40k+ bets | 40-32-1 | 55.6 | 3.4 | 4.3 |  |
| rlm+rlm_quiet | close | 40k+ bets | 47-75-2 | 38.5 | -1.9 | -17.1 |  |
| rlm+rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.8 | -21.2 |  |
| rlm+sharp_gap | close | 40k+ bets | 33-51-1 | 39.3 | -2.6 | -19.0 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 18-32 | 36.0 | -2.4 | -24.3 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 27-41-1 | 39.7 | -1.8 | -18.4 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 24-40 | 37.5 | -1.8 | -21.2 |  |
| money_level+sharp_gap | close | 40k+ bets | 107-81-3 | 56.9 | 2.4 | 3.6 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.5 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| follow_move+money_level | close | 40k+ bets | 96-55-2 | 63.6 | 4.4 | 6.5 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -14.2 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -11.6 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | 1.1 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 32-23-1 | 58.2 | 10.3 | 13.4 |  |
| pin_value+rlm | close | 40k+ bets | 9-14 | 39.1 | -1.4 | -14.8 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 9-14 | 39.1 | -1.4 | -14.8 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.7 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 36-39-1 | 48.0 | 2.9 | -1.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 3.3 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | 0.9 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -1.0 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | -0.1 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.6 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.5 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -2.0 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 30-38 | 44.1 | -1.1 | -3.8 |  |
| money_moving+pre_move | close | 40k+ bets | 5-5 | 50.0 | 4.5 | -6.7 |  |
| money_moving+sharp_gap | close | 40k+ bets | 107-122-2 | 46.7 | -0.9 | -6.4 |  |
| follow_move+money_moving | close | 40k+ bets | 69-82-3 | 45.7 | -4.2 | -15.0 |  |
| money_moving+rlm | close | 40k+ bets | 28-50-2 | 35.9 | -5.3 | -25.3 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 22-42-2 | 34.4 | -6.2 | -28.5 |  |
| money_level+money_moving | close | 40k+ bets | 91-73-1 | 55.5 | -0.6 | -1.5 |  |
| money_level+pin_move | close | 40k+ bets | 85-49-1 | 63.4 | 6.2 | 8.6 |  |
| money_moving+pin_move | close | 40k+ bets | 72-73-1 | 49.7 | 0.7 | -8.3 |  |
| pin_move+pin_value | close | 40k+ bets | 34-37-1 | 47.9 | 2.1 | -4.5 |  |
| pin_move+sharp_gap | close | 40k+ bets | 80-76-2 | 51.3 | 3.3 | -3.2 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 1.2 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 14.6 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -2.3 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | 0.9 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 24-37-1 | 39.3 | -3.1 | -20.3 |  |
| follow_move+pin_rlm | close | 40k+ bets | 22-32 | 40.7 | 1.8 | -15.5 |  |
| money_delta+money_level | close | 40k+ bets | 11-10 | 52.4 | 12.9 | 15.3 |  |
| money_delta+money_moving | close | 40k+ bets | 52-67-2 | 43.7 | 1.0 | -6.0 |  |
| money_delta+pin_rlm | close | 40k+ bets | 19-22 | 46.3 | 7.1 | 3.3 |  |
| money_delta+rlm | close | 40k+ bets | 21-33-1 | 38.9 | -2.5 | -20.3 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 18-23 | 43.9 | 4.3 | -9.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 46-57-1 | 44.7 | 2.7 | -2.5 |  |
| money_level+pin_rlm | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_level+rlm | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_level+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_moving+pin_rlm | close | 40k+ bets | 25-30 | 45.5 | 6.4 | 4.5 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 22-31 | 41.5 | 2.2 | -12.8 |  |
| pin_rlm+rlm | close | 40k+ bets | 22-32 | 40.7 | 1.8 | -15.5 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 22-32 | 40.7 | 1.8 | -15.5 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 26-39 | 40.0 | 1.8 | -8.0 |  |
| follow_move+pin_move | close | 40k+ bets | 124-105-2 | 54.1 | 3.4 | -0.0 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 39-57-1 | 40.6 | -0.8 | -13.4 |  |
| money_delta+pin_move | close | 40k+ bets | 27-34-1 | 44.3 | 0.9 | -12.7 |  |
| money_delta+pin_value | close | 40k+ bets | 8-15 | 34.8 | -7.9 | -15.8 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 15-26-1 | 36.6 | -4.2 | -25.6 |  |
| pin_move+pin_rlm | close | 40k+ bets | 23-36 | 39.0 | -0.3 | -22.2 |  |
| pin_move+rlm | close | 40k+ bets | 44-63-1 | 41.1 | -0.7 | -13.3 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 21-30 | 41.2 | 1.6 | -17.3 |  |
| pin_rlm+pin_value | close | 40k+ bets | 6-13 | 31.6 | -4.3 | -6.1 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 17-25 | 40.5 | 2.9 | -14.4 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 5-8 | 38.5 | -1.3 | -28.2 |  |
| money_delta+pre_move | close | 40k+ bets | 4-4 | 50.0 | 6.2 | -7.7 |  |
| money_level+pre_move | close | 40k+ bets | 2-1 | 66.7 | 23.3 | 23.4 |  |
| pin_move+pre_move | close | 40k+ bets | 2-2 | 50.0 | 7.1 | -10.2 |  |
| pin_rlm+pre_move | close | 40k+ bets | 1-2 | 33.3 | -9.4 | -41.4 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -56.6 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 39-28 | 58.2 | 6.0 | 8.7 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 51.5 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 17-16 | 51.5 | 2.7 | -3.2 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -4.4 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-13 | 53.6 | 2.2 | 0.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -28.2 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-11 | 69.4 | 15.9 | 25.9 |  |
| follow_move+sharp_gap | close | pin $10-50k | 29-20 | 59.2 | 9.0 | 10.3 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -8.4 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 36-32 | 52.9 | 3.1 | 0.2 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 28.2 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.1 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 23-17 | 57.5 | 7.7 | 6.8 |  |
| follow_move+rlm | close | pin $10-50k | 22-19 | 53.7 | 6.6 | 1.7 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 5.9 | 0.2 |  |
| money_moving+rlm | close | pin $10-50k | 15-8 | 65.2 | 18.4 | 23.3 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 12-6 | 66.7 | 20.3 | 26.2 |  |
| rlm+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 5.9 | 0.2 |  |
| money_level+money_moving | close | pin $10-50k | 30-23 | 56.6 | 4.0 | 4.7 |  |
| money_level+pin_move | close | pin $10-50k | 29-15 | 65.9 | 13.2 | 21.8 |  |
| money_moving+pin_move | close | pin $10-50k | 29-19 | 60.4 | 9.9 | 12.5 |  |
| money_moving+pin_value | close | pin $10-50k | 14-16 | 46.7 | -3.0 | -12.4 |  |
| pin_move+pin_value | close | pin $10-50k | 18-12 | 60.0 | 10.6 | 13.1 |  |
| pin_move+sharp_gap | close | pin $10-50k | 32-23 | 58.2 | 8.1 | 9.9 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 16-17 | 48.5 | 0.2 | -7.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 15-13 | 53.6 | 5.5 | 1.6 |  |
| follow_move+money_delta | close | pin $10-50k | 12-6 | 66.7 | 19.3 | 26.4 |  |
| follow_move+pin_move | close | pin $10-50k | 41-26 | 61.2 | 10.7 | 14.2 |  |
| follow_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| follow_move+pin_value | close | pin $10-50k | 13-8 | 61.9 | 13.1 | 16.8 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.3 | 25.9 |  |
| money_delta+pin_move | close | pin $10-50k | 11-8 | 57.9 | 10.3 | 9.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 8-2 | 80.0 | 33.5 | 51.3 |  |
| money_delta+pin_value | close | pin $10-50k | 5-9 | 35.7 | -11.8 | -33.0 |  |
| money_delta+rlm | close | pin $10-50k | 12-5 | 70.6 | 23.3 | 33.8 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 9-4 | 69.2 | 22.3 | 31.5 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 9-3 | 75.0 | 28.2 | 41.9 |  |
| money_moving+pin_rlm | close | pin $10-50k | 11-3 | 78.6 | 31.5 | 48.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 11-4 | 73.3 | 26.2 | 38.4 |  |
| pin_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_move+rlm | close | pin $10-50k | 19-14 | 57.6 | 9.6 | 9.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 16-12 | 57.1 | 9.3 | 8.5 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_rlm+pin_value | close | pin $10-50k | 4-2 | 66.7 | 21.6 | 24.1 |  |
| pin_rlm+rlm | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 8-4 | 66.7 | 19.9 | 26.0 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 11-5 | 68.8 | 21.5 | 29.8 |  |
| pin_value+rlm | close | pin $10-50k | 7-5 | 58.3 | 11.3 | 9.3 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 11.3 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 5-2 | 71.4 | 25.8 | 33.4 |  |
| rlm+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.3 | 25.9 |  |
| rlm+sharp_gap | close | pin $10-50k | 16-10 | 61.5 | 13.8 | 16.4 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 17.2 | 21.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 13-8 | 61.9 | 14.4 | 17.2 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 12-6 | 66.7 | 19.3 | 25.9 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 51.5 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 51.5 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 51.5 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 51.5 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 31-66-2 | 32.0 | -6.2 | -25.6 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 28-60-2 | 31.8 | -6.2 | -25.8 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| follow_move+sharp_gap | close | pin $50k+ | 54-62-3 | 46.6 | -1.9 | -10.8 |  |
| money_level+pin_value | close | pin $50k+ | 25-19-1 | 56.8 | 4.2 | 6.5 |  |
| rlm+rlm_quiet | close | pin $50k+ | 28-58-2 | 32.6 | -5.2 | -24.2 |  |
| rlm+rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| rlm+sharp_gap | close | pin $50k+ | 17-41-1 | 29.3 | -10.0 | -34.6 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-27 | 25.0 | -10.0 | -42.1 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-33-1 | 29.8 | -9.0 | -34.0 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.9 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 6-8 | 42.9 | -0.1 | -5.2 |  |
| follow_move+money_level | close | pin $50k+ | 71-44-2 | 61.7 | 0.8 | 0.5 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -14.2 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -8.2 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 1.9 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 15-15-1 | 50.0 | 3.1 | 1.7 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -15.2 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -15.2 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 68-53-3 | 56.2 | 0.3 | 0.8 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 4.6 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 2.2 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | 0.3 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 2.1 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.2 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 19-23-1 | 45.2 | 3.0 | -0.4 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.8 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.6 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.5 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -0.5 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 16-22 | 42.1 | 0.4 | 3.0 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 1.9 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 43-54-1 | 44.3 | -3.8 | -18.5 |  |
| pin_move+pin_value | close | pin $50k+ | 15-24-1 | 38.5 | -4.4 | -17.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 16.2 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -1.3 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 2.2 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 12-31-1 | 27.9 | -12.4 | -39.4 |  |
| follow_move+money_moving | close | pin $50k+ | 46-65-3 | 41.4 | -8.5 | -22.7 |  |
| follow_move+pin_rlm | close | pin $50k+ | 11-27 | 28.9 | -6.5 | -34.6 |  |
| money_delta+money_level | close | pin $50k+ | 9-10 | 47.4 | 9.0 | 7.5 |  |
| money_delta+money_moving | close | pin $50k+ | 36-50-2 | 41.9 | 1.3 | -5.4 |  |
| money_delta+pin_rlm | close | pin $50k+ | 11-20 | 35.5 | -1.5 | -12.2 |  |
| money_delta+rlm | close | pin $50k+ | 9-28-1 | 24.3 | -14.4 | -44.5 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 9-20 | 31.0 | -5.5 | -30.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 31-44-1 | 41.3 | 1.6 | -4.1 |  |
| money_level+money_moving | close | pin $50k+ | 61-50-1 | 55.0 | -2.7 | -4.4 |  |
| money_level+pin_rlm | close | pin $50k+ | 1-5 | 16.7 | -21.4 | -66.3 |  |
| money_level+rlm | close | pin $50k+ | 1-5 | 16.7 | -21.4 | -66.3 |  |
| money_level+rlm_ratio | close | pin $50k+ | 1-5 | 16.7 | -21.4 | -66.3 |  |
| money_moving+pin_rlm | close | pin $50k+ | 14-27 | 34.1 | -2.2 | -10.5 |  |
| money_moving+rlm | close | pin $50k+ | 13-42-2 | 23.6 | -15.1 | -44.9 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 11-27 | 28.9 | -7.3 | -33.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 71-90-2 | 44.1 | -2.5 | -9.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 11-27 | 28.9 | -6.5 | -34.6 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 11-27 | 28.9 | -6.5 | -34.6 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 15-34 | 30.6 | -4.7 | -20.4 |  |
| follow_move+pin_move | close | pin $50k+ | 80-78-2 | 50.6 | -0.2 | -7.0 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 23-45-1 | 33.8 | -4.9 | -22.3 |  |
| money_delta+pin_move | close | pin $50k+ | 16-26-1 | 38.1 | -3.4 | -22.6 |  |
| money_delta+pin_value | close | pin $50k+ | 3-6 | 33.3 | -2.0 | 11.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-22-1 | 21.4 | -16.5 | -51.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-36-2 | 21.7 | -16.6 | -49.0 |  |
| pin_move+pin_rlm | close | pin $50k+ | 12-31 | 27.9 | -8.4 | -41.5 |  |
| pin_move+rlm | close | pin $50k+ | 25-49-1 | 33.8 | -5.3 | -23.1 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -7.4 | -38.9 |  |
| pin_move+sharp_gap | close | pin $50k+ | 48-53-2 | 47.5 | 0.7 | -10.3 |  |
| pin_rlm+pin_value | close | pin $50k+ | 2-11 | 15.4 | -16.2 | -20.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-21 | 30.0 | -3.9 | -30.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -33.0 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 3-4 | 42.9 | -0.3 | -22.0 |  |
| money_level+pre_move | close | pin $50k+ | 2-1 | 66.7 | 23.3 | 23.4 |  |
| money_moving+pre_move | close | pin $50k+ | 4-3 | 57.1 | 10.0 | 5.8 |  |
| money_level+pin_move | close | pin $50k+ | 56-34-1 | 62.2 | 2.8 | 2.2 |  |
| pin_move+pre_move | close | pin $50k+ | 2-2 | 50.0 | 7.1 | -10.2 |  |
| pin_rlm+pre_move | close | pin $50k+ | 1-2 | 33.3 | -9.4 | -41.4 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -56.6 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 23.5 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 4-0 | 100.0 | 49.2 | 86.4 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.2 | -31.4 | 0.26 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.1 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.5 | -57.4 | 0.06 |
| pin_move | early | <10k bets | 66-65 | 50.4 | -2.7 | -5.5 | 0.66 |
| pin_move | early | pin $10-50k | 20-26 | 43.5 | -8.3 | -22.6 | 0.21 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.8 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 46-38 | 54.8 | 1.3 | 4.9 | 0.84 |
| money_delta | early | <10k bets | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| money_delta | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| pin_rlm | early | <10k bets | 9-15 | 37.5 | 7.6 | 11.1 | 0.08 |
| pin_rlm | early | pin $10-50k | 2-6 | 25.0 | -3.2 | -34.0 | 0.5 |
| pin_rlm | early | pin limit <$10k | 7-9 | 43.8 | 13.0 | 33.6 | -0.12 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.8 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -48.5 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 36-63-1 | 36.4 | 0.8 | -9.6 | -0.17 |
| pre_move | early | pin $10-50k | 9-17 | 34.6 | 2.2 | -13.9 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.2 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 23-39-1 | 37.1 | 0.5 | -4.7 | -0.04 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.6 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 37-39-1 | 48.7 | -2.4 | -6.6 | -0.12 |
| follow_move | early | pin $10-50k | 22-22 | 50.0 | -1.5 | -4.2 | 0.09 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.9 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-13-1 | 43.5 | -6.8 | -16.4 | -0.48 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -8.6 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.3 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -15.8 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.4 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.3 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.0 | -19.9 | -0.06 |
| money_level | early | <10k bets | 212-141-2 | 60.1 | 2.9 | 3.5 | -0.2 |
| money_level | early | pin $10-50k | 60-52 | 53.6 | -3.0 | -5.3 | -0.08 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -0.0 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 130-79-2 | 62.2 | 4.7 | 6.0 | -0.33 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 4.6 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.2 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 177-154-1 | 53.5 | 5.9 | 5.3 | 0.02 |
| sharp_gap | early | pin $10-50k | 52-54 | 49.1 | 1.2 | -4.3 | -0.34 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.2 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 107-87-1 | 55.2 | 7.7 | 9.6 | 0.11 |
| money_moving | early | <10k bets | 44-40 | 52.4 | 2.6 | -0.7 | -0.41 |
| money_moving | early | pin $10-50k | 18-14 | 56.2 | 6.7 | 11.4 | -0.12 |
| money_moving | early | pin limit <$10k | 22-23 | 48.9 | -1.5 | -10.8 | -0.58 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.9 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 18.9 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 97-106 | 47.8 | -0.5 | -6.9 | 0.2 |
| pin_value | early | pin $10-50k | 19-16 | 54.3 | 3.3 | 9.8 | 0.09 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.2 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 80-94 | 46.0 | -1.8 | -11.3 | 0.22 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.1 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 9.8 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -1.9 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 18.0 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 2.2 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 1.7 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.6 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 1.8 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.6 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -4.1 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.8 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 21.8 | 23.0 | 0.55 |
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
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -51.5 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.6 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 2.5 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.6 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -48.5 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -48.5 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.6 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 23-17-1 | 57.5 | 3.0 | 10.3 | -0.27 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 7.8 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 4.7 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 19-14 | 57.6 | 4.2 | 11.2 | 0.03 |
| money_level+money_moving | early | <10k bets | 24-19 | 55.8 | 1.2 | 1.0 | -0.72 |
| money_level+pin_value | early | <10k bets | 26-22 | 54.2 | 2.0 | 2.3 | -0.09 |
| money_level+sharp_gap | early | <10k bets | 119-74 | 61.7 | 7.7 | 12.5 | -0.11 |
| money_moving+pin_value | early | <10k bets | 9-8 | 52.9 | 3.6 | 0.4 | 0.06 |
| money_moving+sharp_gap | early | <10k bets | 22-20 | 52.4 | 4.7 | 3.6 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 28-32 | 46.7 | 0.2 | -6.3 | 0.35 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.5 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -28.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -28.2 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -8.6 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.2 | -31.4 | 0.26 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.0 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-16 | 44.8 | -3.3 | 0.7 | 0.75 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 7.1 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 7.1 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 37-24 | 60.7 | 9.0 | 21.4 | 0.31 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.4 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.9 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-7 | 41.7 | 3.6 | -12.3 | -0.97 |
| pre_move+sharp_gap | early | <10k bets | 36-63-1 | 36.4 | 0.8 | -9.6 | -0.17 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -7.3 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 46-28 | 62.2 | 1.8 | 4.5 | 0.47 |
| money_moving+pin_move | early | <10k bets | 6-7 | 46.2 | -10.5 | -19.9 | -0.19 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 5.1 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 1.9 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -28.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 9-15 | 37.5 | 7.6 | 11.1 | 0.08 |
| pin_rlm+sharp_gap | early | <10k bets | 9-15 | 37.5 | 7.6 | 11.1 | 0.08 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 1.6 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.1 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.0 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.3 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -6.6 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-15 | 21.1 | -14.4 | -42.6 | 0.94 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 15.9 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-8 | 33.3 | -4.6 | -20.8 | 0.56 |
| pin_rlm+pin_value | early | <10k bets | 1-5 | 16.7 | -11.6 | -11.7 | 0.8 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 71.8 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 67.0 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 71.8 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 2.2 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 14.0 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -11.7 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 23.3 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -8.1 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -8.1 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 6-5 | 54.5 | 22.6 | 59.8 | 0.57 |
| pin_move+pre_move | early | <10k bets | 6-5 | 54.5 | 22.6 | 59.8 | 0.57 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 26.4 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.1 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.6 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -56.6 | -100.0 | 0.0 |
| money_delta+money_moving | early | <10k bets | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| money_delta+pin_value | early | <10k bets | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | <10k bets | 0-1 | 0.0 | -43.4 | -100.0 | -2.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 4.5 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 35-32 | 52.2 | -1.1 | -2.8 | -0.32 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -5.1 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.5 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-17 | 34.6 | 2.2 | -13.9 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 8.6 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 7.2 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 12-11 | 52.2 | -2.7 | 0.6 | 0.0 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.5 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 20.1 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 12-9 | 57.1 | 3.1 | 9.4 | 0.12 |
| money_level+money_moving | early | pin $10-50k | 6-8 | 42.9 | -13.1 | -22.9 | -0.29 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 16.7 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 11.5 | 22.4 | 0.16 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 43.1 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -8.0 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.5 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.3 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.1 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.3 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -3.0 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.5 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 11.9 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.2 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -6.6 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.2 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.0 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.8 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.7 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 26.1 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | 0.3 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.8 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 21.8 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-6 | 25.0 | -3.2 | -34.0 | 0.5 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-6 | 25.0 | -3.2 | -34.0 | 0.5 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -9.2 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -1.1 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.8 | -17.6 | -0.86 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -6.6 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 5.0 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.5 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.3 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-3 | 0.0 | -28.2 | -100.0 | -0.43 |
| pin_move+pre_move | early | pin $10-50k | 0-3 | 0.0 | -28.2 | -100.0 | -0.43 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -33.3 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.6 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -28.2 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.9 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.6 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -56.6 | -100.0 | 0.0 |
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
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.7 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.8 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.4 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.2 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -28.2 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.8 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -71.8 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 15-15 | 50.0 | -1.4 | -5.5 | -0.18 |
| money_level+sharp_gap | early | pin limit <$10k | 72-38 | 65.5 | 11.1 | 18.4 | -0.15 |
| pin_value+sharp_gap | early | pin limit <$10k | 19-22 | 46.3 | 1.6 | -4.5 | 0.47 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.4 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.2 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -28.2 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -15.8 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.5 | -57.4 | 0.06 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.5 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-11 | 42.1 | -4.5 | 5.3 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.9 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 5.3 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 15-11 | 57.7 | 3.8 | 3.6 | -1.08 |
| pin_move+sharp_gap | early | pin limit <$10k | 28-12 | 70.0 | 18.0 | 43.9 | 0.77 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.5 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -14.2 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.9 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-3 | 40.0 | -3.0 | -24.4 | -1.82 |
| pre_move+sharp_gap | early | pin limit <$10k | 23-39-1 | 37.1 | 0.5 | -4.7 | -0.04 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -10.9 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 10-14 | 41.7 | -6.2 | -21.9 | -0.85 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 8.1 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | 1.8 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.2 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 7-9 | 43.8 | 13.0 | 33.6 | -0.12 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 7-9 | 43.8 | 13.0 | 33.6 | -0.12 |
| money_moving+pin_value | early | pin limit <$10k | 4-6 | 40.0 | -5.5 | -24.6 | -0.2 |
| pin_value+pre_move | early | pin limit <$10k | 4-12 | 25.0 | -10.8 | -31.8 | 0.92 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 33.4 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-6 | 14.3 | -27.7 | -73.3 | 0.57 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.4 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-4 | 20.0 | -8.2 | 6.0 | 0.1 |
| money_level+pin_move | early | pin limit <$10k | 32-13 | 71.1 | 9.6 | 17.6 | 0.59 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 6.1 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -17.4 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.6 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -28.3 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -28.3 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 6-2 | 75.0 | 41.7 | 119.8 | 0.95 |
| pin_move+pre_move | early | pin limit <$10k | 6-2 | 75.0 | 41.7 | 119.8 | 0.95 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | -0.0 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.8 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.4 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.6 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -30.8 | -60.0 | -0.47 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 71.8 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 71.8 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.6 | 92.6 | 0.5 |
| money_delta+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| money_delta+pin_value | early | pin limit <$10k | 1-1 | 50.0 | 6.6 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | pin limit <$10k | 0-1 | 0.0 | -43.4 | -100.0 | -2.0 |
