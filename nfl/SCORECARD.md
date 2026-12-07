# NFL scorecard

Generated 2026-12-07 02:29 UTC. 83 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 40 on or after it (forward).**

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
this sample ran **61.0% favourites** (n=82)
**53.0% overs** (n=83) and **72.3% moneyline favourites** (n=83) and **50.6% team-total overs** (n=166).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=40 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 3-6 | 33.3 | 46.4 | -13.1 | -3.07 | -34.2 | 0.17 | 33.3 | keep collecting (9/30) |
| pin_move | both | 21-18 | 53.8 | 52.5 | 1.4 | +4.47 | 11.5 | 0.65 | 51.3 | no edge shown yet |
| pin_rlm | both | 3-5 | 37.5 | 36.6 | 0.9 | +3.05 | 38.1 | -0.1 | 50.0 | keep collecting (8/30) |
| pre_move | both | 10-22 | 31.2 | 39.2 | -7.9 | -4.73 | -14.8 | -0.46 | 40.6 | DROP: below break-even |
| follow_move | both | 14-15-1 | 48.3 | 50.7 | -2.4 | -1.97 | -6.6 | -0.45 | 23.3 | keep collecting (29/30) |
| rlm | both | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | keep collecting (8/30) |
| rlm_ratio | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | both | 70-48-1 | 59.3 | 56.6 | 2.8 | +0.97 | 0.8 | -0.18 | 38.7 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 52-52 | 50.0 | 48.9 | 1.1 | +0.03 | 0.0 | 0.05 | 44.2 | no edge shown yet |
| money_moving | both | 7-4 | 63.6 | 51.9 | 11.8 | +2.36 | 21.5 | -0.57 | 36.4 | keep collecting (11/30) |
| pin_value | both | 30-33 | 47.6 | 49.2 | -1.5 | +0.63 | 1.0 | 0.52 | 44.4 | no edge shown yet |
| book_lag | both | 8-5 | 61.5 | 50.2 | 11.4 | +5.04 | 38.7 | -2.41 | 30.8 | keep collecting (13/30) |
| consensus_gap | both | 19-30-1 | 38.8 | 39.0 | -0.2 | +2.45 | 4.9 | 0.99 | 52.0 | DROP: below break-even |
| consensus_gap+money_level | both | 7-3-1 | 70.0 | 53.8 | 16.2 | +3.03 | 27.5 | 2.37 | 54.5 | keep collecting (10/30) |
| consensus_gap+pin_value | both | 7-7 | 50.0 | 43.3 | 6.7 | +6.7 | 47.8 | 1.48 | 42.9 | keep collecting (14/30) |
| consensus_gap+sharp_gap | both | 11-17 | 39.3 | 38.7 | 0.6 | +0.58 | 2.1 | 0.97 | 50.0 | keep collecting (28/30) |
| follow_move+rlm | both | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 3-6 | 33.3 | 46.4 | -13.1 | -3.07 | -34.2 | 0.17 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 9-7 | 56.2 | 54.3 | 1.9 | +0.79 | 4.9 | 0.12 | 31.2 | keep collecting (16/30) |
| money_level+sharp_gap | both | 33-23 | 58.9 | 55.1 | 3.9 | +3.71 | 6.6 | 0.0 | 46.4 | no edge shown yet |
| pin_value+sharp_gap | both | 10-12 | 45.5 | 48.0 | -2.5 | +0.13 | 0.6 | 0.2 | 40.9 | keep collecting (22/30) |
| rlm+rlm_quiet | both | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| money_level+pin_move | both | 14-12 | 53.8 | 57.4 | -3.6 | -2.68 | -10.3 | 0.27 | 46.2 | keep collecting (26/30) |
| pre_move+sharp_gap | both | 10-22 | 31.2 | 39.2 | -7.9 | -4.73 | -14.8 | -0.46 | 40.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 5-15 | 25.0 | 35.0 | -10.0 | -2.58 | -12.9 | -0.2 | 40.0 | keep collecting (20/30) |
| pin_value+pre_move | both | 2-6 | 25.0 | 39.2 | -14.2 | -0.87 | -10.8 | 0.49 | 50.0 | keep collecting (8/30) |
| follow_move+money_level | both | 9-7-1 | 56.2 | 53.2 | 3.0 | +1.28 | 7.5 | -0.62 | 23.5 | keep collecting (16/30) |
| follow_move+pin_move | both | 3-4 | 42.9 | 54.6 | -11.7 | -1.27 | -18.1 | -1.0 | 14.3 | keep collecting (7/30) |
| follow_move+sharp_gap | both | 5-5 | 50.0 | 53.8 | -3.8 | -0.33 | -3.3 | -0.6 | 30.0 | keep collecting (10/30) |
| pin_move+sharp_gap | both | 12-10 | 54.5 | 52.7 | 1.8 | +4.84 | 22.0 | 0.14 | 54.5 | keep collecting (22/30) |
| book_lag+money_level | both | 4-2 | 66.7 | 59.3 | 7.4 | +0.99 | 16.4 | -0.72 | 33.3 | keep collecting (6/30) |
| book_lag+pin_move | both | 3-0 | 100.0 | 59.3 | 40.7 | +2.12 | 70.6 | -0.17 | 66.7 | keep collecting (3/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 56.4 | -6.4 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 2-1 | 66.7 | 56.4 | 10.3 | +0.7 | 23.4 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 3-2 | 60.0 | 37.5 | 22.5 | +6.05 | 121.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_move+pre_move | both | 3-2 | 60.0 | 37.5 | 22.5 | +6.05 | 121.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | both | 3-5 | 37.5 | 36.6 | 0.9 | +3.05 | 38.1 | -0.1 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 3-5 | 37.5 | 36.6 | 0.9 | +3.05 | 38.1 | -0.1 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 2-5 | 28.6 | 35.0 | -6.4 | +2.1 | 30.0 | -0.26 | 42.9 | keep collecting (7/30) |
| pin_rlm+pin_value | both | 1-2 | 33.3 | 35.0 | -1.7 | +2.3 | 76.7 | 0.2 | 33.3 | keep collecting (3/30) |
| book_lag+consensus_gap | both | 3-2 | 60.0 | 39.3 | 20.7 | +3.8 | 76.0 | 0.14 | 60.0 | keep collecting (5/30) |
| book_lag+pre_move | both | 2-0 | 100.0 | 35.0 | 65.0 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 5-1 | 83.3 | 49.3 | 34.1 | +4.19 | 69.8 | -2.77 | 16.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 51.1 | 48.9 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 6-4 | 60.0 | 49.6 | 10.4 | +6.21 | 62.1 | 1.53 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_move | both | 4-4 | 50.0 | 44.1 | 5.9 | +6.36 | 79.5 | 3.55 | 87.5 | keep collecting (8/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 56.4 | 43.6 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 5-3 | 62.5 | 54.5 | 8.0 | +1.45 | 18.2 | -0.69 | 37.5 | keep collecting (8/30) |
| money_moving+sharp_gap | both | 5-3 | 62.5 | 54.5 | 8.0 | +1.5 | 18.8 | -1.0 | 25.0 | keep collecting (8/30) |
| follow_move+money_moving | both | 2-1 | 66.7 | 52.1 | 14.5 | +0.94 | 31.4 | 0.17 | 66.7 | keep collecting (3/30) |
| money_moving+pin_move | both | 1-1 | 50.0 | 54.5 | -4.5 | -0.14 | -6.9 | -0.5 | 50.0 | keep collecting (2/30) |
| money_moving+pin_value | both | 2-1 | 66.7 | 55.1 | 11.6 | +0.77 | 25.7 | -0.5 | 33.3 | keep collecting (3/30) |
| consensus_gap+money_moving | both | 1-1 | 50.0 | 45.7 | 4.3 | -0.14 | -6.9 | 0.35 | 50.0 | keep collecting (2/30) |
| money_moving+rlm | both | 1-0 | 100.0 | 43.6 | 56.4 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | both | 1-0 | 100.0 | 43.6 | 56.4 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 3-6 | 33.3 | 46.4 | -13.1 | -3.07 | -34.2 | 0.17 | 33.3 | keep collecting (9/30) |
| pin_move | moneyline | 9-6 | 60.0 | 55.0 | 5.0 | +5.68 | 37.9 | 1.6 | 66.7 | keep collecting (15/30) |
| pin_move | spread | 7-5 | 58.3 | 52.1 | 6.2 | +1.25 | 10.4 | -0.04 | 41.7 | keep collecting (12/30) |
| pin_move | total | 5-7 | 41.7 | 49.6 | -7.9 | -2.46 | -20.5 | 0.17 | 41.7 | keep collecting (12/30) |
| pin_rlm | moneyline | 2-5 | 28.6 | 35.0 | -6.4 | +2.1 | 30.0 | -0.26 | 42.9 | keep collecting (7/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 6-15 | 28.6 | 35.0 | -6.4 | -1.38 | -6.6 | -0.8 | 38.1 | keep collecting (21/30) |
| pre_move | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move | total | 4-6 | 40.0 | 47.5 | -7.5 | -2.35 | -23.5 | 0.3 | 50.0 | keep collecting (10/30) |
| follow_move | spread | 14-15-1 | 48.3 | 50.7 | -2.4 | -1.97 | -6.6 | -0.45 | 23.3 | keep collecting (29/30) |
| rlm | spread | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | keep collecting (8/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | moneyline | 28-12 | 70.0 | 64.2 | 5.8 | -0.99 | -2.5 | 0.08 | 45.0 | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 22-16-1 | 57.9 | 53.4 | 4.5 | +3.55 | 9.1 | -0.15 | 33.3 | no edge shown yet |
| money_level | total | 20-20 | 50.0 | 51.9 | -1.9 | -1.59 | -4.0 | -0.45 | 37.5 | no edge shown yet |
| sharp_gap | moneyline | 14-21 | 40.0 | 45.3 | -5.3 | -3.15 | -9.0 | 0.11 | 45.7 | no edge shown yet |
| sharp_gap | spread | 18-14 | 56.2 | 51.6 | 4.6 | +1.98 | 6.2 | -0.27 | 34.4 | no edge shown yet |
| sharp_gap | total | 20-17 | 54.1 | 49.9 | 4.1 | +1.2 | 3.2 | 0.27 | 51.4 | no edge shown yet |
| money_moving | moneyline | 0-1 | 0.0 | 35.0 | -35.0 | -1.0 | -100.0 | -1.3 | 0.0 | keep collecting (1/30) |
| money_moving | spread | 5-1 | 83.3 | 54.3 | 29.1 | +3.58 | 59.7 | 0.17 | 50.0 | keep collecting (6/30) |
| money_moving | total | 2-2 | 50.0 | 52.5 | -2.5 | -0.22 | -5.5 | -1.5 | 25.0 | keep collecting (4/30) |
| pin_value | moneyline | 3-5 | 37.5 | 35.0 | 2.5 | +5.3 | 66.2 | 2.28 | 50.0 | keep collecting (8/30) |
| pin_value | spread | 10-4 | 71.4 | 54.6 | 16.8 | +4.7 | 33.5 | 0.25 | 28.6 | keep collecting (14/30) |
| pin_value | total | 4-10 | 28.6 | 48.9 | -20.4 | -6.44 | -46.0 | 0.21 | 42.9 | keep collecting (14/30) |
| pin_value | tt_away | 3-5 | 37.5 | 50.6 | -13.1 | -2.71 | -33.9 | 0.38 | 50.0 | keep collecting (8/30) |
| pin_value | tt_home | 10-9 | 52.6 | 50.7 | 2.0 | -0.21 | -1.1 | 0.26 | 52.6 | keep collecting (19/30) |
| book_lag | moneyline | 4-4 | 50.0 | 46.2 | 3.8 | +2.53 | 31.6 | -3.98 | 25.0 | keep collecting (8/30) |
| book_lag | spread | 4-1 | 80.0 | 56.4 | 23.6 | +2.51 | 50.2 | 0.1 | 40.0 | keep collecting (5/30) |
| consensus_gap | moneyline | 12-28 | 30.0 | 35.7 | -5.7 | -1.45 | -3.6 | 1.17 | 52.5 | DROP: below break-even |
| consensus_gap | spread | 7-2-1 | 77.8 | 53.6 | 24.2 | +3.9 | 39.0 | 0.25 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | moneyline | 3-5 | 37.5 | 35.0 | 2.5 | +5.3 | 66.2 | 2.28 | 50.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 5-15 | 25.0 | 35.0 | -10.0 | -2.58 | -12.9 | -0.2 | 40.0 | keep collecting (20/30) |
| consensus_gap+sharp_gap | moneyline | 6-16 | 27.3 | 35.0 | -7.7 | -2.62 | -11.9 | 1.01 | 45.5 | keep collecting (22/30) |
| pin_value+pre_move | moneyline | 1-4 | 20.0 | 35.0 | -15.0 | +0.3 | 6.0 | 0.58 | 40.0 | keep collecting (5/30) |
| pin_value+sharp_gap | moneyline | 1-4 | 20.0 | 35.0 | -15.0 | +0.3 | 6.0 | 0.58 | 40.0 | keep collecting (5/30) |
| pre_move+sharp_gap | moneyline | 6-15 | 28.6 | 35.0 | -6.4 | -1.38 | -6.6 | -0.8 | 38.1 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 65.0 | -15.0 | -0.61 | -30.8 | -2.65 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 65.0 | 35.0 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 6-4 | 60.0 | 65.0 | -5.0 | -1.82 | -18.2 | 1.14 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | moneyline | 2-5 | 28.6 | 35.0 | -6.4 | +2.1 | 30.0 | -0.26 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 1-2 | 33.3 | 35.0 | -1.7 | +2.3 | 76.7 | 0.2 | 33.3 | keep collecting (3/30) |
| pin_rlm+pre_move | moneyline | 2-5 | 28.6 | 35.0 | -6.4 | +2.1 | 30.0 | -0.26 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 2-5 | 28.6 | 35.0 | -6.4 | +2.1 | 30.0 | -0.26 | 42.9 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 2-2 | 50.0 | 35.0 | 15.0 | +2.94 | 73.5 | -0.32 | 50.0 | keep collecting (4/30) |
| book_lag+pre_move | moneyline | 2-0 | 100.0 | 35.0 | 65.0 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | moneyline | 2-0 | 100.0 | 35.0 | 65.0 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| money_level+sharp_gap | moneyline | 8-5 | 61.5 | 62.7 | -1.2 | -0.77 | -5.9 | 0.55 | 53.8 | keep collecting (13/30) |
| pin_move+sharp_gap | moneyline | 5-5 | 50.0 | 53.0 | -3.0 | +3.57 | 35.7 | 0.46 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_move | moneyline | 3-3 | 50.0 | 40.0 | 10.0 | +6.5 | 108.3 | 4.23 | 83.3 | keep collecting (6/30) |
| pin_move+pin_rlm | moneyline | 2-2 | 50.0 | 35.0 | 15.0 | +5.1 | 127.5 | 1.3 | 75.0 | keep collecting (4/30) |
| pin_move+pre_move | moneyline | 2-2 | 50.0 | 35.0 | 15.0 | +5.1 | 127.5 | 1.3 | 75.0 | keep collecting (4/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 35.0 | 65.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.04 | -1.9 | 12.8 | 100.0 | keep collecting (2/30) |
| pin_move+pin_value | moneyline | 2-0 | 100.0 | 35.0 | 65.0 | +6.7 | 335.0 | 5.15 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | moneyline | 0-1 | 0.0 | 35.0 | -35.0 | -1.0 | -100.0 | -1.3 | 0.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| consensus_gap+money_level | spread | 6-2-1 | 75.0 | 54.8 | 20.2 | +3.06 | 34.0 | 0.06 | 44.4 | keep collecting (8/30) |
| consensus_gap+pin_value | spread | 4-2 | 66.7 | 54.3 | 12.4 | +1.4 | 23.3 | 0.42 | 33.3 | keep collecting (6/30) |
| consensus_gap+sharp_gap | spread | 5-1 | 83.3 | 52.1 | 31.2 | +3.2 | 53.4 | 0.83 | 66.7 | keep collecting (6/30) |
| follow_move+rlm | spread | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 3-6 | 33.3 | 46.4 | -13.1 | -3.07 | -34.2 | 0.17 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 9-3 | 75.0 | 55.3 | 19.7 | +4.79 | 39.9 | 0.42 | 33.3 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 13-8 | 61.9 | 54.0 | 7.9 | +3.52 | 16.8 | -0.19 | 38.1 | keep collecting (21/30) |
| pin_value+sharp_gap | spread | 7-3 | 70.0 | 53.8 | 16.2 | +3.09 | 30.9 | 0.15 | 30.0 | keep collecting (10/30) |
| rlm+rlm_quiet | spread | 3-5 | 37.5 | 45.2 | -7.7 | -2.07 | -25.9 | 0.12 | 25.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+money_level | spread | 9-7-1 | 56.2 | 53.2 | 3.0 | +1.28 | 7.5 | -0.62 | 23.5 | keep collecting (16/30) |
| follow_move+pin_move | spread | 3-4 | 42.9 | 54.6 | -11.7 | -1.27 | -18.1 | -1.0 | 14.3 | keep collecting (7/30) |
| follow_move+sharp_gap | spread | 5-5 | 50.0 | 53.8 | -3.8 | -0.33 | -3.3 | -0.6 | 30.0 | keep collecting (10/30) |
| money_level+pin_move | spread | 5-5 | 50.0 | 53.8 | -3.8 | -0.54 | -5.4 | -0.35 | 30.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 4-3 | 57.1 | 54.6 | 2.6 | +0.6 | 8.6 | -0.79 | 28.6 | keep collecting (7/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 56.4 | -6.4 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 2-1 | 66.7 | 56.4 | 10.3 | +0.7 | 23.4 | 0.33 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 3-1 | 75.0 | 56.4 | 18.6 | +1.6 | 40.0 | 0.25 | 50.0 | keep collecting (4/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 56.4 | 43.6 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 56.4 | 43.6 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 3-1 | 75.0 | 56.4 | 18.6 | +1.65 | 41.2 | -0.38 | 25.0 | keep collecting (4/30) |
| pin_move+pin_value | spread | 3-1 | 75.0 | 56.4 | 18.6 | +1.6 | 40.0 | 1.25 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 56.4 | -6.4 | -0.14 | -6.9 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 56.4 | 43.6 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 3-1 | 75.0 | 56.4 | 18.6 | +1.67 | 41.9 | 0.12 | 50.0 | keep collecting (4/30) |
| money_moving+sharp_gap | spread | 3-1 | 75.0 | 56.4 | 18.6 | +1.72 | 43.0 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+money_moving | spread | 2-1 | 66.7 | 52.1 | 14.5 | +0.94 | 31.4 | 0.17 | 66.7 | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 56.4 | 43.6 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 56.4 | 43.6 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 56.4 | 43.6 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| money_moving+pin_value | spread | 2-0 | 100.0 | 56.4 | 43.6 | +1.77 | 88.5 | 0.75 | 50.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 1-0 | 100.0 | 43.6 | 56.4 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_quiet | spread | 1-0 | 100.0 | 43.6 | 56.4 | +1.0 | 100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 3-3 | 50.0 | 50.8 | -0.8 | -0.32 | -5.4 | -0.17 | 50.0 | keep collecting (6/30) |
| pre_move+sharp_gap | total | 4-6 | 40.0 | 47.5 | -7.5 | -2.35 | -23.5 | 0.3 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 12-10 | 54.5 | 51.6 | 3.0 | +0.96 | 4.4 | -0.14 | 50.0 | keep collecting (22/30) |
| pin_value+pre_move | total | 1-1 | 50.0 | 47.5 | 2.5 | -0.17 | -8.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 2-5 | 28.6 | 48.9 | -20.4 | -3.26 | -46.5 | 0.0 | 57.1 | keep collecting (7/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-2 | 60.0 | 49.5 | 10.5 | +0.68 | 13.6 | 0.8 | 80.0 | keep collecting (5/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 1-3 | 25.0 | 50.0 | -25.0 | -2.09 | -52.3 | 0.0 | 25.0 | keep collecting (4/30) |
| money_level+pin_value | total | 0-4 | 0.0 | 51.2 | -51.2 | -4.0 | -100.0 | -0.75 | 25.0 | keep collecting (4/30) |
| money_level+money_moving | total | 2-2 | 50.0 | 52.5 | -2.5 | -0.22 | -5.5 | -1.5 | 25.0 | redundant -- identical record to money_moving alone, not independent confirmation |
| money_moving+pin_move | total | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_moving+pin_value | total | 0-1 | 0.0 | 52.5 | -52.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_moving+sharp_gap | total | 2-2 | 50.0 | 52.5 | -2.5 | -0.22 | -5.5 | -1.5 | 25.0 | redundant -- identical record to money_moving alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 21-26-1 | 44.7 | 43.5 | 1.2 | +0.39 | 0.8 |  |  | no edge shown yet |
| pin_move | both | 52-47 | 52.5 | 49.9 | 2.7 | +2.13 | 2.1 |  |  | no edge shown yet |
| money_delta | both | 17-24 | 41.5 | 45.8 | -4.4 | -3.99 | -9.7 |  |  | no edge shown yet |
| pin_rlm | both | 7-13 | 35.0 | 42.0 | -7.0 | -5.74 | -28.7 |  |  | keep collecting (20/30) |
| pre_move | both | 1-3 | 25.0 | 37.1 | -12.1 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 87-71-1 | 55.1 | 50.4 | 4.7 | +8.57 | 5.4 |  |  | no edge shown yet |
| rlm | both | 23-28-1 | 45.1 | 44.3 | 0.8 | +0.17 | 0.3 |  |  | no edge shown yet |
| rlm_ratio | both | 6-10 | 37.5 | 42.7 | -5.2 | -3.74 | -23.3 |  |  | keep collecting (16/30) |
| money_level | both | 71-47-1 | 60.2 | 55.5 | 4.7 | +5.15 | 4.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 46-61-1 | 43.0 | 48.7 | -5.7 | -15.41 | -14.3 |  |  | DROP: below break-even |
| money_moving | both | 53-57-1 | 48.2 | 50.9 | -2.8 | -8.44 | -7.6 |  |  | no edge shown yet |
| pin_value | both | 47-59 | 44.3 | 48.6 | -4.3 | -10.69 | -10.1 |  |  | DROP: below break-even |
| consensus_gap | both | 18-30-1 | 37.5 | 38.3 | -0.8 | +3.1 | 6.3 |  |  | DROP: below break-even |
| follow_move+money_level | both | 31-17 | 64.6 | 56.6 | 8.0 | +5.03 | 10.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_moving | both | 23-23-1 | 50.0 | 51.7 | -1.7 | -3.66 | -7.8 |  |  | no edge shown yet |
| money_level+money_moving | both | 32-24 | 57.1 | 56.2 | 0.9 | -0.12 | -0.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 8-15 | 34.8 | 46.5 | -11.8 | -7.89 | -34.3 |  |  | keep collecting (23/30) |
| money_moving+pin_move | both | 24-24 | 50.0 | 50.2 | -0.2 | -2.7 | -5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 30-38 | 44.1 | 49.9 | -5.8 | -8.44 | -12.4 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 27-30 | 47.4 | 48.9 | -1.5 | -5.71 | -10.0 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 6-12 | 33.3 | 36.2 | -2.9 | +0.39 | 2.2 |  |  | keep collecting (18/30) |
| consensus_gap+rlm | both | 5-11 | 31.2 | 35.0 | -3.7 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_quiet | both | 5-11 | 31.2 | 35.0 | -3.7 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | both | 1-5 | 16.7 | 35.0 | -18.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 7-21-1 | 25.0 | 37.6 | -12.6 | -8.65 | -29.8 |  |  | keep collecting (28/30) |
| follow_move+rlm | both | 23-28-1 | 45.1 | 44.3 | 0.8 | +0.17 | 0.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 21-26-1 | 44.7 | 43.5 | 1.2 | +0.39 | 0.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 6-10 | 37.5 | 42.7 | -5.2 | -3.74 | -23.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 26-26 | 50.0 | 50.0 | 0.0 | -2.67 | -5.1 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 21-26-1 | 44.7 | 43.5 | 1.2 | +0.39 | 0.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 6-10 | 37.5 | 42.7 | -5.2 | -3.74 | -23.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 11-16 | 40.7 | 46.5 | -5.7 | -5.07 | -18.8 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | both | 4-9 | 30.8 | 40.2 | -9.5 | -4.52 | -34.7 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | both | 9-14 | 39.1 | 45.1 | -6.0 | -4.85 | -21.1 |  |  | keep collecting (23/30) |
| rlm_ratio+sharp_gap | both | 6-10 | 37.5 | 42.7 | -5.2 | -3.74 | -23.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 47-38 | 55.3 | 50.4 | 4.9 | +6.61 | 7.8 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 6-9 | 40.0 | 43.2 | -3.2 | -2.74 | -18.2 |  |  | keep collecting (15/30) |
| money_moving+pin_rlm | both | 7-8 | 46.7 | 44.3 | 2.3 | -0.74 | -4.9 |  |  | keep collecting (15/30) |
| money_moving+rlm | both | 10-12-1 | 45.5 | 47.4 | -1.9 | -2.06 | -8.9 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | both | 8-10-1 | 44.4 | 45.9 | -1.4 | -1.84 | -9.7 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | both | 6-6 | 50.0 | 45.2 | 4.8 | +0.26 | 2.2 |  |  | keep collecting (12/30) |
| pin_move+pin_rlm | both | 7-13 | 35.0 | 42.0 | -7.0 | -5.74 | -28.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | both | 21-23 | 47.7 | 45.1 | 2.6 | +2.37 | 5.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 19-21 | 47.5 | 44.2 | 3.3 | +2.59 | 6.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 6-9 | 40.0 | 43.2 | -3.2 | -2.74 | -18.2 |  |  | keep collecting (15/30) |
| pin_rlm+rlm | both | 6-9 | 40.0 | 43.2 | -3.2 | -2.74 | -18.2 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | both | 4-8 | 33.3 | 40.7 | -7.3 | -3.52 | -29.3 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | both | 6-9 | 40.0 | 43.2 | -3.2 | -2.74 | -18.2 |  |  | keep collecting (15/30) |
| pin_rlm+sharp_gap | both | 7-13 | 35.0 | 42.0 | -7.0 | -5.74 | -28.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 26-14 | 65.0 | 55.7 | 9.3 | +5.12 | 12.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 26-25-1 | 51.0 | 54.2 | -3.2 | -2.12 | -4.1 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 5-13 | 27.8 | 37.4 | -9.6 | -2.37 | -13.2 |  |  | keep collecting (18/30) |
| pin_move+pin_value | both | 13-14 | 48.1 | 45.6 | 2.5 | +0.13 | 0.5 |  |  | keep collecting (27/30) |
| follow_move+money_delta | both | 7-8 | 46.7 | 49.1 | -2.5 | -0.79 | -5.3 |  |  | keep collecting (15/30) |
| money_delta+pin_move | both | 9-11 | 45.0 | 47.3 | -2.3 | -1.93 | -9.6 |  |  | keep collecting (20/30) |
| money_delta+rlm | both | 7-8 | 46.7 | 49.1 | -2.5 | -0.79 | -5.3 |  |  | keep collecting (15/30) |
| money_delta+rlm_quiet | both | 6-6 | 50.0 | 47.4 | 2.6 | +0.34 | 2.9 |  |  | keep collecting (12/30) |
| money_delta+sharp_gap | both | 12-15 | 44.4 | 45.7 | -1.2 | +0.46 | 1.7 |  |  | keep collecting (27/30) |
| consensus_gap+money_delta | both | 4-3 | 57.1 | 35.0 | 22.1 | +4.93 | 70.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | both | 5-12 | 29.4 | 38.0 | -8.6 | -0.27 | -1.6 |  |  | keep collecting (17/30) |
| consensus_gap+pin_rlm | both | 1-7 | 12.5 | 35.0 | -22.5 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| consensus_gap+pin_value | both | 7-12 | 36.8 | 40.6 | -3.8 | +1.57 | 8.2 |  |  | keep collecting (19/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 35.0 | -35.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 14-18 | 43.8 | 46.1 | -2.4 | -0.68 | -2.1 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 5-5 | 50.0 | 43.9 | 6.1 | +0.48 | 4.8 |  |  | keep collecting (10/30) |
| money_delta+pin_value | both | 2-4 | 33.3 | 46.3 | -12.9 | -2.23 | -37.1 |  |  | keep collecting (6/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 9-13 | 40.9 | 46.5 | -5.6 | -2.21 | -10.0 |  |  | keep collecting (22/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-5 | 16.7 | 38.5 | -21.8 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 35.0 | -35.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 37.1 | -12.1 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 16-12 | 57.1 | 50.9 | 6.3 | +2.22 | 7.9 |  |  | keep collecting (28/30) |
| consensus_gap+money_level | both | 8-5-1 | 61.5 | 47.2 | 14.3 | +4.37 | 31.2 |  |  | keep collecting (13/30) |
| follow_move+pin_value | both | 11-9 | 55.0 | 46.6 | 8.4 | +3.33 | 16.7 |  |  | keep collecting (20/30) |
| pin_value+rlm | both | 4-5 | 44.4 | 40.6 | 3.9 | +1.26 | 14.0 |  |  | keep collecting (9/30) |
| pin_value+rlm_quiet | both | 4-5 | 44.4 | 40.6 | 3.9 | +1.26 | 14.0 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | both | 4-3 | 57.1 | 46.5 | 10.6 | +1.48 | 21.2 |  |  | keep collecting (7/30) |
| pin_value+rlm_ratio | both | 1-2 | 33.3 | 39.2 | -5.8 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_delta+money_level | both | 3-0 | 100.0 | 39.2 | 60.8 | +4.63 | 154.3 |  |  | keep collecting (3/30) |
| money_level+pin_rlm | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 5-12 | 29.4 | 36.8 | -7.4 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| rlm_quiet | spread | 5-11-1 | 31.2 | 46.8 | -15.5 | -6.2 | -36.4 |  |  | keep collecting (16/30) |
| rlm_quiet | total | 11-3 | 78.6 | 47.9 | 30.7 | +7.09 | 50.6 |  |  | keep collecting (14/30) |
| pin_move | moneyline | 12-20 | 37.5 | 50.0 | -12.5 | -7.38 | -23.1 |  |  | DROP: below break-even |
| pin_move | spread | 12-20 | 37.5 | 50.0 | -12.5 | -8.85 | -27.6 |  |  | DROP: below break-even |
| pin_move | total | 28-6 | 82.4 | 49.7 | 32.6 | +19.35 | 56.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_home | 0-1 | 0.0 | 47.5 | -47.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 4-5 | 44.4 | 41.7 | 2.8 | +2.93 | 32.6 |  |  | keep collecting (9/30) |
| money_delta | spread | 6-7 | 46.2 | 45.6 | 0.6 | -1.33 | -10.2 |  |  | keep collecting (13/30) |
| money_delta | total | 7-12 | 36.8 | 48.0 | -11.2 | -5.6 | -29.5 |  |  | keep collecting (19/30) |
| pin_rlm | moneyline | 1-8 | 11.1 | 38.3 | -27.2 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| pin_rlm | spread | 2-5 | 28.6 | 43.6 | -15.0 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| pin_rlm | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| pre_move | moneyline | 0-3 | 0.0 | 35.0 | -35.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 43.6 | 56.4 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 16-21 | 43.2 | 51.2 | -8.0 | -5.58 | -15.1 |  |  | no edge shown yet |
| follow_move | spread | 15-21-1 | 41.7 | 51.1 | -9.4 | -7.04 | -19.0 |  |  | no edge shown yet |
| follow_move | total | 25-6 | 80.6 | 49.6 | 31.0 | +16.75 | 54.0 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 16-9 | 64.0 | 49.5 | 14.5 | +5.26 | 21.1 |  |  | keep collecting (25/30) |
| follow_move | tt_home | 15-14 | 51.7 | 49.9 | 1.8 | -0.82 | -2.8 |  |  | keep collecting (29/30) |
| rlm | moneyline | 5-13 | 27.8 | 38.3 | -10.6 | -1.5 | -8.3 |  |  | keep collecting (18/30) |
| rlm | spread | 5-12-1 | 29.4 | 47.4 | -17.9 | -7.2 | -40.0 |  |  | keep collecting (17/30) |
| rlm | total | 13-3 | 81.2 | 47.8 | 33.4 | +8.87 | 55.4 |  |  | keep collecting (16/30) |
| rlm_ratio | moneyline | 1-6 | 14.3 | 39.3 | -25.0 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | keep collecting (4/30) |
| money_level | moneyline | 29-11 | 72.5 | 61.2 | 11.3 | +3.39 | 8.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 20-18-1 | 52.6 | 53.4 | -0.7 | -0.18 | -0.5 |  |  | no edge shown yet |
| money_level | total | 22-18 | 55.0 | 51.6 | 3.4 | +1.94 | 4.8 |  |  | no edge shown yet |
| sharp_gap | moneyline | 11-25 | 30.6 | 45.0 | -14.4 | -11.66 | -32.4 |  |  | DROP: below break-even |
| sharp_gap | spread | 15-20-1 | 42.9 | 51.3 | -8.4 | -6.09 | -16.9 |  |  | no edge shown yet |
| sharp_gap | total | 20-16 | 55.6 | 50.0 | 5.6 | +2.35 | 6.5 |  |  | no edge shown yet |
| money_moving | moneyline | 19-18 | 51.4 | 53.6 | -2.3 | -0.49 | -1.3 |  |  | no edge shown yet |
| money_moving | spread | 14-21-1 | 40.0 | 49.1 | -9.1 | -7.99 | -22.2 |  |  | no edge shown yet |
| money_moving | total | 20-18 | 52.6 | 50.0 | 2.6 | +0.05 | 0.1 |  |  | no edge shown yet |
| pin_value | moneyline | 4-10 | 28.6 | 35.0 | -6.4 | +0.97 | 6.9 |  |  | keep collecting (14/30) |
| pin_value | spread | 10-8 | 55.6 | 51.4 | 4.1 | +0.8 | 4.4 |  |  | keep collecting (18/30) |
| pin_value | total | 11-9 | 55.0 | 50.5 | 4.5 | +0.64 | 3.2 |  |  | keep collecting (20/30) |
| pin_value | tt_away | 8-18 | 30.8 | 50.4 | -19.6 | -10.83 | -41.6 |  |  | keep collecting (26/30) |
| pin_value | tt_home | 14-14 | 50.0 | 50.5 | -0.5 | -2.27 | -8.1 |  |  | keep collecting (28/30) |
| consensus_gap | moneyline | 14-26 | 35.0 | 35.0 | 0.0 | +3.63 | 9.1 |  |  | DROP: below break-even |
| consensus_gap | spread | 4-4-1 | 50.0 | 54.8 | -4.8 | -0.53 | -5.9 |  |  | keep collecting (8/30) |
| consensus_gap+follow_move | moneyline | 5-12 | 29.4 | 35.0 | -5.6 | -0.5 | -2.9 |  |  | keep collecting (17/30) |
| consensus_gap+rlm | moneyline | 5-11 | 31.2 | 35.0 | -3.7 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_quiet | moneyline | 5-11 | 31.2 | 35.0 | -3.7 | +0.5 | 3.1 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 6-18 | 25.0 | 35.0 | -10.0 | -6.54 | -27.2 |  |  | keep collecting (24/30) |
| follow_move+rlm | moneyline | 5-13 | 27.8 | 38.3 | -10.6 | -1.5 | -8.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 5-12 | 29.4 | 36.8 | -7.4 | -0.5 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 1-6 | 14.3 | 39.3 | -25.0 | -4.28 | -61.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 3-9 | 25.0 | 47.5 | -22.5 | -6.68 | -55.7 |  |  | keep collecting (12/30) |
| money_level+money_moving | moneyline | 16-8 | 66.7 | 61.3 | 5.4 | +1.54 | 6.4 |  |  | keep collecting (24/30) |
| rlm+rlm_quiet | moneyline | 5-12 | 29.4 | 36.8 | -7.4 | -0.5 | -2.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 1-6 | 14.3 | 39.3 | -25.0 | -4.28 | -61.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 1-7 | 12.5 | 42.5 | -30.0 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | moneyline | 1-6 | 14.3 | 39.3 | -25.0 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| rlm_ratio+sharp_gap | moneyline | 1-6 | 14.3 | 39.3 | -25.0 | -4.28 | -61.1 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 4-12 | 25.0 | 35.0 | -10.0 | -2.26 | -14.1 |  |  | keep collecting (16/30) |
| follow_move+pin_move | moneyline | 12-16 | 42.9 | 51.1 | -8.2 | -3.38 | -12.1 |  |  | keep collecting (28/30) |
| money_level+sharp_gap | moneyline | 7-6 | 53.8 | 58.1 | -4.2 | -0.36 | -2.8 |  |  | keep collecting (13/30) |
| money_moving+sharp_gap | moneyline | 8-15 | 34.8 | 49.3 | -14.6 | -5.52 | -24.0 |  |  | keep collecting (23/30) |
| pin_move+rlm | moneyline | 4-10 | 28.6 | 39.3 | -10.7 | -0.26 | -1.9 |  |  | keep collecting (14/30) |
| pin_move+rlm_quiet | moneyline | 4-9 | 30.8 | 37.3 | -6.5 | +0.74 | 5.7 |  |  | keep collecting (13/30) |
| consensus_gap+money_delta | moneyline | 4-3 | 57.1 | 35.0 | 22.1 | +4.93 | 70.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 5-9 | 35.7 | 35.0 | 0.7 | +2.73 | 19.5 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | moneyline | 1-7 | 12.5 | 35.0 | -22.5 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| consensus_gap+pin_value | moneyline | 4-10 | 28.6 | 35.0 | -6.4 | +0.97 | 6.9 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 35.0 | -35.0 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 4-4 | 50.0 | 42.5 | 7.5 | +3.93 | 49.1 |  |  | keep collecting (8/30) |
| money_delta+pin_move | moneyline | 1-4 | 20.0 | 47.0 | -27.0 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_delta+pin_rlm | moneyline | 1-3 | 25.0 | 42.5 | -17.5 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_delta+pin_value | moneyline | 0-1 | 0.0 | 35.0 | -35.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 4-5 | 44.4 | 41.7 | 2.8 | +2.93 | 32.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 4-9 | 30.8 | 53.5 | -22.7 | -5.91 | -45.4 |  |  | keep collecting (13/30) |
| money_moving+pin_rlm | moneyline | 1-3 | 25.0 | 42.5 | -17.5 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_moving+pin_value | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -1.2 | -20.0 |  |  | keep collecting (6/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 1-8 | 11.1 | 38.3 | -27.2 | -6.28 | -69.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | moneyline | 1-7 | 12.5 | 35.0 | -22.5 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 3-11 | 21.4 | 45.7 | -24.3 | -8.68 | -62.0 |  |  | keep collecting (14/30) |
| pin_rlm+pin_value | moneyline | 0-4 | 0.0 | 35.0 | -35.0 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 1-8 | 11.1 | 38.3 | -27.2 | -6.28 | -69.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 35.0 | -35.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-7 | 0.0 | 35.0 | -35.0 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 35.0 | -35.0 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 11-6 | 64.7 | 63.2 | 1.5 | -2.08 | -12.2 |  |  | keep collecting (17/30) |
| follow_move+money_moving | moneyline | 6-8 | 42.9 | 56.4 | -13.6 | -4.19 | -29.9 |  |  | keep collecting (14/30) |
| money_level+pin_move | moneyline | 8-5 | 61.5 | 62.7 | -1.2 | -2.12 | -16.3 |  |  | keep collecting (13/30) |
| consensus_gap+money_level | moneyline | 4-1 | 80.0 | 35.0 | 45.0 | +4.9 | 98.0 |  |  | keep collecting (5/30) |
| follow_move+pin_value | moneyline | 1-5 | 16.7 | 35.0 | -18.3 | -1.4 | -23.3 |  |  | keep collecting (6/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 35.0 | 15.0 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-4 | 20.0 | 35.0 | -15.0 | -0.4 | -8.0 |  |  | keep collecting (5/30) |
| pin_value+rlm_quiet | moneyline | 1-4 | 20.0 | 35.0 | -15.0 | -0.4 | -8.0 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | moneyline | 1-5 | 16.7 | 40.0 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_move+rlm_ratio | moneyline | 1-5 | 16.7 | 40.0 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_rlm+rlm | moneyline | 1-5 | 16.7 | 40.0 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | moneyline | 1-4 | 20.0 | 35.0 | -15.0 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | moneyline | 1-5 | 16.7 | 40.0 | -23.3 | -3.28 | -54.7 |  |  | keep collecting (6/30) |
| money_moving+rlm | moneyline | 1-4 | 20.0 | 47.0 | -27.0 | -2.28 | -45.6 |  |  | keep collecting (5/30) |
| money_moving+rlm_quiet | moneyline | 1-3 | 25.0 | 42.5 | -17.5 | -1.28 | -32.0 |  |  | keep collecting (4/30) |
| money_moving+rlm_ratio | moneyline | 1-2 | 33.3 | 45.0 | -11.7 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| pin_value+rlm_ratio | moneyline | 0-2 | 0.0 | 35.0 | -35.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 1-2 | 33.3 | 55.0 | -21.7 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| money_delta+rlm | moneyline | 1-2 | 33.3 | 55.0 | -21.7 | -0.28 | -9.3 |  |  | keep collecting (3/30) |
| money_delta+rlm_ratio | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | +0.72 | 36.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | moneyline | 2-0 | 100.0 | 35.0 | 65.0 | +3.76 | 188.0 |  |  | keep collecting (2/30) |
| money_delta+rlm_quiet | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | +0.72 | 36.0 |  |  | keep collecting (2/30) |
| follow_move+money_level | spread | 7-8 | 46.7 | 54.7 | -8.0 | -1.64 | -10.9 |  |  | keep collecting (15/30) |
| follow_move+money_moving | spread | 7-13-1 | 35.0 | 50.0 | -15.0 | -6.52 | -31.0 |  |  | keep collecting (20/30) |
| money_level+money_moving | spread | 6-9 | 40.0 | 53.0 | -13.0 | -3.61 | -24.1 |  |  | keep collecting (15/30) |
| pin_value+sharp_gap | spread | 4-4 | 50.0 | 53.2 | -3.2 | -0.45 | -5.6 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 11-16 | 40.7 | 50.7 | -10.0 | -5.85 | -21.7 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| follow_move+rlm | spread | 5-12-1 | 29.4 | 47.4 | -17.9 | -7.2 | -40.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 5-11-1 | 31.2 | 46.8 | -15.5 | -6.2 | -36.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 9-13 | 40.9 | 51.7 | -10.8 | -4.69 | -21.3 |  |  | keep collecting (22/30) |
| money_moving+pin_move | spread | 6-12 | 33.3 | 48.6 | -15.2 | -6.35 | -35.3 |  |  | keep collecting (18/30) |
| money_moving+pin_rlm | spread | 2-5 | 28.6 | 43.6 | -15.0 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 2-8-1 | 20.0 | 47.4 | -27.4 | -6.1 | -55.4 |  |  | keep collecting (10/30) |
| money_moving+rlm_quiet | spread | 2-7-1 | 22.2 | 46.4 | -24.2 | -5.1 | -51.0 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 10-15 | 40.0 | 50.3 | -10.3 | -5.76 | -23.0 |  |  | keep collecting (25/30) |
| pin_move+pin_rlm | spread | 2-5 | 28.6 | 43.6 | -15.0 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 4-11 | 26.7 | 47.9 | -21.2 | -7.24 | -48.2 |  |  | keep collecting (15/30) |
| pin_move+rlm_quiet | spread | 4-10 | 28.6 | 47.3 | -18.7 | -6.24 | -44.5 |  |  | keep collecting (14/30) |
| pin_move+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 9-14 | 39.1 | 50.3 | -11.1 | -5.6 | -24.3 |  |  | keep collecting (23/30) |
| pin_rlm+rlm | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 2-5 | 28.6 | 43.6 | -15.0 | -3.05 | -43.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 5-11-1 | 31.2 | 46.8 | -15.5 | -6.2 | -36.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-7 | 30.0 | 48.7 | -18.7 | -4.14 | -41.4 |  |  | keep collecting (10/30) |
| rlm_quiet+rlm_ratio | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 3-6 | 33.3 | 47.9 | -14.5 | -3.14 | -34.9 |  |  | keep collecting (9/30) |
| rlm_ratio+sharp_gap | spread | 1-4 | 20.0 | 43.6 | -23.6 | -3.05 | -61.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 7-11-1 | 38.9 | 54.3 | -15.4 | -4.72 | -24.8 |  |  | keep collecting (18/30) |
| pin_move+pin_value | spread | 2-4 | 33.3 | 50.0 | -16.7 | -2.27 | -37.9 |  |  | keep collecting (6/30) |
| money_level+pin_value | spread | 9-6 | 60.0 | 52.1 | 7.9 | +1.85 | 12.3 |  |  | keep collecting (15/30) |
| money_moving+pin_value | spread | 2-3 | 40.0 | 51.3 | -11.3 | -1.3 | -25.9 |  |  | keep collecting (5/30) |
| money_level+pin_move | spread | 5-6 | 45.5 | 54.1 | -8.6 | -1.47 | -13.4 |  |  | keep collecting (11/30) |
| consensus_gap+money_level | spread | 4-4-1 | 50.0 | 54.8 | -4.8 | -0.53 | -5.9 |  |  | redundant -- identical record to consensus_gap alone, not independent confirmation |
| consensus_gap+money_moving | spread | 0-3 | 0.0 | 52.1 | -52.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 43.6 | 56.4 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 3-2 | 60.0 | 56.4 | 3.6 | +0.6 | 11.9 |  |  | keep collecting (5/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 53.2 | -28.2 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 4-6 | 40.0 | 46.2 | -6.2 | -2.11 | -21.1 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | spread | 3-4 | 42.9 | 47.3 | -4.4 | -1.1 | -15.8 |  |  | keep collecting (7/30) |
| follow_move+money_delta | spread | 1-5 | 16.7 | 47.9 | -31.2 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+pin_move | spread | 2-5 | 28.6 | 47.3 | -18.7 | -3.05 | -43.5 |  |  | keep collecting (7/30) |
| money_delta+rlm | spread | 1-5 | 16.7 | 47.9 | -31.2 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | spread | 1-4 | 20.0 | 46.2 | -26.2 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| money_delta+pin_rlm | spread | 2-2 | 50.0 | 43.6 | 6.4 | -0.05 | -1.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_ratio | spread | 1-2 | 33.3 | 43.6 | -10.3 | -1.05 | -34.9 |  |  | keep collecting (3/30) |
| follow_move+pin_value | spread | 2-1 | 66.7 | 56.4 | 10.3 | +0.73 | 24.2 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | spread | 1-0 | 100.0 | 56.4 | 43.6 | +0.89 | 89.3 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 56.4 | -6.4 | -0.11 | -5.3 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 43.6 | -43.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 14-3 | 82.4 | 49.6 | 32.8 | +9.56 | 56.2 |  |  | keep collecting (17/30) |
| money_moving+sharp_gap | total | 12-8 | 60.0 | 50.0 | 10.0 | +2.84 | 14.2 |  |  | keep collecting (20/30) |
| pin_move+sharp_gap | total | 15-5 | 75.0 | 49.5 | 25.5 | +8.57 | 42.8 |  |  | keep collecting (20/30) |
| follow_move+money_level | total | 13-3 | 81.2 | 51.3 | 30.0 | +8.75 | 54.7 |  |  | keep collecting (16/30) |
| follow_move+pin_move | total | 24-5 | 82.8 | 49.6 | 33.2 | +16.84 | 58.1 |  |  | keep collecting (29/30) |
| follow_move+sharp_gap | total | 14-4 | 77.8 | 49.4 | 28.3 | +8.7 | 48.3 |  |  | keep collecting (18/30) |
| money_level+pin_move | total | 13-3 | 81.2 | 51.3 | 30.0 | +8.71 | 54.4 |  |  | keep collecting (16/30) |
| money_level+sharp_gap | total | 12-8 | 60.0 | 51.5 | 8.5 | +2.96 | 14.8 |  |  | keep collecting (20/30) |
| follow_move+money_delta | total | 5-1 | 83.3 | 47.5 | 35.8 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| follow_move+rlm | total | 13-3 | 81.2 | 47.8 | 33.4 | +8.87 | 55.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 11-3 | 78.6 | 47.9 | 30.7 | +7.09 | 50.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 6-2 | 75.0 | 47.5 | 27.5 | +3.4 | 42.5 |  |  | keep collecting (8/30) |
| money_delta+rlm | total | 5-1 | 83.3 | 47.5 | 35.8 | +3.54 | 59.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | total | 4-1 | 80.0 | 47.5 | 32.5 | +2.67 | 53.4 |  |  | keep collecting (5/30) |
| money_delta+sharp_gap | total | 5-6 | 45.5 | 48.0 | -2.5 | -1.37 | -12.4 |  |  | keep collecting (11/30) |
| money_level+money_moving | total | 10-7 | 58.8 | 51.9 | 6.9 | +1.96 | 11.5 |  |  | keep collecting (17/30) |
| pin_move+rlm | total | 13-2 | 86.7 | 47.8 | 38.8 | +9.87 | 65.8 |  |  | keep collecting (15/30) |
| pin_move+rlm_quiet | total | 11-2 | 84.6 | 47.9 | 36.7 | +8.09 | 62.2 |  |  | keep collecting (13/30) |
| rlm+rlm_quiet | total | 11-3 | 78.6 | 47.9 | 30.7 | +7.09 | 50.6 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 7-2 | 77.8 | 47.5 | 30.3 | +4.35 | 48.4 |  |  | keep collecting (9/30) |
| rlm_quiet+sharp_gap | total | 5-2 | 71.4 | 47.5 | 23.9 | +2.57 | 36.8 |  |  | keep collecting (7/30) |
| money_level+pin_value | total | 6-5 | 54.5 | 52.0 | 2.5 | +0.25 | 2.3 |  |  | keep collecting (11/30) |
| money_moving+pin_value | total | 6-5 | 54.5 | 50.7 | 3.9 | +0.29 | 2.6 |  |  | keep collecting (11/30) |
| pin_move+pin_value | total | 10-3 | 76.9 | 50.2 | 26.7 | +5.81 | 44.7 |  |  | keep collecting (13/30) |
| pin_value+sharp_gap | total | 4-4 | 50.0 | 50.0 | 0.0 | -0.44 | -5.5 |  |  | keep collecting (8/30) |
| follow_move+money_moving | total | 10-2 | 83.3 | 49.2 | 34.2 | +7.05 | 58.7 |  |  | keep collecting (12/30) |
| money_delta+money_moving | total | 6-8 | 42.9 | 48.2 | -5.4 | -2.51 | -17.9 |  |  | keep collecting (14/30) |
| money_moving+rlm | total | 7-0 | 100.0 | 47.5 | 52.5 | +6.32 | 90.3 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | total | 5-0 | 100.0 | 47.5 | 52.5 | +4.54 | 90.8 |  |  | keep collecting (5/30) |
| follow_move+pin_value | total | 7-3 | 70.0 | 50.0 | 20.0 | +3.21 | 32.1 |  |  | keep collecting (10/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 47.5 | 27.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 47.5 | 27.5 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 2-3 | 40.0 | 48.5 | -8.5 | -1.23 | -24.6 |  |  | keep collecting (5/30) |
| follow_move+pin_rlm | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_rlm+rlm | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 2-0 | 100.0 | 47.5 | 52.5 | +1.81 | 90.6 |  |  | keep collecting (2/30) |
| pin_rlm+rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| rlm+rlm_ratio | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 2-0 | 100.0 | 47.5 | 52.5 | +1.81 | 90.6 |  |  | keep collecting (2/30) |
| rlm_ratio+sharp_gap | total | 4-0 | 100.0 | 47.5 | 52.5 | +3.59 | 89.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 2-0 | 100.0 | 47.5 | 52.5 | +1.81 | 90.6 |  |  | keep collecting (2/30) |
| money_delta+rlm_ratio | total | 2-0 | 100.0 | 47.5 | 52.5 | +1.81 | 90.6 |  |  | keep collecting (2/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 47.5 | 52.5 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 47.5 | -47.5 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 52.5 | 47.5 | +0.8 | 80.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 5-12 | 29.4 | 46.1 | -16.7 | -7.41 | -43.6 | 0.12 | 29.4 | keep collecting (17/30) |
| pin_move | both | 35-33 | 51.5 | 55.9 | -4.4 | -1.1 | -1.6 | 0.82 | 52.9 | no edge shown yet |
| pin_rlm | both | 4-9 | 30.8 | 29.2 | 1.6 | +0.13 | 1.0 | -0.37 | 61.5 | keep collecting (13/30) |
| pre_move | both | 18-38 | 32.1 | 34.9 | -2.7 | -11.33 | -20.2 | -0.38 | 42.9 | DROP: below break-even |
| follow_move | both | 27-28-1 | 49.1 | 52.4 | -3.4 | -3.52 | -6.3 | -0.27 | 23.2 | no edge shown yet |
| rlm | both | 4-11 | 26.7 | 44.1 | -17.5 | -7.24 | -48.3 | 0.1 | 26.7 | keep collecting (15/30) |
| rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | both | 140-81-1 | 63.3 | 59.0 | 4.3 | +18.48 | 8.3 | -0.25 | 32.9 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 112-93 | 54.6 | 49.2 | 5.5 | +11.01 | 5.4 | 0.05 | 39.5 | no edge shown yet |
| money_moving | both | 22-13 | 62.9 | 52.1 | 10.7 | +5.75 | 16.4 | -0.2 | 34.3 | no edge shown yet |
| pin_value | both | 64-58 | 52.5 | 48.7 | 3.8 | +5.15 | 4.2 | 0.35 | 37.7 | no edge shown yet |
| book_lag | both | 10-8 | 55.6 | 48.7 | 6.9 | +3.99 | 22.1 | -1.53 | 44.4 | keep collecting (18/30) |
| consensus_gap | both | 36-61-1 | 37.1 | 34.6 | 2.5 | -10.14 | -10.3 | 0.56 | 52.0 | DROP: below break-even |
| follow_move+rlm | both | 4-11 | 26.7 | 44.1 | -17.5 | -7.24 | -48.3 | 0.1 | 26.7 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 5-12 | 29.4 | 46.1 | -16.7 | -7.41 | -43.6 | 0.12 | 29.4 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 16-11 | 59.3 | 55.3 | 4.0 | +3.73 | 13.8 | -0.07 | 25.9 | keep collecting (27/30) |
| rlm+rlm_quiet | both | 4-11 | 26.7 | 44.1 | -17.5 | -7.24 | -48.3 | 0.1 | 26.7 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 20-10 | 66.7 | 56.0 | 10.7 | +7.6 | 25.3 | 0.05 | 26.7 | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | both | 79-43 | 64.8 | 56.9 | 7.9 | +20.1 | 16.5 | -0.12 | 35.2 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 24-17 | 58.5 | 47.9 | 10.6 | +7.56 | 18.4 | 0.37 | 39.0 | no edge shown yet |
| consensus_gap+pin_value | both | 11-14 | 44.0 | 40.2 | 3.8 | +3.04 | 12.2 | 1.28 | 52.0 | keep collecting (25/30) |
| money_level+pre_move | both | 2-4 | 33.3 | 42.1 | -8.8 | -2.22 | -37.0 | -1.6 | 16.7 | keep collecting (6/30) |
| pre_move+sharp_gap | both | 18-38 | 32.1 | 34.9 | -2.7 | -11.33 | -20.2 | -0.38 | 42.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 7-2 | 77.8 | 58.5 | 19.2 | +4.08 | 45.3 | 0.22 | 22.2 | keep collecting (9/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 52.7 | -2.7 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 14-4-1 | 77.8 | 54.9 | 22.9 | +7.35 | 38.7 | 0.93 | 52.6 | keep collecting (18/30) |
| consensus_gap+sharp_gap | both | 23-32 | 41.8 | 34.8 | 7.0 | -1.49 | -2.7 | 0.66 | 56.4 | DROP: below break-even |
| follow_move+money_level | both | 19-13-1 | 59.4 | 57.0 | 2.4 | +4.23 | 12.8 | -0.38 | 24.2 | no edge shown yet |
| consensus_gap+pre_move | both | 9-25 | 26.5 | 27.7 | -1.2 | -6.82 | -20.1 | -0.24 | 50.0 | DROP: below break-even |
| follow_move+money_moving | both | 5-3 | 62.5 | 56.9 | 5.6 | +1.32 | 16.5 | -0.33 | 25.0 | keep collecting (8/30) |
| money_level+money_moving | both | 15-6 | 71.4 | 57.7 | 13.7 | +6.02 | 28.7 | -0.55 | 33.3 | keep collecting (21/30) |
| money_moving+pin_value | both | 7-3 | 70.0 | 51.1 | 18.9 | +3.33 | 33.3 | 0.55 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | both | 12-6 | 66.7 | 52.9 | 13.7 | +4.65 | 25.8 | -0.43 | 27.8 | keep collecting (18/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 9-7 | 56.2 | 52.2 | 4.0 | +5.86 | 36.6 | 1.27 | 62.5 | keep collecting (16/30) |
| consensus_gap+pin_move | both | 5-6 | 45.5 | 40.8 | 4.6 | +5.23 | 47.6 | 2.55 | 81.8 | keep collecting (11/30) |
| pin_move+sharp_gap | both | 21-13 | 61.8 | 55.2 | 6.6 | +9.05 | 26.6 | 0.39 | 55.9 | no edge shown yet |
| book_lag+consensus_gap | both | 5-4 | 55.6 | 36.4 | 19.2 | +3.75 | 41.7 | 0.72 | 77.8 | keep collecting (9/30) |
| money_level+pin_move | both | 27-15 | 64.3 | 62.7 | 1.6 | +2.89 | 6.9 | 0.7 | 50.0 | beats break-even but not its base rate -- directional bias, not signal |
| money_moving+pin_move | both | 2-1 | 66.7 | 51.0 | 15.7 | +0.81 | 27.1 | -1.0 | 33.3 | keep collecting (3/30) |
| consensus_gap+pin_rlm | both | 3-9 | 25.0 | 27.7 | -2.7 | -0.82 | -6.8 | -0.48 | 58.3 | keep collecting (12/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 4-9 | 30.8 | 29.2 | 1.6 | +0.13 | 1.0 | -0.37 | 61.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 4-9 | 30.8 | 29.2 | 1.6 | +0.13 | 1.0 | -0.37 | 61.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 5-3 | 62.5 | 63.8 | -1.3 | +0.86 | 10.7 | -0.66 | 37.5 | keep collecting (8/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 54.3 | 25.7 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 7-2 | 77.8 | 49.9 | 27.9 | +5.14 | 57.1 | -1.74 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | both | 2-1 | 66.7 | 46.3 | 20.3 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 61.0 | 39.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 3-9 | 25.0 | 33.5 | -8.5 | -2.96 | -24.7 | 1.08 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | both | 3-2 | 60.0 | 36.6 | 23.4 | +0.81 | 16.2 | 1.72 | 80.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 34.1 | 32.5 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 27.7 | -2.7 | +1.3 | 32.5 | 0.6 | 50.0 | keep collecting (4/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 27.7 | 72.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 3-0 | 100.0 | 27.7 | 72.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 27.7 | 72.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 5-7 | 41.7 | 59.1 | -17.5 | -2.41 | -20.1 | -0.58 | 16.7 | keep collecting (12/30) |
| money_moving+rlm | both | 1-1 | 50.0 | 39.0 | 11.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 61.0 | -61.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 61.0 | -61.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 3-3 | 50.0 | 30.9 | 19.1 | +5.05 | 84.2 | 1.2 | 83.3 | keep collecting (6/30) |
| pin_move+pre_move | both | 3-3 | 50.0 | 30.9 | 19.1 | +5.05 | 84.2 | 1.2 | 83.3 | keep collecting (6/30) |
| book_lag+pin_move | both | 4-0 | 100.0 | 63.8 | 36.2 | +2.99 | 74.7 | 0.12 | 75.0 | keep collecting (4/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 54.3 | 45.7 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 5-11 | 31.2 | 47.3 | -16.0 | -6.41 | -40.0 | 0.09 | 25.0 | keep collecting (16/30) |
| pin_move | moneyline | 16-12 | 57.1 | 61.1 | -4.0 | +2.74 | 9.8 | 1.65 | 64.3 | keep collecting (28/30) |
| pin_move | spread | 11-8 | 57.9 | 55.2 | 2.7 | +1.93 | 10.2 | -0.08 | 36.8 | keep collecting (19/30) |
| pin_move | total | 8-13 | 38.1 | 49.6 | -11.5 | -5.77 | -27.5 | 0.52 | 52.4 | keep collecting (21/30) |
| pin_rlm | moneyline | 3-9 | 25.0 | 27.7 | -2.7 | -0.82 | -6.8 | -0.48 | 58.3 | keep collecting (12/30) |
| pin_rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 10-25 | 28.6 | 27.7 | 0.9 | -5.62 | -16.1 | -0.6 | 48.6 | DROP: below break-even |
| pre_move | spread | 1-3 | 25.0 | 44.5 | -19.5 | -2.09 | -52.3 | -0.62 | 25.0 | keep collecting (4/30) |
| pre_move | total | 7-10 | 41.2 | 47.3 | -6.2 | -3.62 | -21.3 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 26-26-1 | 50.0 | 52.5 | -2.5 | -2.08 | -3.9 | -0.18 | 22.6 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.24 | -44.6 | 0.07 | 21.4 | keep collecting (14/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | moneyline | 55-19 | 74.3 | 70.5 | 3.8 | +3.2 | 4.3 | -0.27 | 40.5 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 46-26-1 | 63.9 | 54.6 | 9.3 | +15.69 | 21.5 | -0.13 | 26.0 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 39-36 | 52.0 | 52.0 | 0.0 | -0.42 | -0.6 | -0.35 | 32.0 | no edge shown yet |
| sharp_gap | moneyline | 31-37 | 45.6 | 44.1 | 1.5 | -6.2 | -9.1 | 0.19 | 48.5 | no edge shown yet |
| sharp_gap | spread | 40-27 | 59.7 | 53.1 | 6.6 | +9.02 | 13.5 | -0.09 | 29.9 | no edge shown yet |
| sharp_gap | total | 41-29 | 58.6 | 50.3 | 8.2 | +8.19 | 11.7 | 0.04 | 40.0 | no edge shown yet |
| money_moving | moneyline | 5-3 | 62.5 | 50.0 | 12.5 | +0.1 | 1.2 | 0.12 | 50.0 | keep collecting (8/30) |
| money_moving | spread | 10-6 | 62.5 | 54.1 | 8.4 | +3.17 | 19.8 | 0.06 | 37.5 | keep collecting (16/30) |
| money_moving | total | 7-4 | 63.6 | 50.8 | 12.8 | +2.48 | 22.5 | -0.82 | 18.2 | keep collecting (11/30) |
| pin_value | moneyline | 3-11 | 21.4 | 27.7 | -6.3 | -0.7 | -5.0 | 2.02 | 64.3 | keep collecting (14/30) |
| pin_value | spread | 23-8 | 74.2 | 55.3 | 18.9 | +12.11 | 39.1 | 0.16 | 29.0 | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 10-16 | 38.5 | 49.3 | -10.8 | -7.05 | -27.1 | 0.12 | 30.8 | keep collecting (26/30) |
| pin_value | tt_away | 11-9 | 55.0 | 50.1 | 4.9 | +0.17 | 0.8 | 0.15 | 35.0 | keep collecting (20/30) |
| pin_value | tt_home | 17-14 | 54.8 | 50.1 | 4.8 | +0.62 | 2.0 | 0.13 | 41.9 | no edge shown yet |
| book_lag | moneyline | 5-5 | 50.0 | 41.1 | 8.9 | +2.61 | 26.1 | -2.75 | 40.0 | keep collecting (10/30) |
| book_lag | spread | 5-3 | 62.5 | 58.2 | 4.3 | +1.38 | 17.3 | 0.0 | 50.0 | keep collecting (8/30) |
| consensus_gap | moneyline | 22-53 | 29.3 | 29.5 | -0.2 | -14.05 | -18.7 | 0.65 | 54.7 | DROP: below break-even |
| consensus_gap | spread | 14-8-1 | 63.6 | 52.0 | 11.6 | +3.91 | 17.0 | 0.28 | 43.5 | keep collecting (22/30) |
| money_level+sharp_gap | moneyline | 20-8 | 71.4 | 67.5 | 3.9 | +1.58 | 5.6 | -0.03 | 42.9 | keep collecting (28/30) |
| consensus_gap+pre_move | moneyline | 9-25 | 26.5 | 27.7 | -1.2 | -6.82 | -20.1 | -0.24 | 50.0 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 14-30 | 31.8 | 29.7 | 2.1 | -7.12 | -16.2 | 0.66 | 54.5 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 10-25 | 28.6 | 27.7 | 0.9 | -5.62 | -16.1 | -0.6 | 48.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 3-5 | 37.5 | 33.3 | 4.2 | +4.5 | 56.2 | 3.0 | 75.0 | keep collecting (8/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 72.3 | 27.7 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 8-8 | 50.0 | 55.6 | -5.6 | +2.35 | 14.7 | 0.6 | 56.2 | keep collecting (16/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 72.3 | 27.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 72.3 | 27.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 50.0 | 16.7 | +0.86 | 14.3 | 2.53 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 3-10 | 23.1 | 27.7 | -4.6 | +0.3 | 2.3 | 2.03 | 61.5 | keep collecting (13/30) |
| consensus_gap+pin_rlm | moneyline | 3-9 | 25.0 | 27.7 | -2.7 | -0.82 | -6.8 | -0.48 | 58.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 3-9 | 25.0 | 27.7 | -2.7 | -0.82 | -6.8 | -0.48 | 58.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 3-9 | 25.0 | 27.7 | -2.7 | -0.82 | -6.8 | -0.48 | 58.3 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 42.6 | 24.1 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 27.7 | -15.2 | -2.7 | -33.8 | 1.5 | 62.5 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-7 | 12.5 | 27.7 | -15.2 | -2.7 | -33.8 | 1.5 | 62.5 | keep collecting (8/30) |
| consensus_gap+money_moving | moneyline | 1-2 | 33.3 | 27.7 | 5.6 | -0.92 | -30.7 | 1.87 | 66.7 | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 27.7 | 22.3 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 27.7 | -2.7 | +1.3 | 32.5 | 0.6 | 50.0 | keep collecting (4/30) |
| money_level+pin_move | moneyline | 13-6 | 68.4 | 72.3 | -3.9 | -0.76 | -4.0 | 1.73 | 63.2 | keep collecting (19/30) |
| book_lag+consensus_gap | moneyline | 3-3 | 50.0 | 27.7 | 22.3 | +3.02 | 50.3 | 0.5 | 66.7 | keep collecting (6/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 27.7 | 72.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 27.7 | 72.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 3-0 | 100.0 | 27.7 | 72.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | moneyline | 3-0 | 100.0 | 27.7 | 72.3 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 27.7 | 72.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +4.1 | 82.0 | 1.24 | 80.0 | keep collecting (5/30) |
| pin_move+pre_move | moneyline | 2-3 | 40.0 | 27.7 | 12.3 | +4.1 | 82.0 | 1.24 | 80.0 | keep collecting (5/30) |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 72.3 | -22.3 | -0.61 | -30.8 | -2.65 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 72.3 | 27.7 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 27.7 | 72.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 2-0 | 100.0 | 27.7 | 72.3 | +6.7 | 335.0 | 5.15 | 100.0 | keep collecting (2/30) |
| follow_move+rlm | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.24 | -44.6 | 0.07 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 5-11 | 31.2 | 47.3 | -16.0 | -6.41 | -40.0 | 0.09 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 16-11 | 59.3 | 55.3 | 4.0 | +3.73 | 13.8 | -0.07 | 25.9 | keep collecting (27/30) |
| rlm+rlm_quiet | spread | 4-10 | 28.6 | 45.3 | -16.7 | -6.24 | -44.6 | 0.07 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 46.3 | -13.0 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-4 | 66.7 | 53.7 | 13.0 | +2.74 | 22.8 | 0.46 | 41.7 | keep collecting (12/30) |
| money_level+sharp_gap | spread | 32-16 | 66.7 | 55.5 | 11.2 | +12.95 | 27.0 | -0.09 | 29.2 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 7-2 | 77.8 | 58.5 | 19.2 | +4.08 | 45.3 | 0.22 | 22.2 | keep collecting (9/30) |
| pin_value+sharp_gap | spread | 16-3 | 84.2 | 55.2 | 29.0 | +11.04 | 58.1 | 0.16 | 31.6 | keep collecting (19/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 61.0 | 5.7 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 10-2-1 | 83.3 | 57.3 | 26.0 | +6.49 | 50.0 | 0.19 | 46.2 | keep collecting (12/30) |
| consensus_gap+sharp_gap | spread | 9-2 | 81.8 | 55.0 | 26.8 | +5.63 | 51.2 | 0.68 | 63.6 | keep collecting (11/30) |
| follow_move+money_level | spread | 18-12-1 | 60.0 | 56.6 | 3.4 | +4.67 | 15.1 | -0.21 | 25.8 | no edge shown yet |
| money_level+pin_value | spread | 17-4 | 81.0 | 57.8 | 23.1 | +10.9 | 51.9 | 0.31 | 33.3 | keep collecting (21/30) |
| follow_move+money_moving | spread | 4-3 | 57.1 | 54.7 | 2.4 | +0.76 | 10.8 | 0.07 | 28.6 | keep collecting (7/30) |
| money_level+money_moving | spread | 6-3 | 66.7 | 56.1 | 10.6 | +2.48 | 27.5 | -0.28 | 33.3 | keep collecting (9/30) |
| money_moving+pin_value | spread | 6-1 | 85.7 | 54.7 | 31.0 | +4.41 | 62.9 | 0.5 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | spread | 5-3 | 62.5 | 58.2 | 4.3 | +1.57 | 19.7 | -0.38 | 25.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 53.7 | 13.0 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 39.0 | 11.0 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-3 | 25.0 | 44.5 | -19.5 | -2.09 | -52.3 | -0.62 | 25.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 9-6 | 60.0 | 56.6 | 3.4 | +2.15 | 14.3 | -0.23 | 33.3 | keep collecting (15/30) |
| money_moving+pin_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.81 | 90.7 | 0.0 | 50.0 | keep collecting (2/30) |
| book_lag+money_level | spread | 4-2 | 66.7 | 61.0 | 5.7 | +1.47 | 24.5 | 0.0 | 50.0 | keep collecting (6/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 61.0 | 14.0 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 4-2 | 66.7 | 61.0 | 5.7 | +1.52 | 25.3 | -0.42 | 33.3 | keep collecting (6/30) |
| money_moving+rlm_quiet | spread | 2-1 | 66.7 | 46.3 | 20.3 | +0.83 | 27.8 | 0.33 | 33.3 | keep collecting (3/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.0 | 39.0 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 5-7 | 41.7 | 59.1 | -17.5 | -2.41 | -20.1 | -0.58 | 16.7 | keep collecting (12/30) |
| pin_move+pin_value | spread | 5-2 | 71.4 | 61.0 | 10.5 | +2.38 | 34.0 | 1.0 | 71.4 | keep collecting (7/30) |
| pin_move+sharp_gap | spread | 7-3 | 70.0 | 58.8 | 11.2 | +3.33 | 33.3 | -0.35 | 40.0 | keep collecting (10/30) |
| money_moving+rlm | spread | 1-1 | 50.0 | 39.0 | 11.0 | +0.0 | 0.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 61.0 | -61.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 61.0 | -61.0 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 61.0 | 39.0 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 61.0 | 39.0 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-1 | 66.7 | 61.0 | 5.7 | +0.73 | 24.4 | 1.33 | 100.0 | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.73 | 86.6 | 1.5 | 100.0 | keep collecting (2/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 39.0 | -39.0 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-6 | 33.3 | 51.7 | -18.3 | -3.29 | -36.6 | -0.56 | 11.1 | keep collecting (9/30) |
| money_level+sharp_gap | total | 27-19 | 58.7 | 51.8 | 6.9 | +5.57 | 12.1 | -0.2 | 37.0 | no edge shown yet |
| pin_value+sharp_gap | total | 7-7 | 50.0 | 49.6 | 0.4 | -0.77 | -5.5 | 0.0 | 35.7 | keep collecting (14/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.0 | -15.7 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 7-10 | 41.2 | 47.3 | -6.2 | -3.62 | -21.3 | 0.12 | 35.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 2-5 | 28.6 | 50.4 | -21.9 | -3.22 | -46.0 | 0.43 | 42.9 | keep collecting (7/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 5-3 | 62.5 | 52.3 | 10.2 | +1.53 | 19.1 | -0.75 | 25.0 | keep collecting (8/30) |
| money_moving+sharp_gap | total | 5-2 | 71.4 | 51.3 | 20.1 | +2.61 | 37.3 | -1.14 | 14.3 | keep collecting (7/30) |
| money_moving+pin_value | total | 1-1 | 50.0 | 50.0 | 0.0 | -0.07 | -3.7 | -1.5 | 0.0 | keep collecting (2/30) |
| money_level+pin_move | total | 5-3 | 62.5 | 51.5 | 11.0 | +1.5 | 18.7 | 0.0 | 50.0 | keep collecting (8/30) |
| pin_move+sharp_gap | total | 6-2 | 75.0 | 50.0 | 25.0 | +3.37 | 42.1 | 0.88 | 75.0 | keep collecting (8/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-1 | 0.0 | 53.0 | -53.0 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 27-54-1 | 33.3 | 39.5 | -6.1 | -21.19 | -25.8 |  |  | DROP: below break-even |
| pin_move | both | 91-81 | 52.9 | 50.4 | 2.5 | -1.28 | -0.7 |  |  | no edge shown yet |
| money_delta | both | 28-50 | 35.9 | 41.8 | -5.9 | -18.01 | -23.1 |  |  | DROP: below break-even |
| pin_rlm | both | 12-23 | 34.3 | 36.9 | -2.6 | -10.81 | -30.9 |  |  | DROP: below break-even |
| pre_move | both | 4-11 | 26.7 | 38.3 | -11.6 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 148-136-1 | 52.1 | 50.5 | 1.6 | -5.81 | -2.0 |  |  | no edge shown yet |
| rlm | both | 32-60-1 | 34.8 | 40.0 | -5.2 | -21.6 | -23.2 |  |  | DROP: below break-even |
| rlm_ratio | both | 12-24 | 33.3 | 37.9 | -4.6 | -10.91 | -30.3 |  |  | DROP: below break-even |
| money_level | both | 154-90-1 | 63.1 | 58.5 | 4.6 | +22.3 | 9.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 105-127-1 | 45.3 | 48.6 | -3.3 | -31.09 | -13.3 |  |  | DROP: below break-even |
| money_moving | both | 92-115-1 | 44.4 | 48.7 | -4.2 | -33.05 | -15.9 |  |  | DROP: below break-even |
| pin_value | both | 108-104 | 50.9 | 48.5 | 2.5 | -3.2 | -1.5 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 61.1 | 22.2 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 36-63-1 | 36.4 | 33.8 | 2.6 | -9.56 | -9.6 |  |  | DROP: below break-even |
| follow_move+rlm | both | 32-60-1 | 34.8 | 40.0 | -5.2 | -21.6 | -23.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 27-54-1 | 33.3 | 39.5 | -6.1 | -21.19 | -25.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 12-24 | 33.3 | 37.9 | -4.6 | -10.91 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 51-55 | 48.1 | 49.5 | -1.4 | -10.02 | -9.5 |  |  | no edge shown yet |
| money_level+pin_value | both | 32-18 | 64.0 | 53.3 | 10.7 | +10.08 | 20.2 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm+rlm_quiet | both | 27-53-1 | 33.8 | 39.2 | -5.5 | -20.19 | -24.9 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 12-24 | 33.3 | 37.9 | -4.6 | -10.91 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 18-35 | 34.0 | 41.8 | -7.8 | -16.37 | -30.9 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 7-19 | 26.9 | 35.7 | -8.8 | -11.5 | -44.2 |  |  | keep collecting (26/30) |
| rlm_quiet+sharp_gap | both | 13-28 | 31.7 | 40.7 | -9.0 | -14.96 | -36.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 12-24 | 33.3 | 37.9 | -4.6 | -10.91 | -30.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 68-51-1 | 57.1 | 56.7 | 0.4 | +3.56 | 3.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 15-6-1 | 71.4 | 49.4 | 22.0 | +9.23 | 42.0 |  |  | keep collecting (21/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 38.3 | -11.6 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 62-32 | 66.0 | 60.3 | 5.6 | +11.7 | 12.4 |  |  | PROMOTE: beats break-even and its own base rate |
| book_lag+money_level | both | 2-1 | 66.7 | 68.5 | -1.9 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 27.7 | -11.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 16-36-1 | 30.8 | 32.9 | -2.1 | -12.49 | -23.6 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 23-16 | 59.0 | 47.9 | 11.1 | +6.6 | 16.9 |  |  | no edge shown yet |
| pin_value+rlm | both | 6-11 | 35.3 | 39.1 | -3.8 | -3.0 | -17.7 |  |  | keep collecting (17/30) |
| pin_value+rlm_quiet | both | 6-11 | 35.3 | 39.1 | -3.8 | -3.0 | -17.7 |  |  | keep collecting (17/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.1 | -0.8 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 25-27 | 48.1 | 46.6 | 1.5 | -5.53 | -10.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-27 | 30.8 | 31.7 | -0.9 | -7.27 | -18.6 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 9-26 | 25.7 | 28.7 | -2.9 | -8.7 | -24.9 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | both | 7-25 | 21.9 | 28.8 | -6.9 | -10.6 | -33.1 |  |  | DROP: below break-even |
| consensus_gap+pin_value | both | 10-19 | 34.5 | 34.2 | 0.3 | -2.86 | -9.9 |  |  | keep collecting (29/30) |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 53.7 | 46.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 39.0 | 61.0 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 12-27 | 30.8 | 31.1 | -0.4 | -7.0 | -18.0 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 20-23 | 46.5 | 45.7 | 0.8 | -2.96 | -6.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 36.6 | -19.9 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 57-77 | 42.5 | 47.6 | -5.1 | -23.01 | -17.2 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 40-52-1 | 43.5 | 49.5 | -6.0 | -17.63 | -19.0 |  |  | DROP: below break-even |
| money_moving+rlm | both | 16-34-1 | 32.0 | 41.1 | -9.1 | -17.23 | -33.8 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 11-27-1 | 28.9 | 39.7 | -10.8 | -15.82 | -40.6 |  |  | DROP: below break-even |
| money_level+money_moving | both | 58-39 | 59.8 | 58.0 | 1.8 | +5.14 | 5.3 |  |  | no edge shown yet |
| money_level+pin_move | both | 52-24 | 68.4 | 59.8 | 8.6 | +12.86 | 16.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 44-47 | 48.4 | 49.0 | -0.6 | -9.06 | -10.0 |  |  | no edge shown yet |
| pin_move+pin_value | both | 25-24 | 51.0 | 45.6 | 5.4 | +0.4 | 0.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 48-51 | 48.5 | 48.5 | -0.0 | -8.96 | -9.0 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-21 | 32.3 | 32.4 | -0.1 | -4.89 | -15.8 |  |  | DROP: below break-even |
| consensus_gap+money_delta | both | 8-8 | 50.0 | 27.7 | 22.3 | +5.53 | 34.6 |  |  | keep collecting (16/30) |
| consensus_gap+pin_rlm | both | 3-13 | 18.8 | 27.7 | -9.0 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 27.7 | -1.0 | -5.14 | -34.3 |  |  | keep collecting (15/30) |
| follow_move+money_delta | both | 13-21 | 38.2 | 42.5 | -4.3 | -6.83 | -20.1 |  |  | DROP: below break-even |
| follow_move+pin_rlm | both | 11-19 | 36.7 | 37.7 | -1.0 | -7.81 | -26.0 |  |  | DROP: below break-even |
| money_delta+money_level | both | 6-5 | 54.5 | 38.9 | 15.6 | +2.87 | 26.1 |  |  | keep collecting (11/30) |
| money_delta+money_moving | both | 25-41 | 37.9 | 41.7 | -3.8 | -11.7 | -17.7 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 9-13 | 40.9 | 38.2 | 2.7 | -3.46 | -15.7 |  |  | keep collecting (22/30) |
| money_delta+rlm | both | 12-19 | 38.7 | 42.6 | -3.9 | -5.83 | -18.8 |  |  | DROP: below break-even |
| money_delta+rlm_ratio | both | 9-12 | 42.9 | 38.7 | 4.2 | -1.56 | -7.4 |  |  | keep collecting (21/30) |
| money_delta+sharp_gap | both | 22-37 | 37.3 | 41.1 | -3.8 | -10.51 | -17.8 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 1-3 | 25.0 | 43.7 | -18.7 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_level+rlm | both | 1-3 | 25.0 | 43.7 | -18.7 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | both | 1-3 | 25.0 | 43.7 | -18.7 | -2.13 | -53.2 |  |  | keep collecting (4/30) |
| money_moving+pin_rlm | both | 12-18 | 40.0 | 38.5 | 1.5 | -5.81 | -19.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 12-18 | 40.0 | 38.5 | 1.5 | -4.91 | -16.4 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 11-19 | 36.7 | 37.7 | -1.0 | -7.81 | -26.0 |  |  | DROP: below break-even |
| pin_rlm+rlm_ratio | both | 11-19 | 36.7 | 37.7 | -1.0 | -7.81 | -26.0 |  |  | DROP: below break-even |
| pin_rlm+sharp_gap | both | 12-23 | 34.3 | 36.9 | -2.6 | -10.81 | -30.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 79-66 | 54.5 | 51.0 | 3.4 | +2.96 | 2.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 24-39 | 38.1 | 40.8 | -2.7 | -9.86 | -15.6 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 15-22 | 40.5 | 43.5 | -3.0 | -7.03 | -19.0 |  |  | no edge shown yet |
| money_delta+pin_value | both | 3-9 | 25.0 | 42.5 | -17.5 | -6.4 | -53.3 |  |  | keep collecting (12/30) |
| money_delta+rlm_quiet | both | 8-12 | 40.0 | 41.2 | -1.2 | -3.51 | -17.5 |  |  | keep collecting (20/30) |
| pin_move+pin_rlm | both | 12-21 | 36.4 | 37.5 | -1.1 | -8.81 | -26.7 |  |  | DROP: below break-even |
| pin_move+rlm | both | 28-43 | 39.4 | 41.6 | -2.2 | -10.17 | -14.3 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 11-17 | 39.3 | 38.4 | 0.9 | -5.81 | -20.7 |  |  | keep collecting (28/30) |
| pin_rlm+pin_value | both | 2-8 | 20.0 | 34.6 | -14.6 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | both | 7-15 | 31.8 | 34.7 | -2.8 | -7.5 | -34.1 |  |  | keep collecting (22/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 36.0 | -7.4 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 34.5 | -14.5 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 39.0 | 11.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 7-27 | 20.6 | 29.0 | -8.4 | -12.6 | -37.1 |  |  | DROP: below break-even |
| rlm_quiet | spread | 6-20-1 | 23.1 | 46.6 | -23.5 | -14.32 | -53.1 |  |  | keep collecting (26/30) |
| rlm_quiet | total | 14-7 | 66.7 | 47.6 | 19.1 | +5.74 | 27.3 |  |  | keep collecting (21/30) |
| pin_move | moneyline | 27-31 | 46.6 | 50.0 | -3.4 | -9.46 | -16.3 |  |  | no edge shown yet |
| pin_move | spread | 20-30 | 40.0 | 51.3 | -11.3 | -11.6 | -23.2 |  |  | DROP: below break-even |
| pin_move | total | 42-19 | 68.9 | 50.0 | 18.8 | +19.04 | 31.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 49.4 | 50.6 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 49.4 | 0.6 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 8-10 | 44.4 | 32.7 | 11.8 | +3.53 | 19.6 |  |  | keep collecting (18/30) |
| money_delta | spread | 9-21 | 30.0 | 41.2 | -11.2 | -12.62 | -42.1 |  |  | DROP: below break-even |
| money_delta | total | 11-19 | 36.7 | 47.8 | -11.1 | -8.92 | -29.7 |  |  | DROP: below break-even |
| pin_rlm | moneyline | 3-15 | 16.7 | 30.2 | -13.5 | -11.04 | -61.3 |  |  | keep collecting (18/30) |
| pin_rlm | spread | 2-7 | 22.2 | 41.5 | -19.2 | -5.05 | -56.1 |  |  | keep collecting (9/30) |
| pin_rlm | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | keep collecting (8/30) |
| pre_move | moneyline | 1-6 | 14.3 | 34.1 | -19.8 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 39.0 | 1.0 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 33-39 | 45.8 | 49.4 | -3.5 | -12.71 | -17.6 |  |  | no edge shown yet |
| follow_move | spread | 31-42-1 | 42.5 | 52.9 | -10.4 | -13.37 | -18.1 |  |  | DROP: below break-even |
| follow_move | total | 35-15 | 70.0 | 49.8 | 20.2 | +16.9 | 33.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 25-16 | 61.0 | 49.9 | 11.1 | +6.22 | 15.2 |  |  | no edge shown yet |
| follow_move | tt_home | 24-24 | 50.0 | 49.9 | 0.1 | -2.86 | -6.0 |  |  | no edge shown yet |
| rlm | moneyline | 9-29 | 23.7 | 30.1 | -6.4 | -11.7 | -30.8 |  |  | DROP: below break-even |
| rlm | spread | 6-23-1 | 20.7 | 46.6 | -25.9 | -17.33 | -57.8 |  |  | keep collecting (29/30) |
| rlm | total | 17-8 | 68.0 | 47.5 | 20.5 | +7.43 | 29.7 |  |  | keep collecting (25/30) |
| rlm_ratio | moneyline | 4-13 | 23.5 | 30.3 | -6.8 | -7.14 | -42.0 |  |  | keep collecting (17/30) |
| rlm_ratio | spread | 1-10 | 9.1 | 43.0 | -33.9 | -9.05 | -82.3 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | keep collecting (8/30) |
| money_level | moneyline | 64-18 | 78.0 | 67.9 | 10.1 | +12.76 | 15.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 45-35-1 | 56.2 | 55.2 | 1.0 | +5.44 | 6.7 |  |  | no edge shown yet |
| money_level | total | 45-37 | 54.9 | 52.3 | 2.6 | +4.1 | 5.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 32-44 | 42.1 | 46.5 | -4.4 | -14.46 | -19.0 |  |  | DROP: below break-even |
| sharp_gap | spread | 32-45-1 | 41.6 | 49.0 | -7.4 | -16.0 | -20.5 |  |  | DROP: below break-even |
| sharp_gap | total | 41-38 | 51.9 | 50.3 | 1.6 | -0.63 | -0.8 |  |  | no edge shown yet |
| money_moving | moneyline | 33-37 | 47.1 | 48.7 | -1.6 | -8.7 | -12.4 |  |  | no edge shown yet |
| money_moving | spread | 24-42-1 | 36.4 | 47.0 | -10.6 | -20.08 | -30.0 |  |  | DROP: below break-even |
| money_moving | total | 35-36 | 49.3 | 50.1 | -0.8 | -4.28 | -6.0 |  |  | no edge shown yet |
| pin_value | moneyline | 6-17 | 26.1 | 29.6 | -3.6 | -4.62 | -20.1 |  |  | keep collecting (23/30) |
| pin_value | spread | 26-11 | 70.3 | 53.3 | 17.0 | +11.74 | 31.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value | total | 23-20 | 53.5 | 50.4 | 3.1 | +0.13 | 0.3 |  |  | no edge shown yet |
| pin_value | tt_away | 22-30 | 42.3 | 50.1 | -7.8 | -10.68 | -20.5 |  |  | no edge shown yet |
| pin_value | tt_home | 31-26 | 54.4 | 50.0 | 4.4 | +0.23 | 0.4 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 72.3 | -22.3 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 55.5 | 44.5 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 27-56 | 32.5 | 29.9 | 2.7 | -10.17 | -12.2 |  |  | DROP: below break-even |
| consensus_gap | spread | 9-7-1 | 56.2 | 54.1 | 2.1 | +0.6 | 3.5 |  |  | keep collecting (16/30) |
| consensus_gap+money_level | moneyline | 10-2 | 83.3 | 42.6 | 40.8 | +8.92 | 74.4 |  |  | keep collecting (12/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 34.1 | -19.8 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 72.3 | -22.3 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 27.7 | -11.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 14-32 | 30.4 | 30.6 | -0.2 | -10.22 | -22.2 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 24-10 | 70.6 | 65.7 | 4.9 | +4.8 | 14.1 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| consensus_gap+follow_move | moneyline | 11-26 | 29.7 | 30.1 | -0.4 | -7.16 | -19.4 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 9-25 | 26.5 | 27.7 | -1.2 | -7.7 | -22.6 |  |  | DROP: below break-even |
| consensus_gap+rlm_quiet | moneyline | 7-24 | 22.6 | 27.7 | -5.1 | -9.6 | -31.0 |  |  | DROP: below break-even |
| follow_move+rlm | moneyline | 9-29 | 23.7 | 30.1 | -6.4 | -11.7 | -30.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 7-27 | 20.6 | 29.0 | -8.4 | -12.6 | -37.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 7-27 | 20.6 | 29.0 | -8.4 | -12.6 | -37.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 5-17 | 22.7 | 27.7 | -5.0 | -5.07 | -23.0 |  |  | keep collecting (22/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-12 | 7.7 | 31.1 | -23.4 | -11.56 | -88.9 |  |  | keep collecting (13/30) |
| follow_move+money_level | moneyline | 24-8 | 75.0 | 69.5 | 5.5 | +0.99 | 3.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | moneyline | 12-17 | 41.4 | 46.2 | -4.8 | -7.57 | -26.1 |  |  | keep collecting (29/30) |
| follow_move+money_moving | moneyline | 14-20 | 41.2 | 48.7 | -7.5 | -9.52 | -28.0 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 4-15 | 21.1 | 32.4 | -11.4 | -9.14 | -48.1 |  |  | keep collecting (19/30) |
| money_moving+rlm_quiet | moneyline | 2-13 | 13.3 | 30.7 | -17.3 | -10.04 | -66.9 |  |  | keep collecting (15/30) |
| consensus_gap+money_moving | moneyline | 11-24 | 31.4 | 29.0 | 2.4 | -4.78 | -13.7 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 9-19 | 32.1 | 29.3 | 2.8 | -3.79 | -13.5 |  |  | keep collecting (28/30) |
| money_moving+pin_move | moneyline | 11-15 | 42.3 | 48.3 | -6.0 | -7.11 | -27.3 |  |  | keep collecting (26/30) |
| money_moving+pin_value | moneyline | 3-9 | 25.0 | 31.4 | -6.4 | -3.79 | -31.6 |  |  | keep collecting (12/30) |
| pin_move+pin_value | moneyline | 3-10 | 23.1 | 31.1 | -8.1 | -4.99 | -38.4 |  |  | keep collecting (13/30) |
| consensus_gap+money_delta | moneyline | 8-8 | 50.0 | 27.7 | 22.3 | +5.53 | 34.6 |  |  | keep collecting (16/30) |
| consensus_gap+pin_rlm | moneyline | 3-13 | 18.8 | 27.7 | -9.0 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 27.7 | -1.0 | -5.14 | -34.3 |  |  | keep collecting (15/30) |
| follow_move+money_delta | moneyline | 4-7 | 36.4 | 35.8 | 0.5 | -1.14 | -10.4 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | moneyline | 3-12 | 20.0 | 30.7 | -10.7 | -8.04 | -53.6 |  |  | keep collecting (15/30) |
| follow_move+rlm_ratio | moneyline | 4-13 | 23.5 | 30.3 | -6.8 | -7.14 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-1 | 75.0 | 27.7 | 47.3 | +4.22 | 105.5 |  |  | keep collecting (4/30) |
| money_delta+money_moving | moneyline | 8-9 | 47.1 | 33.0 | 14.1 | +4.53 | 26.6 |  |  | keep collecting (17/30) |
| money_delta+pin_rlm | moneyline | 3-8 | 27.3 | 31.8 | -4.5 | -4.04 | -36.7 |  |  | keep collecting (11/30) |
| money_delta+rlm | moneyline | 4-7 | 36.4 | 35.8 | 0.5 | -1.14 | -10.4 |  |  | keep collecting (11/30) |
| money_delta+rlm_ratio | moneyline | 4-6 | 40.0 | 32.2 | 7.8 | -0.14 | -1.4 |  |  | keep collecting (10/30) |
| money_delta+sharp_gap | moneyline | 8-10 | 44.4 | 32.7 | 11.8 | +3.53 | 19.6 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 26-10 | 72.2 | 66.1 | 6.1 | +5.23 | 14.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 27.7 | -27.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 3-10 | 23.1 | 31.1 | -8.1 | -6.04 | -46.5 |  |  | keep collecting (13/30) |
| money_moving+rlm_ratio | moneyline | 4-9 | 30.8 | 31.1 | -0.4 | -3.14 | -24.2 |  |  | keep collecting (13/30) |
| money_moving+sharp_gap | moneyline | 18-27 | 40.0 | 45.5 | -5.5 | -8.48 | -18.9 |  |  | DROP: below break-even |
| pin_rlm+rlm | moneyline | 3-12 | 20.0 | 30.7 | -10.7 | -8.04 | -53.6 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_ratio | moneyline | 3-12 | 20.0 | 30.7 | -10.7 | -8.04 | -53.6 |  |  | keep collecting (15/30) |
| pin_rlm+sharp_gap | moneyline | 3-15 | 16.7 | 30.2 | -13.5 | -11.04 | -61.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 4-13 | 23.5 | 30.3 | -6.8 | -7.14 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 4-14 | 22.2 | 32.7 | -10.4 | -8.14 | -45.2 |  |  | keep collecting (18/30) |
| rlm_ratio+sharp_gap | moneyline | 4-13 | 23.5 | 30.3 | -6.8 | -7.14 | -42.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 26-25 | 51.0 | 51.3 | -0.3 | -4.42 | -8.7 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-8 | 20.0 | 32.2 | -12.2 | -3.96 | -39.6 |  |  | keep collecting (10/30) |
| money_delta+pin_move | moneyline | 3-7 | 30.0 | 36.6 | -6.6 | -3.04 | -30.4 |  |  | keep collecting (10/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 27.7 | -27.7 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 2-5 | 28.6 | 34.1 | -5.5 | -2.04 | -29.1 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | moneyline | 3-13 | 18.8 | 30.5 | -11.7 | -9.04 | -56.5 |  |  | keep collecting (16/30) |
| pin_move+rlm | moneyline | 7-18 | 28.0 | 31.3 | -3.3 | -4.36 | -17.4 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | moneyline | 6-17 | 26.1 | 29.6 | -3.6 | -4.36 | -19.0 |  |  | keep collecting (23/30) |
| pin_move+rlm_ratio | moneyline | 3-10 | 23.1 | 31.1 | -8.1 | -6.04 | -46.5 |  |  | keep collecting (13/30) |
| pin_move+sharp_gap | moneyline | 9-16 | 36.0 | 43.8 | -7.8 | -9.49 | -38.0 |  |  | keep collecting (25/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 27.7 | -27.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | moneyline | 2-10 | 16.7 | 27.7 | -11.0 | -7.04 | -58.7 |  |  | keep collecting (12/30) |
| pin_value+rlm | moneyline | 1-7 | 12.5 | 27.7 | -15.2 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | moneyline | 1-7 | 12.5 | 27.7 | -15.2 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 27.7 | -27.7 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | moneyline | 2-11 | 15.4 | 27.7 | -12.3 | -8.04 | -61.8 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | moneyline | 2-12 | 14.3 | 30.9 | -16.6 | -9.04 | -64.6 |  |  | keep collecting (14/30) |
| money_level+pin_move | moneyline | 19-6 | 76.0 | 70.5 | 5.5 | +0.94 | 3.8 |  |  | keep collecting (25/30) |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.6 | 24.1 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 27.7 | -27.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 6-23-1 | 20.7 | 46.6 | -25.9 | -17.33 | -57.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 6-20-1 | 23.1 | 46.6 | -23.5 | -14.32 | -53.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-10 | 9.1 | 43.0 | -33.9 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 18-27 | 40.0 | 51.7 | -11.7 | -10.52 | -23.4 |  |  | DROP: below break-even |
| money_level+pin_value | spread | 18-8 | 69.2 | 55.1 | 14.2 | +7.94 | 30.5 |  |  | keep collecting (26/30) |
| rlm+rlm_quiet | spread | 6-19-1 | 24.0 | 46.0 | -22.0 | -13.32 | -51.2 |  |  | keep collecting (25/30) |
| rlm+rlm_ratio | spread | 1-10 | 9.1 | 43.0 | -33.9 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-16 | 15.8 | 46.0 | -30.2 | -13.14 | -69.2 |  |  | keep collecting (19/30) |
| rlm_quiet+rlm_ratio | spread | 1-7 | 12.5 | 41.8 | -29.3 | -6.05 | -75.6 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | spread | 3-12 | 20.0 | 44.9 | -24.9 | -9.14 | -61.0 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | spread | 1-10 | 9.1 | 43.0 | -33.9 | -9.05 | -82.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 19-18 | 51.4 | 58.0 | -6.7 | -0.64 | -1.7 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 9-2 | 81.8 | 59.0 | 22.8 | +5.92 | 53.8 |  |  | keep collecting (11/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 61.0 | 39.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.0 | 39.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 18-21-1 | 46.2 | 54.2 | -8.1 | -4.95 | -12.4 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 53.7 | 46.3 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 12-5 | 70.6 | 53.2 | 17.4 | +5.46 | 32.1 |  |  | keep collecting (17/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 39.0 | 61.0 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-3 | 25.0 | 50.0 | -25.0 | -2.22 | -55.5 |  |  | keep collecting (4/30) |
| consensus_gap+pin_value | spread | 5-2 | 71.4 | 54.7 | 16.7 | +2.21 | 31.6 |  |  | keep collecting (7/30) |
| money_moving+pin_value | spread | 7-3 | 70.0 | 52.2 | 17.8 | +3.04 | 30.4 |  |  | keep collecting (10/30) |
| follow_move+pin_move | spread | 17-26 | 39.5 | 52.3 | -12.8 | -10.34 | -24.0 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 13-15 | 46.4 | 53.9 | -7.5 | -3.31 | -11.8 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | spread | 17-30 | 36.2 | 47.4 | -11.3 | -14.41 | -30.7 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 4-16 | 20.0 | 46.7 | -26.7 | -12.23 | -61.2 |  |  | keep collecting (20/30) |
| money_delta+money_moving | spread | 7-18 | 28.0 | 41.7 | -13.7 | -11.4 | -45.6 |  |  | keep collecting (25/30) |
| money_delta+sharp_gap | spread | 6-16 | 27.3 | 42.0 | -14.7 | -10.4 | -47.3 |  |  | keep collecting (22/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 43.4 | -23.4 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 39.0 | -5.7 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 39.0 | 11.0 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 39.0 | -5.7 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 39.0 | 1.0 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 10-23-1 | 30.3 | 50.3 | -20.0 | -13.7 | -40.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 9-19 | 32.1 | 48.4 | -16.3 | -10.61 | -37.9 |  |  | keep collecting (28/30) |
| money_moving+rlm | spread | 2-15-1 | 11.8 | 45.5 | -33.7 | -13.1 | -72.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | spread | 2-11-1 | 15.4 | 44.1 | -28.7 | -9.1 | -65.0 |  |  | keep collecting (13/30) |
| pin_move+rlm | spread | 4-18 | 18.2 | 47.0 | -28.8 | -14.23 | -64.7 |  |  | keep collecting (22/30) |
| pin_move+sharp_gap | spread | 14-21 | 40.0 | 50.3 | -10.3 | -8.08 | -23.1 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 2-10 | 16.7 | 44.5 | -27.8 | -8.05 | -67.1 |  |  | keep collecting (12/30) |
| follow_move+pin_rlm | spread | 1-6 | 14.3 | 42.2 | -27.9 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| money_delta+pin_move | spread | 4-8 | 33.3 | 44.5 | -11.2 | -4.21 | -35.1 |  |  | keep collecting (12/30) |
| money_delta+pin_rlm | spread | 2-4 | 33.3 | 42.7 | -9.3 | -2.05 | -34.1 |  |  | keep collecting (6/30) |
| money_delta+rlm | spread | 1-9 | 10.0 | 45.6 | -35.6 | -8.05 | -80.5 |  |  | keep collecting (10/30) |
| money_delta+rlm_ratio | spread | 1-5 | 16.7 | 42.7 | -26.0 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| money_level+pin_move | spread | 11-10 | 52.4 | 57.8 | -5.5 | -0.06 | -0.3 |  |  | keep collecting (21/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 2-7 | 22.2 | 41.5 | -19.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 1-8 | 11.1 | 41.5 | -30.4 | -7.05 | -78.3 |  |  | keep collecting (9/30) |
| pin_move+pin_rlm | spread | 2-7 | 22.2 | 41.5 | -19.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 1-6 | 14.3 | 42.2 | -27.9 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm | spread | 1-6 | 14.3 | 42.2 | -27.9 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | spread | 1-6 | 14.3 | 42.2 | -27.9 | -5.05 | -72.1 |  |  | keep collecting (7/30) |
| pin_rlm+sharp_gap | spread | 2-7 | 22.2 | 41.5 | -19.2 | -5.05 | -56.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 1-5 | 16.7 | 42.7 | -26.0 | -4.05 | -67.5 |  |  | keep collecting (6/30) |
| consensus_gap+follow_move | spread | 1-1 | 50.0 | 61.0 | -11.0 | -0.11 | -5.3 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 61.0 | -27.6 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 61.0 | -61.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 61.0 | -61.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 39.0 | 61.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 6-4 | 60.0 | 52.2 | 7.8 | +1.25 | 12.5 |  |  | keep collecting (10/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 61.0 | 39.0 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 5-4-1 | 55.6 | 58.5 | -3.0 | +0.31 | 3.1 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 1-4 | 20.0 | 39.0 | -19.0 | -3.05 | -61.0 |  |  | keep collecting (5/30) |
| pin_rlm+pin_value | spread | 0-1 | 0.0 | 39.0 | -39.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 26-20 | 56.5 | 52.2 | 4.3 | +3.71 | 8.1 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 12-10 | 54.5 | 50.5 | 4.0 | +0.56 | 2.6 |  |  | keep collecting (22/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 47.0 | -13.7 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 12-9 | 57.1 | 52.7 | 4.4 | +1.58 | 7.5 |  |  | keep collecting (21/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 47.0 | -47.0 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 22-20 | 52.4 | 50.1 | 2.2 | -0.12 | -0.3 |  |  | no edge shown yet |
| money_level+money_moving | total | 19-14 | 57.6 | 52.6 | 4.9 | +3.22 | 9.7 |  |  | no edge shown yet |
| money_level+pin_move | total | 22-8 | 73.3 | 52.2 | 21.1 | +11.98 | 39.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 24-13 | 64.9 | 49.9 | 14.9 | +8.65 | 23.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 10-11 | 47.6 | 50.7 | -3.1 | -2.21 | -10.5 |  |  | keep collecting (21/30) |
| pin_move+pin_value | total | 15-10 | 60.0 | 50.4 | 9.6 | +3.26 | 13.1 |  |  | keep collecting (25/30) |
| pin_move+sharp_gap | total | 25-14 | 64.1 | 49.9 | 14.2 | +8.61 | 22.1 |  |  | no edge shown yet |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 10-14 | 41.7 | 48.0 | -6.3 | -4.83 | -20.1 |  |  | keep collecting (24/30) |
| money_delta+sharp_gap | total | 8-11 | 42.1 | 47.9 | -5.8 | -3.64 | -19.2 |  |  | keep collecting (19/30) |
| follow_move+money_delta | total | 7-4 | 63.6 | 47.0 | 16.6 | +2.36 | 21.4 |  |  | keep collecting (11/30) |
| follow_move+money_moving | total | 16-9 | 64.0 | 49.4 | 14.6 | +5.6 | 22.4 |  |  | keep collecting (25/30) |
| follow_move+pin_move | total | 34-14 | 70.8 | 49.7 | 21.1 | +16.99 | 35.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 9-6 | 60.0 | 49.8 | 10.2 | +2.03 | 13.5 |  |  | keep collecting (15/30) |
| follow_move+rlm | total | 17-8 | 68.0 | 47.5 | 20.5 | +7.43 | 29.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 14-7 | 66.7 | 47.6 | 19.1 | +5.74 | 27.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 21-11 | 65.6 | 49.4 | 16.2 | +8.07 | 25.2 |  |  | no edge shown yet |
| money_delta+pin_move | total | 8-7 | 53.3 | 47.4 | 5.9 | +0.22 | 1.5 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | total | 4-1 | 80.0 | 47.0 | 33.0 | +2.63 | 52.6 |  |  | keep collecting (5/30) |
| money_delta+pin_value | total | 2-6 | 25.0 | 48.5 | -23.5 | -4.23 | -52.9 |  |  | keep collecting (8/30) |
| money_delta+rlm | total | 7-3 | 70.0 | 47.0 | 23.0 | +3.36 | 33.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | total | 5-2 | 71.4 | 47.0 | 24.4 | +2.58 | 36.8 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 4-1 | 80.0 | 47.0 | 33.0 | +2.63 | 52.6 |  |  | keep collecting (5/30) |
| money_moving+pin_rlm | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 10-4 | 71.4 | 47.4 | 24.0 | +5.01 | 35.8 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | total | 7-3 | 70.0 | 47.6 | 22.4 | +3.32 | 33.2 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 17-7 | 70.8 | 47.5 | 23.3 | +8.43 | 35.1 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | total | 14-6 | 70.0 | 47.6 | 22.4 | +6.74 | 33.7 |  |  | keep collecting (20/30) |
| pin_move+rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 4-1 | 80.0 | 47.0 | 33.0 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| pin_rlm+rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 47.7 | 2.3 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 47.7 | 2.3 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 47.0 | 19.7 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 14-7 | 66.7 | 47.6 | 19.1 | +5.74 | 27.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 11-5 | 68.8 | 47.0 | 21.8 | +4.91 | 30.7 |  |  | keep collecting (16/30) |
| rlm_quiet+rlm_ratio | total | 4-1 | 80.0 | 47.0 | 33.0 | +2.59 | 51.8 |  |  | keep collecting (5/30) |
| rlm_quiet+sharp_gap | total | 8-4 | 66.7 | 47.0 | 19.7 | +3.22 | 26.9 |  |  | keep collecting (12/30) |
| rlm_ratio+sharp_gap | total | 7-1 | 87.5 | 47.0 | 40.5 | +5.28 | 66.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 19-6 | 76.0 | 52.0 | 24.0 | +11.34 | 45.4 |  |  | keep collecting (25/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 47.0 | 53.0 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 49.4 | 50.6 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 49.4 | 0.6 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 49.8 | 50.2 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 49.4 | 50.6 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 27-54-1 | 33.3 | -6.1 | -25.8 |  |
| rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.9 | 4.0 |  |
| rlm_quiet | close | pin $50k+ | 15-44-1 | 25.4 | -12.1 | -36.8 |  |
| pin_move | close | 40k+ bets | 91-81 | 52.9 | 2.5 | -0.7 |  |
| pin_move | close | pin $10-50k | 39-19 | 67.2 | 16.5 | 25.0 |  |
| pin_move | close | pin $50k+ | 50-61 | 45.0 | -5.2 | -14.9 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.3 | 24.4 |  |
| money_delta | close | 40k+ bets | 28-50 | 35.9 | -5.9 | -23.1 |  |
| money_delta | close | pin $10-50k | 9-18 | 33.3 | -13.8 | -36.2 |  |
| money_delta | close | pin $50k+ | 19-32 | 37.3 | -1.7 | -16.1 |  |
| pin_rlm | close | 40k+ bets | 12-23 | 34.3 | -2.6 | -30.9 |  |
| pin_rlm | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_rlm | close | pin $50k+ | 5-21 | 19.2 | -15.0 | -58.0 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -11.6 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -17.2 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -9.6 | -29.7 |  |
| follow_move | close | 40k+ bets | 148-136-1 | 52.1 | 1.6 | -2.0 |  |
| follow_move | close | pin $10-50k | 35-17 | 67.3 | 17.2 | 23.5 |  |
| follow_move | close | pin $50k+ | 64-79-1 | 44.8 | -6.3 | -14.9 |  |
| follow_move | close | pin limit <$10k | 49-40 | 55.1 | 5.2 | 3.8 |  |
| rlm | close | 40k+ bets | 32-60-1 | 34.8 | -5.2 | -23.2 |  |
| rlm | close | pin $10-50k | 15-11 | 57.7 | 12.7 | 9.8 |  |
| rlm | close | pin $50k+ | 17-49-1 | 25.8 | -12.3 | -36.1 |  |
| rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -4.6 | -30.3 |  |
| rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| rlm_ratio | close | pin $50k+ | 5-22 | 18.5 | -17.1 | -56.3 |  |
| money_level | close | 40k+ bets | 154-90-1 | 63.1 | 4.6 | 9.1 |  |
| money_level | close | pin $10-50k | 49-33 | 59.8 | 5.5 | 7.6 |  |
| money_level | close | pin $50k+ | 105-57-1 | 64.8 | 4.2 | 9.8 |  |
| sharp_gap | close | 40k+ bets | 105-127-1 | 45.3 | -3.3 | -13.3 |  |
| sharp_gap | close | pin $10-50k | 39-38 | 50.6 | 0.3 | -5.6 |  |
| sharp_gap | close | pin $50k+ | 66-89-1 | 42.6 | -5.2 | -17.2 |  |
| money_moving | close | 40k+ bets | 92-115-1 | 44.4 | -4.2 | -15.9 |  |
| money_moving | close | pin $10-50k | 32-39 | 45.1 | -4.7 | -16.7 |  |
| money_moving | close | pin $50k+ | 60-76-1 | 44.1 | -4.0 | -15.5 |  |
| pin_value | close | 40k+ bets | 108-104 | 50.9 | 2.5 | -1.5 |  |
| pin_value | close | pin $10-50k | 22-21 | 51.2 | 2.4 | -4.0 |  |
| pin_value | close | pin $50k+ | 33-27 | 55.0 | 9.6 | 15.0 |  |
| pin_value | close | pin limit <$10k | 53-56 | 48.6 | -1.4 | -9.6 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 22.2 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 22.2 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 36-63-1 | 36.4 | 2.6 | -9.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -20.8 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 35-56-1 | 38.5 | 4.6 | -3.1 |  |
| follow_move+rlm | close | 40k+ bets | 32-60-1 | 34.8 | -5.2 | -23.2 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 27-54-1 | 33.3 | -6.1 | -25.8 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -4.6 | -30.3 |  |
| follow_move+sharp_gap | close | 40k+ bets | 51-55 | 48.1 | -1.4 | -9.5 |  |
| money_level+pin_value | close | 40k+ bets | 32-18 | 64.0 | 10.7 | 20.2 |  |
| rlm+rlm_quiet | close | 40k+ bets | 27-53-1 | 33.8 | -5.5 | -24.9 |  |
| rlm+rlm_ratio | close | 40k+ bets | 12-24 | 33.3 | -4.6 | -30.3 |  |
| rlm+sharp_gap | close | 40k+ bets | 18-35 | 34.0 | -7.8 | -30.9 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 7-19 | 26.9 | -8.8 | -44.2 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 13-28 | 31.7 | -9.0 | -36.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 12-24 | 33.3 | -4.6 | -30.3 |  |
| money_level+sharp_gap | close | 40k+ bets | 68-51-1 | 57.1 | 0.4 | 3.0 |  |
| consensus_gap+money_level | close | 40k+ bets | 15-6-1 | 71.4 | 22.0 | 42.0 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -11.6 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 62-32 | 66.0 | 5.6 | 12.4 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -1.9 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -11.0 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 16-36-1 | 30.8 | -2.1 | -23.6 |  |
| follow_move+pin_value | close | 40k+ bets | 23-16 | 59.0 | 11.1 | 16.9 |  |
| pin_value+rlm | close | 40k+ bets | 6-11 | 35.3 | -3.8 | -17.7 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 6-11 | 35.3 | -3.8 | -17.7 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -0.8 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 25-27 | 48.1 | 1.5 | -10.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 12-27 | 30.8 | -0.9 | -18.6 |  |
| consensus_gap+rlm | close | 40k+ bets | 9-26 | 25.7 | -2.9 | -24.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 7-25 | 21.9 | -6.9 | -33.1 |  |
| consensus_gap+pin_value | close | 40k+ bets | 10-19 | 34.5 | 0.3 | -9.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 46.3 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 61.0 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 12-27 | 30.8 | -0.4 | -18.0 |  |
| money_moving+pin_value | close | 40k+ bets | 20-23 | 46.5 | 0.8 | -6.9 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -19.9 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 57-77 | 42.5 | -5.1 | -17.2 |  |
| follow_move+money_moving | close | 40k+ bets | 40-52-1 | 43.5 | -6.0 | -19.0 |  |
| money_moving+rlm | close | 40k+ bets | 16-34-1 | 32.0 | -9.1 | -33.8 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 11-27-1 | 28.9 | -10.8 | -40.6 |  |
| money_level+money_moving | close | 40k+ bets | 58-39 | 59.8 | 1.8 | 5.3 |  |
| money_level+pin_move | close | 40k+ bets | 52-24 | 68.4 | 8.6 | 16.9 |  |
| money_moving+pin_move | close | 40k+ bets | 44-47 | 48.4 | -0.6 | -10.0 |  |
| pin_move+pin_value | close | 40k+ bets | 25-24 | 51.0 | 5.4 | 0.8 |  |
| pin_move+sharp_gap | close | 40k+ bets | 48-51 | 48.5 | -0.0 | -9.0 |  |
| consensus_gap+pin_move | close | 40k+ bets | 10-21 | 32.3 | -0.1 | -15.8 |  |
| consensus_gap+money_delta | close | 40k+ bets | 8-8 | 50.0 | 22.3 | 34.6 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 3-13 | 18.8 | -9.0 | -56.5 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 4-11 | 26.7 | -1.0 | -34.3 |  |
| follow_move+money_delta | close | 40k+ bets | 13-21 | 38.2 | -4.3 | -20.1 |  |
| follow_move+pin_rlm | close | 40k+ bets | 11-19 | 36.7 | -1.0 | -26.0 |  |
| money_delta+money_level | close | 40k+ bets | 6-5 | 54.5 | 15.6 | 26.1 |  |
| money_delta+money_moving | close | 40k+ bets | 25-41 | 37.9 | -3.8 | -17.7 |  |
| money_delta+pin_rlm | close | 40k+ bets | 9-13 | 40.9 | 2.7 | -15.7 |  |
| money_delta+rlm | close | 40k+ bets | 12-19 | 38.7 | -3.9 | -18.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 9-12 | 42.9 | 4.2 | -7.4 |  |
| money_delta+sharp_gap | close | 40k+ bets | 22-37 | 37.3 | -3.8 | -17.8 |  |
| money_level+pin_rlm | close | 40k+ bets | 1-3 | 25.0 | -18.7 | -53.2 |  |
| money_level+rlm | close | 40k+ bets | 1-3 | 25.0 | -18.7 | -53.2 |  |
| money_level+rlm_ratio | close | 40k+ bets | 1-3 | 25.0 | -18.7 | -53.2 |  |
| money_moving+pin_rlm | close | 40k+ bets | 12-18 | 40.0 | 1.5 | -19.4 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 12-18 | 40.0 | 1.5 | -16.4 |  |
| pin_rlm+rlm | close | 40k+ bets | 11-19 | 36.7 | -1.0 | -26.0 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 11-19 | 36.7 | -1.0 | -26.0 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 12-23 | 34.3 | -2.6 | -30.9 |  |
| follow_move+pin_move | close | 40k+ bets | 79-66 | 54.5 | 3.4 | 2.0 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 24-39 | 38.1 | -2.7 | -15.6 |  |
| money_delta+pin_move | close | 40k+ bets | 15-22 | 40.5 | -3.0 | -19.0 |  |
| money_delta+pin_value | close | 40k+ bets | 3-9 | 25.0 | -17.5 | -53.3 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 8-12 | 40.0 | -1.2 | -17.5 |  |
| pin_move+pin_rlm | close | 40k+ bets | 12-21 | 36.4 | -1.1 | -26.7 |  |
| pin_move+rlm | close | 40k+ bets | 28-43 | 39.4 | -2.2 | -14.3 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 11-17 | 39.3 | 0.9 | -20.7 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-8 | 20.0 | -14.6 | -62.6 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 7-15 | 31.8 | -2.8 | -34.1 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -7.4 | -46.6 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -14.5 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 11.0 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -27.7 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -27.7 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 26-18 | 59.1 | 5.3 | 9.0 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 53.0 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 12-12 | 50.0 | 1.4 | -6.0 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -17.2 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 12-7 | 63.2 | 10.5 | 18.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -27.7 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 21-5 | 80.8 | 25.5 | 44.4 |  |
| follow_move+sharp_gap | close | pin $10-50k | 20-12 | 62.5 | 12.3 | 15.6 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -37.3 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 19-22 | 46.3 | -3.3 | -12.8 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 27.7 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -13.9 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 16-11 | 59.3 | 9.8 | 9.3 |  |
| follow_move+rlm | close | pin $10-50k | 15-11 | 57.7 | 12.7 | 9.8 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.9 | 4.0 |  |
| money_moving+rlm | close | pin $10-50k | 10-6 | 62.5 | 17.5 | 18.8 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 14.1 | 11.0 |  |
| rlm+rlm_quiet | close | pin $10-50k | 12-10 | 54.5 | 9.9 | 4.0 |  |
| money_level+money_moving | close | pin $10-50k | 18-13 | 58.1 | 3.4 | 4.9 |  |
| money_level+pin_move | close | pin $10-50k | 22-7 | 75.9 | 21.5 | 38.6 |  |
| money_moving+pin_move | close | pin $10-50k | 22-14 | 61.1 | 10.6 | 13.3 |  |
| money_moving+pin_value | close | pin $10-50k | 9-11 | 45.0 | -4.6 | -15.3 |  |
| pin_move+pin_value | close | pin $10-50k | 14-10 | 58.3 | 8.9 | 10.0 |  |
| pin_move+sharp_gap | close | pin $10-50k | 22-15 | 59.5 | 9.5 | 12.3 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 8-15 | 34.8 | -12.4 | -33.4 |  |
| money_delta+sharp_gap | close | pin $10-50k | 7-11 | 38.9 | -8.0 | -25.8 |  |
| follow_move+money_delta | close | pin $10-50k | 7-5 | 58.3 | 13.0 | 11.3 |  |
| follow_move+pin_move | close | pin $10-50k | 33-14 | 70.2 | 19.6 | 30.3 |  |
| follow_move+pin_rlm | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| follow_move+pin_value | close | pin $10-50k | 9-6 | 60.0 | 11.9 | 13.5 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| money_delta+pin_move | close | pin $10-50k | 7-8 | 46.7 | 0.6 | -10.9 |  |
| money_delta+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 22.9 | 27.2 |  |
| money_delta+pin_value | close | pin $10-50k | 1-7 | 12.5 | -33.6 | -76.1 |  |
| money_delta+rlm | close | pin $10-50k | 7-4 | 63.6 | 18.4 | 21.4 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 5-3 | 62.5 | 17.9 | 19.7 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.9 | 27.2 |  |
| money_moving+pin_rlm | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_move+pin_rlm | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_move+rlm | close | pin $10-50k | 15-8 | 65.2 | 18.8 | 24.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 12-7 | 63.2 | 16.9 | 20.4 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 7.8 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 4-2 | 66.7 | 22.9 | 26.5 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | -1.1 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | -1.1 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 7.8 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| rlm+sharp_gap | close | pin $10-50k | 10-6 | 62.5 | 16.7 | 18.6 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 22.9 | 26.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 7-5 | 58.3 | 13.0 | 10.7 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 7-2 | 77.8 | 32.9 | 47.6 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 53.0 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 53.0 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 53.0 | 87.0 |  |
| follow_move+rlm | close | pin $50k+ | 17-49-1 | 25.8 | -12.3 | -36.1 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 15-44-1 | 25.4 | -12.1 | -36.8 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 5-22 | 18.5 | -17.1 | -56.3 |  |
| follow_move+sharp_gap | close | pin $50k+ | 31-43 | 41.9 | -7.3 | -20.3 |  |
| money_level+pin_value | close | pin $50k+ | 20-11 | 64.5 | 10.8 | 21.0 |  |
| rlm+rlm_quiet | close | pin $50k+ | 15-43-1 | 25.9 | -11.3 | -35.7 |  |
| rlm+rlm_ratio | close | pin $50k+ | 5-22 | 18.5 | -17.1 | -56.3 |  |
| rlm+sharp_gap | close | pin $50k+ | 8-29 | 21.6 | -18.4 | -52.3 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 3-17 | 15.0 | -18.3 | -65.4 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 6-23 | 20.7 | -18.1 | -56.0 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 5-22 | 18.5 | -17.1 | -56.3 |  |
| consensus_gap+money_level | close | pin $50k+ | 14-6-1 | 70.0 | 21.7 | 42.6 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -9.6 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 41-27 | 60.3 | -2.0 | 0.2 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -1.9 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -7.7 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 15-33-1 | 31.2 | -1.1 | -20.0 |  |
| follow_move+pin_value | close | pin $50k+ | 11-10 | 52.4 | 5.0 | 9.3 |  |
| pin_value+rlm | close | pin $50k+ | 2-6 | 25.0 | -6.9 | -19.1 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-6 | 25.0 | -6.9 | -19.1 |  |
| money_level+sharp_gap | close | pin $50k+ | 42-33-1 | 56.0 | -2.5 | -0.5 |  |
| consensus_gap+follow_move | close | pin $50k+ | 12-25 | 32.4 | 0.5 | -14.2 |  |
| consensus_gap+rlm | close | pin $50k+ | 9-24 | 27.3 | -1.4 | -20.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 7-23 | 23.3 | -5.5 | -28.7 |  |
| consensus_gap+pin_value | close | pin $50k+ | 10-16 | 38.5 | 3.5 | 0.5 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.7 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 13-15 | 46.4 | 1.6 | -14.6 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 46.3 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 61.0 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 12-24 | 33.3 | 1.9 | -11.1 |  |
| money_moving+pin_value | close | pin $50k+ | 11-12 | 47.8 | 5.6 | 0.5 |  |
| consensus_gap+pin_move | close | pin $50k+ | 10-20 | 33.3 | 0.8 | -13.0 |  |
| money_moving+pin_move | close | pin $50k+ | 22-33 | 40.0 | -8.0 | -25.2 |  |
| pin_move+pin_value | close | pin $50k+ | 10-14 | 41.7 | 0.0 | -12.0 |  |
| consensus_gap+money_delta | close | pin $50k+ | 8-7 | 53.3 | 25.6 | 43.5 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 3-12 | 20.0 | -7.7 | -53.6 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 4-10 | 28.6 | 0.9 | -29.6 |  |
| follow_move+money_delta | close | pin $50k+ | 6-16 | 27.3 | -13.7 | -37.2 |  |
| follow_move+money_moving | close | pin $50k+ | 24-41-1 | 36.9 | -12.6 | -30.5 |  |
| follow_move+pin_rlm | close | pin $50k+ | 4-17 | 19.0 | -15.6 | -57.6 |  |
| money_delta+money_level | close | pin $50k+ | 4-5 | 44.4 | 8.0 | 12.1 |  |
| money_delta+money_moving | close | pin $50k+ | 17-26 | 39.5 | 0.7 | -9.3 |  |
| money_delta+pin_rlm | close | pin $50k+ | 5-11 | 31.2 | -4.9 | -31.8 |  |
| money_delta+rlm | close | pin $50k+ | 5-15 | 25.0 | -16.1 | -40.9 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 5-10 | 33.3 | -3.3 | -21.3 |  |
| money_delta+sharp_gap | close | pin $50k+ | 15-26 | 36.6 | -1.9 | -14.3 |  |
| money_level+money_moving | close | pin $50k+ | 40-26 | 60.6 | 1.0 | 5.5 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-3 | 0.0 | -42.6 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-3 | 0.0 | -42.6 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -42.6 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 5-16 | 23.8 | -11.9 | -48.0 |  |
| money_moving+rlm | close | pin $50k+ | 6-28-1 | 17.6 | -21.6 | -57.8 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 5-16 | 23.8 | -11.9 | -43.8 |  |
| money_moving+sharp_gap | close | pin $50k+ | 38-55 | 40.9 | -5.9 | -19.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 4-17 | 19.0 | -15.6 | -57.6 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 4-17 | 19.0 | -15.6 | -57.6 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 5-21 | 19.2 | -15.0 | -58.0 |  |
| follow_move+pin_move | close | pin $50k+ | 44-51 | 46.3 | -5.0 | -12.6 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 12-32 | 27.3 | -11.1 | -31.2 |  |
| money_delta+pin_move | close | pin $50k+ | 8-14 | 36.4 | -5.4 | -24.5 |  |
| money_delta+pin_value | close | pin $50k+ | 2-2 | 50.0 | 14.6 | -7.6 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 3-9 | 25.0 | -13.9 | -42.4 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 4-22-1 | 15.4 | -22.2 | -63.5 |  |
| pin_move+pin_rlm | close | pin $50k+ | 5-19 | 20.8 | -13.9 | -54.5 |  |
| pin_move+rlm | close | pin $50k+ | 13-35 | 27.1 | -12.3 | -32.8 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 4-15 | 21.1 | -14.3 | -53.1 |  |
| pin_move+sharp_gap | close | pin $50k+ | 26-36 | 41.9 | -5.7 | -21.8 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-6 | 0.0 | -29.6 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 3-13 | 18.8 | -12.5 | -56.8 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -27.7 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -14.5 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 11.0 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -11.2 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 30-17 | 63.8 | 0.7 | 3.6 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.7 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -27.7 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.3 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 3-0 | 100.0 | 50.2 | 87.0 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 50.6 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 5-11 | 31.2 | -15.3 | -40.0 | 0.12 |
| rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.3 | -14.8 | 0.28 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.8 | -67.9 | -0.08 |
| pin_move | early | <10k bets | 35-33 | 51.5 | -4.4 | -1.6 | 0.82 |
| pin_move | early | pin $10-50k | 9-6 | 60.0 | 7.1 | 12.7 | 0.21 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.3 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 26-26 | 50.0 | -6.4 | -3.8 | 0.91 |
| pin_rlm | early | <10k bets | 4-9 | 30.8 | 1.6 | 1.0 | -0.37 |
| pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 5.6 | -30.7 | -0.93 |
| pin_rlm | early | pin limit <$10k | 3-7 | 30.0 | 0.4 | 10.5 | -0.2 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.3 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 17-36 | 32.1 | -2.8 | -20.4 | -0.43 |
| pre_move | early | pin $10-50k | 3-7 | 30.0 | -5.2 | -32.6 | -1.84 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -27.7 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 13-24 | 35.1 | 0.7 | -9.1 | -0.04 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 11.0 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 25-27-1 | 48.1 | -4.7 | -7.9 | -0.28 |
| follow_move | early | pin $10-50k | 13-13 | 50.0 | -3.4 | -4.6 | -0.04 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 20.3 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 7-10-1 | 41.2 | -11.6 | -20.6 | -0.67 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm | early | <10k bets | 4-10 | 28.6 | -15.9 | -44.6 | 0.11 |
| rlm | early | pin $10-50k | 3-4 | 42.9 | -2.4 | -16.7 | 0.29 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.8 | -67.9 | -0.08 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.4 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -11.5 | -19.9 | -0.06 |
| money_level | early | <10k bets | 133-74-1 | 64.3 | 5.3 | 10.0 | -0.26 |
| money_level | early | pin $10-50k | 29-27 | 51.8 | -5.1 | -4.8 | -0.01 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -1.4 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 85-43-1 | 66.4 | 6.8 | 10.7 | -0.5 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 2.8 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.1 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 105-85 | 55.3 | 6.4 | 7.1 | 0.05 |
| sharp_gap | early | pin $10-50k | 27-26 | 50.9 | -0.5 | -3.3 | -0.68 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.8 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 65-50 | 56.5 | 8.8 | 11.1 | 0.22 |
| money_moving | early | <10k bets | 22-13 | 62.9 | 10.7 | 16.4 | -0.2 |
| money_moving | early | pin $10-50k | 8-3 | 72.7 | 20.8 | 41.5 | 0.04 |
| money_moving | early | pin limit <$10k | 10-8 | 55.6 | 2.0 | -2.5 | -0.31 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -20.3 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 19.7 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 59-54 | 52.2 | 3.6 | 4.4 | 0.38 |
| pin_value | early | pin $10-50k | 16-6 | 72.7 | 16.6 | 49.9 | -0.06 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 53.7 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 45-52 | 46.4 | -0.7 | -8.5 | 0.46 |
| book_lag | early | <10k bets | 10-8 | 55.6 | 6.9 | 22.1 | -1.53 |
| book_lag | early | pin $10-50k | 6-3 | 66.7 | 19.2 | 61.3 | -1.3 |
| book_lag | early | pin limit <$10k | 2-4 | 33.3 | -14.8 | -45.8 | 0.02 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 5.7 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 19.5 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 32-57-1 | 36.0 | 1.6 | -11.3 | 0.59 |
| consensus_gap | early | pin $10-50k | 11-12 | 47.8 | 4.6 | 8.3 | 1.13 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.3 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 16-39-1 | 29.1 | -2.1 | -20.9 | 0.09 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 5.7 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -7.0 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.3 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 22.3 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 11.0 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -53.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -18.7 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 4.0 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.0 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -47.0 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.0 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 18-13-1 | 58.1 | 1.2 | 10.7 | -0.39 |
| follow_move+money_moving | early | <10k bets | 5-3 | 62.5 | 5.6 | 16.5 | -0.33 |
| follow_move+pin_value | early | <10k bets | 5-2 | 71.4 | 10.5 | 34.6 | 0.29 |
| follow_move+sharp_gap | early | <10k bets | 14-10 | 58.3 | 1.9 | 12.8 | -0.08 |
| money_level+money_moving | early | <10k bets | 15-6 | 71.4 | 13.7 | 28.7 | -0.55 |
| money_level+pin_value | early | <10k bets | 19-9 | 67.9 | 11.9 | 27.8 | 0.05 |
| money_level+sharp_gap | early | <10k bets | 75-38 | 66.4 | 9.8 | 20.1 | -0.12 |
| money_moving+pin_value | early | <10k bets | 7-3 | 70.0 | 18.9 | 33.3 | 0.55 |
| money_moving+sharp_gap | early | <10k bets | 12-6 | 66.7 | 13.7 | 25.8 | -0.43 |
| pin_value+sharp_gap | early | <10k bets | 22-16 | 57.9 | 10.2 | 18.2 | 0.39 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -16.6 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -27.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -27.7 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 4-10 | 28.6 | -15.9 | -44.6 | 0.11 |
| follow_move+rlm_quiet | early | <10k bets | 5-11 | 31.2 | -15.3 | -40.0 | 0.12 |
| rlm+rlm_quiet | early | <10k bets | 4-10 | 28.6 | -15.9 | -44.6 | 0.11 |
| pin_move+pin_value | early | <10k bets | 9-7 | 56.2 | 4.0 | 36.6 | 1.27 |
| consensus_gap+pin_move | early | <10k bets | 5-6 | 45.5 | 4.6 | 47.6 | 2.55 |
| consensus_gap+sharp_gap | early | <10k bets | 21-30 | 41.2 | 7.1 | -3.5 | 0.68 |
| pin_move+sharp_gap | early | <10k bets | 21-13 | 61.8 | 6.6 | 26.6 | 0.39 |
| consensus_gap+money_level | early | <10k bets | 13-4-1 | 76.5 | 22.0 | 36.3 | 0.98 |
| book_lag+consensus_gap | early | <10k bets | 5-4 | 55.6 | 19.2 | 41.7 | 0.72 |
| money_level+pre_move | early | <10k bets | 2-3 | 40.0 | -1.2 | -24.4 | -1.92 |
| pre_move+sharp_gap | early | <10k bets | 17-36 | 32.1 | -2.8 | -20.4 | -0.43 |
| consensus_gap+pin_value | early | <10k bets | 9-14 | 39.1 | -0.2 | 6.3 | 1.39 |
| money_level+pin_move | early | <10k bets | 27-15 | 64.3 | 1.6 | 6.9 | 0.7 |
| money_moving+pin_move | early | <10k bets | 2-1 | 66.7 | 15.7 | 27.1 | -1.0 |
| consensus_gap+pin_rlm | early | <10k bets | 3-9 | 25.0 | -2.7 | -6.8 | -0.48 |
| consensus_gap+pre_move | early | <10k bets | 8-24 | 25.0 | -2.7 | -22.7 | -0.29 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -27.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 4-9 | 30.8 | 1.6 | 1.0 | -0.37 |
| pin_rlm+sharp_gap | early | <10k bets | 4-9 | 30.8 | 1.6 | 1.0 | -0.37 |
| book_lag+money_level | early | <10k bets | 5-3 | 62.5 | -1.3 | 10.7 | -0.66 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 25.7 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 7-2 | 77.8 | 27.9 | 57.1 | -1.74 |
| money_moving+rlm_quiet | early | <10k bets | 2-1 | 66.7 | 20.3 | 27.8 | 0.33 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 39.0 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 3-9 | 25.0 | -8.5 | -24.7 | 1.08 |
| consensus_gap+money_moving | early | <10k bets | 3-2 | 60.0 | 23.4 | 16.2 | 1.72 |
| money_moving+pre_move | early | <10k bets | 2-1 | 66.7 | 32.5 | 34.4 | 1.63 |
| pin_rlm+pin_value | early | <10k bets | 1-3 | 25.0 | -2.7 | 32.5 | 0.6 |
| book_lag+pin_rlm | early | <10k bets | 1-0 | 100.0 | 72.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | <10k bets | 3-0 | 100.0 | 72.3 | 120.7 | -4.4 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 72.3 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | <10k bets | 5-7 | 41.7 | -17.5 | -20.1 | -0.58 |
| money_moving+rlm | early | <10k bets | 1-1 | 50.0 | 11.0 | 0.0 | 0.5 |
| pin_move+rlm | early | <10k bets | 0-2 | 0.0 | -61.0 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 0-2 | 0.0 | -61.0 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 3-3 | 50.0 | 19.1 | 84.2 | 1.2 |
| pin_move+pre_move | early | <10k bets | 3-3 | 50.0 | 19.1 | 84.2 | 1.2 |
| book_lag+pin_move | early | <10k bets | 4-0 | 100.0 | 36.2 | 74.7 | 0.12 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 45.7 | 142.2 | 0.72 |
| money_level+pin_value | early | pin $10-50k | 11-3 | 78.6 | 19.7 | 48.3 | 0.14 |
| money_level+sharp_gap | early | pin $10-50k | 19-17 | 52.8 | -3.3 | -2.6 | -0.5 |
| pin_value+sharp_gap | early | pin $10-50k | 9-3 | 75.0 | 18.3 | 42.2 | -0.12 |
| money_level+pre_move | early | pin $10-50k | 0-2 | 0.0 | -43.0 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | pin $10-50k | 3-7 | 30.0 | -5.2 | -32.6 | -1.84 |
| consensus_gap+pre_move | early | pin $10-50k | 2-3 | 40.0 | 12.3 | -9.2 | -1.04 |
| consensus_gap+sharp_gap | early | pin $10-50k | 6-3 | 66.7 | 26.6 | 32.7 | -0.47 |
| follow_move+money_level | early | pin $10-50k | 8-7 | 53.3 | -3.3 | 1.8 | -0.07 |
| follow_move+money_moving | early | pin $10-50k | 3-1 | 75.0 | 19.5 | 45.3 | 0.0 |
| follow_move+pin_value | early | pin $10-50k | 5-0 | 100.0 | 39.0 | 88.5 | 0.2 |
| follow_move+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 0.9 | 9.1 | -0.07 |
| money_level+money_moving | early | pin $10-50k | 3-2 | 60.0 | 3.4 | 15.9 | -0.6 |
| money_moving+pin_value | early | pin $10-50k | 5-1 | 83.3 | 26.0 | 58.9 | 0.42 |
| money_moving+sharp_gap | early | pin $10-50k | 3-2 | 60.0 | 5.7 | 19.4 | -0.32 |
| book_lag+consensus_gap | early | pin $10-50k | 3-1 | 75.0 | 36.1 | 113.5 | 0.88 |
| money_level+pin_move | early | pin $10-50k | 7-5 | 58.3 | 1.0 | 9.3 | 0.02 |
| money_moving+pin_move | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 90.7 | 0.0 |
| follow_move+rlm | early | pin $10-50k | 3-4 | 42.9 | -2.4 | -16.7 | 0.29 |
| follow_move+rlm_quiet | early | pin $10-50k | 4-5 | 44.4 | -4.3 | -14.8 | 0.28 |
| rlm+rlm_quiet | early | pin $10-50k | 3-4 | 42.9 | -2.4 | -16.7 | 0.29 |
| book_lag+money_level | early | pin $10-50k | 2-2 | 50.0 | -11.0 | -6.7 | 0.0 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 22.3 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 4-2 | 66.7 | 16.8 | 34.3 | -2.22 |
| money_moving+rlm_quiet | early | pin $10-50k | 2-0 | 100.0 | 50.0 | 91.6 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 39.0 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 6-2 | 75.0 | 15.4 | 38.8 | 1.98 |
| consensus_gap+pin_value | early | pin $10-50k | 5-2 | 71.4 | 18.3 | 71.4 | 0.09 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 2-0 | 100.0 | 72.3 | 114.0 | -5.4 |
| consensus_gap+money_moving | early | pin $10-50k | 2-0 | 100.0 | 55.7 | 97.1 | 1.95 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 5.6 | -30.7 | -0.93 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.3 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 72.3 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-2 | 33.3 | 5.6 | -30.7 | -0.93 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-2 | 33.3 | 5.6 | -30.7 | -0.93 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 3-3 | 50.0 | -7.3 | -5.2 | -0.67 |
| pin_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 39.0 | 87.8 | 1.25 |
| pin_move+sharp_gap | early | pin $10-50k | 5-3 | 62.5 | 7.0 | 16.3 | -1.57 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 39.0 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 2-0 | 100.0 | 39.0 | 86.6 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 47.3 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-2 | 33.3 | -20.3 | -37.9 | 4.93 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -27.7 | -100.0 | 0.0 |
| pin_value+pre_move | early | pin $10-50k | 0-1 | 0.0 | -39.0 | -100.0 | -1.0 |
| money_moving+rlm | early | pin $10-50k | 1-0 | 100.0 | 61.0 | 100.0 | 1.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 20.3 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -39.0 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -27.8 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -16.6 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 39.0 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -27.7 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -27.7 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.3 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -72.3 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 8-7 | 53.3 | 0.3 | 0.1 | -0.03 |
| money_level+sharp_gap | early | pin limit <$10k | 46-20 | 69.7 | 13.2 | 25.3 | -0.18 |
| pin_value+sharp_gap | early | pin limit <$10k | 13-14 | 48.1 | 4.3 | 3.1 | 0.61 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -44.3 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -27.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -27.7 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.8 | -67.9 | -0.08 |
| follow_move+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.8 | -67.9 | -0.08 |
| rlm+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.8 | -67.9 | -0.08 |
| pin_move+pin_value | early | pin limit <$10k | 5-7 | 41.7 | -7.6 | 19.6 | 1.28 |
| consensus_gap+pin_move | early | pin limit <$10k | 4-4 | 50.0 | 14.0 | 79.6 | 1.65 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 11-24 | 31.4 | -1.1 | -17.3 | 0.36 |
| money_level+money_moving | early | pin limit <$10k | 9-4 | 69.2 | 11.2 | 19.6 | -0.78 |
| pin_move+sharp_gap | early | pin limit <$10k | 16-9 | 64.0 | 9.6 | 35.0 | 0.81 |
| follow_move+money_level | early | pin limit <$10k | 6-4-1 | 60.0 | 0.9 | 12.5 | -1.05 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -16.6 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 19.9 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 8.3 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 13-24 | 35.1 | 0.7 | -9.1 | -0.04 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-12 | 25.0 | -8.3 | -22.2 | 1.96 |
| money_moving+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 4.6 | 0.5 | -0.62 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 2-7 | 22.2 | -5.5 | 1.1 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 6-18 | 25.0 | -2.7 | -15.4 | -0.22 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -27.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 3-7 | 30.0 | 0.4 | 10.5 | -0.2 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 3-7 | 30.0 | 0.4 | 10.5 | -0.2 |
| money_moving+pin_value | early | pin limit <$10k | 2-2 | 50.0 | 8.3 | -5.1 | 0.75 |
| pin_value+pre_move | early | pin limit <$10k | 3-8 | 27.3 | -5.7 | -17.8 | 1.27 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 16.6 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 0-1 | 0.0 | -27.7 | -100.0 | 5.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 4-3 | 57.1 | -0.7 | 12.2 | 0.14 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -2.7 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 20-9 | 69.0 | 4.4 | 9.5 | 0.82 |
| book_lag+consensus_gap | early | pin limit <$10k | 1-3 | 25.0 | -11.0 | -53.2 | 1.35 |
| follow_move+pin_move | early | pin limit <$10k | 2-4 | 33.3 | -27.6 | -34.9 | -0.5 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -61.0 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 0-2 | 0.0 | -61.0 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | pin limit <$10k | 0-2 | 0.0 | -61.0 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | pin limit <$10k | 3-2 | 60.0 | 28.4 | 121.0 | 1.44 |
| pin_move+pre_move | early | pin limit <$10k | 3-2 | 60.0 | 28.4 | 121.0 | 1.44 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | -1.9 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 2-0 | 100.0 | 33.4 | 62.7 | -1.75 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 39.0 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 39.0 | 87.0 | 1.0 |
| money_moving+pin_move | early | pin limit <$10k | 0-1 | 0.0 | -53.0 | -100.0 | -3.0 |
