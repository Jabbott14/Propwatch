# NFL scorecard

Generated 2026-12-02 11:05 UTC. 71 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 28 on or after it (forward).**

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
this sample ran **61.4% favourites** (n=70)
**53.5% overs** (n=71) and **74.6% moneyline favourites** (n=71) and **50.7% team-total overs** (n=142).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=28 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 2-6 | 25.0 | 47.2 | -22.2 | -4.07 | -50.9 | 0.06 | 25.0 | keep collecting (8/30) |
| pin_move | both | 9-10 | 47.4 | 55.3 | -7.9 | -3.83 | -20.2 | 0.92 | 52.6 | keep collecting (19/30) |
| pin_rlm | both | 1-3 | 25.0 | 35.7 | -10.7 | -2.05 | -51.2 | -0.93 | 25.0 | keep collecting (4/30) |
| pre_move | both | 8-19 | 29.6 | 37.4 | -7.8 | -8.83 | -32.7 | -0.62 | 37.0 | keep collecting (27/30) |
| follow_move | both | 10-13-1 | 43.5 | 49.8 | -6.3 | -3.69 | -15.4 | -0.38 | 20.8 | keep collecting (23/30) |
| rlm | both | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | both | 49-33-1 | 59.8 | 57.1 | 2.6 | +1.11 | 1.3 | 0.06 | 37.3 | no edge shown yet |
| sharp_gap | both | 31-38 | 44.9 | 45.9 | -1.0 | -7.91 | -11.5 | 0.36 | 47.8 | no edge shown yet |
| pin_value | both | 17-22 | 43.6 | 48.6 | -5.0 | -4.37 | -11.2 | 0.45 | 41.0 | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 45.7 | 25.7 | +5.4 | 77.1 | -4.26 | 28.6 | keep collecting (7/30) |
| consensus_gap | both | 14-22-1 | 38.9 | 37.7 | 1.2 | -1.71 | -4.6 | 0.91 | 45.9 | DROP: below break-even |
| consensus_gap+money_level | both | 6-3-1 | 66.7 | 53.1 | 13.6 | +2.16 | 21.6 | 2.41 | 50.0 | keep collecting (9/30) |
| consensus_gap+pin_value | both | 4-6 | 40.0 | 42.7 | -2.7 | +0.14 | 1.4 | 1.07 | 30.0 | keep collecting (10/30) |
| consensus_gap+sharp_gap | both | 9-15 | 37.5 | 37.1 | 0.4 | -4.52 | -18.8 | 1.02 | 45.8 | keep collecting (24/30) |
| follow_move+rlm | both | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 2-6 | 25.0 | 47.2 | -22.2 | -4.07 | -50.9 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 6-5 | 54.5 | 53.4 | 1.2 | +0.19 | 1.7 | 0.23 | 27.3 | keep collecting (11/30) |
| money_level+sharp_gap | both | 17-13 | 56.7 | 53.6 | 3.1 | +1.61 | 5.4 | 0.84 | 56.7 | no edge shown yet |
| pin_value+sharp_gap | both | 6-8 | 42.9 | 46.3 | -3.5 | -2.81 | -20.1 | 0.56 | 50.0 | keep collecting (14/30) |
| rlm+rlm_quiet | both | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| money_level+pin_move | both | 8-8 | 50.0 | 57.4 | -7.4 | -2.78 | -17.4 | 1.09 | 56.2 | keep collecting (16/30) |
| pre_move+sharp_gap | both | 8-19 | 29.6 | 37.4 | -7.8 | -8.83 | -32.7 | -0.62 | 37.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 3-13 | 18.8 | 32.1 | -13.4 | -7.68 | -48.0 | -0.44 | 31.2 | keep collecting (16/30) |
| pin_value+pre_move | both | 1-4 | 20.0 | 37.9 | -17.9 | -3.17 | -63.3 | 0.86 | 60.0 | keep collecting (5/30) |
| follow_move+money_level | both | 6-5-1 | 54.5 | 51.5 | 3.0 | +0.56 | 4.7 | -0.42 | 25.0 | keep collecting (11/30) |
| follow_move+pin_move | both | 1-3 | 25.0 | 52.8 | -27.8 | -2.05 | -51.2 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+sharp_gap | both | 2-3 | 40.0 | 51.1 | -11.1 | -1.05 | -21.0 | -0.1 | 40.0 | keep collecting (5/30) |
| pin_move+sharp_gap | both | 5-5 | 50.0 | 51.8 | -1.8 | -0.5 | -5.0 | 1.05 | 70.0 | keep collecting (10/30) |
| book_lag+money_level | both | 2-0 | 100.0 | 61.7 | 38.3 | +1.25 | 62.7 | -1.25 | 50.0 | keep collecting (2/30) |
| book_lag+pin_move | both | 2-0 | 100.0 | 61.7 | 38.3 | +1.25 | 62.7 | -1.25 | 50.0 | keep collecting (2/30) |
| consensus_gap+follow_move | both | 1-1-1 | 50.0 | 55.6 | -5.6 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | both | 1-1 | 50.0 | 55.6 | -5.6 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | both | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | both | 1-1 | 50.0 | 39.3 | 10.7 | -0.05 | -2.4 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_rlm+pre_move | both | 1-3 | 25.0 | 35.7 | -10.7 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 1-3 | 25.0 | 35.7 | -10.7 | -2.05 | -51.2 | -0.93 | 25.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+consensus_gap | both | 2-1 | 66.7 | 32.1 | 34.5 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | both | 2-0 | 100.0 | 32.1 | 67.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 3-0 | 100.0 | 39.9 | 60.1 | +3.41 | 113.7 | -4.37 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 43.8 | 56.2 | +4.47 | 223.5 | 0.55 | 50.0 | keep collecting (2/30) |
| pin_move+pin_value | both | 1-2 | 33.3 | 54.9 | -21.6 | -1.13 | -37.7 | 0.67 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_move | both | 0-3 | 0.0 | 51.9 | -51.9 | -3.0 | -100.0 | 4.6 | 66.7 | keep collecting (3/30) |
| rlm_quiet | spread | 2-6 | 25.0 | 47.2 | -22.2 | -4.07 | -50.9 | 0.06 | 25.0 | keep collecting (8/30) |
| pin_move | moneyline | 3-4 | 42.9 | 62.8 | -19.9 | -3.28 | -46.9 | 2.57 | 71.4 | keep collecting (7/30) |
| pin_move | spread | 2-4 | 33.3 | 51.9 | -18.5 | -2.18 | -36.3 | -0.08 | 33.3 | keep collecting (6/30) |
| pin_move | total | 4-2 | 66.7 | 50.0 | 16.7 | +1.63 | 27.2 | 0.0 | 50.0 | keep collecting (6/30) |
| pin_rlm | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | -1.57 | 0.0 | keep collecting (3/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 4-13 | 23.5 | 32.1 | -8.6 | -6.48 | -38.1 | -1.16 | 29.4 | keep collecting (17/30) |
| pre_move | total | 4-6 | 40.0 | 46.4 | -6.4 | -2.35 | -23.5 | 0.3 | 50.0 | keep collecting (10/30) |
| follow_move | spread | 10-13-1 | 43.5 | 49.8 | -6.3 | -3.69 | -15.4 | -0.38 | 20.8 | keep collecting (23/30) |
| rlm | spread | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | keep collecting (7/30) |
| rlm_ratio | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level | moneyline | 20-8 | 71.4 | 66.6 | 4.8 | -0.06 | -0.2 | 0.61 | 50.0 | keep collecting (28/30) |
| money_level | spread | 15-11-1 | 57.7 | 52.1 | 5.6 | +2.32 | 8.6 | -0.06 | 29.6 | keep collecting (26/30) |
| money_level | total | 14-14 | 50.0 | 52.3 | -2.3 | -1.14 | -4.1 | -0.39 | 32.1 | keep collecting (28/30) |
| sharp_gap | moneyline | 7-17 | 29.2 | 39.6 | -10.4 | -8.34 | -34.8 | 0.71 | 45.8 | keep collecting (24/30) |
| sharp_gap | spread | 12-8 | 60.0 | 50.0 | 10.0 | +2.61 | 13.0 | 0.15 | 45.0 | keep collecting (20/30) |
| sharp_gap | total | 12-13 | 48.0 | 48.7 | -0.7 | -2.17 | -8.7 | 0.2 | 52.0 | keep collecting (25/30) |
| pin_value | moneyline | 1-4 | 20.0 | 32.1 | -12.1 | -0.4 | -8.0 | 2.04 | 40.0 | keep collecting (5/30) |
| pin_value | spread | 6-2 | 75.0 | 54.2 | 20.8 | +3.19 | 39.8 | 0.31 | 25.0 | keep collecting (8/30) |
| pin_value | total | 3-6 | 33.3 | 48.8 | -15.5 | -3.35 | -37.2 | 0.33 | 55.6 | keep collecting (9/30) |
| pin_value | tt_away | 2-3 | 40.0 | 50.7 | -10.7 | -1.42 | -28.4 | 0.2 | 40.0 | keep collecting (5/30) |
| pin_value | tt_home | 5-7 | 41.7 | 50.6 | -8.9 | -2.39 | -19.9 | 0.08 | 41.7 | keep collecting (12/30) |
| book_lag | moneyline | 4-2 | 66.7 | 44.0 | 22.6 | +4.53 | 75.4 | -5.3 | 16.7 | keep collecting (6/30) |
| book_lag | spread | 1-0 | 100.0 | 55.6 | 44.4 | +0.87 | 87.0 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap | moneyline | 8-20 | 28.6 | 33.4 | -4.8 | -4.75 | -17.0 | 1.18 | 46.4 | keep collecting (28/30) |
| consensus_gap | spread | 6-2-1 | 75.0 | 52.8 | 22.2 | +3.04 | 33.7 | 0.06 | 44.4 | keep collecting (8/30) |
| consensus_gap+pin_value | moneyline | 1-4 | 20.0 | 32.1 | -12.1 | -0.4 | -8.0 | 2.04 | 40.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 3-13 | 18.8 | 32.1 | -13.4 | -7.68 | -48.0 | -0.44 | 31.2 | keep collecting (16/30) |
| consensus_gap+sharp_gap | moneyline | 4-14 | 22.2 | 32.1 | -9.9 | -7.72 | -42.9 | 1.08 | 38.9 | keep collecting (18/30) |
| pin_value+pre_move | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pin_value+sharp_gap | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | 0.77 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | moneyline | 4-13 | 23.5 | 32.1 | -8.6 | -6.48 | -38.1 | -1.16 | 29.4 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 67.9 | 32.1 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 67.9 | 32.1 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | moneyline | 3-3 | 50.0 | 67.9 | -17.9 | -2.28 | -38.1 | 3.0 | 83.3 | keep collecting (6/30) |
| consensus_gap+pin_rlm | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+pin_value | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 | -1.57 | 0.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 2-1 | 66.7 | 32.1 | 34.5 | +3.94 | 131.3 | -0.7 | 33.3 | keep collecting (3/30) |
| book_lag+pre_move | moneyline | 2-0 | 100.0 | 32.1 | 67.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| book_lag+sharp_gap | moneyline | 2-0 | 100.0 | 32.1 | 67.9 | +2.54 | 127.0 | -7.55 | 0.0 | keep collecting (2/30) |
| money_level+sharp_gap | moneyline | 3-3 | 50.0 | 61.9 | -11.9 | -0.86 | -14.4 | 3.85 | 83.3 | keep collecting (6/30) |
| pin_move+sharp_gap | moneyline | 0-3 | 0.0 | 56.0 | -56.0 | -3.0 | -100.0 | 2.0 | 66.7 | keep collecting (3/30) |
| consensus_gap+pin_move | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | 6.4 | 50.0 | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+pre_move | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 32.1 | 67.9 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.04 | -1.9 | 12.8 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_level | spread | 5-2-1 | 71.4 | 54.0 | 17.5 | +2.2 | 27.5 | -0.19 | 37.5 | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 3-2 | 60.0 | 53.3 | 6.7 | +0.54 | 10.7 | 0.1 | 20.0 | keep collecting (5/30) |
| consensus_gap+sharp_gap | spread | 5-1 | 83.3 | 51.9 | 31.5 | +3.2 | 53.4 | 0.83 | 66.7 | keep collecting (6/30) |
| follow_move+rlm | spread | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 2-6 | 25.0 | 47.2 | -22.2 | -4.07 | -50.9 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 6-2 | 75.0 | 54.2 | 20.8 | +3.19 | 39.8 | 0.31 | 25.0 | redundant -- identical record to pin_value alone, not independent confirmation |
| money_level+sharp_gap | spread | 8-4 | 66.7 | 51.9 | 14.8 | +3.06 | 25.5 | 0.33 | 50.0 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 4-1 | 80.0 | 53.3 | 26.7 | +2.44 | 48.9 | 0.5 | 40.0 | keep collecting (5/30) |
| rlm+rlm_quiet | spread | 2-5 | 28.6 | 46.0 | -17.5 | -3.07 | -43.9 | 0.0 | 14.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+money_level | spread | 6-5-1 | 54.5 | 51.5 | 3.0 | +0.56 | 4.7 | -0.42 | 25.0 | keep collecting (11/30) |
| follow_move+pin_move | spread | 1-3 | 25.0 | 52.8 | -27.8 | -2.05 | -51.2 | -0.5 | 25.0 | keep collecting (4/30) |
| follow_move+sharp_gap | spread | 2-3 | 40.0 | 51.1 | -11.1 | -1.05 | -21.0 | -0.1 | 40.0 | keep collecting (5/30) |
| money_level+pin_move | spread | 2-4 | 33.3 | 51.9 | -18.5 | -2.18 | -36.3 | -0.08 | 33.3 | redundant -- identical record to pin_move alone, not independent confirmation |
| pin_move+sharp_gap | spread | 2-2 | 50.0 | 52.8 | -2.8 | -0.18 | -4.4 | -0.12 | 50.0 | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 1-1-1 | 50.0 | 55.6 | -5.6 | -0.17 | -5.6 | -1.17 | 33.3 | keep collecting (2/30) |
| follow_move+pin_value | spread | 1-1 | 50.0 | 55.6 | -5.6 | -0.17 | -8.4 | 0.5 | 50.0 | keep collecting (2/30) |
| follow_move+rlm_ratio | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet+rlm_ratio | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| rlm_ratio+sharp_gap | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 1-0 | 100.0 | 55.6 | 44.4 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 1-0 | 100.0 | 55.6 | 44.4 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 1-0 | 100.0 | 55.6 | 44.4 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+sharp_gap | spread | 1-0 | 100.0 | 55.6 | 44.4 | +0.87 | 87.0 | 2.0 | 100.0 | redundant -- identical record to book_lag alone, not independent confirmation |
| pin_move+pin_value | spread | 1-1 | 50.0 | 55.6 | -5.6 | -0.13 | -6.5 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 55.6 | -55.6 | -1.0 | -100.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 3-1 | 75.0 | 50.0 | 25.0 | +1.68 | 41.9 | 0.0 | 50.0 | keep collecting (4/30) |
| pre_move+sharp_gap | total | 4-6 | 40.0 | 46.4 | -6.4 | -2.35 | -23.5 | 0.3 | 50.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 6-6 | 50.0 | 51.2 | -1.2 | -0.59 | -4.9 | -0.17 | 50.0 | keep collecting (12/30) |
| pin_value+pre_move | total | 1-1 | 50.0 | 46.4 | 3.6 | -0.17 | -8.4 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_value+sharp_gap | total | 2-4 | 33.3 | 47.6 | -14.3 | -2.26 | -37.6 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_move+sharp_gap | total | 3-0 | 100.0 | 46.4 | 53.6 | +2.68 | 89.3 | 1.67 | 100.0 | keep collecting (3/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 0-1 | 0.0 | 53.6 | -53.6 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 0-3 | 0.0 | 51.2 | -51.2 | -3.0 | -100.0 | 0.0 | 33.3 | keep collecting (3/30) |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 14-21-1 | 40.0 | 43.5 | -3.5 | -7.19 | -20.0 |  |  | no edge shown yet |
| pin_move | both | 33-35 | 48.5 | 50.0 | -1.5 | -7.22 | -10.6 |  |  | no edge shown yet |
| money_delta | both | 10-14 | 41.7 | 44.8 | -3.2 | -1.34 | -5.6 |  |  | keep collecting (24/30) |
| pin_rlm | both | 1-10 | 9.1 | 40.0 | -31.0 | -9.13 | -83.0 |  |  | keep collecting (11/30) |
| pre_move | both | 1-3 | 25.0 | 35.2 | -10.2 | -2.04 | -51.0 |  |  | keep collecting (4/30) |
| follow_move | both | 55-51-1 | 51.9 | 50.5 | 1.4 | -3.69 | -3.4 |  |  | no edge shown yet |
| rlm | both | 14-22-1 | 38.9 | 44.2 | -5.3 | -8.19 | -22.1 |  |  | DROP: below break-even |
| rlm_ratio | both | 1-8 | 11.1 | 41.8 | -30.7 | -7.13 | -79.2 |  |  | keep collecting (9/30) |
| money_level | both | 49-33-1 | 59.8 | 55.9 | 3.9 | +3.3 | 4.0 |  |  | no edge shown yet |
| sharp_gap | both | 30-42-1 | 41.7 | 46.7 | -5.1 | -10.06 | -13.8 |  |  | DROP: below break-even |
| money_moving | both | 39-38-1 | 50.6 | 51.3 | -0.6 | -0.65 | -0.8 |  |  | no edge shown yet |
| pin_value | both | 28-41 | 40.6 | 48.2 | -7.6 | -12.2 | -17.7 |  |  | DROP: below break-even |
| consensus_gap | both | 10-21-1 | 32.3 | 34.4 | -2.2 | -1.4 | -4.4 |  |  | DROP: below break-even |
| follow_move+money_level | both | 18-14 | 56.2 | 57.5 | -1.3 | -0.97 | -3.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 14-16-1 | 46.7 | 52.6 | -6.0 | -4.11 | -13.3 |  |  | no edge shown yet |
| money_level+money_moving | both | 25-18 | 58.1 | 56.3 | 1.8 | +2.06 | 4.8 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 6-11 | 35.3 | 44.1 | -8.8 | -5.62 | -33.1 |  |  | keep collecting (17/30) |
| money_moving+pin_move | both | 14-14 | 50.0 | 50.9 | -0.9 | -1.98 | -7.1 |  |  | keep collecting (28/30) |
| money_moving+sharp_gap | both | 20-25 | 44.4 | 48.7 | -4.2 | -4.18 | -9.3 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 14-19 | 42.4 | 46.5 | -4.1 | -6.13 | -18.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 1-9 | 10.0 | 32.1 | -22.1 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm | both | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | both | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_ratio | both | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+sharp_gap | both | 5-16-1 | 23.8 | 33.3 | -9.4 | -6.26 | -28.5 |  |  | keep collecting (21/30) |
| follow_move+rlm | both | 14-22-1 | 38.9 | 44.2 | -5.3 | -8.19 | -22.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 14-21-1 | 40.0 | 43.5 | -3.5 | -7.19 | -20.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-8 | 11.1 | 41.8 | -30.7 | -7.13 | -79.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 13-19 | 40.6 | 48.5 | -7.9 | -7.0 | -21.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 14-21-1 | 40.0 | 43.5 | -3.5 | -7.19 | -20.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-8 | 11.1 | 41.8 | -30.7 | -7.13 | -79.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 6-12 | 33.3 | 45.5 | -12.2 | -6.46 | -35.9 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | both | 1-7 | 12.5 | 38.5 | -26.0 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| rlm_quiet+sharp_gap | both | 6-11 | 35.3 | 44.2 | -8.9 | -5.46 | -32.1 |  |  | keep collecting (17/30) |
| rlm_ratio+sharp_gap | both | 1-8 | 11.1 | 41.8 | -30.7 | -7.13 | -79.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 30-30 | 50.0 | 50.9 | -0.9 | -4.87 | -8.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 1-7 | 12.5 | 43.0 | -30.5 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | both | 1-6 | 14.3 | 44.6 | -30.3 | -5.13 | -73.3 |  |  | keep collecting (7/30) |
| money_moving+rlm | both | 5-8-1 | 38.5 | 47.6 | -9.2 | -3.45 | -24.6 |  |  | keep collecting (13/30) |
| money_moving+rlm_quiet | both | 5-7-1 | 41.7 | 45.9 | -4.3 | -2.45 | -18.9 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | both | 1-5 | 16.7 | 46.6 | -30.0 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| pin_move+pin_rlm | both | 1-10 | 9.1 | 40.0 | -31.0 | -9.13 | -83.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | both | 13-18 | 41.9 | 44.9 | -2.9 | -5.23 | -16.9 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 13-17 | 43.3 | 44.1 | -0.8 | -4.23 | -14.1 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 1-7 | 12.5 | 43.0 | -30.5 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+rlm | both | 1-7 | 12.5 | 43.0 | -30.5 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+rlm_quiet | both | 1-6 | 14.3 | 39.5 | -25.2 | -5.13 | -73.3 |  |  | keep collecting (7/30) |
| pin_rlm+rlm_ratio | both | 1-7 | 12.5 | 43.0 | -30.5 | -6.13 | -76.6 |  |  | keep collecting (8/30) |
| pin_rlm+sharp_gap | both | 1-10 | 9.1 | 40.0 | -31.0 | -9.13 | -83.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 17-10 | 63.0 | 56.4 | 6.5 | +2.32 | 8.6 |  |  | keep collecting (27/30) |
| money_level+sharp_gap | both | 15-16-1 | 48.4 | 52.7 | -4.3 | -1.25 | -3.9 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 1-10 | 9.1 | 32.1 | -23.1 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| pin_move+pin_value | both | 8-10 | 44.4 | 43.4 | 1.0 | -2.96 | -16.5 |  |  | keep collecting (18/30) |
| follow_move+money_delta | both | 3-5 | 37.5 | 49.8 | -12.3 | -2.27 | -28.4 |  |  | keep collecting (8/30) |
| money_delta+pin_move | both | 3-7 | 30.0 | 46.2 | -16.2 | -4.27 | -42.7 |  |  | keep collecting (10/30) |
| money_delta+rlm | both | 3-5 | 37.5 | 49.8 | -12.3 | -2.27 | -28.4 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | both | 3-4 | 42.9 | 47.2 | -4.3 | -1.27 | -18.2 |  |  | keep collecting (7/30) |
| money_delta+sharp_gap | both | 7-9 | 43.8 | 44.1 | -0.3 | +0.97 | 6.1 |  |  | keep collecting (16/30) |
| consensus_gap+money_delta | both | 3-2 | 60.0 | 32.1 | 27.9 | +4.21 | 84.2 |  |  | keep collecting (5/30) |
| consensus_gap+money_moving | both | 4-9 | 30.8 | 35.7 | -5.0 | +1.01 | 7.8 |  |  | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 0-6 | 0.0 | 32.1 | -32.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | both | 3-8 | 27.3 | 36.4 | -9.1 | -0.88 | -8.0 |  |  | keep collecting (11/30) |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 7-9 | 43.8 | 45.3 | -1.5 | +0.97 | 6.1 |  |  | keep collecting (16/30) |
| money_delta+pin_rlm | both | 0-4 | 0.0 | 44.1 | -44.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_delta+pin_value | both | 1-3 | 25.0 | 44.6 | -19.6 | -2.09 | -52.3 |  |  | keep collecting (4/30) |
| money_delta+pre_move | both | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_value | both | 7-9 | 43.8 | 45.7 | -1.9 | +0.1 | 0.6 |  |  | keep collecting (16/30) |
| money_moving+pre_move | both | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 35.0 | -15.0 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 1-3 | 25.0 | 35.2 | -10.2 | -2.04 | -51.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 9-7 | 56.2 | 50.0 | 6.2 | +0.85 | 5.3 |  |  | keep collecting (16/30) |
| consensus_gap+money_level | both | 4-3-1 | 57.1 | 42.2 | 15.0 | +2.65 | 33.1 |  |  | keep collecting (7/30) |
| follow_move+pin_value | both | 6-6 | 50.0 | 43.5 | 6.5 | -0.7 | -5.9 |  |  | keep collecting (12/30) |
| pin_value+rlm | both | 3-4 | 42.9 | 40.3 | 2.6 | -1.34 | -19.2 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | both | 3-4 | 42.9 | 40.3 | 2.6 | -1.34 | -19.2 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | both | 0-2 | 0.0 | 56.2 | -56.2 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | both | 1-2 | 33.3 | 36.9 | -3.6 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_delta+money_level | both | 2-0 | 100.0 | 32.1 | 67.9 | +3.76 | 188.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| rlm_quiet | spread | 3-10-1 | 23.1 | 47.9 | -24.8 | -7.06 | -50.4 |  |  | keep collecting (13/30) |
| rlm_quiet | total | 10-3 | 76.9 | 47.0 | 29.9 | +6.15 | 47.3 |  |  | keep collecting (13/30) |
| pin_move | moneyline | 7-16 | 30.4 | 50.8 | -20.3 | -12.0 | -52.2 |  |  | keep collecting (23/30) |
| pin_move | spread | 5-15 | 25.0 | 50.0 | -25.0 | -10.29 | -51.5 |  |  | keep collecting (20/30) |
| pin_move | total | 21-3 | 87.5 | 49.4 | 38.1 | +16.07 | 67.0 |  |  | keep collecting (24/30) |
| pin_move | tt_home | 0-1 | 0.0 | 46.4 | -46.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta | moneyline | 3-3 | 50.0 | 38.1 | 11.9 | +3.21 | 53.5 |  |  | keep collecting (6/30) |
| money_delta | spread | 3-4 | 42.9 | 46.0 | -3.2 | -1.28 | -18.3 |  |  | keep collecting (7/30) |
| money_delta | total | 4-7 | 36.4 | 47.7 | -11.4 | -3.27 | -29.8 |  |  | keep collecting (11/30) |
| pin_rlm | moneyline | 0-7 | 0.0 | 37.2 | -37.2 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_rlm | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pre_move | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pre_move | spread | 1-0 | 100.0 | 44.4 | 55.6 | +0.96 | 96.2 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 8-17 | 32.0 | 53.6 | -21.6 | -12.33 | -49.3 |  |  | keep collecting (25/30) |
| follow_move | spread | 8-17-1 | 32.0 | 50.7 | -18.7 | -9.42 | -36.2 |  |  | keep collecting (25/30) |
| follow_move | total | 18-4 | 81.8 | 48.7 | 33.1 | +12.42 | 56.5 |  |  | keep collecting (22/30) |
| follow_move | tt_away | 11-4 | 73.3 | 48.8 | 24.5 | +5.82 | 38.8 |  |  | keep collecting (15/30) |
| follow_move | tt_home | 10-9 | 52.6 | 49.4 | 3.2 | -0.19 | -1.0 |  |  | keep collecting (19/30) |
| rlm | moneyline | 1-9 | 10.0 | 35.7 | -25.7 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| rlm | spread | 3-10-1 | 23.1 | 47.9 | -24.8 | -7.06 | -50.4 |  |  | keep collecting (13/30) |
| rlm | total | 10-3 | 76.9 | 47.0 | 29.9 | +6.15 | 47.3 |  |  | keep collecting (13/30) |
| rlm_ratio | moneyline | 0-5 | 0.0 | 39.3 | -39.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level | moneyline | 21-7 | 75.0 | 62.8 | 12.2 | +4.07 | 14.5 |  |  | keep collecting (28/30) |
| money_level | spread | 13-13-1 | 50.0 | 52.6 | -2.6 | -1.41 | -5.2 |  |  | keep collecting (26/30) |
| money_level | total | 15-13 | 53.6 | 52.0 | 1.5 | +0.63 | 2.3 |  |  | keep collecting (28/30) |
| sharp_gap | moneyline | 7-18 | 28.0 | 39.3 | -11.3 | -7.31 | -29.2 |  |  | keep collecting (25/30) |
| sharp_gap | spread | 10-13-1 | 43.5 | 51.7 | -8.2 | -3.68 | -15.3 |  |  | keep collecting (23/30) |
| sharp_gap | total | 13-11 | 54.2 | 49.7 | 4.5 | +0.93 | 3.9 |  |  | keep collecting (24/30) |
| money_moving | moneyline | 14-12 | 53.8 | 52.7 | 1.1 | +2.57 | 9.9 |  |  | keep collecting (26/30) |
| money_moving | spread | 9-15-1 | 37.5 | 50.0 | -12.5 | -6.68 | -26.7 |  |  | keep collecting (24/30) |
| money_moving | total | 16-11 | 59.3 | 50.9 | 8.3 | +3.46 | 12.8 |  |  | keep collecting (27/30) |
| pin_value | moneyline | 2-7 | 22.2 | 32.1 | -9.9 | -0.75 | -8.3 |  |  | keep collecting (9/30) |
| pin_value | spread | 6-4 | 60.0 | 50.0 | 10.0 | +1.29 | 12.9 |  |  | keep collecting (10/30) |
| pin_value | total | 8-6 | 57.1 | 50.5 | 6.6 | +1.04 | 7.4 |  |  | keep collecting (14/30) |
| pin_value | tt_away | 4-13 | 23.5 | 50.6 | -27.1 | -9.37 | -55.1 |  |  | keep collecting (17/30) |
| pin_value | tt_home | 8-11 | 42.1 | 50.9 | -8.8 | -4.4 | -23.2 |  |  | keep collecting (19/30) |
| consensus_gap | moneyline | 9-19 | 32.1 | 32.1 | 0.0 | -0.27 | -1.0 |  |  | keep collecting (28/30) |
| consensus_gap | spread | 1-2-1 | 33.3 | 55.6 | -22.2 | -1.13 | -28.2 |  |  | keep collecting (3/30) |
| consensus_gap+follow_move | moneyline | 1-9 | 10.0 | 32.1 | -22.1 | -7.28 | -72.8 |  |  | keep collecting (10/30) |
| consensus_gap+rlm | moneyline | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | keep collecting (9/30) |
| consensus_gap+rlm_quiet | moneyline | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+rlm_ratio | moneyline | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+sharp_gap | moneyline | 5-15 | 25.0 | 32.1 | -7.1 | -5.26 | -26.3 |  |  | keep collecting (20/30) |
| follow_move+rlm | moneyline | 1-9 | 10.0 | 35.7 | -25.7 | -7.28 | -72.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 0-5 | 0.0 | 39.3 | -39.3 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 0-7 | 0.0 | 42.3 | -42.3 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_level+money_moving | moneyline | 12-5 | 70.6 | 61.6 | 9.0 | +3.32 | 19.5 |  |  | keep collecting (17/30) |
| rlm+rlm_quiet | moneyline | 1-8 | 11.1 | 32.1 | -21.0 | -6.28 | -69.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 0-5 | 0.0 | 39.3 | -39.3 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 0-5 | 0.0 | 39.3 | -39.3 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | moneyline | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | moneyline | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_ratio+sharp_gap | moneyline | 0-5 | 0.0 | 39.3 | -39.3 | -5.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 1-10 | 9.1 | 32.1 | -23.1 | -8.28 | -75.3 |  |  | keep collecting (11/30) |
| follow_move+pin_move | moneyline | 7-13 | 35.0 | 53.6 | -18.6 | -9.0 | -45.0 |  |  | keep collecting (20/30) |
| money_level+sharp_gap | moneyline | 4-3 | 57.1 | 52.6 | 4.6 | +1.71 | 24.5 |  |  | keep collecting (7/30) |
| money_moving+sharp_gap | moneyline | 5-10 | 33.3 | 44.0 | -10.7 | -2.84 | -18.9 |  |  | keep collecting (15/30) |
| pin_move+rlm | moneyline | 1-7 | 12.5 | 36.6 | -24.1 | -5.28 | -66.0 |  |  | keep collecting (8/30) |
| pin_move+rlm_quiet | moneyline | 1-6 | 14.3 | 32.1 | -17.9 | -4.28 | -61.1 |  |  | keep collecting (7/30) |
| consensus_gap+money_delta | moneyline | 3-2 | 60.0 | 32.1 | 27.9 | +4.21 | 84.2 |  |  | keep collecting (5/30) |
| consensus_gap+money_moving | moneyline | 4-7 | 36.4 | 32.1 | 4.2 | +3.01 | 27.4 |  |  | keep collecting (11/30) |
| consensus_gap+pin_rlm | moneyline | 0-6 | 0.0 | 32.1 | -32.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 2-7 | 22.2 | 32.1 | -9.9 | -0.75 | -8.3 |  |  | redundant -- identical record to pin_value alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_delta+money_moving | moneyline | 3-2 | 60.0 | 39.3 | 20.7 | +4.21 | 84.2 |  |  | keep collecting (5/30) |
| money_delta+pin_move | moneyline | 0-3 | 0.0 | 44.0 | -44.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_rlm | moneyline | 0-3 | 0.0 | 44.0 | -44.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_value | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+sharp_gap | moneyline | 3-3 | 50.0 | 38.1 | 11.9 | +3.21 | 53.5 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_moving+pin_move | moneyline | 2-6 | 25.0 | 54.5 | -29.5 | -4.91 | -61.3 |  |  | keep collecting (8/30) |
| money_moving+pin_rlm | moneyline | 0-3 | 0.0 | 44.0 | -44.0 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_value | moneyline | 1-4 | 20.0 | 32.1 | -12.1 | -0.2 | -4.0 |  |  | keep collecting (5/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pin_rlm | moneyline | 0-7 | 0.0 | 37.2 | -37.2 | -7.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | moneyline | 0-6 | 0.0 | 32.1 | -32.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+sharp_gap | moneyline | 0-8 | 0.0 | 36.6 | -36.6 | -8.0 | -100.0 |  |  | keep collecting (8/30) |
| pin_rlm+pin_value | moneyline | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+sharp_gap | moneyline | 0-7 | 0.0 | 37.2 | -37.2 | -7.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 0-6 | 0.0 | 32.1 | -32.1 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 7-6 | 53.8 | 65.1 | -11.3 | -3.05 | -23.4 |  |  | keep collecting (13/30) |
| follow_move+money_moving | moneyline | 3-6 | 33.3 | 59.9 | -26.6 | -4.23 | -47.0 |  |  | keep collecting (9/30) |
| money_level+pin_move | moneyline | 6-4 | 60.0 | 64.3 | -4.3 | -1.72 | -17.2 |  |  | keep collecting (10/30) |
| consensus_gap+money_level | moneyline | 3-1 | 75.0 | 32.1 | 42.9 | +3.78 | 94.5 |  |  | keep collecting (4/30) |
| follow_move+pin_value | moneyline | 0-4 | 0.0 | 32.1 | -32.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_value+rlm_quiet | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | moneyline | 0-4 | 0.0 | 41.1 | -41.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_move+rlm_ratio | moneyline | 0-4 | 0.0 | 41.1 | -41.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm | moneyline | 0-4 | 0.0 | 41.1 | -41.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_quiet | moneyline | 0-3 | 0.0 | 32.1 | -32.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| pin_rlm+rlm_ratio | moneyline | 0-4 | 0.0 | 41.1 | -41.1 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_moving+rlm | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+rlm_quiet | moneyline | 0-1 | 0.0 | 32.1 | -32.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+rlm_ratio | moneyline | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+rlm_ratio | moneyline | 0-2 | 0.0 | 32.1 | -32.1 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+money_delta | moneyline | 0-1 | 0.0 | 67.9 | -67.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+rlm | moneyline | 0-1 | 0.0 | 67.9 | -67.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+rlm_ratio | moneyline | 0-1 | 0.0 | 67.9 | -67.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+money_level | moneyline | 2-0 | 100.0 | 32.1 | 67.9 | +3.76 | 188.0 |  |  | keep collecting (2/30) |
| follow_move+money_level | spread | 3-7 | 30.0 | 53.3 | -23.3 | -4.2 | -42.0 |  |  | keep collecting (10/30) |
| follow_move+money_moving | spread | 4-10-1 | 28.6 | 50.0 | -21.4 | -6.21 | -41.4 |  |  | keep collecting (14/30) |
| money_level+money_moving | spread | 4-8 | 33.3 | 52.8 | -19.4 | -4.35 | -36.3 |  |  | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 2-2 | 50.0 | 52.8 | -2.8 | -0.18 | -4.4 |  |  | keep collecting (4/30) |
| follow_move+pin_move | spread | 5-13 | 27.8 | 50.6 | -22.8 | -8.29 | -46.1 |  |  | keep collecting (18/30) |
| follow_move+pin_rlm | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm | spread | 3-10-1 | 23.1 | 47.9 | -24.8 | -7.06 | -50.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 3-10-1 | 23.1 | 47.9 | -24.8 | -7.06 | -50.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 5-10 | 33.3 | 51.9 | -18.5 | -5.28 | -35.2 |  |  | keep collecting (15/30) |
| money_moving+pin_move | spread | 2-8 | 20.0 | 48.9 | -28.9 | -6.05 | -60.5 |  |  | keep collecting (10/30) |
| money_moving+pin_rlm | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 1-6-1 | 14.3 | 47.6 | -33.3 | -5.05 | -63.1 |  |  | keep collecting (7/30) |
| money_moving+rlm_quiet | spread | 1-6-1 | 14.3 | 47.6 | -33.3 | -5.05 | -63.1 |  |  | keep collecting (7/30) |
| money_moving+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 6-10 | 37.5 | 51.4 | -13.9 | -4.46 | -27.9 |  |  | keep collecting (16/30) |
| pin_move+pin_rlm | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 2-9 | 18.2 | 48.5 | -30.3 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| pin_move+rlm_quiet | spread | 2-9 | 18.2 | 48.5 | -30.3 | -7.1 | -64.5 |  |  | keep collecting (11/30) |
| pin_move+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+sharp_gap | spread | 4-9 | 30.8 | 50.4 | -19.7 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm+rlm | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 3-10-1 | 23.1 | 47.9 | -24.8 | -7.06 | -50.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-5 | 28.6 | 49.2 | -20.6 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 2-5 | 28.6 | 49.2 | -20.6 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| rlm_ratio+sharp_gap | spread | 0-3 | 0.0 | 44.4 | -44.4 | -3.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 4-8-1 | 33.3 | 53.7 | -20.4 | -4.35 | -33.5 |  |  | keep collecting (12/30) |
| pin_move+pin_value | spread | 0-2 | 0.0 | 44.4 | -44.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+pin_value | spread | 5-3 | 62.5 | 50.0 | 12.5 | +1.34 | 16.7 |  |  | keep collecting (8/30) |
| money_moving+pin_value | spread | 1-2 | 33.3 | 51.9 | -18.5 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pin_move | spread | 2-5 | 28.6 | 52.4 | -23.8 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| consensus_gap+money_level | spread | 1-2-1 | 33.3 | 55.6 | -22.2 | -1.13 | -28.2 |  |  | redundant -- identical record to consensus_gap alone, not independent confirmation |
| consensus_gap+money_moving | spread | 0-2 | 0.0 | 55.6 | -55.6 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-0 | 100.0 | 44.4 | 55.6 | +0.96 | 96.2 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 1-1 | 50.0 | 55.6 | -5.6 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| consensus_gap+sharp_gap | spread | 0-1-1 | 0.0 | 55.6 | -55.6 | -1.0 | -50.0 |  |  | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-3 | 25.0 | 47.2 | -22.2 | -2.06 | -51.4 |  |  | keep collecting (4/30) |
| money_delta+sharp_gap | spread | 1-2 | 33.3 | 48.1 | -14.8 | -1.06 | -35.2 |  |  | keep collecting (3/30) |
| follow_move+money_delta | spread | 0-3 | 0.0 | 48.1 | -48.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_move | spread | 0-3 | 0.0 | 48.1 | -48.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm | spread | 0-3 | 0.0 | 48.1 | -48.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | spread | 0-3 | 0.0 | 48.1 | -48.1 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+pin_rlm | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+rlm_ratio | spread | 0-1 | 0.0 | 44.4 | -44.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 10-0 | 100.0 | 50.0 | 50.0 | +8.98 | 89.8 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | total | 9-5 | 64.3 | 50.5 | 13.8 | +3.12 | 22.3 |  |  | keep collecting (14/30) |
| pin_move+sharp_gap | total | 10-2 | 83.3 | 48.8 | 34.5 | +7.06 | 58.8 |  |  | keep collecting (12/30) |
| follow_move+money_level | total | 8-1 | 88.9 | 51.2 | 37.7 | +6.28 | 69.7 |  |  | keep collecting (9/30) |
| follow_move+pin_move | total | 18-3 | 85.7 | 48.8 | 36.9 | +13.42 | 63.9 |  |  | keep collecting (21/30) |
| follow_move+sharp_gap | total | 8-2 | 80.0 | 47.9 | 32.1 | +5.28 | 52.8 |  |  | keep collecting (10/30) |
| money_level+pin_move | total | 9-1 | 90.0 | 51.4 | 38.6 | +7.15 | 71.5 |  |  | keep collecting (10/30) |
| money_level+sharp_gap | total | 7-5 | 58.3 | 51.8 | 6.5 | +1.39 | 11.6 |  |  | keep collecting (12/30) |
| follow_move+money_delta | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| follow_move+rlm | total | 10-3 | 76.9 | 47.0 | 29.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 10-3 | 76.9 | 47.0 | 29.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| money_delta+rlm | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| money_delta+rlm_quiet | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.73 | 43.2 |  |  | keep collecting (4/30) |
| money_delta+sharp_gap | total | 3-4 | 42.9 | 47.4 | -4.6 | -1.18 | -16.9 |  |  | keep collecting (7/30) |
| money_level+money_moving | total | 9-5 | 64.3 | 53.1 | 11.2 | +3.09 | 22.0 |  |  | keep collecting (14/30) |
| pin_move+rlm | total | 10-2 | 83.3 | 47.0 | 36.3 | +7.15 | 59.6 |  |  | keep collecting (12/30) |
| pin_move+rlm_quiet | total | 10-2 | 83.3 | 47.0 | 36.3 | +7.15 | 59.6 |  |  | keep collecting (12/30) |
| rlm+rlm_quiet | total | 10-3 | 76.9 | 47.0 | 29.9 | +6.15 | 47.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+sharp_gap | total | 4-2 | 66.7 | 46.4 | 20.2 | +1.63 | 27.2 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | total | 4-2 | 66.7 | 46.4 | 20.2 | +1.63 | 27.2 |  |  | keep collecting (6/30) |
| money_level+pin_value | total | 4-3 | 57.1 | 52.6 | 4.6 | +0.51 | 7.3 |  |  | keep collecting (7/30) |
| money_moving+pin_value | total | 5-3 | 62.5 | 51.8 | 10.7 | +1.43 | 17.8 |  |  | keep collecting (8/30) |
| pin_move+pin_value | total | 8-2 | 80.0 | 50.0 | 30.0 | +5.04 | 50.4 |  |  | keep collecting (10/30) |
| pin_value+sharp_gap | total | 4-3 | 57.1 | 49.5 | 7.7 | +0.56 | 8.0 |  |  | keep collecting (7/30) |
| follow_move+money_moving | total | 7-0 | 100.0 | 48.5 | 51.5 | +6.33 | 90.4 |  |  | keep collecting (7/30) |
| money_delta+money_moving | total | 3-4 | 42.9 | 48.5 | -5.6 | -1.18 | -16.9 |  |  | keep collecting (7/30) |
| money_moving+rlm | total | 4-0 | 100.0 | 46.4 | 53.6 | +3.6 | 89.9 |  |  | keep collecting (4/30) |
| money_moving+rlm_quiet | total | 4-0 | 100.0 | 46.4 | 53.6 | +3.6 | 89.9 |  |  | keep collecting (4/30) |
| follow_move+pin_value | total | 6-2 | 75.0 | 49.1 | 25.9 | +3.3 | 41.2 |  |  | keep collecting (8/30) |
| pin_value+rlm | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| pin_value+rlm_quiet | total | 3-1 | 75.0 | 46.4 | 28.6 | +1.66 | 41.4 |  |  | keep collecting (4/30) |
| money_delta+pin_value | total | 1-2 | 33.3 | 48.8 | -15.5 | -1.09 | -36.4 |  |  | keep collecting (3/30) |
| follow_move+pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_ratio+sharp_gap | total | 1-0 | 100.0 | 46.4 | 53.6 | +0.87 | 87.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 46.4 | -46.4 | -1.0 | -100.0 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |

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
| rlm_quiet | both | 4-12 | 25.0 | 46.3 | -21.3 | -8.41 | -52.5 | 0.06 | 25.0 | keep collecting (16/30) |
| pin_move | both | 23-25 | 47.9 | 58.8 | -10.9 | -9.4 | -19.6 | 1.0 | 54.2 | no edge shown yet |
| pin_rlm | both | 2-7 | 22.2 | 27.7 | -5.5 | -4.97 | -55.2 | -0.86 | 55.6 | keep collecting (9/30) |
| pre_move | both | 16-35 | 31.4 | 33.8 | -2.4 | -15.43 | -30.3 | -0.46 | 41.2 | DROP: below break-even |
| follow_move | both | 23-26-1 | 46.9 | 51.9 | -5.0 | -5.24 | -10.5 | -0.21 | 22.0 | no edge shown yet |
| rlm | both | 3-11 | 21.4 | 44.2 | -22.7 | -8.24 | -58.9 | 0.04 | 21.4 | keep collecting (14/30) |
| rlm_ratio | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | both | 119-66-1 | 64.3 | 59.4 | 4.9 | +18.62 | 10.0 | -0.16 | 31.2 | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 91-79 | 53.5 | 47.7 | 5.8 | +3.08 | 1.8 | 0.17 | 40.0 | no edge shown yet |
| money_moving | both | 15-9 | 62.5 | 51.8 | 10.7 | +3.38 | 14.1 | -0.03 | 33.3 | keep collecting (24/30) |
| pin_value | both | 51-47 | 52.0 | 48.4 | 3.6 | +0.15 | 0.2 | 0.29 | 34.7 | no edge shown yet |
| book_lag | both | 7-5 | 58.3 | 43.7 | 14.6 | +4.35 | 36.2 | -2.17 | 50.0 | keep collecting (12/30) |
| consensus_gap | both | 31-53-1 | 36.9 | 33.7 | 3.2 | -14.3 | -16.8 | 0.46 | 49.4 | DROP: below break-even |
| follow_move+rlm | both | 3-11 | 21.4 | 44.2 | -22.7 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 4-12 | 25.0 | 46.3 | -21.3 | -8.41 | -52.5 | 0.06 | 25.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 13-9 | 59.1 | 54.2 | 4.9 | +3.01 | 13.7 | 0.16 | 27.3 | keep collecting (22/30) |
| rlm+rlm_quiet | both | 3-11 | 21.4 | 44.2 | -22.7 | -8.24 | -58.9 | 0.04 | 21.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 17-8 | 68.0 | 55.6 | 12.4 | +7.0 | 28.0 | 0.08 | 24.0 | keep collecting (25/30) |
| money_level+sharp_gap | both | 63-33 | 65.6 | 56.3 | 9.3 | +17.99 | 18.7 | 0.11 | 35.4 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 20-13 | 60.6 | 47.3 | 13.3 | +4.61 | 14.0 | 0.56 | 42.4 | no edge shown yet |
| consensus_gap+pin_value | both | 8-13 | 38.1 | 39.9 | -1.8 | -3.52 | -16.8 | 1.04 | 47.6 | keep collecting (21/30) |
| money_level+pre_move | both | 2-4 | 33.3 | 41.5 | -8.2 | -2.22 | -37.0 | -1.6 | 16.7 | keep collecting (6/30) |
| pre_move+sharp_gap | both | 16-35 | 31.4 | 33.8 | -2.4 | -15.43 | -30.3 | -0.46 | 41.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 6-2 | 75.0 | 58.6 | 16.4 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| consensus_gap+follow_move | both | 2-2-1 | 50.0 | 52.4 | -2.4 | -0.35 | -6.9 | -0.6 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | both | 13-4-1 | 76.5 | 54.7 | 21.8 | +6.49 | 36.1 | 0.87 | 50.0 | keep collecting (17/30) |
| consensus_gap+sharp_gap | both | 21-30 | 41.2 | 33.7 | 7.5 | -6.59 | -12.9 | 0.66 | 54.9 | DROP: below break-even |
| follow_move+money_level | both | 16-11-1 | 59.3 | 56.5 | 2.7 | +3.51 | 12.5 | -0.25 | 25.0 | keep collecting (27/30) |
| consensus_gap+pre_move | both | 7-23 | 23.3 | 25.4 | -2.0 | -11.92 | -39.7 | -0.37 | 46.7 | DROP: below break-even |
| follow_move+money_moving | both | 3-2 | 60.0 | 59.5 | 0.5 | +0.38 | 7.5 | -0.62 | 0.0 | keep collecting (5/30) |
| money_level+money_moving | both | 10-3 | 76.9 | 59.0 | 17.9 | +4.57 | 35.1 | -0.47 | 30.8 | keep collecting (13/30) |
| money_moving+pin_value | both | 5-2 | 71.4 | 47.6 | 23.8 | +2.56 | 36.6 | 1.0 | 42.9 | keep collecting (7/30) |
| money_moving+sharp_gap | both | 7-3 | 70.0 | 49.5 | 20.5 | +3.15 | 31.5 | 0.03 | 30.0 | keep collecting (10/30) |
| consensus_gap+rlm | both | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 4-5 | 44.4 | 57.1 | -12.7 | -1.48 | -16.5 | 0.78 | 66.7 | keep collecting (9/30) |
| consensus_gap+pin_move | both | 1-5 | 16.7 | 45.6 | -28.9 | -4.13 | -68.8 | 2.23 | 66.7 | keep collecting (6/30) |
| pin_move+sharp_gap | both | 14-8 | 63.6 | 55.6 | 8.0 | +3.71 | 16.8 | 0.93 | 63.6 | keep collecting (22/30) |
| book_lag+consensus_gap | both | 4-3 | 57.1 | 32.4 | 24.7 | +3.89 | 55.6 | 0.53 | 71.4 | keep collecting (7/30) |
| money_level+pin_move | both | 21-11 | 65.6 | 63.6 | 2.1 | +2.78 | 8.7 | 1.25 | 56.2 | no edge shown yet |
| money_moving+pin_move | both | 1-0 | 100.0 | 38.6 | 61.4 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| consensus_gap+pin_rlm | both | 1-7 | 12.5 | 25.4 | -12.9 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 2-7 | 22.2 | 27.7 | -5.5 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 2-7 | 22.2 | 27.7 | -5.5 | -4.97 | -55.2 | -0.86 | 55.6 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 3-1 | 75.0 | 64.7 | 10.3 | +1.12 | 28.1 | -0.88 | 50.0 | keep collecting (4/30) |
| book_lag+money_moving | both | 1-1 | 50.0 | 43.4 | 6.6 | +0.08 | 4.0 | -0.05 | 50.0 | keep collecting (2/30) |
| book_lag+sharp_gap | both | 5-1 | 83.3 | 43.4 | 39.9 | +4.36 | 72.7 | -2.03 | 50.0 | keep collecting (6/30) |
| money_moving+rlm_quiet | both | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | both | 1-0 | 100.0 | 61.4 | 38.6 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | both | 2-7 | 22.2 | 32.4 | -10.2 | -5.26 | -58.4 | 1.49 | 66.7 | keep collecting (9/30) |
| consensus_gap+money_moving | both | 2-1 | 66.7 | 29.8 | 36.9 | +0.95 | 31.7 | 2.63 | 100.0 | keep collecting (3/30) |
| money_moving+pre_move | both | 2-1 | 66.7 | 32.4 | 34.3 | +1.03 | 34.4 | 1.63 | 66.7 | keep collecting (3/30) |
| pin_rlm+pin_value | both | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 25.4 | 74.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | both | 3-0 | 100.0 | 25.4 | 74.6 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 25.4 | 74.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 3-6 | 33.3 | 58.9 | -25.6 | -3.19 | -35.4 | -0.22 | 22.2 | keep collecting (9/30) |
| money_moving+rlm | both | 0-1 | 0.0 | 38.6 | -38.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | both | 0-2 | 0.0 | 61.4 | -61.4 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | both | 0-2 | 0.0 | 61.4 | -61.4 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+pin_rlm | both | 1-2 | 33.3 | 32.4 | 0.9 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pre_move | both | 1-2 | 33.3 | 32.4 | 0.9 | -1.05 | -34.9 | 0.67 | 66.7 | keep collecting (3/30) |
| book_lag+pin_move | both | 3-0 | 100.0 | 65.8 | 34.2 | +2.12 | 70.8 | -0.5 | 66.7 | keep collecting (3/30) |
| book_lag+pin_value | both | 3-0 | 100.0 | 49.4 | 50.6 | +5.34 | 178.0 | 0.7 | 66.7 | keep collecting (3/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 4-11 | 26.7 | 47.7 | -21.0 | -7.41 | -49.4 | 0.03 | 20.0 | keep collecting (15/30) |
| pin_move | moneyline | 10-10 | 50.0 | 67.3 | -17.3 | -6.22 | -31.1 | 2.01 | 65.0 | keep collecting (20/30) |
| pin_move | spread | 6-7 | 46.2 | 56.2 | -10.0 | -1.5 | -11.5 | -0.12 | 30.8 | keep collecting (13/30) |
| pin_move | total | 7-8 | 46.7 | 49.8 | -3.1 | -1.68 | -11.2 | 0.6 | 60.0 | keep collecting (15/30) |
| pin_rlm | moneyline | 1-7 | 12.5 | 25.4 | -12.9 | -5.92 | -74.0 | -1.09 | 50.0 | keep collecting (8/30) |
| pin_rlm | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pre_move | moneyline | 8-23 | 25.8 | 25.4 | 0.5 | -10.72 | -34.6 | -0.77 | 45.2 | DROP: below break-even |
| pre_move | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.09 | -36.4 | -0.5 | 33.3 | keep collecting (3/30) |
| pre_move | total | 7-10 | 41.2 | 46.9 | -5.7 | -3.62 | -21.3 | 0.12 | 35.3 | keep collecting (17/30) |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 22-24-1 | 47.8 | 52.0 | -4.2 | -3.81 | -8.1 | -0.11 | 21.3 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 3-10 | 23.1 | 45.6 | -22.5 | -7.24 | -55.7 | 0.0 | 15.4 | keep collecting (13/30) |
| rlm_ratio | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| money_level | moneyline | 47-15 | 75.8 | 72.3 | 3.5 | +4.13 | 6.7 | -0.09 | 41.9 | beats break-even but not its base rate -- directional bias, not signal |
| money_level | spread | 39-21-1 | 65.0 | 53.8 | 11.2 | +14.46 | 23.7 | -0.08 | 23.0 | PROMOTE: beats break-even and its own base rate |
| money_level | total | 33-30 | 52.4 | 52.1 | 0.3 | +0.03 | 0.1 | -0.3 | 28.6 | no edge shown yet |
| sharp_gap | moneyline | 24-33 | 42.1 | 40.9 | 1.2 | -11.4 | -20.0 | 0.46 | 49.1 | DROP: below break-even |
| sharp_gap | spread | 34-21 | 61.8 | 52.3 | 9.5 | +9.65 | 17.6 | 0.1 | 32.7 | no edge shown yet |
| sharp_gap | total | 33-25 | 56.9 | 50.0 | 6.9 | +4.83 | 8.3 | -0.03 | 37.9 | no edge shown yet |
| money_moving | moneyline | 5-2 | 71.4 | 53.5 | 17.9 | +1.1 | 15.6 | 0.33 | 57.1 | keep collecting (7/30) |
| money_moving | spread | 5-5 | 50.0 | 52.3 | -2.3 | -0.41 | -4.1 | 0.0 | 30.0 | keep collecting (10/30) |
| money_moving | total | 5-2 | 71.4 | 49.5 | 21.9 | +2.7 | 38.6 | -0.43 | 14.3 | keep collecting (7/30) |
| pin_value | moneyline | 1-10 | 9.1 | 25.4 | -16.3 | -6.4 | -58.2 | 1.85 | 63.6 | keep collecting (11/30) |
| pin_value | spread | 19-6 | 76.0 | 55.0 | 21.0 | +10.6 | 42.4 | 0.16 | 28.0 | keep collecting (25/30) |
| pin_value | total | 9-12 | 42.9 | 49.5 | -6.6 | -3.96 | -18.8 | 0.14 | 33.3 | keep collecting (21/30) |
| pin_value | tt_away | 10-7 | 58.8 | 50.0 | 8.8 | +1.46 | 8.6 | 0.06 | 29.4 | keep collecting (17/30) |
| pin_value | tt_home | 12-12 | 50.0 | 50.0 | 0.0 | -1.56 | -6.5 | 0.0 | 33.3 | keep collecting (24/30) |
| book_lag | moneyline | 5-3 | 62.5 | 37.7 | 24.8 | +4.61 | 57.6 | -3.44 | 37.5 | keep collecting (8/30) |
| book_lag | spread | 2-2 | 50.0 | 55.7 | -5.7 | -0.26 | -6.5 | 0.38 | 75.0 | keep collecting (4/30) |
| consensus_gap | moneyline | 18-45 | 28.6 | 27.7 | 0.9 | -17.35 | -27.5 | 0.55 | 52.4 | DROP: below break-even |
| consensus_gap | spread | 13-8-1 | 61.9 | 51.6 | 10.3 | +3.05 | 13.9 | 0.2 | 40.9 | keep collecting (21/30) |
| money_level+sharp_gap | moneyline | 15-6 | 71.4 | 67.6 | 3.8 | +1.48 | 7.0 | 0.72 | 47.6 | keep collecting (21/30) |
| consensus_gap+pre_move | moneyline | 7-23 | 23.3 | 25.4 | -2.0 | -11.92 | -39.7 | -0.37 | 46.7 | DROP: below break-even |
| consensus_gap+sharp_gap | moneyline | 12-28 | 30.0 | 27.8 | 2.2 | -12.22 | -30.6 | 0.65 | 52.5 | DROP: below break-even |
| pre_move+sharp_gap | moneyline | 8-23 | 25.8 | 25.4 | 0.5 | -10.72 | -34.6 | -0.77 | 45.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 0-4 | 0.0 | 37.7 | -37.7 | -4.0 | -100.0 | 2.85 | 50.0 | keep collecting (4/30) |
| money_level+money_moving | moneyline | 4-0 | 100.0 | 74.6 | 25.4 | +2.02 | 50.4 | -0.78 | 50.0 | keep collecting (4/30) |
| pin_move+sharp_gap | moneyline | 3-6 | 33.3 | 58.2 | -24.9 | -4.21 | -46.8 | 1.22 | 55.6 | keep collecting (9/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 74.6 | 25.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 74.6 | 25.4 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-2 | 66.7 | 50.0 | 16.7 | +0.86 | 14.3 | 2.53 | 66.7 | keep collecting (6/30) |
| consensus_gap+pin_value | moneyline | 1-9 | 10.0 | 25.4 | -15.4 | -5.4 | -54.0 | 1.84 | 60.0 | keep collecting (10/30) |
| consensus_gap+pin_rlm | moneyline | 1-7 | 12.5 | 25.4 | -12.9 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | moneyline | 1-7 | 12.5 | 25.4 | -12.9 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 1-7 | 12.5 | 25.4 | -12.9 | -5.92 | -74.0 | -1.09 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 2-1 | 66.7 | 41.8 | 24.9 | +0.47 | 15.7 | 1.1 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | moneyline | 0-6 | 0.0 | 25.4 | -25.4 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| pin_value+sharp_gap | moneyline | 0-6 | 0.0 | 25.4 | -25.4 | -6.0 | -100.0 | 1.9 | 66.7 | keep collecting (6/30) |
| consensus_gap+money_moving | moneyline | 1-1 | 50.0 | 25.4 | 24.6 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 1-1 | 50.0 | 25.4 | 24.6 | +0.08 | 4.0 | 3.45 | 100.0 | keep collecting (2/30) |
| pin_rlm+pin_value | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 | 0.9 | 50.0 | keep collecting (2/30) |
| money_level+pin_move | moneyline | 10-5 | 66.7 | 74.6 | -8.0 | -1.22 | -8.1 | 2.63 | 73.3 | keep collecting (15/30) |
| book_lag+consensus_gap | moneyline | 3-2 | 60.0 | 25.4 | 34.6 | +4.02 | 80.4 | 0.44 | 60.0 | keep collecting (5/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 25.4 | 74.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 25.4 | 74.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pre_move | moneyline | 3-0 | 100.0 | 25.4 | 74.6 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| book_lag+sharp_gap | moneyline | 3-0 | 100.0 | 25.4 | 74.6 | +3.62 | 120.7 | -4.4 | 33.3 | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 25.4 | 74.6 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 | 0.5 | 50.0 | keep collecting (2/30) |
| book_lag+money_level | moneyline | 1-0 | 100.0 | 74.6 | 25.4 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_move | moneyline | 1-0 | 100.0 | 74.6 | 25.4 | +0.39 | 38.5 | -4.5 | 0.0 | keep collecting (1/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 25.4 | 74.6 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 3-10 | 23.1 | 45.6 | -22.5 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-11 | 26.7 | 47.7 | -21.0 | -7.41 | -49.4 | 0.03 | 20.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 13-9 | 59.1 | 54.2 | 4.9 | +3.01 | 13.7 | 0.16 | 27.3 | keep collecting (22/30) |
| rlm+rlm_quiet | spread | 3-10 | 23.1 | 45.6 | -22.5 | -7.24 | -55.7 | 0.0 | 15.4 | redundant -- identical record to rlm alone, not independent confirmation |
| rlm+rlm_ratio | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_quiet+rlm_ratio | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.17 | -38.9 | 0.0 | 0.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 7-4 | 63.6 | 53.1 | 10.5 | +1.88 | 17.1 | 0.32 | 36.4 | keep collecting (11/30) |
| money_level+sharp_gap | spread | 27-12 | 69.2 | 54.4 | 14.8 | +12.49 | 32.0 | 0.09 | 30.8 | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_value | spread | 6-2 | 75.0 | 58.6 | 16.4 | +3.21 | 40.1 | 0.25 | 25.0 | keep collecting (8/30) |
| pin_value+sharp_gap | spread | 13-1 | 92.9 | 54.9 | 38.0 | +10.39 | 74.2 | 0.29 | 35.7 | keep collecting (14/30) |
| consensus_gap+follow_move | spread | 2-1-1 | 66.7 | 61.4 | 5.2 | +0.65 | 16.3 | -0.88 | 25.0 | keep collecting (3/30) |
| consensus_gap+money_level | spread | 9-2-1 | 81.8 | 57.3 | 24.5 | +5.63 | 46.9 | 0.04 | 41.7 | keep collecting (11/30) |
| consensus_gap+sharp_gap | spread | 9-2 | 81.8 | 55.2 | 26.6 | +5.63 | 51.2 | 0.68 | 63.6 | keep collecting (11/30) |
| follow_move+money_level | spread | 15-10-1 | 60.0 | 55.9 | 4.1 | +3.95 | 15.2 | -0.04 | 26.9 | keep collecting (25/30) |
| money_level+pin_value | spread | 14-3 | 82.4 | 57.4 | 25.0 | +9.3 | 54.7 | 0.24 | 29.4 | keep collecting (17/30) |
| follow_move+money_moving | spread | 2-2 | 50.0 | 55.7 | -5.7 | -0.19 | -4.7 | 0.0 | 0.0 | keep collecting (4/30) |
| money_level+money_moving | spread | 3-2 | 60.0 | 52.3 | 7.7 | +0.8 | 16.0 | -0.6 | 20.0 | keep collecting (5/30) |
| money_moving+pin_value | spread | 4-1 | 80.0 | 52.3 | 27.7 | +2.63 | 52.7 | 0.4 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | spread | 2-2 | 50.0 | 55.7 | -5.7 | -0.15 | -3.8 | -0.25 | 25.0 | keep collecting (4/30) |
| book_lag+consensus_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 38.6 | 11.4 | -0.09 | -4.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 46.2 | -12.9 | -1.09 | -36.4 | -0.5 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 6-5 | 54.5 | 55.2 | -0.6 | +0.5 | 4.6 | -0.05 | 36.4 | keep collecting (11/30) |
| money_moving+pin_move | spread | 1-0 | 100.0 | 38.6 | 61.4 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+money_level | spread | 2-1 | 66.7 | 61.4 | 5.2 | +0.74 | 24.7 | 0.33 | 66.7 | keep collecting (3/30) |
| book_lag+money_moving | spread | 0-1 | 0.0 | 61.4 | -61.4 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| book_lag+sharp_gap | spread | 2-1 | 66.7 | 61.4 | 5.2 | +0.74 | 24.7 | 0.33 | 66.7 | keep collecting (3/30) |
| money_moving+rlm_quiet | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.4 | 38.6 | +0.83 | 83.3 | 0.0 | 0.0 | keep collecting (1/30) |
| follow_move+pin_move | spread | 3-6 | 33.3 | 58.9 | -25.6 | -3.19 | -35.4 | -0.22 | 22.2 | keep collecting (9/30) |
| pin_move+pin_value | spread | 3-2 | 60.0 | 61.4 | -1.4 | +0.65 | 13.0 | 1.0 | 80.0 | keep collecting (5/30) |
| pin_move+sharp_gap | spread | 5-2 | 71.4 | 58.2 | 13.3 | +2.55 | 36.5 | 0.21 | 57.1 | keep collecting (7/30) |
| money_moving+rlm | spread | 0-1 | 0.0 | 38.6 | -38.6 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 0-2 | 0.0 | 61.4 | -61.4 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| pin_move+rlm_quiet | spread | 0-2 | 0.0 | 61.4 | -61.4 | -2.0 | -100.0 | -0.5 | 0.0 | keep collecting (2/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 61.4 | 38.6 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 61.4 | 38.6 | +1.74 | 87.0 | 1.5 | 100.0 | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-1 | 50.0 | 61.4 | -11.4 | -0.13 | -6.5 | 1.0 | 100.0 | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-0 | 100.0 | 38.6 | 61.4 | +0.87 | 87.0 | 1.0 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 3-5 | 37.5 | 51.8 | -14.3 | -2.29 | -28.7 | -0.25 | 12.5 | keep collecting (8/30) |
| money_level+sharp_gap | total | 21-15 | 58.3 | 51.8 | 6.6 | +4.02 | 11.2 | -0.22 | 33.3 | no edge shown yet |
| pin_value+sharp_gap | total | 7-6 | 53.8 | 49.2 | 4.7 | +0.23 | 1.7 | 0.23 | 38.5 | keep collecting (13/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 48.8 | -15.5 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 7-10 | 41.2 | 46.9 | -5.7 | -3.62 | -21.3 | 0.12 | 35.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 1-3 | 25.0 | 51.8 | -26.8 | -2.13 | -53.2 | 0.5 | 50.0 | keep collecting (4/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 53.5 | -53.5 | -1.0 | -100.0 | -3.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |
| money_level+money_moving | total | 3-1 | 75.0 | 51.8 | 23.2 | +1.75 | 43.7 | 0.0 | 25.0 | keep collecting (4/30) |
| money_moving+sharp_gap | total | 3-0 | 100.0 | 48.8 | 51.2 | +2.83 | 94.3 | -0.67 | 0.0 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.93 | 92.6 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 5-1 | 83.3 | 51.2 | 32.2 | +3.5 | 58.3 | 0.17 | 50.0 | keep collecting (6/30) |
| pin_move+sharp_gap | total | 6-0 | 100.0 | 48.8 | 51.2 | +5.37 | 89.4 | 1.33 | 83.3 | keep collecting (6/30) |
| money_moving+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | -2.0 | 0.0 | keep collecting (1/30) |
| pin_value+pre_move | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.74 | 24.7 | 0.67 | 66.7 | keep collecting (3/30) |
| pin_move+pin_rlm | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | 1.0 | 100.0 | keep collecting (1/30) |
| pin_rlm+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.95 | 95.2 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 20-49-1 | 29.0 | 39.1 | -10.1 | -28.77 | -41.1 |  |  | DROP: below break-even |
| pin_move | both | 72-69 | 51.1 | 50.7 | 0.4 | -10.63 | -7.5 |  |  | no edge shown yet |
| money_delta | both | 21-40 | 34.4 | 40.2 | -5.8 | -15.36 | -25.2 |  |  | DROP: below break-even |
| pin_rlm | both | 6-20 | 23.1 | 34.7 | -11.7 | -14.2 | -54.6 |  |  | keep collecting (26/30) |
| pre_move | both | 4-11 | 26.7 | 37.3 | -10.6 | -5.42 | -36.1 |  |  | keep collecting (15/30) |
| follow_move | both | 116-116-1 | 50.0 | 50.6 | -0.6 | -18.07 | -7.8 |  |  | no edge shown yet |
| rlm | both | 23-54-1 | 29.9 | 39.2 | -9.3 | -29.96 | -38.4 |  |  | DROP: below break-even |
| rlm_ratio | both | 7-22 | 24.1 | 36.4 | -12.2 | -14.3 | -49.3 |  |  | keep collecting (29/30) |
| money_level | both | 132-76-1 | 63.5 | 59.2 | 4.3 | +20.45 | 9.8 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| sharp_gap | both | 89-108-1 | 45.2 | 47.8 | -2.6 | -25.74 | -13.0 |  |  | DROP: below break-even |
| money_moving | both | 78-96-1 | 44.8 | 48.1 | -3.2 | -25.27 | -14.4 |  |  | DROP: below break-even |
| pin_value | both | 89-86 | 50.9 | 48.3 | 2.6 | -4.72 | -2.7 |  |  | no edge shown yet |
| book_lag | both | 5-1 | 83.3 | 62.0 | 21.3 | +2.86 | 47.7 |  |  | keep collecting (6/30) |
| consensus_gap | both | 28-54-1 | 34.1 | 31.5 | 2.7 | -14.07 | -16.9 |  |  | DROP: below break-even |
| follow_move+rlm | both | 23-54-1 | 29.9 | 39.2 | -9.3 | -29.96 | -38.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 20-49-1 | 29.0 | 39.1 | -10.1 | -28.77 | -41.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 7-22 | 24.1 | 36.4 | -12.2 | -14.3 | -49.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 38-48 | 44.2 | 48.8 | -4.6 | -14.35 | -16.7 |  |  | DROP: below break-even |
| money_level+pin_value | both | 25-13 | 65.8 | 53.5 | 12.3 | +8.71 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm+rlm_quiet | both | 20-48-1 | 29.4 | 38.7 | -9.3 | -27.77 | -40.2 |  |  | DROP: below break-even |
| rlm+rlm_ratio | both | 7-22 | 24.1 | 36.4 | -12.2 | -14.3 | -49.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 13-31 | 29.5 | 40.1 | -10.6 | -17.77 | -40.4 |  |  | DROP: below break-even |
| rlm_quiet+rlm_ratio | both | 4-17 | 19.0 | 34.2 | -15.2 | -13.11 | -62.4 |  |  | keep collecting (21/30) |
| rlm_quiet+sharp_gap | both | 10-25 | 28.6 | 39.5 | -10.9 | -15.58 | -44.5 |  |  | DROP: below break-even |
| rlm_ratio+sharp_gap | both | 7-22 | 24.1 | 36.4 | -12.2 | -14.3 | -49.3 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 57-42-1 | 57.6 | 56.7 | 0.8 | +4.43 | 4.4 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-4-1 | 73.3 | 48.1 | 25.2 | +7.51 | 46.9 |  |  | keep collecting (15/30) |
| pre_move+sharp_gap | both | 4-11 | 26.7 | 37.3 | -10.6 | -5.42 | -36.1 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 49-29 | 62.8 | 61.3 | 1.5 | +5.7 | 7.3 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| book_lag+money_level | both | 2-1 | 66.7 | 70.2 | -3.6 | +0.4 | 13.4 |  |  | keep collecting (3/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 25.4 | -8.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 14-31-1 | 31.1 | 30.0 | 1.1 | -10.1 | -22.0 |  |  | DROP: below break-even |
| follow_move+pin_value | both | 18-13 | 58.1 | 47.1 | 11.0 | +2.57 | 8.3 |  |  | no edge shown yet |
| pin_value+rlm | both | 5-10 | 33.3 | 39.5 | -6.2 | -5.6 | -37.4 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 5-10 | 33.3 | 39.5 | -6.2 | -5.6 | -37.4 |  |  | keep collecting (15/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 32.4 | 0.9 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 23-23 | 50.0 | 45.6 | 4.4 | -3.26 | -7.1 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 7-24 | 22.6 | 29.7 | -7.1 | -14.94 | -48.2 |  |  | DROP: below break-even |
| consensus_gap+rlm | both | 5-23 | 17.9 | 26.6 | -8.8 | -15.48 | -55.3 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 3-22 | 12.0 | 26.8 | -14.8 | -17.38 | -69.5 |  |  | keep collecting (25/30) |
| consensus_gap+pin_value | both | 6-15 | 28.6 | 30.0 | -1.5 | -5.3 | -25.3 |  |  | keep collecting (21/30) |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 53.8 | 46.2 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 38.6 | 61.4 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | both | 11-24 | 31.4 | 29.2 | 2.2 | -5.72 | -16.3 |  |  | DROP: below break-even |
| money_moving+pin_value | both | 18-19 | 48.6 | 45.2 | 3.5 | -0.65 | -1.8 |  |  | no edge shown yet |
| money_moving+pre_move | both | 1-5 | 16.7 | 35.5 | -18.8 | -4.13 | -68.8 |  |  | keep collecting (6/30) |
| money_moving+sharp_gap | both | 47-64 | 42.3 | 46.4 | -4.1 | -18.75 | -16.9 |  |  | DROP: below break-even |
| follow_move+money_moving | both | 31-45-1 | 40.8 | 49.0 | -8.2 | -18.08 | -23.5 |  |  | DROP: below break-even |
| money_moving+rlm | both | 11-30-1 | 26.8 | 39.1 | -12.3 | -18.62 | -44.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 8-24-1 | 25.0 | 38.2 | -13.2 | -16.43 | -49.8 |  |  | DROP: below break-even |
| money_level+money_moving | both | 51-33 | 60.7 | 58.0 | 2.7 | +7.31 | 8.7 |  |  | beats break-even but not its base rate -- directional bias, not signal |
| money_level+pin_move | both | 43-20 | 68.3 | 60.8 | 7.4 | +10.06 | 16.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 34-37 | 47.9 | 48.7 | -0.8 | -8.34 | -11.7 |  |  | no edge shown yet |
| pin_move+pin_value | both | 20-20 | 50.0 | 44.6 | 5.4 | -2.7 | -6.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 35-40 | 46.7 | 47.1 | -0.5 | -9.37 | -12.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 6-18 | 25.0 | 28.9 | -3.9 | -10.81 | -45.0 |  |  | keep collecting (24/30) |
| consensus_gap+money_delta | both | 7-7 | 50.0 | 25.4 | 24.6 | +4.81 | 34.4 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | both | 2-12 | 14.3 | 25.4 | -11.1 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | both | 3-10 | 23.1 | 25.4 | -2.3 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| follow_move+money_delta | both | 9-18 | 33.3 | 40.3 | -7.0 | -8.32 | -30.8 |  |  | keep collecting (27/30) |
| follow_move+pin_rlm | both | 6-17 | 26.1 | 36.0 | -9.9 | -11.2 | -48.7 |  |  | keep collecting (23/30) |
| money_delta+money_level | both | 5-5 | 50.0 | 37.1 | 12.9 | +2.0 | 20.0 |  |  | keep collecting (10/30) |
| money_delta+money_moving | both | 18-32 | 36.0 | 40.0 | -4.0 | -10.05 | -20.1 |  |  | DROP: below break-even |
| money_delta+pin_rlm | both | 4-12 | 25.0 | 36.3 | -11.3 | -7.94 | -49.6 |  |  | keep collecting (16/30) |
| money_delta+rlm | both | 8-16 | 33.3 | 40.2 | -6.9 | -7.32 | -30.5 |  |  | keep collecting (24/30) |
| money_delta+rlm_ratio | both | 5-11 | 31.2 | 37.1 | -5.9 | -5.04 | -31.5 |  |  | keep collecting (16/30) |
| money_delta+sharp_gap | both | 17-31 | 35.4 | 39.3 | -3.9 | -10.0 | -20.8 |  |  | DROP: below break-even |
| money_level+pin_rlm | both | 0-3 | 0.0 | 41.8 | -41.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | both | 0-3 | 0.0 | 41.8 | -41.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | both | 0-3 | 0.0 | 41.8 | -41.8 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | both | 6-16 | 27.3 | 36.4 | -9.2 | -10.2 | -46.4 |  |  | keep collecting (22/30) |
| money_moving+rlm_ratio | both | 7-17 | 29.2 | 36.6 | -7.4 | -9.3 | -38.8 |  |  | keep collecting (24/30) |
| pin_rlm+rlm | both | 6-17 | 26.1 | 36.0 | -9.9 | -11.2 | -48.7 |  |  | keep collecting (23/30) |
| pin_rlm+rlm_ratio | both | 6-17 | 26.1 | 36.0 | -9.9 | -11.2 | -48.7 |  |  | keep collecting (23/30) |
| pin_rlm+sharp_gap | both | 6-20 | 23.1 | 34.7 | -11.7 | -14.2 | -54.6 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 62-58 | 51.7 | 51.6 | 0.1 | -8.53 | -7.1 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 18-35 | 34.0 | 40.5 | -6.5 | -16.68 | -31.5 |  |  | DROP: below break-even |
| money_delta+pin_move | both | 9-18 | 33.3 | 41.7 | -8.3 | -9.38 | -34.7 |  |  | keep collecting (27/30) |
| money_delta+pin_value | both | 2-8 | 20.0 | 40.8 | -20.8 | -6.26 | -62.6 |  |  | keep collecting (10/30) |
| money_delta+rlm_quiet | both | 5-10 | 33.3 | 38.9 | -5.5 | -5.12 | -34.2 |  |  | keep collecting (15/30) |
| pin_move+pin_rlm | both | 6-18 | 25.0 | 35.5 | -10.5 | -12.2 | -50.8 |  |  | keep collecting (24/30) |
| pin_move+rlm | both | 20-38 | 34.5 | 41.0 | -6.5 | -17.77 | -30.6 |  |  | DROP: below break-even |
| pin_move+rlm_ratio | both | 6-15 | 28.6 | 37.0 | -8.4 | -9.2 | -43.8 |  |  | keep collecting (21/30) |
| pin_rlm+pin_value | both | 2-7 | 22.2 | 32.4 | -10.2 | -5.26 | -58.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | both | 4-13 | 23.5 | 32.7 | -9.1 | -9.11 | -53.6 |  |  | keep collecting (17/30) |
| pin_value+rlm_ratio | both | 2-5 | 28.6 | 34.4 | -5.8 | -3.26 | -46.6 |  |  | keep collecting (7/30) |
| money_delta+pre_move | both | 1-4 | 20.0 | 33.3 | -13.3 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_level+pre_move | both | 1-1 | 50.0 | 38.6 | 11.4 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_move+pre_move | both | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | both | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| rlm_quiet | moneyline | 3-23 | 11.5 | 25.4 | -13.8 | -18.38 | -70.7 |  |  | keep collecting (26/30) |
| rlm_quiet | spread | 4-19-1 | 17.4 | 47.5 | -30.1 | -15.19 | -63.3 |  |  | keep collecting (23/30) |
| rlm_quiet | total | 13-7 | 65.0 | 47.2 | 17.8 | +4.8 | 24.0 |  |  | keep collecting (20/30) |
| pin_move | moneyline | 22-27 | 44.9 | 50.5 | -5.6 | -14.08 | -28.7 |  |  | no edge shown yet |
| pin_move | spread | 13-25 | 34.2 | 51.8 | -17.6 | -13.05 | -34.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move | total | 35-16 | 68.6 | 50.1 | 18.6 | +15.77 | 30.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 49.3 | 50.7 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 1-1 | 50.0 | 49.3 | 0.7 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 7-8 | 46.7 | 28.6 | 18.0 | +3.81 | 25.4 |  |  | keep collecting (15/30) |
| money_delta | spread | 6-18 | 25.0 | 40.5 | -15.5 | -12.58 | -52.4 |  |  | keep collecting (24/30) |
| money_delta | total | 8-14 | 36.4 | 47.8 | -11.4 | -6.59 | -30.0 |  |  | keep collecting (22/30) |
| pin_rlm | moneyline | 2-14 | 12.5 | 28.4 | -15.9 | -11.76 | -73.5 |  |  | keep collecting (16/30) |
| pin_rlm | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | keep collecting (5/30) |
| pre_move | moneyline | 1-6 | 14.3 | 32.4 | -18.1 | -3.1 | -44.3 |  |  | keep collecting (7/30) |
| pre_move | spread | 2-3 | 40.0 | 38.6 | 1.4 | -1.17 | -23.4 |  |  | keep collecting (5/30) |
| pre_move | total | 1-2 | 33.3 | 46.5 | -13.1 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| follow_move | moneyline | 25-35 | 41.7 | 50.0 | -8.3 | -19.45 | -32.4 |  |  | DROP: below break-even |
| follow_move | spread | 24-38-1 | 38.7 | 52.9 | -14.2 | -15.74 | -25.0 |  |  | DROP: below break-even |
| follow_move | total | 28-13 | 68.3 | 49.4 | 18.9 | +12.57 | 30.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 20-11 | 64.5 | 49.8 | 14.7 | +6.78 | 21.9 |  |  | no edge shown yet |
| follow_move | tt_home | 19-19 | 50.0 | 49.9 | 0.1 | -2.23 | -5.9 |  |  | no edge shown yet |
| rlm | moneyline | 5-25 | 16.7 | 27.0 | -10.3 | -17.48 | -58.3 |  |  | DROP: below break-even |
| rlm | spread | 4-21-1 | 16.0 | 46.8 | -30.8 | -17.19 | -66.1 |  |  | keep collecting (25/30) |
| rlm | total | 14-8 | 63.6 | 47.1 | 16.5 | +4.71 | 21.4 |  |  | keep collecting (22/30) |
| rlm_ratio | moneyline | 3-12 | 20.0 | 28.6 | -8.6 | -7.86 | -52.4 |  |  | keep collecting (15/30) |
| rlm_ratio | spread | 0-9 | 0.0 | 43.7 | -43.7 | -9.0 | -100.0 |  |  | keep collecting (9/30) |
| rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | keep collecting (5/30) |
| money_level | moneyline | 56-14 | 80.0 | 69.7 | 10.3 | +13.44 | 19.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level | spread | 38-30-1 | 55.9 | 55.0 | 0.8 | +4.22 | 6.1 |  |  | no edge shown yet |
| money_level | total | 38-32 | 54.3 | 52.6 | 1.7 | +2.79 | 4.0 |  |  | no edge shown yet |
| sharp_gap | moneyline | 28-37 | 43.1 | 44.3 | -1.2 | -10.1 | -15.5 |  |  | DROP: below break-even |
| sharp_gap | spread | 27-38-1 | 41.5 | 48.8 | -7.2 | -13.59 | -20.6 |  |  | DROP: below break-even |
| sharp_gap | total | 34-33 | 50.7 | 50.3 | 0.5 | -2.04 | -3.1 |  |  | no edge shown yet |
| money_moving | moneyline | 28-31 | 47.5 | 46.2 | 1.2 | -5.63 | -9.6 |  |  | no edge shown yet |
| money_moving | spread | 19-36-1 | 34.5 | 47.3 | -12.8 | -18.77 | -33.5 |  |  | DROP: below break-even |
| money_moving | total | 31-29 | 51.7 | 50.6 | 1.1 | -0.86 | -1.4 |  |  | no edge shown yet |
| pin_value | moneyline | 4-14 | 22.2 | 28.1 | -5.9 | -6.34 | -35.2 |  |  | keep collecting (18/30) |
| pin_value | spread | 22-7 | 75.9 | 52.8 | 23.1 | +12.23 | 42.2 |  |  | keep collecting (29/30) |
| pin_value | total | 20-17 | 54.1 | 50.3 | 3.8 | +0.52 | 1.4 |  |  | no edge shown yet |
| pin_value | tt_away | 18-25 | 41.9 | 50.1 | -8.2 | -9.22 | -21.5 |  |  | no edge shown yet |
| pin_value | tt_home | 25-23 | 52.1 | 50.0 | 2.1 | -1.91 | -4.0 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 74.6 | -24.6 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-0 | 100.0 | 55.7 | 44.3 | +3.29 | 82.4 |  |  | keep collecting (4/30) |
| consensus_gap | moneyline | 22-49 | 31.0 | 28.1 | 2.9 | -14.07 | -19.8 |  |  | DROP: below break-even |
| consensus_gap | spread | 6-5-1 | 54.5 | 53.1 | 1.4 | -0.0 | -0.0 |  |  | keep collecting (11/30) |
| consensus_gap+money_level | moneyline | 9-2 | 81.8 | 43.3 | 38.5 | +7.8 | 70.9 |  |  | keep collecting (11/30) |
| pre_move+sharp_gap | moneyline | 1-6 | 14.3 | 32.4 | -18.1 | -3.1 | -44.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 74.6 | -24.6 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 25.4 | -8.7 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 13-29 | 31.0 | 28.9 | 2.1 | -8.94 | -21.3 |  |  | DROP: below break-even |
| money_level+sharp_gap | moneyline | 21-7 | 75.0 | 65.8 | 9.2 | +6.88 | 24.6 |  |  | keep collecting (28/30) |
| consensus_gap+follow_move | moneyline | 7-23 | 23.3 | 28.6 | -5.3 | -13.94 | -46.5 |  |  | DROP: below break-even |
| consensus_gap+rlm | moneyline | 5-22 | 18.5 | 25.4 | -6.8 | -14.48 | -53.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_quiet | moneyline | 3-21 | 12.5 | 25.4 | -12.9 | -16.38 | -68.2 |  |  | keep collecting (24/30) |
| follow_move+rlm | moneyline | 5-25 | 16.7 | 27.0 | -10.3 | -17.48 | -58.3 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 3-23 | 11.5 | 25.4 | -13.8 | -18.38 | -70.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 3-23 | 11.5 | 25.4 | -13.8 | -18.38 | -70.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 3-14 | 17.6 | 25.4 | -7.7 | -6.79 | -39.9 |  |  | keep collecting (17/30) |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 29.5 | -21.1 | -10.56 | -88.0 |  |  | keep collecting (12/30) |
| follow_move+money_level | moneyline | 20-8 | 71.4 | 71.1 | 0.3 | +0.03 | 0.1 |  |  | keep collecting (28/30) |
| follow_move+sharp_gap | moneyline | 9-15 | 37.5 | 43.8 | -6.3 | -7.89 | -32.9 |  |  | keep collecting (24/30) |
| follow_move+money_moving | moneyline | 11-18 | 37.9 | 47.5 | -9.5 | -9.56 | -33.0 |  |  | keep collecting (29/30) |
| money_moving+rlm | moneyline | 3-13 | 18.8 | 28.4 | -9.7 | -8.86 | -55.4 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | moneyline | 1-11 | 8.3 | 25.4 | -17.0 | -9.76 | -81.3 |  |  | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 10-22 | 31.2 | 26.9 | 4.4 | -4.5 | -14.1 |  |  | DROP: below break-even |
| consensus_gap+pin_move | moneyline | 6-17 | 26.1 | 27.5 | -1.4 | -9.81 | -42.6 |  |  | keep collecting (23/30) |
| money_moving+pin_move | moneyline | 9-12 | 42.9 | 46.5 | -3.6 | -6.1 | -29.1 |  |  | keep collecting (21/30) |
| money_moving+pin_value | moneyline | 3-8 | 27.3 | 29.8 | -2.6 | -2.79 | -25.4 |  |  | keep collecting (11/30) |
| pin_move+pin_value | moneyline | 2-9 | 18.2 | 29.8 | -11.7 | -7.59 | -69.0 |  |  | keep collecting (11/30) |
| consensus_gap+money_delta | moneyline | 7-7 | 50.0 | 25.4 | 24.6 | +4.81 | 34.4 |  |  | keep collecting (14/30) |
| consensus_gap+pin_rlm | moneyline | 2-12 | 14.3 | 25.4 | -11.1 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| consensus_gap+rlm_ratio | moneyline | 3-10 | 23.1 | 25.4 | -2.3 | -5.86 | -45.1 |  |  | keep collecting (13/30) |
| follow_move+money_delta | moneyline | 3-6 | 33.3 | 30.8 | 2.5 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| follow_move+pin_rlm | moneyline | 2-11 | 15.4 | 29.1 | -13.8 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| follow_move+rlm_ratio | moneyline | 3-12 | 20.0 | 28.6 | -8.6 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 3-1 | 75.0 | 25.4 | 49.6 | +4.22 | 105.5 |  |  | keep collecting (4/30) |
| money_delta+money_moving | moneyline | 7-7 | 50.0 | 28.9 | 21.1 | +4.81 | 34.4 |  |  | keep collecting (14/30) |
| money_delta+pin_rlm | moneyline | 2-8 | 20.0 | 30.3 | -10.3 | -5.76 | -57.6 |  |  | keep collecting (10/30) |
| money_delta+rlm | moneyline | 3-6 | 33.3 | 30.8 | 2.5 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| money_delta+rlm_ratio | moneyline | 3-6 | 33.3 | 30.8 | 2.5 | -1.86 | -20.7 |  |  | keep collecting (9/30) |
| money_delta+sharp_gap | moneyline | 7-8 | 46.7 | 28.6 | 18.0 | +3.81 | 25.4 |  |  | redundant -- identical record to money_delta alone, not independent confirmation |
| money_level+money_moving | moneyline | 22-7 | 75.9 | 66.1 | 9.7 | +7.01 | 24.2 |  |  | keep collecting (29/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | moneyline | 0-1 | 0.0 | 25.4 | -25.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_rlm | moneyline | 2-10 | 16.7 | 29.5 | -12.8 | -7.76 | -64.7 |  |  | keep collecting (12/30) |
| money_moving+rlm_ratio | moneyline | 3-9 | 25.0 | 29.5 | -4.5 | -4.86 | -40.5 |  |  | keep collecting (12/30) |
| money_moving+sharp_gap | moneyline | 15-22 | 40.5 | 41.3 | -0.8 | -5.8 | -15.7 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 2-11 | 15.4 | 29.1 | -13.8 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 2-11 | 15.4 | 29.1 | -13.8 | -8.76 | -67.4 |  |  | keep collecting (13/30) |
| pin_rlm+sharp_gap | moneyline | 2-14 | 12.5 | 28.4 | -15.9 | -11.76 | -73.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 3-12 | 20.0 | 28.6 | -8.6 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 3-12 | 20.0 | 28.6 | -8.6 | -7.86 | -52.4 |  |  | keep collecting (15/30) |
| rlm_ratio+sharp_gap | moneyline | 3-12 | 20.0 | 28.6 | -8.6 | -7.86 | -52.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 21-22 | 48.8 | 52.9 | -4.0 | -10.04 | -23.4 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 31.5 | -19.0 | -6.56 | -82.0 |  |  | keep collecting (8/30) |
| money_delta+pin_move | moneyline | 2-6 | 25.0 | 31.5 | -6.5 | -3.76 | -47.0 |  |  | keep collecting (8/30) |
| money_delta+pin_value | moneyline | 0-3 | 0.0 | 25.4 | -25.4 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm_quiet | moneyline | 1-4 | 20.0 | 25.4 | -5.4 | -2.76 | -55.2 |  |  | keep collecting (5/30) |
| pin_move+pin_rlm | moneyline | 2-12 | 14.3 | 28.9 | -14.6 | -9.76 | -69.7 |  |  | keep collecting (14/30) |
| pin_move+rlm | moneyline | 4-15 | 21.1 | 27.9 | -6.9 | -9.38 | -49.4 |  |  | keep collecting (19/30) |
| pin_move+rlm_quiet | moneyline | 3-14 | 17.6 | 25.4 | -7.7 | -9.38 | -55.2 |  |  | keep collecting (17/30) |
| pin_move+rlm_ratio | moneyline | 2-9 | 18.2 | 29.8 | -11.7 | -6.76 | -61.5 |  |  | keep collecting (11/30) |
| pin_move+sharp_gap | moneyline | 6-13 | 31.6 | 38.3 | -6.7 | -8.81 | -46.4 |  |  | keep collecting (19/30) |
| pin_rlm+pin_value | moneyline | 0-6 | 0.0 | 25.4 | -25.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_rlm+rlm_quiet | moneyline | 1-9 | 10.0 | 25.4 | -15.4 | -7.76 | -77.6 |  |  | keep collecting (10/30) |
| pin_value+rlm | moneyline | 0-6 | 0.0 | 25.4 | -25.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_value+rlm_quiet | moneyline | 0-6 | 0.0 | 25.4 | -25.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 25.4 | -25.4 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| rlm_quiet+rlm_ratio | moneyline | 1-10 | 9.1 | 25.4 | -16.3 | -8.76 | -79.6 |  |  | keep collecting (11/30) |
| rlm_quiet+sharp_gap | moneyline | 1-10 | 9.1 | 25.4 | -16.3 | -8.76 | -79.6 |  |  | keep collecting (11/30) |
| money_level+pin_move | moneyline | 17-5 | 77.3 | 72.4 | 4.9 | +1.34 | 6.1 |  |  | keep collecting (22/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.56 | -27.8 |  |  | keep collecting (2/30) |
| money_delta+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_move+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_rlm+pre_move | moneyline | 0-2 | 0.0 | 25.4 | -25.4 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| follow_move+rlm | spread | 4-21-1 | 16.0 | 46.8 | -30.8 | -17.19 | -66.1 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 4-19-1 | 17.4 | 47.5 | -30.1 | -15.19 | -63.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 0-9 | 0.0 | 43.7 | -43.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 14-24 | 36.8 | 51.8 | -15.0 | -11.11 | -29.2 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+pin_value | spread | 14-5 | 73.7 | 54.2 | 19.5 | +7.43 | 39.1 |  |  | keep collecting (19/30) |
| rlm+rlm_quiet | spread | 4-18-1 | 18.2 | 46.9 | -28.7 | -14.19 | -61.7 |  |  | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 0-9 | 0.0 | 43.7 | -43.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-14 | 12.5 | 45.7 | -33.2 | -12.1 | -75.6 |  |  | keep collecting (16/30) |
| rlm_quiet+rlm_ratio | spread | 0-6 | 0.0 | 42.4 | -42.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+sharp_gap | spread | 2-11 | 15.4 | 45.6 | -30.2 | -9.1 | -70.0 |  |  | keep collecting (13/30) |
| rlm_ratio+sharp_gap | spread | 0-9 | 0.0 | 43.7 | -43.7 | -9.0 | -100.0 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 15-17 | 46.9 | 57.9 | -11.0 | -3.2 | -10.0 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 7-1 | 87.5 | 58.6 | 28.9 | +5.19 | 64.9 |  |  | keep collecting (8/30) |
| pin_value+rlm | spread | 1-0 | 100.0 | 61.4 | 38.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 1-0 | 100.0 | 61.4 | 38.6 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | spread | 15-18-1 | 45.5 | 53.8 | -8.4 | -4.58 | -13.5 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 1-2-1 | 33.3 | 46.2 | -12.9 | -1.17 | -29.2 |  |  | keep collecting (3/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 53.8 | 46.2 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 10-3 | 76.9 | 52.6 | 24.3 | +5.74 | 44.1 |  |  | keep collecting (13/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 38.6 | 61.4 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.61 | 80.7 |  |  | keep collecting (2/30) |
| consensus_gap+money_moving | spread | 1-2 | 33.3 | 53.8 | -20.5 | -1.22 | -40.6 |  |  | keep collecting (3/30) |
| consensus_gap+pin_value | spread | 3-1 | 75.0 | 50.0 | 25.0 | +1.48 | 37.1 |  |  | keep collecting (4/30) |
| money_moving+pin_value | spread | 6-2 | 75.0 | 52.9 | 22.1 | +3.21 | 40.1 |  |  | keep collecting (8/30) |
| follow_move+pin_move | spread | 11-23 | 32.4 | 52.7 | -20.3 | -12.79 | -37.6 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 11-14 | 44.0 | 54.1 | -10.1 | -4.05 | -16.2 |  |  | keep collecting (25/30) |
| money_moving+sharp_gap | spread | 13-25 | 34.2 | 47.6 | -13.4 | -13.1 | -34.5 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 2-15 | 11.8 | 48.0 | -36.2 | -13.1 | -77.0 |  |  | keep collecting (17/30) |
| money_delta+money_moving | spread | 4-15 | 21.1 | 41.0 | -19.9 | -11.35 | -59.8 |  |  | keep collecting (19/30) |
| money_delta+sharp_gap | spread | 4-14 | 22.2 | 41.1 | -18.9 | -10.35 | -57.5 |  |  | keep collecting (18/30) |
| money_delta+money_level | spread | 1-4 | 20.0 | 43.1 | -23.1 | -3.13 | -62.6 |  |  | keep collecting (5/30) |
| money_delta+pre_move | spread | 1-2 | 33.3 | 38.6 | -5.2 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 38.6 | 11.4 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_moving+pre_move | spread | 1-2 | 33.3 | 38.6 | -5.2 | -1.13 | -37.7 |  |  | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 38.6 | 1.4 | -1.17 | -23.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 7-20-1 | 25.9 | 50.4 | -24.5 | -13.4 | -47.8 |  |  | keep collecting (27/30) |
| money_moving+pin_move | spread | 5-15 | 25.0 | 48.9 | -23.9 | -10.31 | -51.5 |  |  | keep collecting (20/30) |
| money_moving+rlm | spread | 1-13-1 | 7.1 | 45.1 | -38.0 | -12.05 | -80.3 |  |  | keep collecting (14/30) |
| money_moving+rlm_quiet | spread | 1-10-1 | 9.1 | 44.8 | -35.7 | -9.05 | -75.4 |  |  | keep collecting (11/30) |
| pin_move+rlm | spread | 2-16 | 11.1 | 47.5 | -36.3 | -14.1 | -78.3 |  |  | keep collecting (18/30) |
| pin_move+sharp_gap | spread | 9-16 | 36.0 | 50.5 | -14.5 | -7.67 | -30.7 |  |  | keep collecting (25/30) |
| follow_move+money_delta | spread | 1-8 | 11.1 | 43.7 | -32.5 | -7.0 | -77.8 |  |  | keep collecting (9/30) |
| follow_move+pin_rlm | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+pin_move | spread | 2-6 | 25.0 | 44.3 | -19.3 | -4.17 | -52.1 |  |  | keep collecting (8/30) |
| money_delta+pin_rlm | spread | 0-3 | 0.0 | 46.2 | -46.2 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+rlm | spread | 0-7 | 0.0 | 45.1 | -45.1 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 0-4 | 0.0 | 44.3 | -44.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| money_level+pin_move | spread | 8-9 | 47.1 | 57.4 | -10.3 | -1.69 | -10.0 |  |  | keep collecting (17/30) |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 0-7 | 0.0 | 41.8 | -41.8 | -7.0 | -100.0 |  |  | keep collecting (7/30) |
| pin_move+pin_rlm | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_ratio | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | spread | 0-5 | 0.0 | 43.1 | -43.1 | -5.0 | -100.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 0-4 | 0.0 | 44.3 | -44.3 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| consensus_gap+follow_move | spread | 0-1 | 0.0 | 61.4 | -61.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+pin_move | spread | 0-1 | 0.0 | 61.4 | -61.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 61.4 | -61.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 61.4 | -61.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-0 | 100.0 | 38.6 | 61.4 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| pin_move+pin_value | spread | 4-2 | 66.7 | 50.0 | 16.7 | +1.52 | 25.3 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 1-0 | 100.0 | 61.4 | 38.6 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| consensus_gap+money_level | spread | 2-2-1 | 50.0 | 61.4 | -11.4 | -0.3 | -5.9 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_quiet | spread | 0-3 | 0.0 | 38.6 | -38.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+sharp_gap | total | 21-17 | 55.3 | 52.6 | 2.7 | +2.14 | 5.6 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 46.5 | 53.5 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 12-9 | 57.1 | 50.5 | 6.6 | +1.56 | 7.4 |  |  | keep collecting (21/30) |
| pre_move+sharp_gap | total | 1-2 | 33.3 | 46.5 | -13.1 | -1.15 | -38.4 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 10-7 | 58.8 | 53.1 | 5.7 | +1.84 | 10.8 |  |  | keep collecting (17/30) |
| money_moving+pre_move | total | 0-1 | 0.0 | 46.5 | -46.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+sharp_gap | total | 19-17 | 52.8 | 50.4 | 2.4 | +0.15 | 0.4 |  |  | no edge shown yet |
| money_level+money_moving | total | 18-12 | 60.0 | 53.3 | 6.7 | +4.35 | 14.5 |  |  | no edge shown yet |
| money_level+pin_move | total | 18-6 | 75.0 | 52.6 | 22.4 | +10.41 | 43.4 |  |  | keep collecting (24/30) |
| money_moving+pin_move | total | 20-10 | 66.7 | 50.2 | 16.4 | +8.07 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 9-9 | 50.0 | 51.2 | -1.2 | -1.07 | -5.9 |  |  | keep collecting (18/30) |
| pin_move+pin_value | total | 13-9 | 59.1 | 50.3 | 8.8 | +2.49 | 11.3 |  |  | keep collecting (22/30) |
| pin_move+sharp_gap | total | 20-11 | 64.5 | 49.9 | 14.6 | +7.1 | 22.9 |  |  | no edge shown yet |
| money_delta+money_level | total | 1-0 | 100.0 | 53.5 | 46.5 | +0.91 | 90.9 |  |  | keep collecting (1/30) |
| money_delta+money_moving | total | 7-10 | 41.2 | 48.1 | -7.0 | -3.5 | -20.6 |  |  | keep collecting (17/30) |
| money_delta+sharp_gap | total | 6-9 | 40.0 | 47.9 | -7.9 | -3.46 | -23.0 |  |  | keep collecting (15/30) |
| follow_move+money_delta | total | 5-4 | 55.6 | 46.5 | 9.1 | +0.55 | 6.1 |  |  | keep collecting (9/30) |
| follow_move+money_moving | total | 13-7 | 65.0 | 49.3 | 15.7 | +4.88 | 24.4 |  |  | keep collecting (20/30) |
| follow_move+pin_move | total | 28-12 | 70.0 | 49.5 | 20.5 | +13.57 | 33.9 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 8-5 | 61.5 | 49.2 | 12.4 | +2.12 | 16.3 |  |  | keep collecting (13/30) |
| follow_move+rlm | total | 14-8 | 63.6 | 47.1 | 16.5 | +4.71 | 21.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 13-7 | 65.0 | 47.2 | 17.8 | +4.8 | 24.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 15-9 | 62.5 | 48.8 | 13.7 | +4.65 | 19.4 |  |  | keep collecting (24/30) |
| money_delta+pin_move | total | 5-6 | 45.5 | 47.1 | -1.7 | -1.46 | -13.2 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_delta+pin_value | total | 1-5 | 16.7 | 48.8 | -32.2 | -4.09 | -68.2 |  |  | keep collecting (6/30) |
| money_delta+rlm | total | 5-3 | 62.5 | 46.5 | 16.0 | +1.55 | 19.3 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | total | 4-2 | 66.7 | 46.5 | 20.2 | +1.64 | 27.3 |  |  | keep collecting (6/30) |
| money_delta+rlm_ratio | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.82 | 27.3 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | total | 7-4 | 63.6 | 47.1 | 16.5 | +2.29 | 20.8 |  |  | keep collecting (11/30) |
| money_moving+rlm_quiet | total | 6-3 | 66.7 | 47.3 | 19.4 | +2.38 | 26.4 |  |  | keep collecting (9/30) |
| money_moving+rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 14-7 | 66.7 | 47.1 | 19.5 | +5.71 | 27.2 |  |  | keep collecting (21/30) |
| pin_move+rlm_quiet | total | 13-6 | 68.4 | 47.2 | 21.2 | +5.8 | 30.5 |  |  | keep collecting (19/30) |
| pin_move+rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_rlm+pin_value | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.65 | 41.2 |  |  | keep collecting (4/30) |
| pin_rlm+rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 4-4 | 50.0 | 47.4 | 2.6 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_quiet | total | 4-4 | 50.0 | 47.4 | 2.6 | -0.47 | -5.9 |  |  | keep collecting (8/30) |
| pin_value+rlm_ratio | total | 2-1 | 66.7 | 46.5 | 20.2 | +0.74 | 24.7 |  |  | keep collecting (3/30) |
| rlm+rlm_quiet | total | 13-7 | 65.0 | 47.2 | 17.8 | +4.8 | 24.0 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 8-5 | 61.5 | 46.5 | 15.1 | +2.19 | 16.8 |  |  | keep collecting (13/30) |
| rlm_quiet+rlm_ratio | total | 3-1 | 75.0 | 46.5 | 28.5 | +1.65 | 41.2 |  |  | keep collecting (4/30) |
| rlm_quiet+sharp_gap | total | 7-4 | 63.6 | 46.5 | 17.2 | +2.28 | 20.7 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 4-1 | 80.0 | 46.5 | 33.5 | +2.56 | 51.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 14-4 | 77.8 | 52.3 | 25.4 | +8.87 | 49.3 |  |  | keep collecting (18/30) |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 49.3 | 50.7 | +0.85 | 84.7 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 49.3 | 0.7 | -0.11 | -5.8 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_home | 2-0 | 100.0 | 49.3 | 50.7 | +1.81 | 90.5 |  |  | keep collecting (2/30) |
| pin_move+pin_value | tt_home | 1-0 | 100.0 | 49.3 | 50.7 | +0.89 | 88.5 |  |  | keep collecting (1/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 20-49-1 | 29.0 | -10.1 | -41.1 |  |
| rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 8.6 | -0.3 |  |
| rlm_quiet | close | pin $50k+ | 9-39-1 | 18.8 | -18.2 | -58.6 |  |
| pin_move | close | 40k+ bets | 72-69 | 51.1 | 0.4 | -7.5 |  |
| pin_move | close | pin $10-50k | 33-16 | 67.3 | 16.4 | 24.7 |  |
| pin_move | close | pin $50k+ | 37-52 | 41.6 | -9.0 | -26.4 |  |
| pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.4 | 24.4 |  |
| money_delta | close | 40k+ bets | 21-40 | 34.4 | -5.8 | -25.2 |  |
| money_delta | close | pin $10-50k | 7-13 | 35.0 | -11.8 | -33.0 |  |
| money_delta | close | pin $50k+ | 14-27 | 34.1 | -2.8 | -21.4 |  |
| pin_rlm | close | 40k+ bets | 6-20 | 23.1 | -11.7 | -54.6 |  |
| pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_rlm | close | pin $50k+ | 2-18 | 10.0 | -22.3 | -78.8 |  |
| pre_move | close | 40k+ bets | 4-11 | 26.7 | -10.6 | -36.1 |  |
| pre_move | close | pin $10-50k | 1-3 | 25.0 | -16.2 | -53.8 |  |
| pre_move | close | pin $50k+ | 3-8 | 27.3 | -8.6 | -29.7 |  |
| follow_move | close | 40k+ bets | 116-116-1 | 50.0 | -0.6 | -7.8 |  |
| follow_move | close | pin $10-50k | 28-15 | 65.1 | 15.2 | 18.4 |  |
| follow_move | close | pin $50k+ | 49-71-1 | 40.8 | -10.5 | -25.2 |  |
| follow_move | close | pin limit <$10k | 39-30 | 56.5 | 6.7 | 6.6 |  |
| rlm | close | 40k+ bets | 23-54-1 | 29.9 | -9.3 | -38.4 |  |
| rlm | close | pin $10-50k | 12-11 | 52.2 | 8.1 | -0.7 |  |
| rlm | close | pin $50k+ | 11-43-1 | 20.4 | -16.7 | -54.2 |  |
| rlm_ratio | close | 40k+ bets | 7-22 | 24.1 | -12.2 | -49.3 |  |
| rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| rlm_ratio | close | pin $50k+ | 3-20 | 13.0 | -21.6 | -69.0 |  |
| money_level | close | 40k+ bets | 132-76-1 | 63.5 | 4.3 | 9.8 |  |
| money_level | close | pin $10-50k | 42-29 | 59.2 | 3.9 | 5.6 |  |
| money_level | close | pin $50k+ | 90-47-1 | 65.7 | 4.5 | 11.9 |  |
| sharp_gap | close | 40k+ bets | 89-108-1 | 45.2 | -2.6 | -13.0 |  |
| sharp_gap | close | pin $10-50k | 32-34 | 48.5 | -1.9 | -10.2 |  |
| sharp_gap | close | pin $50k+ | 57-74-1 | 43.5 | -3.0 | -14.4 |  |
| money_moving | close | 40k+ bets | 78-96-1 | 44.8 | -3.2 | -14.4 |  |
| money_moving | close | pin $10-50k | 29-32 | 47.5 | -2.5 | -12.4 |  |
| money_moving | close | pin $50k+ | 49-64-1 | 43.4 | -3.6 | -15.5 |  |
| pin_value | close | 40k+ bets | 89-86 | 50.9 | 2.6 | -2.7 |  |
| pin_value | close | pin $10-50k | 20-18 | 52.6 | 4.5 | -1.3 |  |
| pin_value | close | pin $50k+ | 26-20 | 56.5 | 11.6 | 15.0 |  |
| pin_value | close | pin limit <$10k | 43-48 | 47.3 | -2.8 | -12.2 |  |
| book_lag | close | 40k+ bets | 5-1 | 83.3 | 21.3 | 47.7 |  |
| book_lag | close | pin $50k+ | 5-1 | 83.3 | 21.3 | 47.7 |  |
| consensus_gap | close | 40k+ bets | 28-54-1 | 34.1 | 2.7 | -16.9 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -19.0 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 27-47-1 | 36.5 | 5.0 | -9.8 |  |
| follow_move+rlm | close | 40k+ bets | 23-54-1 | 29.9 | -9.3 | -38.4 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 20-49-1 | 29.0 | -10.1 | -41.1 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 7-22 | 24.1 | -12.2 | -49.3 |  |
| follow_move+sharp_gap | close | 40k+ bets | 38-48 | 44.2 | -4.6 | -16.7 |  |
| money_level+pin_value | close | 40k+ bets | 25-13 | 65.8 | 12.3 | 22.9 |  |
| rlm+rlm_quiet | close | 40k+ bets | 20-48-1 | 29.4 | -9.3 | -40.2 |  |
| rlm+rlm_ratio | close | 40k+ bets | 7-22 | 24.1 | -12.2 | -49.3 |  |
| rlm+sharp_gap | close | 40k+ bets | 13-31 | 29.5 | -10.6 | -40.4 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 4-17 | 19.0 | -15.2 | -62.4 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 10-25 | 28.6 | -10.9 | -44.5 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 7-22 | 24.1 | -12.2 | -49.3 |  |
| money_level+sharp_gap | close | 40k+ bets | 57-42-1 | 57.6 | 0.8 | 4.4 |  |
| consensus_gap+money_level | close | 40k+ bets | 11-4-1 | 73.3 | 25.2 | 46.9 |  |
| pre_move+sharp_gap | close | 40k+ bets | 4-11 | 26.7 | -10.6 | -36.1 |  |
| follow_move+money_level | close | 40k+ bets | 49-29 | 62.8 | 1.5 | 7.3 |  |
| book_lag+money_level | close | 40k+ bets | 2-1 | 66.7 | -3.6 | 13.4 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -8.7 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 14-31-1 | 31.1 | 1.1 | -22.0 |  |
| follow_move+pin_value | close | 40k+ bets | 18-13 | 58.1 | 11.0 | 8.3 |  |
| pin_value+rlm | close | 40k+ bets | 5-10 | 33.3 | -6.2 | -37.4 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 5-10 | 33.3 | -6.2 | -37.4 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | 0.9 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 23-23 | 50.0 | 4.4 | -7.1 |  |
| consensus_gap+follow_move | close | 40k+ bets | 7-24 | 22.6 | -7.1 | -48.2 |  |
| consensus_gap+rlm | close | 40k+ bets | 5-23 | 17.9 | -8.8 | -55.3 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 3-22 | 12.0 | -14.8 | -69.5 |  |
| consensus_gap+pin_value | close | 40k+ bets | 6-15 | 28.6 | -1.5 | -25.3 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 46.2 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 61.4 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | 40k+ bets | 11-24 | 31.4 | 2.2 | -16.3 |  |
| money_moving+pin_value | close | 40k+ bets | 18-19 | 48.6 | 3.5 | -1.8 |  |
| money_moving+pre_move | close | 40k+ bets | 1-5 | 16.7 | -18.8 | -68.8 |  |
| money_moving+sharp_gap | close | 40k+ bets | 47-64 | 42.3 | -4.1 | -16.9 |  |
| follow_move+money_moving | close | 40k+ bets | 31-45-1 | 40.8 | -8.2 | -23.5 |  |
| money_moving+rlm | close | 40k+ bets | 11-30-1 | 26.8 | -12.3 | -44.3 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 8-24-1 | 25.0 | -13.2 | -49.8 |  |
| money_level+money_moving | close | 40k+ bets | 51-33 | 60.7 | 2.7 | 8.7 |  |
| money_level+pin_move | close | 40k+ bets | 43-20 | 68.3 | 7.4 | 16.0 |  |
| money_moving+pin_move | close | 40k+ bets | 34-37 | 47.9 | -0.8 | -11.7 |  |
| pin_move+pin_value | close | 40k+ bets | 20-20 | 50.0 | 5.4 | -6.7 |  |
| pin_move+sharp_gap | close | 40k+ bets | 35-40 | 46.7 | -0.5 | -12.5 |  |
| consensus_gap+pin_move | close | 40k+ bets | 6-18 | 25.0 | -3.9 | -45.0 |  |
| consensus_gap+money_delta | close | 40k+ bets | 7-7 | 50.0 | 24.6 | 34.4 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 2-12 | 14.3 | -11.1 | -69.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 3-10 | 23.1 | -2.3 | -45.1 |  |
| follow_move+money_delta | close | 40k+ bets | 9-18 | 33.3 | -7.0 | -30.8 |  |
| follow_move+pin_rlm | close | 40k+ bets | 6-17 | 26.1 | -9.9 | -48.7 |  |
| money_delta+money_level | close | 40k+ bets | 5-5 | 50.0 | 12.9 | 20.0 |  |
| money_delta+money_moving | close | 40k+ bets | 18-32 | 36.0 | -4.0 | -20.1 |  |
| money_delta+pin_rlm | close | 40k+ bets | 4-12 | 25.0 | -11.3 | -49.6 |  |
| money_delta+rlm | close | 40k+ bets | 8-16 | 33.3 | -6.9 | -30.5 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 5-11 | 31.2 | -5.9 | -31.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 17-31 | 35.4 | -3.9 | -20.8 |  |
| money_level+pin_rlm | close | 40k+ bets | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_level+rlm | close | 40k+ bets | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_level+rlm_ratio | close | 40k+ bets | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_moving+pin_rlm | close | 40k+ bets | 6-16 | 27.3 | -9.2 | -46.4 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | -7.4 | -38.8 |  |
| pin_rlm+rlm | close | 40k+ bets | 6-17 | 26.1 | -9.9 | -48.7 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 6-17 | 26.1 | -9.9 | -48.7 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 6-20 | 23.1 | -11.7 | -54.6 |  |
| follow_move+pin_move | close | 40k+ bets | 62-58 | 51.7 | 0.1 | -7.1 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 18-35 | 34.0 | -6.5 | -31.5 |  |
| money_delta+pin_move | close | 40k+ bets | 9-18 | 33.3 | -8.3 | -34.7 |  |
| money_delta+pin_value | close | 40k+ bets | 2-8 | 20.0 | -20.8 | -62.6 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 5-10 | 33.3 | -5.5 | -34.2 |  |
| pin_move+pin_rlm | close | 40k+ bets | 6-18 | 25.0 | -10.5 | -50.8 |  |
| pin_move+rlm | close | 40k+ bets | 20-38 | 34.5 | -6.5 | -30.6 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 6-15 | 28.6 | -8.4 | -43.8 |  |
| pin_rlm+pin_value | close | 40k+ bets | 2-7 | 22.2 | -10.2 | -58.4 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 4-13 | 23.5 | -9.1 | -53.6 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -5.8 | -46.6 |  |
| money_delta+pre_move | close | 40k+ bets | 1-4 | 20.0 | -13.3 | -62.6 |  |
| money_level+pre_move | close | 40k+ bets | 1-1 | 50.0 | 11.4 | -6.5 |  |
| pin_move+pre_move | close | 40k+ bets | 0-2 | 0.0 | -25.4 | -100.0 |  |
| pin_rlm+pre_move | close | 40k+ bets | 0-2 | 0.0 | -25.4 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 21-16 | 56.8 | 2.1 | 3.8 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 53.5 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 12-11 | 52.2 | 3.9 | -1.9 |  |
| pre_move+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -16.2 | -53.8 |  |
| money_level+pin_value | close | pin $10-50k | 10-5 | 66.7 | 13.6 | 25.6 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -25.4 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 16-3 | 84.2 | 27.0 | 47.8 |  |
| follow_move+sharp_gap | close | pin $10-50k | 14-10 | 58.3 | 8.3 | 6.6 |  |
| money_moving+pre_move | close | pin $10-50k | 0-2 | 0.0 | -35.9 | -100.0 |  |
| money_moving+sharp_gap | close | pin $10-50k | 16-19 | 45.7 | -4.0 | -14.2 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 25.4 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -12.7 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 13-9 | 59.1 | 9.7 | 8.1 |  |
| follow_move+rlm | close | pin $10-50k | 12-11 | 52.2 | 8.1 | -0.7 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 8.6 | -0.3 |  |
| money_moving+rlm | close | pin $10-50k | 7-6 | 53.8 | 10.1 | 2.2 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 6-5 | 54.5 | 11.3 | 3.4 |  |
| rlm+rlm_quiet | close | pin $10-50k | 11-10 | 52.4 | 8.6 | -0.3 |  |
| money_level+money_moving | close | pin $10-50k | 17-11 | 60.7 | 4.9 | 9.5 |  |
| money_level+pin_move | close | pin $10-50k | 18-5 | 78.3 | 22.6 | 41.8 |  |
| money_moving+pin_move | close | pin $10-50k | 19-11 | 63.3 | 12.4 | 16.9 |  |
| money_moving+pin_value | close | pin $10-50k | 9-9 | 50.0 | 0.4 | -5.9 |  |
| pin_move+pin_value | close | pin $10-50k | 13-9 | 59.1 | 10.1 | 11.3 |  |
| pin_move+sharp_gap | close | pin $10-50k | 17-12 | 58.6 | 8.7 | 10.5 |  |
| money_delta+money_level | close | pin $10-50k | 1-0 | 100.0 | 46.5 | 90.9 |  |
| money_delta+money_moving | close | pin $10-50k | 6-11 | 35.3 | -11.6 | -32.4 |  |
| money_delta+sharp_gap | close | pin $10-50k | 5-9 | 35.7 | -10.8 | -31.8 |  |
| follow_move+money_delta | close | pin $10-50k | 5-5 | 50.0 | 5.6 | -4.5 |  |
| follow_move+pin_move | close | pin $10-50k | 27-12 | 69.2 | 18.6 | 27.8 |  |
| follow_move+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| follow_move+pin_value | close | pin $10-50k | 8-5 | 61.5 | 14.5 | 16.3 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| money_delta+pin_move | close | pin $10-50k | 5-7 | 41.7 | -3.6 | -20.5 |  |
| money_delta+pin_rlm | close | pin $10-50k | 2-2 | 50.0 | 8.8 | -4.5 |  |
| money_delta+pin_value | close | pin $10-50k | 1-6 | 14.3 | -31.2 | -72.7 |  |
| money_delta+rlm | close | pin $10-50k | 5-4 | 55.6 | 11.4 | 6.1 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 4-3 | 57.1 | 13.7 | 9.1 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 8.8 | -4.5 |  |
| money_moving+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_move+pin_rlm | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_move+rlm | close | pin $10-50k | 12-8 | 60.0 | 14.2 | 14.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 11-7 | 61.1 | 15.4 | 16.3 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_rlm+pin_value | close | pin $10-50k | 2-2 | 50.0 | 8.8 | -6.5 |  |
| pin_rlm+rlm | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 3-2 | 60.0 | 17.7 | 13.0 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| pin_value+rlm | close | pin $10-50k | 4-5 | 44.4 | -0.5 | -16.4 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 4-5 | 44.4 | -0.5 | -16.4 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 2-2 | 50.0 | 8.8 | -6.5 |  |
| rlm+rlm_ratio | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| rlm+sharp_gap | close | pin $10-50k | 7-6 | 53.8 | 9.0 | 1.9 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 3-2 | 60.0 | 17.7 | 13.0 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 6-5 | 54.5 | 10.0 | 3.1 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 4-2 | 66.7 | 23.7 | 26.0 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 |  |
| follow_move+rlm | close | pin $50k+ | 11-43-1 | 20.4 | -16.7 | -54.2 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 9-39-1 | 18.8 | -18.2 | -58.6 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 3-20 | 13.0 | -21.6 | -69.0 |  |
| follow_move+sharp_gap | close | pin $50k+ | 24-38 | 38.7 | -9.6 | -25.7 |  |
| money_level+pin_value | close | pin $50k+ | 15-8 | 65.2 | 11.4 | 21.2 |  |
| rlm+rlm_quiet | close | pin $50k+ | 9-38-1 | 19.1 | -17.3 | -57.7 |  |
| rlm+rlm_ratio | close | pin $50k+ | 3-20 | 13.0 | -21.6 | -69.0 |  |
| rlm+sharp_gap | close | pin $50k+ | 6-25 | 19.4 | -18.8 | -58.1 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 1-15 | 6.2 | -25.5 | -86.0 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 4-20 | 16.7 | -20.5 | -66.3 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 3-20 | 13.0 | -21.6 | -69.0 |  |
| consensus_gap+money_level | close | pin $50k+ | 10-4-1 | 71.4 | 25.2 | 48.1 |  |
| pre_move+sharp_gap | close | pin $50k+ | 3-8 | 27.3 | -8.6 | -29.7 |  |
| follow_move+money_level | close | pin $50k+ | 33-26 | 55.9 | -6.7 | -5.7 |  |
| book_lag+money_level | close | pin $50k+ | 2-1 | 66.7 | -3.6 | 13.4 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -5.4 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 13-28-1 | 31.7 | 2.4 | -17.6 |  |
| follow_move+pin_value | close | pin $50k+ | 8-8 | 50.0 | 3.2 | -8.5 |  |
| pin_value+rlm | close | pin $50k+ | 1-5 | 16.7 | -14.7 | -68.8 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 1-5 | 16.7 | -14.7 | -68.8 |  |
| money_level+sharp_gap | close | pin $50k+ | 36-26-1 | 58.1 | 0.1 | 4.8 |  |
| consensus_gap+follow_move | close | pin $50k+ | 7-22 | 24.1 | -5.9 | -44.6 |  |
| consensus_gap+rlm | close | pin $50k+ | 5-21 | 19.2 | -7.5 | -51.8 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 3-20 | 13.0 | -13.9 | -66.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 6-12 | 33.3 | 2.5 | -12.8 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -25.4 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 11-12 | 47.8 | 4.9 | -12.3 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 46.2 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 61.4 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.7 |  |
| consensus_gap+money_moving | close | pin $50k+ | 11-21 | 34.4 | 4.8 | -8.5 |  |
| money_moving+pin_value | close | pin $50k+ | 9-10 | 47.4 | 6.4 | 2.2 |  |
| consensus_gap+pin_move | close | pin $50k+ | 6-17 | 26.1 | -3.0 | -42.6 |  |
| money_moving+pin_move | close | pin $50k+ | 15-26 | 36.6 | -10.5 | -32.7 |  |
| pin_move+pin_value | close | pin $50k+ | 6-11 | 35.3 | -3.3 | -35.7 |  |
| consensus_gap+money_delta | close | pin $50k+ | 7-6 | 53.8 | 28.5 | 44.7 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 2-11 | 15.4 | -10.0 | -67.4 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 3-9 | 25.0 | -0.4 | -40.5 |  |
| follow_move+money_delta | close | pin $50k+ | 4-13 | 23.5 | -14.4 | -46.2 |  |
| follow_move+money_moving | close | pin $50k+ | 18-36-1 | 33.3 | -15.5 | -36.1 |  |
| follow_move+pin_rlm | close | pin $50k+ | 2-15 | 11.8 | -21.7 | -75.1 |  |
| money_delta+money_level | close | pin $50k+ | 4-5 | 44.4 | 9.2 | 12.1 |  |
| money_delta+money_moving | close | pin $50k+ | 12-21 | 36.4 | -0.1 | -13.8 |  |
| money_delta+pin_rlm | close | pin $50k+ | 2-10 | 16.7 | -18.0 | -64.7 |  |
| money_delta+rlm | close | pin $50k+ | 3-12 | 20.0 | -17.9 | -52.4 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 3-9 | 25.0 | -10.8 | -40.5 |  |
| money_delta+sharp_gap | close | pin $50k+ | 12-22 | 35.3 | -1.1 | -16.3 |  |
| money_level+money_moving | close | pin $50k+ | 34-22 | 60.7 | 1.6 | 8.3 |  |
| money_level+pin_rlm | close | pin $50k+ | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_level+rlm | close | pin $50k+ | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_level+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -41.8 | -100.0 |  |
| money_moving+pin_rlm | close | pin $50k+ | 2-14 | 12.5 | -21.5 | -73.5 |  |
| money_moving+rlm | close | pin $50k+ | 4-24-1 | 14.3 | -22.7 | -65.2 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 3-15 | 16.7 | -17.8 | -60.3 |  |
| money_moving+sharp_gap | close | pin $50k+ | 31-45 | 40.8 | -4.1 | -18.1 |  |
| pin_rlm+rlm | close | pin $50k+ | 2-15 | 11.8 | -21.7 | -75.1 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 2-15 | 11.8 | -21.7 | -75.1 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 2-18 | 10.0 | -22.3 | -78.8 |  |
| follow_move+pin_move | close | pin $50k+ | 33-45 | 42.3 | -9.9 | -25.7 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 7-28 | 20.0 | -17.8 | -56.0 |  |
| money_delta+pin_move | close | pin $50k+ | 4-11 | 26.7 | -12.1 | -46.2 |  |
| money_delta+pin_value | close | pin $50k+ | 1-2 | 33.3 | 3.6 | -38.9 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 1-7 | 12.5 | -22.3 | -72.0 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 2-19-1 | 9.5 | -26.0 | -76.4 |  |
| pin_move+pin_rlm | close | pin $50k+ | 2-16 | 11.1 | -21.9 | -76.4 |  |
| pin_move+rlm | close | pin $50k+ | 8-30 | 21.1 | -17.4 | -54.2 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 2-13 | 13.3 | -21.2 | -71.7 |  |
| pin_move+sharp_gap | close | pin $50k+ | 18-28 | 39.1 | -6.3 | -27.0 |  |
| pin_rlm+pin_value | close | pin $50k+ | 0-5 | 0.0 | -25.4 | -100.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 1-11 | 8.3 | -20.3 | -81.3 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-3 | 0.0 | -25.4 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 1-4 | 20.0 | -13.3 | -62.6 |  |
| money_level+pre_move | close | pin $50k+ | 1-1 | 50.0 | 11.4 | -6.5 |  |
| money_moving+pre_move | close | pin $50k+ | 1-3 | 25.0 | -10.3 | -53.2 |  |
| money_level+pin_move | close | pin $50k+ | 25-15 | 62.5 | -1.3 | 1.1 |  |
| pin_move+pre_move | close | pin $50k+ | 0-2 | 0.0 | -25.4 | -100.0 |  |
| pin_rlm+pre_move | close | pin $50k+ | 0-2 | 0.0 | -25.4 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 2-1 | 66.7 | 17.4 | 24.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 2-0 | 100.0 | 50.7 | 90.5 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-0 | 100.0 | 50.7 | 88.5 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 4-11 | 26.7 | -20.2 | -49.4 | 0.07 |
| rlm_quiet | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -29.2 | 0.19 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.3 | -67.9 | -0.08 |
| pin_move | early | <10k bets | 23-25 | 47.9 | -10.9 | -19.6 | 1.0 |
| pin_move | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -28.4 | 1.66 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -74.6 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 20-19 | 51.3 | -8.9 | -15.7 | 0.75 |
| pin_rlm | early | <10k bets | 2-7 | 22.2 | -5.5 | -55.2 | -0.86 |
| pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 8.0 | -30.7 | -0.93 |
| pin_rlm | early | pin limit <$10k | 1-5 | 16.7 | -12.2 | -67.5 | -0.82 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 24.6 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.5 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 15-33 | 31.2 | -2.6 | -31.0 | -0.51 |
| pre_move | early | pin $10-50k | 3-6 | 33.3 | 0.2 | -25.1 | -1.93 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -25.4 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 11-22 | 33.3 | -0.3 | -25.7 | -0.13 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 11.4 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 21-25-1 | 45.7 | -6.7 | -12.5 | -0.23 |
| follow_move | early | pin $10-50k | 10-11 | 47.6 | -5.1 | -9.4 | 0.19 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 20.5 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 7-10-1 | 41.2 | -11.7 | -20.6 | -0.67 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm | early | <10k bets | 3-10 | 23.1 | -21.5 | -55.7 | 0.04 |
| rlm | early | pin $10-50k | 2-4 | 33.3 | -12.9 | -36.1 | 0.17 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.3 | -67.9 | -0.08 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -8.2 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -12.5 | -19.9 | -0.06 |
| money_level | early | <10k bets | 112-59-1 | 65.5 | 6.2 | 12.2 | -0.16 |
| money_level | early | pin $10-50k | 24-21 | 53.3 | -3.6 | -2.1 | 0.34 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -2.7 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 74-35-1 | 67.9 | 7.8 | 13.2 | -0.49 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 3.2 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.9 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 84-71 | 54.2 | 7.0 | 3.6 | 0.18 |
| sharp_gap | early | pin $10-50k | 23-19 | 54.8 | 5.0 | 4.3 | -0.32 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -23.4 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 54-43 | 55.7 | 9.1 | 5.6 | 0.22 |
| money_moving | early | <10k bets | 15-9 | 62.5 | 10.7 | 14.1 | -0.03 |
| money_moving | early | pin $10-50k | 5-2 | 71.4 | 21.7 | 40.0 | -0.16 |
| money_moving | early | pin limit <$10k | 9-6 | 60.0 | 6.0 | 4.2 | 0.16 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -20.5 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 19.8 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 46-43 | 51.7 | 3.3 | -0.0 | 0.32 |
| pin_value | early | pin $10-50k | 13-4 | 76.5 | 20.3 | 60.7 | -0.05 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 53.8 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 35-43 | 44.9 | -1.9 | -16.2 | 0.37 |
| book_lag | early | <10k bets | 7-5 | 58.3 | 14.6 | 36.2 | -2.17 |
| book_lag | early | pin $10-50k | 4-2 | 66.7 | 27.1 | 79.2 | -1.87 |
| book_lag | early | pin limit <$10k | 2-2 | 50.0 | 3.3 | -18.6 | 0.02 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 6.6 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 21.3 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 27-49-1 | 35.5 | 2.1 | -18.6 | 0.48 |
| consensus_gap | early | pin $10-50k | 10-11 | 47.6 | 5.4 | 9.8 | 0.66 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 19.6 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 12-34-1 | 26.1 | -3.8 | -38.3 | 0.06 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 6.6 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -7.5 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 24.6 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 24.6 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 11.4 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -53.5 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -19.8 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 4.0 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.4 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -46.5 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -46.5 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 61.4 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 15-11-1 | 57.7 | 1.3 | 10.0 | -0.26 |
| follow_move+money_moving | early | <10k bets | 3-2 | 60.0 | 0.5 | 7.5 | -0.62 |
| follow_move+pin_value | early | <10k bets | 4-2 | 66.7 | 5.2 | 25.9 | 0.33 |
| follow_move+sharp_gap | early | <10k bets | 11-8 | 57.9 | 2.5 | 12.4 | 0.18 |
| money_level+money_moving | early | <10k bets | 10-3 | 76.9 | 17.9 | 35.1 | -0.47 |
| money_level+pin_value | early | <10k bets | 16-7 | 69.6 | 14.1 | 31.2 | 0.09 |
| money_level+sharp_gap | early | <10k bets | 59-28 | 67.8 | 12.1 | 23.7 | 0.13 |
| money_moving+pin_value | early | <10k bets | 5-2 | 71.4 | 23.8 | 36.6 | 1.0 |
| money_moving+sharp_gap | early | <10k bets | 7-3 | 70.0 | 20.5 | 31.5 | 0.03 |
| pin_value+sharp_gap | early | <10k bets | 18-12 | 60.0 | 13.1 | 13.2 | 0.61 |
| consensus_gap+follow_move | early | <10k bets | 1-2-1 | 33.3 | -16.1 | -29.2 | -0.75 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -25.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -25.4 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 3-10 | 23.1 | -21.5 | -55.7 | 0.04 |
| follow_move+rlm_quiet | early | <10k bets | 4-11 | 26.7 | -20.2 | -49.4 | 0.07 |
| rlm+rlm_quiet | early | <10k bets | 3-10 | 23.1 | -21.5 | -55.7 | 0.04 |
| pin_move+pin_value | early | <10k bets | 4-5 | 44.4 | -12.7 | -16.5 | 0.78 |
| consensus_gap+pin_move | early | <10k bets | 1-5 | 16.7 | -28.9 | -68.8 | 2.23 |
| consensus_gap+sharp_gap | early | <10k bets | 19-28 | 40.4 | 7.5 | -14.6 | 0.68 |
| pin_move+sharp_gap | early | <10k bets | 14-8 | 63.6 | 8.0 | 16.8 | 0.93 |
| consensus_gap+money_level | early | <10k bets | 12-4-1 | 75.0 | 20.7 | 33.4 | 0.92 |
| book_lag+consensus_gap | early | <10k bets | 4-3 | 57.1 | 24.7 | 55.6 | 0.53 |
| money_level+pre_move | early | <10k bets | 2-3 | 40.0 | -0.5 | -24.4 | -1.92 |
| pre_move+sharp_gap | early | <10k bets | 15-33 | 31.2 | -2.6 | -31.0 | -0.51 |
| consensus_gap+pin_value | early | <10k bets | 6-13 | 31.6 | -7.3 | -27.0 | 1.15 |
| money_level+pin_move | early | <10k bets | 21-11 | 65.6 | 2.1 | 8.7 | 1.25 |
| money_moving+pin_move | early | <10k bets | 1-0 | 100.0 | 61.4 | 95.2 | -2.0 |
| consensus_gap+pin_rlm | early | <10k bets | 1-7 | 12.5 | -12.9 | -74.0 | -1.09 |
| consensus_gap+pre_move | early | <10k bets | 6-22 | 21.4 | -3.9 | -44.2 | -0.44 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -25.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 2-7 | 22.2 | -5.5 | -55.2 | -0.86 |
| pin_rlm+sharp_gap | early | <10k bets | 2-7 | 22.2 | -5.5 | -55.2 | -0.86 |
| book_lag+money_level | early | <10k bets | 3-1 | 75.0 | 10.3 | 28.1 | -0.88 |
| book_lag+money_moving | early | <10k bets | 1-1 | 50.0 | 6.6 | 4.0 | -0.05 |
| book_lag+sharp_gap | early | <10k bets | 5-1 | 83.3 | 39.9 | 72.7 | -2.03 |
| money_moving+rlm_quiet | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| pin_value+rlm_quiet | early | <10k bets | 1-0 | 100.0 | 38.6 | 83.3 | 0.0 |
| pin_value+pre_move | early | <10k bets | 2-7 | 22.2 | -10.2 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | <10k bets | 2-1 | 66.7 | 36.9 | 31.7 | 2.63 |
| money_moving+pre_move | early | <10k bets | 2-1 | 66.7 | 34.3 | 34.4 | 1.63 |
| pin_rlm+pin_value | early | <10k bets | 0-2 | 0.0 | -25.4 | -100.0 | 0.9 |
| book_lag+pin_rlm | early | <10k bets | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| book_lag+pre_move | early | <10k bets | 3-0 | 100.0 | 74.6 | 120.7 | -4.4 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | <10k bets | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | <10k bets | 3-6 | 33.3 | -25.6 | -35.4 | -0.22 |
| money_moving+rlm | early | <10k bets | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| pin_move+rlm | early | <10k bets | 0-2 | 0.0 | -61.4 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | <10k bets | 0-2 | 0.0 | -61.4 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | <10k bets | 1-2 | 33.3 | 0.9 | -34.9 | 0.67 |
| pin_move+pre_move | early | <10k bets | 1-2 | 33.3 | 0.9 | -34.9 | 0.67 |
| book_lag+pin_move | early | <10k bets | 3-0 | 100.0 | 34.2 | 70.8 | -0.5 |
| book_lag+pin_value | early | <10k bets | 3-0 | 100.0 | 50.6 | 178.0 | 0.7 |
| money_level+pin_value | early | pin $10-50k | 9-2 | 81.8 | 23.2 | 54.8 | 0.09 |
| money_level+sharp_gap | early | pin $10-50k | 16-12 | 57.1 | 2.2 | 5.5 | 0.04 |
| pin_value+sharp_gap | early | pin $10-50k | 7-1 | 87.5 | 29.9 | 66.1 | 0.12 |
| money_level+pre_move | early | pin $10-50k | 0-2 | 0.0 | -42.5 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | pin $10-50k | 3-6 | 33.3 | 0.2 | -25.1 | -1.93 |
| consensus_gap+pre_move | early | pin $10-50k | 2-3 | 40.0 | 14.6 | -9.2 | -1.04 |
| consensus_gap+sharp_gap | early | pin $10-50k | 6-3 | 66.7 | 27.8 | 32.7 | -0.47 |
| follow_move+money_level | early | pin $10-50k | 6-5 | 54.5 | -0.6 | 4.5 | 0.45 |
| follow_move+money_moving | early | pin $10-50k | 2-0 | 100.0 | 38.6 | 90.6 | 0.0 |
| follow_move+pin_value | early | pin $10-50k | 4-0 | 100.0 | 38.6 | 88.9 | 0.25 |
| follow_move+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 5.4 | 15.0 | 0.5 |
| money_level+money_moving | early | pin $10-50k | 2-1 | 66.7 | 12.9 | 31.1 | -1.33 |
| money_moving+pin_value | early | pin $10-50k | 3-1 | 75.0 | 19.3 | 44.1 | 0.25 |
| money_moving+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 17.3 | 35.3 | -0.03 |
| book_lag+consensus_gap | early | pin $10-50k | 2-1 | 66.7 | 36.9 | 122.7 | 0.5 |
| money_level+pin_move | early | pin $10-50k | 3-4 | 42.9 | -10.7 | -18.1 | 1.9 |
| money_moving+pin_move | early | pin $10-50k | 1-0 | 100.0 | 61.4 | 95.2 | -2.0 |
| follow_move+rlm | early | pin $10-50k | 2-4 | 33.3 | -12.9 | -36.1 | 0.17 |
| follow_move+rlm_quiet | early | pin $10-50k | 3-5 | 37.5 | -12.5 | -29.2 | 0.19 |
| rlm+rlm_quiet | early | pin $10-50k | 2-4 | 33.3 | -12.9 | -36.1 | 0.17 |
| book_lag+money_level | early | pin $10-50k | 1-1 | 50.0 | -11.4 | -6.5 | 0.0 |
| book_lag+money_moving | early | pin $10-50k | 1-1 | 50.0 | 6.6 | 4.0 | -0.05 |
| book_lag+sharp_gap | early | pin $10-50k | 3-1 | 75.0 | 31.6 | 53.8 | -2.7 |
| money_moving+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 38.6 | 83.3 | 0.0 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-0 | 100.0 | 38.6 | 83.3 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 5-2 | 71.4 | 11.4 | 32.0 | 1.97 |
| consensus_gap+pin_value | early | pin $10-50k | 4-2 | 66.7 | 15.1 | 68.9 | -0.23 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 2-0 | 100.0 | 74.6 | 114.0 | -5.4 |
| consensus_gap+money_moving | early | pin $10-50k | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| consensus_gap+pin_rlm | early | pin $10-50k | 1-2 | 33.3 | 8.0 | -30.7 | -0.93 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 1-0 | 100.0 | 74.6 | 108.0 | 1.9 |
| pin_rlm+pre_move | early | pin $10-50k | 1-2 | 33.3 | 8.0 | -30.7 | -0.93 |
| pin_rlm+sharp_gap | early | pin $10-50k | 1-2 | 33.3 | 8.0 | -30.7 | -0.93 |
| follow_move+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 1-1 | 50.0 | 0.0 | -8.4 | 0.0 |
| follow_move+pin_move | early | pin $10-50k | 1-2 | 33.3 | -20.5 | -36.4 | 0.33 |
| pin_move+pin_value | early | pin $10-50k | 2-0 | 100.0 | 38.6 | 88.9 | 1.5 |
| pin_move+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 3.3 | -5.5 | 0.62 |
| consensus_gap+follow_move | early | pin $10-50k | 1-0 | 100.0 | 38.6 | 83.3 | 0.0 |
| book_lag+pin_move | early | pin $10-50k | 1-0 | 100.0 | 38.6 | 87.0 | 2.0 |
| book_lag+pin_value | early | pin $10-50k | 2-0 | 100.0 | 56.6 | 223.5 | 0.55 |
| consensus_gap+pin_move | early | pin $10-50k | 0-2 | 0.0 | -50.0 | -100.0 | 6.4 |
| pin_move+pin_rlm | early | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 | 0.0 |
| pin_move+pre_move | early | pin $10-50k | 0-1 | 0.0 | -25.4 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 20.5 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -38.6 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -29.4 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -16.1 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 38.6 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -25.4 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -25.4 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -74.6 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -74.6 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 7-6 | 53.8 | 1.3 | 1.1 | 0.08 |
| money_level+sharp_gap | early | pin limit <$10k | 38-15 | 71.7 | 15.4 | 29.2 | -0.12 |
| pin_value+sharp_gap | early | pin limit <$10k | 11-12 | 47.8 | 4.4 | -10.1 | 0.76 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -43.4 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -25.4 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -25.4 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 1-5 | 16.7 | -27.3 | -67.9 | -0.08 |
| follow_move+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.3 | -67.9 | -0.08 |
| rlm+rlm_quiet | early | pin limit <$10k | 1-5 | 16.7 | -27.3 | -67.9 | -0.08 |
| pin_move+pin_value | early | pin limit <$10k | 2-5 | 28.6 | -27.3 | -46.6 | 0.57 |
| consensus_gap+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -18.4 | -53.2 | 0.15 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 9-22 | 29.0 | -2.3 | -36.0 | 0.31 |
| money_level+money_moving | early | pin limit <$10k | 8-2 | 80.0 | 19.4 | 36.3 | -0.21 |
| pin_move+sharp_gap | early | pin limit <$10k | 12-5 | 70.6 | 14.0 | 29.0 | 0.74 |
| follow_move+money_level | early | pin limit <$10k | 6-4-1 | 60.0 | 0.3 | 12.5 | -1.05 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -18.0 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 5-2-1 | 71.4 | 19.8 | 20.5 | -1.49 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 9.0 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 11-22 | 33.3 | -0.3 | -25.7 | -0.13 |
| consensus_gap+pin_value | early | pin limit <$10k | 2-11 | 15.4 | -17.6 | -71.2 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 4-2 | 66.7 | 16.7 | 19.0 | 0.4 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 0-5 | 0.0 | -25.4 | -100.0 | -1.18 |
| consensus_gap+pre_move | early | pin limit <$10k | 4-16 | 20.0 | -5.4 | -44.0 | -0.41 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -25.4 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 1-5 | 16.7 | -12.2 | -67.5 | -0.82 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 1-5 | 16.7 | -12.2 | -67.5 | -0.82 |
| money_moving+pin_value | early | pin limit <$10k | 2-1 | 66.7 | 29.9 | 26.5 | 2.0 |
| pin_value+pre_move | early | pin limit <$10k | 2-7 | 22.2 | -10.2 | -58.4 | 1.49 |
| consensus_gap+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 18.0 | -6.5 | 3.0 |
| money_moving+pre_move | early | pin limit <$10k | 0-1 | 0.0 | -25.4 | -100.0 | 5.0 |
| follow_move+sharp_gap | early | pin limit <$10k | 4-3 | 57.1 | -1.0 | 12.2 | 0.14 |
| pin_rlm+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -25.4 | -100.0 | 0.9 |
| money_level+pin_move | early | pin limit <$10k | 18-6 | 75.0 | 9.0 | 21.0 | 0.88 |
| book_lag+consensus_gap | early | pin limit <$10k | 1-2 | 33.3 | -4.0 | -37.7 | 1.53 |
| follow_move+pin_move | early | pin limit <$10k | 2-4 | 33.3 | -28.1 | -34.9 | -0.5 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -61.4 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 0-2 | 0.0 | -61.4 | -100.0 | -0.5 |
| pin_move+rlm_quiet | early | pin limit <$10k | 0-2 | 0.0 | -61.4 | -100.0 | -0.5 |
| pin_move+pin_rlm | early | pin limit <$10k | 1-1 | 50.0 | 14.1 | -2.4 | 1.0 |
| pin_move+pre_move | early | pin limit <$10k | 1-1 | 50.0 | 14.1 | -2.4 | 1.0 |
| book_lag+money_level | early | pin limit <$10k | 2-0 | 100.0 | 32.0 | 62.7 | -1.75 |
| book_lag+pin_move | early | pin limit <$10k | 2-0 | 100.0 | 32.0 | 62.7 | -1.75 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 38.6 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 1-0 | 100.0 | 38.6 | 87.0 | 1.0 |
