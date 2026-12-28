# NFL scorecard

Generated 2026-12-28 01:38 UTC. 130 graded games (1 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 87 on or after it (forward).**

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
this sample ran **56.2% favourites** (n=128)
**52.3% overs** (n=130) and **71.3% moneyline favourites** (n=129) and **49.2% team-total overs** (n=260).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=87 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-11 | 38.9 | 49.0 | -10.1 | -4.51 | -25.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_move | both | 52-50 | 51.0 | 51.0 | -0.1 | -1.69 | -1.7 | 0.55 | 46.1 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 8-9 | 47.1 | 34.4 | 12.7 | +7.58 | 44.6 | 0.26 | 47.1 | keep collecting (17/30) |
| pre_move | both | 29-46-1 | 38.7 | 38.1 | 0.6 | -0.54 | -0.7 | -0.14 | 39.5 | no edge shown yet |
| follow_move | both | 26-27-1 | 49.1 | 50.0 | -1.0 | -2.87 | -5.3 | -0.15 | 29.6 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 48.8 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 146-112-2 | 56.6 | 55.4 | 1.2 | -6.19 | -2.4 | -0.16 | 38.1 | no edge shown yet |
| sharp_gap | both | 123-116-1 | 51.5 | 47.5 | 3.9 | +8.21 | 3.4 | -0.01 | 39.2 | no edge shown yet |
| money_moving | both | 28-30 | 48.3 | 49.5 | -1.2 | -3.92 | -6.8 | -0.6 | 31.0 | no edge shown yet |
| pin_value | both | 66-83 | 44.3 | 48.4 | -4.1 | -17.95 | -12.0 | 0.21 | 38.9 | DROP: below break-even |
| book_lag | both | 12-8 | 60.0 | 49.0 | 11.0 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 36.2 | 1.3 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 45.1 | 12.8 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 38.8 | -5.5 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 35.8 | 3.1 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 48.8 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-11 | 38.9 | 49.0 | -10.1 | -4.51 | -25.1 | 0.33 | 38.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 16-19 | 45.7 | 50.7 | -5.0 | -4.87 | -13.9 | -0.17 | 37.1 | no edge shown yet |
| money_level+sharp_gap | both | 76-56 | 57.6 | 52.5 | 5.0 | +7.08 | 5.4 | -0.1 | 37.9 | no edge shown yet |
| pin_value+sharp_gap | both | 16-26 | 38.1 | 46.5 | -8.4 | -8.56 | -20.4 | 0.24 | 45.2 | no edge shown yet |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 48.9 | -5.1 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 33-25 | 56.9 | 56.8 | 0.1 | -2.26 | -3.9 | 0.22 | 43.1 | no edge shown yet |
| pre_move+sharp_gap | both | 29-46-1 | 38.7 | 38.1 | 0.6 | -0.54 | -0.7 | -0.14 | 39.5 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 32.6 | -0.9 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-11 | 21.4 | 39.3 | -17.9 | -5.0 | -35.7 | 0.76 | 57.1 | keep collecting (14/30) |
| follow_move+money_level | both | 14-11-1 | 56.0 | 51.1 | 4.9 | +2.08 | 8.0 | -0.35 | 30.8 | keep collecting (25/30) |
| follow_move+pin_move | both | 9-12 | 42.9 | 50.9 | -8.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | both | 10-9 | 52.6 | 50.8 | 1.8 | +0.3 | 1.6 | -0.16 | 42.1 | keep collecting (19/30) |
| pin_move+sharp_gap | both | 28-21 | 57.1 | 50.0 | 7.1 | +8.82 | 18.0 | 0.18 | 44.9 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 53.0 | 7.0 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 54.2 | 25.8 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 51.8 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-3 | 50.0 | 51.2 | -1.2 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 48.9 | -8.9 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 6-4 | 60.0 | 35.7 | 24.3 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_move+pre_move | both | 6-4 | 60.0 | 35.7 | 24.3 | +7.58 | 75.8 | 0.53 | 60.0 | keep collecting (10/30) |
| pin_rlm+pre_move | both | 8-9 | 47.1 | 34.4 | 12.7 | +7.58 | 44.6 | 0.26 | 47.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 8-9 | 47.1 | 34.4 | 12.7 | +7.58 | 44.6 | 0.26 | 47.1 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 32.6 | 5.9 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-3 | 25.0 | 32.6 | -7.6 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 35.3 | 36.1 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 36.4 | 63.6 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.8 | 27.9 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 47.0 | 53.0 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-13 | 43.5 | 46.7 | -3.2 | +0.55 | 2.4 | 0.73 | 47.8 | keep collecting (23/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 37.7 | 6.7 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 13-15 | 46.4 | 52.4 | -5.9 | -4.11 | -14.7 | -0.92 | 32.1 | keep collecting (28/30) |
| money_moving+sharp_gap | both | 14-16 | 46.7 | 47.5 | -0.8 | -1.58 | -5.3 | -0.66 | 36.7 | no edge shown yet |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 5-7 | 41.7 | 55.1 | -13.4 | -3.54 | -29.5 | -0.04 | 41.7 | keep collecting (12/30) |
| money_moving+pin_value | both | 4-6 | 40.0 | 50.0 | -10.0 | -2.49 | -24.9 | -0.6 | 40.0 | keep collecting (10/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 37.5 | 5.3 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-3 | 50.0 | 35.8 | 14.2 | +0.75 | 12.5 | -0.42 | 16.7 | keep collecting (6/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-6 | 25.0 | 40.4 | -15.4 | -2.53 | -31.6 | 0.16 | 50.0 | keep collecting (8/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 32.6 | 67.4 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_quiet | total | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 23-20 | 53.5 | 52.0 | 1.5 | +1.82 | 4.2 | 1.12 | 60.5 | no edge shown yet |
| pin_move | spread | 15-16 | 48.4 | 50.5 | -2.1 | -2.3 | -7.4 | 0.08 | 29.0 | no edge shown yet |
| pin_move | total | 14-14 | 50.0 | 50.1 | -0.1 | -1.21 | -4.3 | 0.18 | 42.9 | keep collecting (28/30) |
| money_delta | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 6-9 | 40.0 | 32.6 | 7.4 | +5.72 | 38.1 | 0.17 | 40.0 | keep collecting (15/30) |
| pin_rlm | total | 2-0 | 100.0 | 48.3 | 51.7 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 16-33-1 | 32.7 | 32.6 | 0.1 | +0.66 | 1.3 | -0.41 | 34.0 | no edge shown yet |
| pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | keep collecting (2/30) |
| pre_move | total | 12-12 | 50.0 | 48.3 | 1.7 | -1.07 | -4.5 | 0.46 | 54.2 | keep collecting (24/30) |
| follow_move | spread | 26-26-1 | 50.0 | 50.1 | -0.1 | -1.87 | -3.5 | -0.13 | 30.2 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| rlm | spread | 8-10 | 44.4 | 48.8 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 58-28-1 | 67.4 | 63.8 | 3.7 | -2.38 | -2.7 | -0.13 | 48.3 | no edge shown yet |
| money_level | spread | 43-42-1 | 50.6 | 50.9 | -0.3 | -3.42 | -4.0 | -0.05 | 30.2 | no edge shown yet |
| money_level | total | 45-42 | 51.7 | 51.5 | 0.2 | -0.38 | -0.4 | -0.3 | 35.6 | no edge shown yet |
| sharp_gap | moneyline | 35-44-1 | 44.3 | 42.3 | 2.0 | +0.48 | 0.6 | -0.27 | 38.8 | no edge shown yet |
| sharp_gap | spread | 39-37 | 51.3 | 50.3 | 1.0 | -2.15 | -2.8 | -0.09 | 32.9 | no edge shown yet |
| sharp_gap | total | 49-35 | 58.3 | 50.0 | 8.3 | +9.89 | 11.8 | 0.31 | 45.2 | no edge shown yet |
| money_moving | moneyline | 5-7 | 41.7 | 47.1 | -5.4 | -1.93 | -16.1 | -0.94 | 50.0 | keep collecting (12/30) |
| money_moving | spread | 15-11 | 57.7 | 49.9 | 7.8 | +2.71 | 10.4 | -0.29 | 26.9 | keep collecting (26/30) |
| money_moving | total | 8-12 | 40.0 | 50.3 | -10.3 | -4.71 | -23.5 | -0.8 | 25.0 | keep collecting (20/30) |
| pin_value | moneyline | 4-12 | 25.0 | 34.7 | -9.7 | -1.02 | -6.3 | 1.59 | 56.2 | keep collecting (16/30) |
| pin_value | spread | 14-13 | 51.9 | 50.7 | 1.1 | -0.74 | -2.7 | 0.06 | 29.6 | keep collecting (27/30) |
| pin_value | total | 14-22 | 38.9 | 49.7 | -10.8 | -9.51 | -26.4 | 0.03 | 41.7 | DROP: below break-even |
| pin_value | tt_away | 18-13 | 58.1 | 50.0 | 8.0 | +2.34 | 7.5 | 0.06 | 35.5 | no edge shown yet |
| pin_value | tt_home | 16-23 | 41.0 | 50.0 | -8.9 | -9.03 | -23.2 | 0.05 | 38.5 | DROP: below break-even |
| book_lag | moneyline | 7-5 | 58.3 | 47.1 | 11.2 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 51.8 | 10.7 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 33.0 | 0.3 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.4 | 5.8 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 32.6 | -11.1 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 32.6 | -0.9 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 32.6 | 0.8 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-7 | 12.5 | 32.6 | -20.1 | -2.7 | -33.8 | 1.07 | 50.0 | keep collecting (8/30) |
| pin_value+sharp_gap | moneyline | 1-8 | 11.1 | 32.6 | -21.4 | -3.7 | -41.1 | 0.69 | 44.4 | keep collecting (9/30) |
| pre_move+sharp_gap | moneyline | 16-33-1 | 32.7 | 32.6 | 0.1 | +0.66 | 1.3 | -0.41 | 34.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 55.8 | 10.9 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 55.8 | 10.9 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 15-7 | 68.2 | 65.9 | 2.3 | -0.75 | -3.4 | 0.87 | 59.1 | keep collecting (22/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 32.6 | 5.9 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | moneyline | 1-3 | 25.0 | 32.6 | -7.6 | +1.3 | 32.5 | 1.23 | 50.0 | keep collecting (4/30) |
| pin_rlm+pre_move | moneyline | 6-9 | 40.0 | 32.6 | 7.4 | +5.72 | 38.1 | 0.17 | 40.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-9 | 40.0 | 32.6 | 7.4 | +5.72 | 38.1 | 0.17 | 40.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 32.6 | 34.1 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 32.6 | 67.4 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 32.6 | 67.4 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 20-11 | 64.5 | 57.3 | 7.2 | +1.22 | 3.9 | -0.37 | 41.9 | no edge shown yet |
| pin_move+sharp_gap | moneyline | 11-8 | 57.9 | 49.1 | 8.8 | +6.31 | 33.2 | 0.08 | 47.4 | keep collecting (19/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 34.9 | 11.8 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 32.6 | 17.4 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 32.6 | 17.4 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 32.6 | 67.4 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 36.9 | 13.1 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 37.5 | 5.3 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 32.6 | 7.4 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 32.6 | 67.4 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 3-1 | 75.0 | 58.7 | 16.3 | +0.75 | 18.7 | -2.8 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 67.4 | -0.8 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 32.6 | 7.4 | -0.12 | -2.4 | -0.5 | 20.0 | keep collecting (5/30) |
| money_moving+pre_move | moneyline | 1-3 | 25.0 | 32.6 | -7.6 | -0.4 | -10.0 | 0.57 | 50.0 | keep collecting (4/30) |
| money_moving+sharp_gap | moneyline | 2-3 | 40.0 | 32.6 | 7.4 | +0.62 | 12.4 | -2.08 | 40.0 | keep collecting (5/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 32.6 | -32.6 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 51.1 | 12.5 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 51.3 | 5.9 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.2 | 13.5 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 48.8 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-8 | 55.6 | 51.2 | 4.4 | +0.7 | 3.9 | 0.25 | 38.9 | keep collecting (18/30) |
| money_level+sharp_gap | spread | 28-26 | 51.9 | 50.8 | 1.0 | -0.86 | -1.6 | -0.05 | 33.3 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-10 | 44.4 | 50.8 | -6.3 | -3.0 | -16.7 | -0.06 | 33.3 | keep collecting (18/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 48.9 | -5.1 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 14-11-1 | 56.0 | 51.1 | 4.9 | +2.08 | 8.0 | -0.35 | 30.8 | keep collecting (25/30) |
| follow_move+pin_move | spread | 9-12 | 42.9 | 50.9 | -8.1 | -3.67 | -17.5 | -0.19 | 23.8 | keep collecting (21/30) |
| follow_move+sharp_gap | spread | 10-9 | 52.6 | 50.8 | 1.8 | +0.3 | 1.6 | -0.16 | 42.1 | keep collecting (19/30) |
| money_level+pin_move | spread | 9-11 | 45.0 | 51.2 | -6.2 | -2.76 | -13.8 | -0.23 | 25.0 | keep collecting (20/30) |
| pin_move+sharp_gap | spread | 8-8 | 50.0 | 50.9 | -0.9 | -0.68 | -4.2 | -0.28 | 25.0 | keep collecting (16/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 51.8 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-3 | 50.0 | 51.2 | -1.2 | -0.42 | -7.0 | 0.5 | 50.0 | keep collecting (6/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 48.9 | -8.9 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 48.2 | 1.8 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-3 | 57.1 | 51.8 | 5.4 | +0.47 | 6.7 | 0.29 | 42.9 | keep collecting (7/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.8 | 48.2 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-3 | 57.1 | 51.8 | 5.4 | +0.52 | 7.4 | -0.07 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | spread | 3-4 | 42.9 | 51.3 | -8.4 | -1.4 | -20.0 | 0.86 | 57.1 | keep collecting (7/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 51.8 | -18.4 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.8 | 48.2 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 5-7 | 41.7 | 50.9 | -9.2 | -2.46 | -20.5 | -0.12 | 33.3 | keep collecting (12/30) |
| money_moving+sharp_gap | spread | 7-5 | 58.3 | 50.3 | 8.0 | +1.29 | 10.8 | -0.29 | 33.3 | keep collecting (12/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 51.2 | -1.2 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 3-2 | 60.0 | 50.4 | 9.6 | +0.64 | 12.8 | 0.0 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | -0.5 | 0.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.2 | 51.8 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 51.8 | 48.2 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 49.6 | 10.4 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 48.2 | 1.8 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 48.2 | -48.2 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-7 | 56.2 | 51.3 | 5.0 | +1.24 | 7.8 | -0.12 | 43.8 | keep collecting (16/30) |
| pre_move+sharp_gap | total | 12-12 | 50.0 | 48.3 | 1.7 | -1.07 | -4.5 | 0.46 | 54.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 28-19 | 59.6 | 51.4 | 8.2 | +6.73 | 14.3 | 0.02 | 40.4 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 48.3 | -8.3 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 7-8 | 46.7 | 49.7 | -3.0 | -1.86 | -12.4 | 0.33 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 48.3 | 51.7 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 48.3 | 51.7 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_move+sharp_gap | total | 9-5 | 64.3 | 50.2 | 14.0 | +3.19 | 22.8 | 0.86 | 64.3 | keep collecting (14/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 48.3 | 51.7 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 48.3 | 51.7 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.2 | -5.7 | -1.44 | -15.9 | -0.11 | 22.2 | keep collecting (9/30) |
| money_level+pin_value | total | 6-10 | 37.5 | 51.3 | -13.8 | -4.57 | -28.6 | -0.5 | 37.5 | keep collecting (16/30) |
| money_level+money_moving | total | 5-7 | 41.7 | 51.7 | -10.1 | -2.4 | -20.0 | -1.08 | 25.0 | keep collecting (12/30) |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 49.7 | -29.7 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-8 | 38.5 | 50.7 | -12.2 | -3.49 | -26.8 | -0.46 | 38.5 | keep collecting (13/30) |
| money_moving+pre_move | total | 1-3 | 25.0 | 48.3 | -23.3 | -2.13 | -53.2 | -0.25 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-48-2 | 46.1 | 43.5 | 2.6 | -0.61 | -0.7 |  |  | no edge shown yet |
| pin_move | both | 109-97-1 | 52.9 | 49.8 | 3.1 | +0.23 | 0.1 |  |  | no edge shown yet |
| money_delta | both | 46-51-1 | 47.4 | 45.5 | 2.0 | +1.26 | 1.3 |  |  | no edge shown yet |
| pin_rlm | both | 21-27 | 43.8 | 41.6 | 2.1 | +1.85 | 3.8 |  |  | no edge shown yet |
| pre_move | both | 5-3 | 62.5 | 45.2 | 17.3 | +1.42 | 17.8 |  |  | keep collecting (8/30) |
| follow_move | both | 172-147-3 | 53.9 | 50.9 | 3.0 | +2.68 | 0.8 |  |  | no edge shown yet |
| rlm | both | 44-51-2 | 46.3 | 43.7 | 2.6 | -0.85 | -0.9 |  |  | no edge shown yet |
| rlm_ratio | both | 18-24 | 42.9 | 42.4 | 0.4 | -4.42 | -10.5 |  |  | no edge shown yet |
| money_level | both | 143-114-3 | 55.6 | 54.8 | 0.8 | -9.22 | -3.5 |  |  | no edge shown yet |
| sharp_gap | both | 119-116-3 | 50.6 | 47.9 | 2.8 | +4.02 | 1.7 |  |  | no edge shown yet |
| money_moving | both | 117-126-3 | 48.1 | 50.2 | -2.0 | -13.44 | -5.5 |  |  | no edge shown yet |
| pin_value | both | 107-115 | 48.2 | 48.1 | 0.1 | -6.46 | -2.9 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 36.1 | 1.7 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 64-37-1 | 63.4 | 57.1 | 6.3 | +5.96 | 5.8 |  |  | no edge shown yet |
| follow_move+money_moving | both | 51-50-3 | 50.5 | 51.3 | -0.8 | -6.5 | -6.2 |  |  | no edge shown yet |
| money_level+money_moving | both | 64-56-1 | 53.3 | 54.9 | -1.6 | -5.97 | -4.9 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 19-27 | 41.3 | 44.2 | -2.9 | -3.59 | -7.8 |  |  | no edge shown yet |
| money_moving+pin_move | both | 51-47-1 | 52.0 | 49.9 | 2.2 | -3.03 | -3.1 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 80-80-2 | 50.0 | 48.7 | 1.3 | +2.83 | 1.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 59-51-1 | 53.6 | 48.3 | 5.3 | +2.11 | 1.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 33.7 | 5.0 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 32.6 | 3.2 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 32.6 | 4.5 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 32.6 | -5.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 34.1 | -3.4 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 44-51-2 | 46.3 | 43.7 | 2.6 | -0.85 | -0.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-48-2 | 46.1 | 43.5 | 2.6 | -0.61 | -0.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 18-24 | 42.9 | 42.4 | 0.4 | -4.42 | -10.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 58-49-2 | 54.2 | 49.2 | 5.0 | +3.52 | 3.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-47-2 | 46.6 | 43.4 | 3.1 | +0.39 | 0.4 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 18-24 | 42.9 | 42.4 | 0.4 | -4.42 | -10.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 26-30-1 | 46.4 | 44.6 | 1.9 | -2.85 | -5.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 15-21 | 41.7 | 41.8 | -0.1 | -4.18 | -11.6 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 23-26-1 | 46.9 | 44.2 | 2.7 | -1.61 | -3.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 18-24 | 42.9 | 42.4 | 0.4 | -4.42 | -10.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 91-73-1 | 55.5 | 50.4 | 5.1 | +7.32 | 4.4 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 17-20 | 45.9 | 42.5 | 3.4 | -1.31 | -3.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 20-19 | 51.3 | 42.9 | 8.4 | +8.53 | 21.9 |  |  | no edge shown yet |
| money_moving+rlm | both | 22-27-2 | 44.9 | 44.9 | -0.0 | -4.08 | -8.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 19-24-2 | 44.2 | 44.6 | -0.5 | -3.84 | -8.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 16-18 | 47.1 | 43.4 | 3.7 | -0.63 | -1.9 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 18-26 | 40.9 | 42.4 | -1.5 | -8.01 | -18.2 |  |  | no edge shown yet |
| pin_move+rlm | both | 37-41-1 | 47.4 | 44.1 | 3.3 | +0.23 | 0.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-38-1 | 47.2 | 43.9 | 3.3 | +0.47 | 0.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 16-20 | 44.4 | 42.8 | 1.7 | -3.76 | -10.5 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 17-20 | 45.9 | 42.5 | 3.4 | -1.31 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 14-17 | 45.2 | 41.8 | 3.4 | -1.07 | -3.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 17-20 | 45.9 | 42.5 | 3.4 | -1.31 | -3.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 21-27 | 43.8 | 41.6 | 2.1 | +1.85 | 3.8 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 58-36 | 61.7 | 54.7 | 7.0 | +6.56 | 7.0 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 65-52-2 | 55.6 | 52.6 | 2.9 | +4.16 | 3.5 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 34.2 | -3.9 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 22-27 | 44.9 | 45.6 | -0.7 | -3.48 | -7.1 |  |  | no edge shown yet |
| follow_move+money_delta | both | 18-23-1 | 43.9 | 45.8 | -1.9 | -5.56 | -13.2 |  |  | no edge shown yet |
| money_delta+pin_move | both | 21-22-1 | 48.8 | 45.9 | 2.9 | -1.77 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-21-1 | 43.2 | 44.9 | -1.7 | -5.13 | -13.5 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 13-19-1 | 40.6 | 44.7 | -4.0 | -5.89 | -17.9 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 36-34-1 | 51.4 | 44.5 | 6.9 | +9.34 | 13.1 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 32.6 | 9.5 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 35.4 | -7.6 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 32.6 | -6.2 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 37.0 | -2.7 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 32.6 | -32.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 41-43-1 | 48.8 | 45.4 | 3.4 | +4.72 | 5.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 15-13 | 53.6 | 43.0 | 10.5 | +6.3 | 22.5 |  |  | keep collecting (28/30) |
| money_delta+pin_value | both | 7-10 | 41.2 | 44.1 | -2.9 | +0.54 | 3.2 |  |  | keep collecting (17/30) |
| money_delta+pre_move | both | 3-2 | 60.0 | 45.8 | 14.2 | +0.52 | 10.3 |  |  | keep collecting (5/30) |
| money_moving+pin_value | both | 19-28 | 40.4 | 45.5 | -5.0 | -1.83 | -3.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 4-2 | 66.7 | 46.8 | 19.9 | +1.46 | 24.3 |  |  | keep collecting (6/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 45.2 | 4.8 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pin_value | both | 5-10 | 33.3 | 38.0 | -4.7 | +0.97 | 6.5 |  |  | keep collecting (15/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 44.2 | -10.9 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 32.6 | -32.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 5-3 | 62.5 | 45.2 | 17.3 | +1.42 | 17.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 24-26 | 48.0 | 50.4 | -2.4 | -4.73 | -9.5 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 43.3 | 2.5 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 20-16 | 55.6 | 46.6 | 8.9 | +4.25 | 11.8 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-8 | 46.7 | 41.2 | 5.5 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 7-8 | 46.7 | 41.2 | 5.5 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | both | 13-13 | 50.0 | 43.7 | 6.3 | +0.14 | 0.5 |  |  | keep collecting (26/30) |
| pin_value+rlm_ratio | both | 4-5 | 44.4 | 41.7 | 2.8 | -1.53 | -17.0 |  |  | keep collecting (9/30) |
| money_delta+money_level | both | 8-5 | 61.5 | 41.3 | 20.3 | +4.97 | 38.2 |  |  | keep collecting (13/30) |
| money_level+pin_rlm | both | 2-1 | 66.7 | 37.8 | 28.9 | +0.89 | 29.7 |  |  | keep collecting (3/30) |
| money_level+rlm | both | 2-1 | 66.7 | 37.8 | 28.9 | +0.89 | 29.7 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | both | 2-1 | 66.7 | 37.8 | 28.9 | +0.89 | 29.7 |  |  | keep collecting (3/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_level+pre_move | both | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-21 | 32.3 | 33.7 | -1.4 | -2.23 | -7.2 |  |  | no edge shown yet |
| rlm_quiet | spread | 11-17-2 | 39.3 | 49.1 | -9.8 | -6.44 | -21.5 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 20-10 | 66.7 | 48.4 | 18.3 | +8.06 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | moneyline | 31-36 | 46.3 | 49.2 | -3.0 | -9.73 | -14.5 |  |  | no edge shown yet |
| pin_move | spread | 29-38-1 | 43.3 | 50.1 | -6.8 | -11.25 | -16.5 |  |  | no edge shown yet |
| pin_move | total | 48-21 | 69.6 | 50.0 | 19.5 | +22.33 | 32.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 50.6 | 49.4 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 11-17 | 39.3 | 37.5 | 1.7 | +3.55 | 12.7 |  |  | keep collecting (28/30) |
| money_delta | spread | 17-18-1 | 48.6 | 48.8 | -0.3 | -2.59 | -7.2 |  |  | no edge shown yet |
| money_delta | total | 18-16 | 52.9 | 48.5 | 4.5 | +0.3 | 0.9 |  |  | no edge shown yet |
| pin_rlm | moneyline | 8-17 | 32.0 | 35.3 | -3.3 | +0.05 | 0.2 |  |  | keep collecting (25/30) |
| pin_rlm | spread | 4-7 | 36.4 | 48.6 | -12.2 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| pin_rlm | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pre_move | moneyline | 1-3 | 25.0 | 41.3 | -16.3 | -2.24 | -56.0 |  |  | keep collecting (4/30) |
| pre_move | spread | 3-0 | 100.0 | 49.4 | 50.6 | +2.74 | 91.3 |  |  | keep collecting (3/30) |
| pre_move | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 43-39-1 | 52.4 | 53.4 | -1.0 | -6.16 | -7.4 |  |  | no edge shown yet |
| follow_move | spread | 31-35-2 | 47.0 | 50.2 | -3.2 | -6.18 | -9.1 |  |  | no edge shown yet |
| follow_move | total | 42-20 | 67.7 | 49.8 | 18.0 | +18.02 | 29.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 29-23 | 55.8 | 50.1 | 5.7 | +2.77 | 5.3 |  |  | no edge shown yet |
| follow_move | tt_home | 27-30 | 47.4 | 50.0 | -2.6 | -5.76 | -10.1 |  |  | no edge shown yet |
| rlm | moneyline | 11-23 | 32.4 | 34.6 | -2.3 | -3.21 | -9.4 |  |  | no edge shown yet |
| rlm | spread | 11-17-2 | 39.3 | 49.2 | -10.0 | -6.44 | -21.5 |  |  | keep collecting (28/30) |
| rlm | total | 22-11 | 66.7 | 48.4 | 18.3 | +8.8 | 26.7 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | moneyline | 5-13 | 27.8 | 34.5 | -6.7 | -5.11 | -28.4 |  |  | keep collecting (18/30) |
| rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_ratio | total | 10-4 | 71.4 | 48.3 | 23.2 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| money_level | moneyline | 59-27-1 | 68.6 | 62.2 | 6.4 | +2.0 | 2.3 |  |  | no edge shown yet |
| money_level | spread | 38-46-2 | 45.2 | 50.8 | -5.6 | -11.96 | -13.9 |  |  | no edge shown yet |
| money_level | total | 46-41 | 52.9 | 51.4 | 1.4 | +0.75 | 0.9 |  |  | no edge shown yet |
| sharp_gap | moneyline | 30-50-1 | 37.5 | 43.5 | -6.0 | -11.46 | -14.1 |  |  | no edge shown yet |
| sharp_gap | spread | 41-34-2 | 54.7 | 50.1 | 4.5 | +3.77 | 4.9 |  |  | no edge shown yet |
| sharp_gap | total | 48-32 | 60.0 | 50.2 | 9.8 | +11.71 | 14.6 |  |  | no edge shown yet |
| money_moving | moneyline | 38-42-1 | 47.5 | 50.9 | -3.4 | -1.21 | -1.5 |  |  | no edge shown yet |
| money_moving | spread | 33-47-2 | 41.2 | 49.6 | -8.4 | -16.69 | -20.4 |  |  | DROP: below break-even |
| money_moving | total | 46-37 | 55.4 | 50.1 | 5.3 | +4.47 | 5.4 |  |  | no edge shown yet |
| pin_value | moneyline | 7-19 | 26.9 | 32.6 | -5.6 | +2.67 | 10.3 |  |  | keep collecting (26/30) |
| pin_value | spread | 18-19 | 48.6 | 50.6 | -2.0 | -3.09 | -8.4 |  |  | no edge shown yet |
| pin_value | total | 21-19 | 52.5 | 50.2 | 2.3 | -0.58 | -1.5 |  |  | no edge shown yet |
| pin_value | tt_away | 30-28 | 51.7 | 50.0 | 1.7 | -1.79 | -3.1 |  |  | no edge shown yet |
| pin_value | tt_home | 31-30 | 50.8 | 49.9 | 0.9 | -3.66 | -6.0 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 32.6 | 3.6 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 50.4 | -5.9 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 32.6 | 1.9 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 32.6 | 3.2 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 32.6 | 4.5 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 32.6 | -5.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 32.6 | -1.4 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 11-23 | 32.4 | 34.6 | -2.3 | -3.21 | -9.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-21 | 32.3 | 33.7 | -1.4 | -2.23 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 5-13 | 27.8 | 34.5 | -6.7 | -5.11 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 13-18-1 | 41.9 | 47.2 | -5.3 | -6.6 | -20.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 27-16-1 | 62.8 | 61.8 | 1.0 | +0.61 | 1.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-21 | 32.3 | 33.7 | -1.4 | -2.23 | -7.2 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 5-13 | 27.8 | 34.5 | -6.7 | -5.11 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 5-14 | 26.3 | 36.2 | -9.9 | -6.11 | -32.2 |  |  | keep collecting (19/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-11 | 26.7 | 32.6 | -5.9 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| rlm_quiet+sharp_gap | moneyline | 4-12 | 25.0 | 34.7 | -9.7 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | moneyline | 5-13 | 27.8 | 34.5 | -6.7 | -5.11 | -28.4 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 32.6 | -2.6 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 28-27 | 50.9 | 51.0 | -0.0 | -4.2 | -7.6 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 18-14-1 | 56.2 | 56.5 | -0.3 | -0.55 | -1.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-34-1 | 39.3 | 46.3 | -7.0 | -3.84 | -6.7 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 9-18 | 33.3 | 35.1 | -1.8 | -2.42 | -9.0 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | moneyline | 8-16 | 33.3 | 34.0 | -0.7 | -1.44 | -6.0 |  |  | keep collecting (24/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 32.6 | 9.5 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 32.6 | 0.8 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 32.6 | -6.2 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 32.6 | -7.6 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 32.6 | -32.6 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | moneyline | 11-15 | 42.3 | 37.9 | 4.4 | +5.55 | 21.4 |  |  | keep collecting (26/30) |
| money_delta+pin_move | moneyline | 4-10 | 28.6 | 40.0 | -11.5 | -5.12 | -36.6 |  |  | keep collecting (14/30) |
| money_delta+pin_rlm | moneyline | 5-9 | 35.7 | 37.5 | -1.8 | +1.18 | 8.4 |  |  | keep collecting (14/30) |
| money_delta+pin_value | moneyline | 1-4 | 20.0 | 32.6 | -12.6 | +1.3 | 26.0 |  |  | keep collecting (5/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 44.2 | -10.9 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_delta+sharp_gap | moneyline | 10-15 | 40.0 | 36.7 | 3.3 | +4.87 | 19.5 |  |  | keep collecting (25/30) |
| money_moving+pin_move | moneyline | 12-18 | 40.0 | 50.0 | -10.0 | -9.5 | -31.7 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 7-11 | 38.9 | 36.4 | 2.5 | +4.73 | 26.3 |  |  | keep collecting (18/30) |
| money_moving+pin_value | moneyline | 3-10 | 23.1 | 32.6 | -9.5 | +2.2 | 16.9 |  |  | keep collecting (13/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 44.2 | -10.9 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 5-16 | 23.8 | 35.9 | -12.1 | -9.8 | -46.7 |  |  | keep collecting (21/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 32.6 | -17.2 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 44.2 | -10.9 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 9-20 | 31.0 | 43.4 | -12.3 | -12.42 | -42.8 |  |  | keep collecting (29/30) |
| pin_rlm+pin_value | moneyline | 2-8 | 20.0 | 32.6 | -12.6 | +0.4 | 4.0 |  |  | keep collecting (10/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 44.2 | -10.9 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 8-17 | 32.0 | 35.3 | -3.3 | +0.05 | 0.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 32.6 | -32.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 2-14 | 12.5 | 32.6 | -20.1 | -5.6 | -35.0 |  |  | keep collecting (16/30) |
| pre_move+sharp_gap | moneyline | 1-3 | 25.0 | 41.3 | -16.3 | -2.24 | -56.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 30-13-1 | 69.8 | 65.0 | 4.8 | -0.96 | -2.2 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 18-20-1 | 47.4 | 53.7 | -6.3 | -6.6 | -16.9 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 19-8 | 70.4 | 63.6 | 6.8 | -0.69 | -2.6 |  |  | keep collecting (27/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 32.6 | 27.4 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 32.6 | -20.1 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 32.6 | 17.4 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 32.6 | -18.3 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 32.6 | -18.3 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 5-11 | 31.2 | 34.7 | -3.5 | -3.11 | -19.4 |  |  | keep collecting (16/30) |
| pin_move+rlm_ratio | moneyline | 4-11 | 26.7 | 34.9 | -8.2 | -5.56 | -37.1 |  |  | keep collecting (15/30) |
| pin_rlm+rlm | moneyline | 5-11 | 31.2 | 34.7 | -3.5 | -3.11 | -19.4 |  |  | keep collecting (16/30) |
| pin_rlm+rlm_quiet | moneyline | 4-9 | 30.8 | 32.6 | -1.8 | -2.13 | -16.4 |  |  | keep collecting (13/30) |
| pin_rlm+rlm_ratio | moneyline | 5-11 | 31.2 | 34.7 | -3.5 | -3.11 | -19.4 |  |  | keep collecting (16/30) |
| money_moving+rlm | moneyline | 4-12 | 25.0 | 36.9 | -11.9 | -5.43 | -33.9 |  |  | keep collecting (16/30) |
| money_moving+rlm_quiet | moneyline | 3-10 | 23.1 | 35.2 | -12.2 | -4.45 | -34.2 |  |  | keep collecting (13/30) |
| money_moving+rlm_ratio | moneyline | 4-9 | 30.8 | 35.2 | -4.5 | -2.43 | -18.7 |  |  | keep collecting (13/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 32.6 | -32.6 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 4-10 | 28.6 | 40.0 | -11.5 | -5.2 | -37.1 |  |  | keep collecting (14/30) |
| money_delta+rlm | moneyline | 3-10 | 23.1 | 37.9 | -14.8 | -5.88 | -45.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | moneyline | 3-7 | 30.0 | 36.0 | -6.0 | -2.88 | -28.8 |  |  | keep collecting (10/30) |
| money_delta+money_level | moneyline | 4-2 | 66.7 | 32.6 | 34.1 | +4.5 | 75.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 2-8 | 20.0 | 36.0 | -16.0 | -4.9 | -49.0 |  |  | keep collecting (10/30) |
| money_level+pin_rlm | moneyline | 1-1 | 50.0 | 32.6 | 17.4 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 1-1 | 50.0 | 32.6 | 17.4 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-1 | 50.0 | 32.6 | 17.4 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| follow_move+money_level | spread | 13-15 | 46.4 | 51.3 | -4.8 | -3.16 | -11.3 |  |  | keep collecting (28/30) |
| follow_move+money_moving | spread | 12-23-2 | 34.3 | 49.8 | -15.6 | -11.77 | -31.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 12-23 | 34.3 | 50.5 | -16.2 | -12.2 | -34.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_value+sharp_gap | spread | 8-5 | 61.5 | 51.2 | 10.3 | +2.07 | 16.0 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 24-28-1 | 46.2 | 50.3 | -4.1 | -5.8 | -10.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-6 | 33.3 | 48.6 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| follow_move+rlm | spread | 11-17-2 | 39.3 | 49.2 | -10.0 | -6.44 | -21.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-2 | 39.3 | 49.1 | -9.8 | -6.44 | -21.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-19-1 | 50.0 | 50.3 | -0.3 | -1.36 | -3.5 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 14-22-1 | 38.9 | 49.6 | -10.7 | -8.91 | -24.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 48.6 | -12.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm | spread | 5-13-2 | 27.8 | 49.2 | -21.4 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-2 | 27.8 | 49.0 | -21.2 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+sharp_gap | spread | 26-29-1 | 47.3 | 49.8 | -2.6 | -5.27 | -9.4 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-7 | 36.4 | 48.6 | -12.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-15-1 | 37.5 | 49.4 | -11.9 | -6.48 | -25.9 |  |  | keep collecting (24/30) |
| pin_move+rlm_quiet | spread | 9-15-1 | 37.5 | 49.3 | -11.8 | -6.48 | -25.9 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_move+sharp_gap | spread | 21-18-1 | 53.8 | 50.0 | 3.8 | +1.42 | 3.5 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-6 | 33.3 | 48.6 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 48.6 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-6 | 33.3 | 48.6 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+sharp_gap | spread | 4-7 | 36.4 | 48.6 | -12.2 | -3.19 | -29.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-2 | 40.7 | 49.2 | -8.4 | -5.44 | -18.8 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-10-1 | 41.2 | 49.5 | -8.3 | -3.28 | -18.2 |  |  | keep collecting (17/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+sharp_gap | spread | 7-9-1 | 43.8 | 49.3 | -5.6 | -2.28 | -13.4 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 18-20-1 | 47.4 | 50.8 | -3.5 | -3.76 | -9.6 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 5-10 | 33.3 | 50.6 | -17.3 | -5.59 | -37.2 |  |  | keep collecting (15/30) |
| money_level+pin_value | spread | 13-14 | 48.1 | 50.8 | -2.7 | -2.63 | -9.7 |  |  | keep collecting (27/30) |
| money_moving+pin_value | spread | 3-7 | 30.0 | 50.7 | -20.7 | -4.43 | -44.3 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-17 | 45.2 | 51.0 | -5.8 | -4.36 | -14.1 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 51.0 | -15.3 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 49.4 | -49.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 3-0 | 100.0 | 49.4 | 50.6 | +2.74 | 91.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 50.4 | 12.1 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.9 | -25.9 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 15-17-1 | 46.9 | 48.9 | -2.0 | -3.37 | -10.2 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 12-11-1 | 52.2 | 49.2 | 3.0 | -0.17 | -0.7 |  |  | keep collecting (23/30) |
| follow_move+money_delta | spread | 3-11-1 | 21.4 | 49.2 | -27.8 | -8.2 | -54.7 |  |  | keep collecting (14/30) |
| money_delta+pin_move | spread | 6-10-1 | 37.5 | 49.1 | -11.6 | -4.46 | -26.2 |  |  | keep collecting (16/30) |
| money_delta+rlm | spread | 2-9-1 | 18.2 | 49.2 | -31.0 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9-1 | 18.2 | 48.9 | -30.7 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 48.7 | -5.9 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 48.7 | -20.2 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 5-4 | 55.6 | 51.8 | 3.8 | +0.41 | 4.6 |  |  | keep collecting (9/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.6 | -17.3 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 3-3 | 50.0 | 48.8 | 1.2 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 51.8 | -51.8 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pre_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.8 |  |  | keep collecting (2/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 48.2 | 51.8 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 25-7 | 78.1 | 50.0 | 28.1 | +15.39 | 48.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | total | 32-17 | 65.3 | 50.2 | 15.1 | +11.94 | 24.4 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move+sharp_gap | total | 29-13 | 69.0 | 50.1 | 19.0 | +13.11 | 31.2 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 21-9 | 70.0 | 51.3 | 18.7 | +10.09 | 33.6 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 38-17 | 69.1 | 49.9 | 19.2 | +17.44 | 31.7 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 26-12 | 68.4 | 49.7 | 18.7 | +11.48 | 30.2 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 25-11 | 69.4 | 51.3 | 18.1 | +11.61 | 32.3 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 29-18 | 61.7 | 51.4 | 10.3 | +8.46 | 18.0 |  |  | no edge shown yet |
| follow_move+money_delta | total | 11-2 | 84.6 | 48.3 | 36.3 | +7.84 | 60.3 |  |  | keep collecting (13/30) |
| follow_move+rlm | total | 22-11 | 66.7 | 48.4 | 18.3 | +8.8 | 26.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 20-10 | 66.7 | 48.4 | 18.3 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 11-2 | 84.6 | 48.3 | 36.3 | +7.81 | 60.1 |  |  | keep collecting (13/30) |
| money_delta+rlm | total | 11-2 | 84.6 | 48.3 | 36.3 | +7.84 | 60.3 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 9-2 | 81.8 | 48.3 | 33.5 | +6.1 | 55.5 |  |  | keep collecting (11/30) |
| money_delta+sharp_gap | total | 14-8 | 63.6 | 48.4 | 15.2 | +4.64 | 21.1 |  |  | keep collecting (22/30) |
| money_level+money_moving | total | 25-17 | 59.5 | 51.6 | 8.0 | +5.61 | 13.4 |  |  | no edge shown yet |
| pin_move+rlm | total | 19-8 | 70.4 | 48.4 | 22.0 | +9.13 | 33.8 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | total | 17-7 | 70.8 | 48.4 | 22.4 | +8.39 | 35.0 |  |  | keep collecting (24/30) |
| rlm+rlm_quiet | total | 20-10 | 66.7 | 48.4 | 18.3 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 14-6 | 70.0 | 48.3 | 21.7 | +6.55 | 32.7 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | total | 12-5 | 70.6 | 48.3 | 22.3 | +5.81 | 34.2 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-11 | 47.6 | 51.6 | -3.9 | -2.22 | -10.6 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 13-11 | 54.2 | 50.3 | 3.9 | +0.4 | 1.6 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 15-5 | 75.0 | 50.2 | 24.8 | +8.21 | 41.0 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | total | 9-8 | 52.9 | 49.9 | 3.0 | -0.07 | -0.4 |  |  | keep collecting (17/30) |
| follow_move+money_moving | total | 21-7 | 75.0 | 49.8 | 25.2 | +11.87 | 42.4 |  |  | keep collecting (28/30) |
| money_delta+money_moving | total | 15-11 | 57.7 | 48.5 | 9.2 | +2.53 | 9.7 |  |  | keep collecting (26/30) |
| money_moving+rlm | total | 13-2 | 86.7 | 48.3 | 38.4 | +9.58 | 63.9 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | total | 11-1 | 91.7 | 48.3 | 43.4 | +8.84 | 73.7 |  |  | keep collecting (12/30) |
| follow_move+pin_value | total | 12-5 | 70.6 | 50.1 | 20.5 | +5.59 | 32.9 |  |  | keep collecting (17/30) |
| pin_value+rlm | total | 6-1 | 85.7 | 48.3 | 37.4 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 6-1 | 85.7 | 48.3 | 37.4 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 6-5 | 54.5 | 48.6 | 6.0 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 10-4 | 71.4 | 48.3 | 23.2 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 9-1 | 90.0 | 48.3 | 41.7 | +6.98 | 69.8 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 9-2 | 81.8 | 48.3 | 33.5 | +5.98 | 54.4 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | total | 3-0 | 100.0 | 48.3 | 51.7 | +2.57 | 85.8 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 7-2 | 77.8 | 48.3 | 29.5 | +4.24 | 47.2 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-3 | 75.0 | 48.3 | 26.7 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 4-0 | 100.0 | 48.3 | 51.7 | +3.47 | 86.7 |  |  | keep collecting (4/30) |
| rlm+rlm_ratio | total | 10-4 | 71.4 | 48.3 | 23.2 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-3 | 72.7 | 48.3 | 24.5 | +4.14 | 37.6 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 10-4 | 71.4 | 48.3 | 23.2 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pin_rlm | total | 7-0 | 100.0 | 48.3 | 51.7 | +6.22 | 88.9 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 8-1 | 88.9 | 48.3 | 40.6 | +6.11 | 67.9 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 50.6 | 49.4 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 50.6 | 49.4 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 50.6 | -50.6 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 49.4 | 50.6 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 49.4 | -49.4 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| rlm_quiet | both | 9-17 | 34.6 | 47.2 | -12.6 | -8.85 | -34.0 | 0.25 | 34.6 | keep collecting (26/30) |
| pin_move | both | 66-65 | 50.4 | 53.0 | -2.6 | -7.26 | -5.5 | 0.66 | 48.1 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 9-13 | 40.9 | 30.4 | 10.5 | +4.66 | 21.2 | 0.02 | 54.5 | keep collecting (22/30) |
| pre_move | both | 37-62-1 | 37.4 | 35.7 | 1.7 | -7.14 | -7.1 | -0.17 | 41.0 | no edge shown yet |
| follow_move | both | 39-40-1 | 49.4 | 50.9 | -1.5 | -4.42 | -5.5 | -0.12 | 27.5 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.1 | -10.1 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 216-145-2 | 59.8 | 57.3 | 2.6 | +11.32 | 3.1 | -0.21 | 34.7 | no edge shown yet |
| sharp_gap | both | 183-157-1 | 53.8 | 47.9 | 5.9 | +19.19 | 5.6 | 0.01 | 37.8 | no edge shown yet |
| money_moving | both | 43-39 | 52.4 | 49.8 | 2.6 | -0.54 | -0.7 | -0.43 | 31.7 | no edge shown yet |
| pin_value | both | 100-108 | 48.1 | 48.4 | -0.3 | -13.43 | -6.5 | 0.2 | 36.5 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.8 | 7.2 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 34.3 | 2.5 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.1 | -10.1 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-17 | 34.6 | 47.2 | -12.6 | -8.85 | -34.0 | 0.25 | 34.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 21-15 | 58.3 | 52.8 | 5.6 | +4.36 | 12.1 | 0.03 | 33.3 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.4 | -11.6 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.3 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 27-22 | 55.1 | 52.4 | 2.7 | +1.94 | 4.0 | -0.13 | 32.7 | no edge shown yet |
| money_level+sharp_gap | both | 122-76 | 61.6 | 54.3 | 7.3 | +23.47 | 11.9 | -0.14 | 33.8 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 30-31 | 49.2 | 46.9 | 2.3 | -1.13 | -1.9 | 0.34 | 42.6 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 38.3 | -3.9 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-7 | 41.7 | 38.6 | 3.0 | -1.47 | -12.3 | -1.01 | 16.7 | keep collecting (12/30) |
| pre_move+sharp_gap | both | 37-62-1 | 37.4 | 35.7 | 1.7 | -7.14 | -7.1 | -0.17 | 41.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-4 | 66.7 | 54.2 | 12.5 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.7 | -10.7 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.3 | 19.3 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 33.9 | 6.8 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 24-17-1 | 58.5 | 54.4 | 4.1 | +5.03 | 12.0 | -0.26 | 28.6 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 28.7 | 2.2 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.6 | 8.0 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 23-18 | 56.1 | 55.0 | 1.1 | +0.46 | 1.1 | -0.78 | 31.7 | no edge shown yet |
| money_moving+pin_value | both | 9-8 | 52.9 | 49.2 | 3.7 | +0.07 | 0.4 | 0.06 | 41.2 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 21-19 | 52.5 | 47.7 | 4.8 | +1.58 | 3.9 | -0.49 | 35.0 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-16 | 44.8 | 48.2 | -3.4 | +0.2 | 0.7 | 0.75 | 51.7 | keep collecting (29/30) |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 36.0 | 6.9 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 37-24 | 60.7 | 51.6 | 9.1 | +13.03 | 21.4 | 0.31 | 47.5 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 35.1 | 28.6 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 46-28 | 62.2 | 60.2 | 1.9 | +3.3 | 4.5 | 0.47 | 45.9 | no edge shown yet |
| money_moving+pin_move | both | 6-7 | 46.2 | 56.5 | -10.4 | -2.59 | -19.9 | -0.19 | 38.5 | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 28.7 | 4.7 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 9-13 | 40.9 | 30.4 | 10.5 | +4.66 | 21.2 | 0.02 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 9-13 | 40.9 | 30.4 | 10.5 | +4.66 | 21.2 | 0.02 | 54.5 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 56.5 | 1.9 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.7 | 29.3 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.4 | 25.0 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-14 | 22.2 | 35.9 | -13.6 | -7.09 | -39.4 | 1.09 | 61.1 | keep collecting (18/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 34.5 | 15.5 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-7 | 36.4 | 37.3 | -1.0 | -1.5 | -13.6 | 0.56 | 54.5 | keep collecting (11/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 28.7 | -8.7 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 28.7 | 71.3 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 33.3 | 66.7 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 28.7 | 71.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-15 | 42.3 | 53.8 | -11.5 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.8 | 22.9 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 6-5 | 54.5 | 32.1 | 22.4 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| pin_move+pre_move | both | 6-5 | 54.5 | 32.1 | 22.4 | +6.58 | 59.8 | 0.57 | 63.6 | keep collecting (11/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.7 | 26.7 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.7 | 49.3 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 47.9 | -10.4 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| rlm_quiet | total | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 30-26 | 53.6 | 55.3 | -1.8 | -1.12 | -2.0 | 1.26 | 60.7 | no edge shown yet |
| pin_move | spread | 19-19 | 50.0 | 52.3 | -2.3 | -1.62 | -4.3 | 0.04 | 28.9 | no edge shown yet |
| pin_move | total | 17-20 | 45.9 | 50.1 | -4.1 | -4.52 | -12.2 | 0.38 | 48.6 | no edge shown yet |
| money_delta | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 7-13 | 35.0 | 28.7 | 6.3 | +2.8 | 14.0 | -0.07 | 50.0 | keep collecting (20/30) |
| pin_rlm | total | 2-0 | 100.0 | 47.7 | 52.3 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pre_move | moneyline | 20-43-1 | 31.7 | 28.7 | 3.1 | -3.58 | -5.6 | -0.39 | 40.6 | no edge shown yet |
| pre_move | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.22 | -24.4 | -0.5 | 20.0 | keep collecting (5/30) |
| pre_move | total | 15-16 | 48.4 | 47.8 | 0.5 | -2.34 | -7.6 | 0.32 | 45.2 | no edge shown yet |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 38-37-1 | 50.7 | 50.9 | -0.2 | -1.98 | -2.6 | -0.04 | 27.6 | no edge shown yet |
| follow_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.0 | 0.0 | keep collecting (2/30) |
| rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 85-35-1 | 70.8 | 67.4 | 3.4 | +1.81 | 1.5 | -0.28 | 44.6 | no edge shown yet |
| money_level | spread | 67-52-1 | 56.3 | 52.7 | 3.6 | +8.72 | 7.3 | -0.07 | 26.7 | no edge shown yet |
| money_level | total | 64-58 | 52.5 | 51.8 | 0.7 | +0.79 | 0.6 | -0.28 | 32.8 | no edge shown yet |
| sharp_gap | moneyline | 52-60-1 | 46.4 | 42.0 | 4.4 | -2.58 | -2.3 | -0.11 | 42.5 | no edge shown yet |
| sharp_gap | spread | 61-50 | 55.0 | 51.4 | 3.5 | +4.9 | 4.4 | -0.04 | 30.6 | no edge shown yet |
| sharp_gap | total | 70-47 | 59.8 | 50.2 | 9.7 | +16.88 | 14.4 | 0.16 | 40.2 | PROMOTE: beats break-even and its own base rate |
| money_moving | moneyline | 10-9 | 52.6 | 48.9 | 3.8 | -0.83 | -4.4 | -0.47 | 52.6 | keep collecting (19/30) |
| money_moving | spread | 20-16 | 55.6 | 50.0 | 5.6 | +2.3 | 6.4 | -0.21 | 27.8 | no edge shown yet |
| money_moving | total | 13-14 | 48.1 | 50.3 | -2.1 | -2.01 | -7.4 | -0.7 | 22.2 | keep collecting (27/30) |
| pin_value | moneyline | 4-18 | 18.2 | 30.6 | -12.4 | -7.02 | -31.9 | 1.61 | 63.6 | keep collecting (22/30) |
| pin_value | spread | 27-17 | 61.4 | 52.3 | 9.1 | +6.68 | 15.2 | 0.07 | 29.5 | no edge shown yet |
| pin_value | total | 20-28 | 41.7 | 49.7 | -8.0 | -10.11 | -21.1 | 0.02 | 35.4 | DROP: below break-even |
| pin_value | tt_away | 26-17 | 60.5 | 50.0 | 10.4 | +5.21 | 12.1 | 0.05 | 32.6 | no edge shown yet |
| pin_value | tt_home | 23-28 | 45.1 | 50.0 | -4.9 | -8.2 | -16.1 | 0.02 | 35.3 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 43.9 | 13.2 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 55.1 | -0.6 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 29.9 | 1.9 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.6 | 4.5 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 32-14 | 69.6 | 61.1 | 8.4 | +3.56 | 7.7 | -0.42 | 39.1 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 28.7 | 2.2 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 29.9 | 4.4 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 20-43-1 | 31.7 | 28.7 | 3.1 | -3.58 | -5.6 | -0.39 | 40.6 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 31.2 | 10.0 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 7-1 | 87.5 | 66.0 | 21.5 | +2.76 | 34.5 | -1.79 | 50.0 | keep collecting (8/30) |
| pin_move+sharp_gap | moneyline | 14-11 | 56.0 | 50.9 | 5.1 | +5.1 | 20.4 | 0.26 | 48.0 | keep collecting (25/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 71.3 | 28.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 71.3 | 28.7 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.3 | 19.0 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 28.7 | -12.9 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 28.7 | 4.7 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-4 | 33.3 | 28.7 | 4.7 | -1.12 | -18.7 | -2.18 | 16.7 | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 7-13 | 35.0 | 28.7 | 6.3 | +2.8 | 14.0 | -0.07 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 7-13 | 35.0 | 28.7 | 6.3 | +2.8 | 14.0 | -0.07 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-4 | 50.0 | 34.0 | 16.0 | +1.09 | 13.7 | -0.89 | 50.0 | keep collecting (8/30) |
| pin_value+pre_move | moneyline | 1-10 | 9.1 | 28.7 | -19.6 | -5.7 | -51.8 | 1.61 | 63.6 | keep collecting (11/30) |
| pin_value+sharp_gap | moneyline | 1-11 | 8.3 | 28.7 | -20.3 | -6.7 | -55.8 | 1.28 | 58.3 | keep collecting (12/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 28.7 | 14.2 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-4 | 33.3 | 28.7 | 4.7 | -0.32 | -5.3 | 1.53 | 66.7 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 28.7 | -8.7 | +0.3 | 6.0 | 1.34 | 60.0 | keep collecting (5/30) |
| money_level+pin_move | moneyline | 22-9 | 71.0 | 69.9 | 1.0 | +0.31 | 1.0 | 1.31 | 61.3 | no edge shown yet |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 28.7 | 33.8 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 28.7 | 71.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 28.7 | 71.3 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 28.7 | 71.3 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 28.7 | 71.3 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 28.7 | 71.3 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-5 | 44.4 | 28.7 | 15.8 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| pin_move+pre_move | moneyline | 4-5 | 44.4 | 28.7 | 15.8 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.1 | 9.6 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 57.1 | 9.6 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 28.7 | 71.3 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 34.8 | 8.1 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 71.3 | -4.7 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 28.7 | -28.7 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 47.9 | -10.4 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 21-15 | 58.3 | 52.8 | 5.6 | +4.36 | 12.1 | 0.03 | 33.3 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.2 | -10.8 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.3 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.8 | 4.2 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.4 | 9.1 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 47-34 | 58.0 | 52.9 | 5.2 | +8.57 | 10.6 | -0.04 | 29.6 | no edge shown yet |
| follow_move+pin_value | spread | 8-4 | 66.7 | 54.2 | 12.5 | +2.96 | 24.6 | 0.33 | 33.3 | keep collecting (12/30) |
| pin_value+sharp_gap | spread | 17-10 | 63.0 | 52.5 | 10.4 | +4.94 | 18.3 | 0.02 | 33.3 | keep collecting (27/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 56.2 | -6.2 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.8 | 19.6 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.6 | 17.2 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 23-16-1 | 59.0 | 54.0 | 5.0 | +5.46 | 13.7 | -0.12 | 30.0 | no edge shown yet |
| money_level+pin_value | spread | 18-9 | 66.7 | 53.9 | 12.7 | +6.81 | 25.2 | 0.22 | 37.0 | keep collecting (27/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 52.1 | 6.2 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 8-9 | 47.1 | 52.6 | -5.5 | -1.65 | -9.7 | -0.26 | 29.4 | keep collecting (17/30) |
| money_moving+pin_value | spread | 7-3 | 70.0 | 51.2 | 18.8 | +3.28 | 32.8 | 0.2 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 9-7 | 56.2 | 51.6 | 4.7 | +1.15 | 7.2 | -0.28 | 31.2 | keep collecting (16/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 47.9 | 18.8 | +0.78 | 26.0 | -0.67 | 0.0 | keep collecting (3/30) |
| pre_move+sharp_gap | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.22 | -24.4 | -0.5 | 20.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 13-12 | 52.0 | 54.2 | -2.2 | -0.07 | -0.3 | -0.18 | 28.0 | keep collecting (25/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.7 | 4.5 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 56.2 | -0.7 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.2 | 18.8 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 56.2 | -0.7 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-15 | 42.3 | 53.8 | -11.5 | -4.81 | -18.5 | -0.15 | 23.1 | keep collecting (26/30) |
| pin_move+pin_value | spread | 5-5 | 50.0 | 55.0 | -5.0 | -0.62 | -6.2 | 0.8 | 60.0 | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 11-8 | 57.9 | 53.6 | 4.3 | +2.05 | 10.8 | -0.13 | 31.6 | keep collecting (19/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.8 | 22.9 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.2 | 43.8 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.2 | 43.8 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 56.2 | -6.2 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.9 | 18.8 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.2 | 43.8 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_level+pin_value | total | 9-12 | 42.9 | 51.6 | -8.8 | -3.86 | -18.4 | -0.48 | 28.6 | keep collecting (21/30) |
| money_level+sharp_gap | total | 43-28 | 60.6 | 51.7 | 8.9 | +11.34 | 16.0 | -0.07 | 35.2 | no edge shown yet |
| pin_value+sharp_gap | total | 12-10 | 54.5 | 49.8 | 4.8 | +0.62 | 2.8 | 0.23 | 45.5 | keep collecting (22/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.2 | -15.9 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 15-16 | 48.4 | 47.8 | 0.5 | -2.34 | -7.6 | 0.32 | 45.2 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.4 | -8.7 | -2.56 | -21.4 | 0.17 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 52.3 | -52.3 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | total | 8-8 | 50.0 | 52.0 | -2.0 | -0.65 | -4.1 | -0.81 | 25.0 | keep collecting (16/30) |
| money_moving+sharp_gap | total | 8-8 | 50.0 | 50.6 | -0.6 | -0.66 | -4.1 | -0.5 | 31.2 | keep collecting (16/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 49.2 | -15.9 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-7 | 61.1 | 51.8 | 9.3 | +3.06 | 17.0 | -0.06 | 44.4 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 12-5 | 70.6 | 50.4 | 20.2 | +5.88 | 34.6 | 0.88 | 64.7 | keep collecting (17/30) |
| money_moving+pre_move | total | 2-3 | 40.0 | 47.7 | -7.7 | -1.18 | -23.6 | -0.6 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 47.7 | 2.3 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 2-0 | 100.0 | 47.7 | 52.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 2-0 | 100.0 | 47.7 | 52.3 | +1.86 | 93.0 | 1.0 | 100.0 | keep collecting (2/30) |
| pin_rlm+pre_move | total | 2-0 | 100.0 | 47.7 | 52.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 2-0 | 100.0 | 47.7 | 52.3 | +1.86 | 93.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.8 | -50.8 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 47.7 | -47.7 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 47-76-2 | 38.2 | 40.7 | -2.5 | -22.19 | -17.8 |  |  | DROP: below break-even |
| pin_move | both | 148-131-1 | 53.0 | 50.1 | 3.0 | -3.17 | -1.1 |  |  | no edge shown yet |
| money_delta | both | 57-77-1 | 42.5 | 43.0 | -0.4 | -12.76 | -9.4 |  |  | no edge shown yet |
| pin_rlm | both | 26-37 | 41.3 | 38.4 | 2.9 | -3.23 | -5.1 |  |  | no edge shown yet |
| pre_move | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | keep collecting (19/30) |
| follow_move | both | 233-212-3 | 52.4 | 50.8 | 1.5 | -11.7 | -2.6 |  |  | no edge shown yet |
| rlm | both | 53-83-2 | 39.0 | 40.9 | -1.9 | -22.62 | -16.4 |  |  | no edge shown yet |
| rlm_ratio | both | 24-38 | 38.7 | 39.4 | -0.7 | -11.59 | -18.7 |  |  | no edge shown yet |
| money_level | both | 226-157-3 | 59.0 | 56.9 | 2.1 | +7.94 | 2.1 |  |  | no edge shown yet |
| sharp_gap | both | 178-182-3 | 49.4 | 48.2 | 1.3 | -11.66 | -3.2 |  |  | no edge shown yet |
| money_moving | both | 156-184-3 | 45.9 | 48.9 | -3.0 | -38.05 | -11.1 |  |  | DROP: below break-even |
| pin_value | both | 168-160 | 51.2 | 48.3 | 3.0 | +1.02 | 0.3 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.8 | 12.7 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 34.0 | 2.9 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 53-83-2 | 39.0 | 40.9 | -1.9 | -22.62 | -16.4 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 47-76-2 | 38.2 | 40.7 | -2.5 | -22.19 | -17.8 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 24-38 | 38.7 | 39.4 | -0.7 | -11.59 | -18.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 83-78-2 | 51.6 | 49.1 | 2.5 | -3.83 | -2.3 |  |  | no edge shown yet |
| money_level+pin_value | both | 40-32 | 55.6 | 52.4 | 3.2 | +3.14 | 4.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 47-74-2 | 38.8 | 40.5 | -1.7 | -20.19 | -16.4 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 24-38 | 38.7 | 39.4 | -0.7 | -11.59 | -18.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 33-49-1 | 40.2 | 42.0 | -1.7 | -14.15 | -17.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 18-31 | 36.7 | 38.6 | -1.9 | -11.16 | -22.8 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 27-40-1 | 40.3 | 41.6 | -1.3 | -11.72 | -17.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 24-38 | 38.7 | 39.4 | -0.7 | -11.59 | -18.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 107-78-2 | 57.8 | 54.8 | 3.0 | +9.84 | 5.3 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.8 | 10.5 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 95-52-1 | 64.6 | 59.3 | 5.4 | +12.63 | 8.5 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 63.8 | -13.8 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 28.7 | -12.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 32.2 | 0.7 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 32-23 | 58.2 | 47.9 | 10.3 | +7.52 | 13.7 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_value+rlm | both | 9-14 | 39.1 | 40.4 | -1.2 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+rlm_quiet | both | 9-14 | 39.1 | 40.4 | -1.2 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 35.0 | -1.7 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 36-39 | 48.0 | 45.2 | 2.8 | -1.23 | -1.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 31.7 | 2.9 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 29.3 | 0.5 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 29.3 | -1.4 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 33.8 | -0.4 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.1 | 47.9 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.1 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 31.7 | -2.4 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 30-38 | 44.1 | 45.3 | -1.2 | -2.58 | -3.8 |  |  | no edge shown yet |
| money_moving+pre_move | both | 5-5 | 50.0 | 45.5 | 4.5 | -0.67 | -6.7 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | both | 107-119-2 | 47.3 | 47.7 | -0.4 | -11.74 | -5.2 |  |  | no edge shown yet |
| follow_move+money_moving | both | 68-79-3 | 46.3 | 49.8 | -3.6 | -20.47 | -13.6 |  |  | no edge shown yet |
| money_moving+rlm | both | 28-49-2 | 36.4 | 41.3 | -4.9 | -19.26 | -24.4 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 22-41-2 | 34.9 | 40.8 | -5.9 | -17.83 | -27.4 |  |  | DROP: below break-even |
| money_level+money_moving | both | 90-71-1 | 55.9 | 56.1 | -0.2 | -0.72 | -0.4 |  |  | no edge shown yet |
| money_level+pin_move | both | 84-46 | 64.6 | 57.4 | 7.3 | +14.3 | 11.0 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | both | 71-70-1 | 50.4 | 48.9 | 1.4 | -9.39 | -6.6 |  |  | no edge shown yet |
| pin_move+pin_value | both | 34-37 | 47.9 | 45.9 | 1.9 | -3.21 | -4.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 80-72-1 | 52.6 | 48.2 | 4.5 | -1.13 | -0.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 31.7 | 0.9 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 28.7 | 14.2 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 28.7 | -2.8 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 28.7 | 0.5 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 24-36-1 | 40.0 | 42.6 | -2.6 | -11.6 | -19.0 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 22-30 | 42.3 | 39.0 | 3.3 | -6.38 | -12.3 |  |  | no edge shown yet |
| money_delta+money_level | both | 11-10 | 52.4 | 39.8 | 12.6 | +3.21 | 15.3 |  |  | keep collecting (21/30) |
| money_delta+money_moving | both | 52-66-1 | 44.1 | 42.8 | 1.2 | -6.3 | -5.3 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 19-21 | 47.5 | 39.6 | 7.9 | +2.36 | 5.9 |  |  | no edge shown yet |
| money_delta+rlm | both | 21-32-1 | 39.6 | 41.6 | -2.0 | -10.18 | -18.8 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 18-22 | 45.0 | 39.8 | 5.2 | -2.9 | -7.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 46-56-1 | 45.1 | 42.1 | 3.0 | -1.63 | -1.6 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 2-4 | 33.3 | 39.0 | -5.6 | -2.11 | -35.2 |  |  | keep collecting (6/30) |
| money_level+rlm | both | 2-4 | 33.3 | 39.0 | -5.6 | -2.11 | -35.2 |  |  | keep collecting (6/30) |
| money_level+rlm_ratio | both | 2-4 | 33.3 | 39.0 | -5.6 | -2.11 | -35.2 |  |  | keep collecting (6/30) |
| money_moving+pin_rlm | both | 25-29 | 46.3 | 39.3 | 7.0 | +3.45 | 6.4 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 22-30 | 42.3 | 39.5 | 2.8 | -5.8 | -11.2 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 22-30 | 42.3 | 39.0 | 3.3 | -6.38 | -12.3 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 22-30 | 42.3 | 39.0 | 3.3 | -6.38 | -12.3 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 26-37 | 41.3 | 38.4 | 2.9 | -3.23 | -5.1 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 123-101-1 | 54.9 | 50.8 | 4.1 | +3.67 | 1.6 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 39-56-1 | 41.1 | 41.5 | -0.5 | -11.98 | -12.5 |  |  | no edge shown yet |
| money_delta+pin_move | both | 27-33-1 | 45.0 | 43.5 | 1.5 | -6.88 | -11.3 |  |  | no edge shown yet |
| money_delta+pin_value | both | 8-15 | 34.8 | 42.5 | -7.7 | -3.63 | -15.8 |  |  | keep collecting (23/30) |
| money_delta+rlm_quiet | both | 15-25-1 | 37.5 | 41.1 | -3.6 | -9.75 | -23.8 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 23-34 | 40.4 | 39.4 | 1.0 | -11.08 | -19.4 |  |  | no edge shown yet |
| pin_move+rlm | both | 44-61-1 | 41.9 | 41.9 | 0.0 | -12.31 | -11.6 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 21-28 | 42.9 | 39.7 | 3.2 | -6.83 | -13.9 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 6-13 | 31.6 | 35.9 | -4.3 | -1.16 | -6.1 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_quiet | both | 17-24 | 41.5 | 37.9 | 3.6 | -5.05 | -12.3 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 5-8 | 38.5 | 39.6 | -1.1 | -3.66 | -28.2 |  |  | keep collecting (13/30) |
| money_delta+pre_move | both | 4-4 | 50.0 | 43.9 | 6.1 | -0.61 | -7.7 |  |  | keep collecting (8/30) |
| money_level+pre_move | both | 2-1 | 66.7 | 43.8 | 22.9 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 43.1 | 6.9 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 42.9 | -9.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-36 | 25.0 | 29.6 | -4.6 | -14.33 | -29.9 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-2 | 31.6 | 47.7 | -16.1 | -14.57 | -36.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 23-14 | 62.2 | 47.9 | 14.2 | +6.71 | 18.1 |  |  | no edge shown yet |
| pin_move | moneyline | 46-47 | 49.5 | 49.3 | 0.2 | -11.81 | -12.7 |  |  | no edge shown yet |
| pin_move | spread | 37-48-1 | 43.5 | 50.8 | -7.3 | -14.0 | -16.3 |  |  | DROP: below break-even |
| pin_move | total | 62-34 | 64.6 | 50.1 | 14.4 | +22.02 | 22.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 50.8 | 49.2 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 50.3 | -16.9 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 15-22 | 40.5 | 33.3 | 7.2 | +4.15 | 11.2 |  |  | no edge shown yet |
| money_delta | spread | 20-32-1 | 38.5 | 45.4 | -7.0 | -13.88 | -26.2 |  |  | DROP: below break-even |
| money_delta | total | 22-23 | 48.9 | 48.1 | 0.8 | -3.02 | -6.7 |  |  | no edge shown yet |
| pin_rlm | moneyline | 10-24 | 29.4 | 31.2 | -1.8 | -4.71 | -13.9 |  |  | no edge shown yet |
| pin_rlm | spread | 4-9 | 30.8 | 45.7 | -14.9 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| pin_rlm | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pre_move | moneyline | 2-6 | 25.0 | 39.3 | -14.3 | -2.34 | -29.3 |  |  | keep collecting (8/30) |
| pre_move | spread | 4-3 | 57.1 | 45.5 | 11.6 | +0.61 | 8.7 |  |  | keep collecting (7/30) |
| pre_move | total | 2-2 | 50.0 | 47.7 | 2.3 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 60-57-1 | 51.3 | 52.0 | -0.7 | -13.28 | -11.3 |  |  | no edge shown yet |
| follow_move | spread | 47-56-2 | 45.6 | 51.3 | -5.6 | -12.51 | -11.9 |  |  | no edge shown yet |
| follow_move | total | 52-29 | 64.2 | 49.8 | 14.4 | +18.17 | 22.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 38-30 | 55.9 | 50.1 | 5.8 | +3.73 | 5.5 |  |  | no edge shown yet |
| follow_move | tt_home | 36-40 | 47.4 | 50.1 | -2.7 | -7.8 | -10.3 |  |  | no edge shown yet |
| rlm | moneyline | 15-39 | 27.8 | 30.3 | -2.5 | -13.41 | -24.8 |  |  | no edge shown yet |
| rlm | spread | 12-28-2 | 30.0 | 47.8 | -17.8 | -16.57 | -39.5 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 26-16 | 61.9 | 47.9 | 14.0 | +7.36 | 17.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 8-20 | 28.6 | 30.2 | -1.6 | -7.97 | -28.5 |  |  | keep collecting (28/30) |
| rlm_ratio | spread | 3-13 | 18.8 | 46.1 | -27.3 | -10.19 | -63.7 |  |  | keep collecting (16/30) |
| rlm_ratio | total | 13-5 | 72.2 | 47.7 | 24.5 | +6.57 | 36.5 |  |  | keep collecting (18/30) |
| money_level | moneyline | 94-34-1 | 73.4 | 66.0 | 7.4 | +11.36 | 8.8 |  |  | no edge shown yet |
| money_level | spread | 63-63-2 | 50.0 | 52.8 | -2.8 | -6.34 | -5.0 |  |  | no edge shown yet |
| money_level | total | 69-60 | 53.5 | 51.9 | 1.5 | +2.91 | 2.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 51-69-1 | 42.5 | 44.7 | -2.2 | -14.25 | -11.8 |  |  | no edge shown yet |
| sharp_gap | spread | 58-59-2 | 49.6 | 49.5 | 0.1 | -6.14 | -5.2 |  |  | no edge shown yet |
| sharp_gap | total | 69-54 | 56.1 | 50.3 | 5.8 | +8.73 | 7.1 |  |  | no edge shown yet |
| money_moving | moneyline | 52-61-1 | 46.0 | 48.3 | -2.3 | -9.42 | -8.3 |  |  | no edge shown yet |
| money_moving | spread | 43-68-2 | 38.7 | 48.3 | -9.5 | -28.78 | -25.5 |  |  | DROP: below break-even |
| money_moving | total | 61-55 | 52.6 | 50.2 | 2.4 | +0.15 | 0.1 |  |  | no edge shown yet |
| pin_value | moneyline | 9-26 | 25.7 | 29.9 | -4.2 | -2.92 | -8.4 |  |  | no edge shown yet |
| pin_value | spread | 34-22 | 60.7 | 52.2 | 8.5 | +7.85 | 14.0 |  |  | no edge shown yet |
| pin_value | total | 33-30 | 52.4 | 50.2 | 2.2 | -1.09 | -1.7 |  |  | no edge shown yet |
| pin_value | tt_away | 44-40 | 52.4 | 50.0 | 2.4 | -1.65 | -2.0 |  |  | no edge shown yet |
| pin_value | tt_home | 48-42 | 53.3 | 50.0 | 3.4 | -1.16 | -1.3 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 71.3 | -21.3 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.8 | 26.2 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 30.2 | 3.7 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 51.0 | -1.0 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 38.7 | 31.9 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 2-6 | 25.0 | 39.3 | -14.3 | -2.34 | -29.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 71.3 | -21.3 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 28.7 | -12.0 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 30.6 | 2.2 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 35-18-1 | 66.0 | 61.7 | 4.4 | +4.62 | 8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 30.4 | 2.2 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 28.7 | 1.8 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 28.7 | -0.1 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 15-39 | 27.8 | 30.3 | -2.5 | -13.41 | -24.8 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-36 | 25.0 | 29.6 | -4.6 | -14.33 | -29.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-36 | 25.0 | 29.6 | -4.6 | -14.33 | -29.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 28.7 | -6.8 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 28.7 | -28.7 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 3-19 | 13.6 | 30.6 | -17.0 | -10.16 | -46.2 |  |  | keep collecting (22/30) |
| follow_move+money_level | moneyline | 43-15-1 | 74.1 | 68.4 | 5.8 | +2.12 | 3.6 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 22-26-1 | 45.8 | 46.4 | -0.6 | -7.49 | -15.3 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 26-32-1 | 44.8 | 50.0 | -5.2 | -11.94 | -20.2 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 7-23 | 23.3 | 31.5 | -8.2 | -12.29 | -41.0 |  |  | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 4-20 | 16.7 | 30.5 | -13.8 | -13.21 | -55.0 |  |  | keep collecting (24/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 29.5 | 1.9 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 29.7 | 3.6 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 19-24 | 44.2 | 47.5 | -3.3 | -10.7 | -24.9 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 5-14 | 26.3 | 30.9 | -4.6 | -0.39 | -2.1 |  |  | keep collecting (19/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 31.1 | -8.8 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 28.7 | 14.2 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 28.7 | -2.8 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 28.7 | 0.5 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 7-15 | 31.8 | 34.5 | -2.7 | -6.05 | -27.5 |  |  | keep collecting (22/30) |
| follow_move+pin_rlm | moneyline | 7-18 | 28.0 | 30.4 | -2.4 | -7.87 | -31.5 |  |  | keep collecting (25/30) |
| follow_move+rlm_ratio | moneyline | 8-20 | 28.6 | 30.2 | -1.6 | -7.97 | -28.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 5-3 | 62.5 | 28.7 | 33.8 | +4.96 | 62.0 |  |  | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 15-20 | 42.9 | 33.6 | 9.3 | +6.15 | 17.6 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 7-14 | 33.3 | 32.7 | 0.6 | -1.58 | -7.5 |  |  | keep collecting (21/30) |
| money_delta+rlm | moneyline | 6-15 | 28.6 | 32.7 | -4.2 | -6.74 | -32.1 |  |  | keep collecting (21/30) |
| money_delta+rlm_ratio | moneyline | 6-12 | 33.3 | 31.1 | 2.3 | -3.74 | -20.8 |  |  | keep collecting (18/30) |
| money_delta+sharp_gap | moneyline | 14-20 | 41.2 | 32.4 | 8.7 | +5.47 | 16.1 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 37-18-1 | 67.3 | 64.3 | 2.9 | +4.31 | 7.7 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 28.7 | 4.7 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm | moneyline | 1-2 | 33.3 | 28.7 | 4.7 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 1-2 | 33.3 | 28.7 | 4.7 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 9-18 | 33.3 | 31.8 | 1.5 | -0.03 | -0.1 |  |  | keep collecting (27/30) |
| money_moving+rlm_ratio | moneyline | 7-16 | 30.4 | 30.5 | -0.1 | -5.29 | -23.0 |  |  | keep collecting (23/30) |
| money_moving+sharp_gap | moneyline | 32-46-1 | 41.0 | 44.5 | -3.5 | -6.8 | -8.6 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 7-18 | 28.0 | 30.4 | -2.4 | -7.87 | -31.5 |  |  | keep collecting (25/30) |
| pin_rlm+rlm_ratio | moneyline | 7-18 | 28.0 | 30.4 | -2.4 | -7.87 | -31.5 |  |  | keep collecting (25/30) |
| pin_rlm+sharp_gap | moneyline | 10-24 | 29.4 | 31.2 | -1.8 | -4.71 | -13.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 8-20 | 28.6 | 30.2 | -1.6 | -7.97 | -28.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 8-21 | 27.6 | 31.6 | -4.0 | -8.97 | -30.9 |  |  | keep collecting (29/30) |
| rlm_ratio+sharp_gap | moneyline | 8-20 | 28.6 | 30.2 | -1.6 | -7.97 | -28.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 42-36 | 53.8 | 51.1 | 2.8 | -5.24 | -6.7 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 32.2 | -15.6 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 6-13 | 31.6 | 35.4 | -3.8 | -5.88 | -31.0 |  |  | keep collecting (19/30) |
| money_delta+pin_value | moneyline | 1-6 | 14.3 | 28.7 | -14.4 | -0.7 | -10.0 |  |  | keep collecting (7/30) |
| money_delta+rlm_quiet | moneyline | 3-12 | 20.0 | 31.5 | -11.5 | -7.66 | -51.1 |  |  | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 7-21 | 25.0 | 31.7 | -6.7 | -12.56 | -44.9 |  |  | keep collecting (28/30) |
| pin_move+rlm | moneyline | 12-26 | 31.6 | 30.9 | 0.7 | -6.52 | -17.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-24 | 29.4 | 29.9 | -0.5 | -6.54 | -19.2 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 6-16 | 27.3 | 30.6 | -3.3 | -8.32 | -37.8 |  |  | keep collecting (22/30) |
| pin_move+sharp_gap | moneyline | 15-25 | 37.5 | 42.5 | -5.0 | -13.23 | -33.1 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 2-10 | 16.7 | 28.7 | -12.0 | -1.6 | -13.3 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | moneyline | 5-15 | 25.0 | 28.7 | -3.7 | -6.89 | -34.5 |  |  | keep collecting (20/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 28.7 | -18.7 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 28.7 | -18.7 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 28.7 | -28.7 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-17 | 22.7 | 28.7 | -6.0 | -8.89 | -40.4 |  |  | keep collecting (22/30) |
| rlm_quiet+sharp_gap | moneyline | 5-18 | 21.7 | 30.5 | -8.8 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| money_level+pin_move | moneyline | 30-9 | 76.9 | 68.0 | 8.9 | +2.37 | 6.1 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.9 | 23.8 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 42.9 | -9.6 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| follow_move+rlm | spread | 12-28-2 | 30.0 | 47.8 | -17.8 | -16.57 | -39.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-2 | 31.6 | 47.7 | -16.1 | -14.57 | -36.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-13 | 18.8 | 46.1 | -27.3 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-33-1 | 45.9 | 50.7 | -4.8 | -7.18 | -11.6 |  |  | no edge shown yet |
| money_level+pin_value | spread | 22-16 | 57.9 | 53.3 | 4.6 | +3.47 | 9.1 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-2 | 33.3 | 47.6 | -14.2 | -12.57 | -33.1 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-13 | 18.8 | 46.1 | -27.3 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-19-1 | 26.9 | 47.6 | -20.7 | -12.28 | -45.5 |  |  | keep collecting (26/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 45.7 | -22.6 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15-1 | 31.8 | 47.2 | -15.3 | -8.28 | -36.0 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-13 | 18.8 | 46.1 | -27.3 | -10.19 | -63.7 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 25-25 | 50.0 | 54.5 | -4.5 | -2.17 | -4.3 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-5 | 70.6 | 55.5 | 15.1 | +5.61 | 33.0 |  |  | keep collecting (17/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 29-30-1 | 49.2 | 52.2 | -3.1 | -3.99 | -6.7 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.1 | 47.9 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 16-6 | 72.7 | 52.8 | 19.9 | +7.99 | 36.3 |  |  | keep collecting (22/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.3 | -33.0 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 8-7 | 53.3 | 52.1 | 1.2 | -0.09 | -0.6 |  |  | keep collecting (15/30) |
| follow_move+pin_move | spread | 30-38-1 | 44.1 | 51.3 | -7.2 | -10.29 | -14.9 |  |  | no edge shown yet |
| money_level+money_moving | spread | 19-29 | 39.6 | 51.6 | -12.0 | -11.9 | -24.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 33-44-1 | 42.9 | 48.6 | -5.8 | -13.91 | -17.8 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21-1 | 30.0 | 47.9 | -17.9 | -12.48 | -40.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 18-29-1 | 38.3 | 45.6 | -7.3 | -12.66 | -26.4 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 15-23-1 | 39.5 | 46.1 | -6.6 | -9.47 | -24.3 |  |  | DROP: below break-even |
| money_delta+money_level | spread | 4-7 | 36.4 | 46.0 | -9.7 | -3.53 | -32.1 |  |  | keep collecting (11/30) |
| money_delta+pre_move | spread | 2-2 | 50.0 | 43.8 | 6.2 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 43.8 | 22.9 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | spread | 3-2 | 60.0 | 46.2 | 13.8 | +0.65 | 12.9 |  |  | keep collecting (5/30) |
| pre_move+sharp_gap | spread | 4-3 | 57.1 | 45.5 | 11.6 | +0.61 | 8.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 15-33-2 | 31.2 | 49.7 | -18.5 | -18.95 | -37.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 17-29-1 | 37.0 | 48.9 | -12.0 | -13.17 | -28.0 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-20-2 | 20.0 | 47.2 | -27.2 | -15.23 | -56.4 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-2 | 22.7 | 46.6 | -23.9 | -12.23 | -51.0 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-22-1 | 29.0 | 48.2 | -19.2 | -13.48 | -42.1 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 26-25-1 | 51.0 | 50.1 | 0.9 | -1.06 | -2.0 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 4-16-1 | 20.0 | 46.9 | -26.9 | -12.2 | -58.1 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 3-8 | 27.3 | 46.0 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| money_delta+pin_move | spread | 8-13-1 | 38.1 | 46.7 | -8.6 | -5.63 | -25.6 |  |  | keep collecting (21/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 46.5 | -13.2 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13-1 | 13.3 | 47.1 | -33.8 | -11.1 | -69.3 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.2 | -26.2 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 20-21 | 48.8 | 53.8 | -5.0 | -2.95 | -7.2 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 45.7 | -14.9 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 45.5 | -24.1 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-9 | 30.8 | 45.7 | -14.9 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-8 | 27.3 | 46.0 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm | spread | 3-8 | 27.3 | 46.0 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+rlm_ratio | spread | 3-8 | 27.3 | 46.0 | -18.8 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| pin_rlm+sharp_gap | spread | 4-9 | 30.8 | 45.7 | -14.9 | -5.19 | -39.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10-1 | 16.7 | 45.8 | -29.2 | -8.1 | -62.3 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.1 | -28.1 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 9-10 | 47.4 | 52.3 | -4.9 | -2.06 | -10.9 |  |  | keep collecting (19/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.8 | -13.8 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 45.1 | -11.8 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 43-30 | 58.9 | 51.9 | 7.0 | +9.21 | 12.6 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 17-14 | 54.8 | 50.2 | 4.6 | +0.94 | 3.0 |  |  | no edge shown yet |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 47.7 | 2.3 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-15 | 51.6 | 52.2 | -0.5 | -0.89 | -2.9 |  |  | no edge shown yet |
| money_moving+pre_move | total | 1-1 | 50.0 | 47.7 | 2.3 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 42-29 | 59.2 | 50.3 | 8.9 | +8.97 | 12.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 34-24 | 58.6 | 52.1 | 6.5 | +6.87 | 11.8 |  |  | no edge shown yet |
| money_level+pin_move | total | 34-16 | 68.0 | 51.9 | 16.1 | +14.88 | 29.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 35-17 | 67.3 | 50.1 | 17.2 | +14.48 | 27.8 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 17-17 | 50.0 | 50.4 | -0.4 | -2.1 | -6.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 20-12 | 62.5 | 50.3 | 12.2 | +5.66 | 17.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 39-22 | 63.9 | 50.2 | 13.7 | +13.16 | 21.6 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.9 |  |  | keep collecting (2/30) |
| money_delta+money_moving | total | 19-17 | 52.8 | 48.2 | 4.6 | +0.21 | 0.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 17-13 | 56.7 | 48.2 | 8.5 | +2.36 | 7.9 |  |  | no edge shown yet |
| follow_move+money_delta | total | 13-5 | 72.2 | 47.7 | 24.5 | +6.66 | 37.0 |  |  | keep collecting (18/30) |
| follow_move+money_moving | total | 27-14 | 65.9 | 49.7 | 16.1 | +10.42 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 48-26 | 64.9 | 49.9 | 14.9 | +17.59 | 23.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 14-8 | 63.6 | 50.0 | 13.6 | +4.41 | 20.0 |  |  | keep collecting (22/30) |
| follow_move+rlm | total | 26-16 | 61.9 | 47.9 | 14.0 | +7.36 | 17.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 23-14 | 62.2 | 47.9 | 14.2 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-5 | 72.2 | 47.7 | 24.5 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 33-19 | 63.5 | 49.6 | 13.8 | +10.85 | 20.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+pin_move | total | 13-7 | 65.0 | 47.9 | 17.1 | +4.63 | 23.1 |  |  | keep collecting (20/30) |
| money_delta+pin_rlm | total | 9-1 | 90.0 | 47.7 | 42.3 | +7.04 | 70.4 |  |  | keep collecting (10/30) |
| money_delta+pin_value | total | 6-8 | 42.9 | 48.4 | -5.5 | -2.76 | -19.7 |  |  | keep collecting (14/30) |
| money_delta+rlm | total | 13-4 | 76.5 | 47.7 | 28.8 | +7.66 | 45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | total | 10-3 | 76.9 | 47.7 | 29.2 | +6.01 | 46.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | total | 10-2 | 83.3 | 47.7 | 35.6 | +6.93 | 57.8 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | total | 12-2 | 85.7 | 47.7 | 38.0 | +8.67 | 61.9 |  |  | keep collecting (14/30) |
| money_moving+rlm | total | 16-6 | 72.7 | 47.9 | 24.8 | +8.27 | 37.6 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | total | 13-4 | 76.5 | 48.0 | 28.5 | +7.62 | 44.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | total | 12-3 | 80.0 | 47.7 | 32.3 | +7.67 | 51.1 |  |  | keep collecting (15/30) |
| pin_move+pin_rlm | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 23-13 | 63.9 | 47.9 | 15.9 | +7.69 | 21.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 20-11 | 64.5 | 48.0 | 16.5 | +7.04 | 22.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 4-1 | 80.0 | 47.7 | 32.3 | +2.44 | 48.9 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 9-3 | 75.0 | 47.7 | 27.3 | +5.02 | 41.9 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 12-4 | 75.0 | 47.7 | 27.3 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 7-4 | 63.6 | 48.1 | 15.5 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | total | 7-4 | 63.6 | 48.1 | 15.5 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 5-1 | 83.3 | 47.7 | 35.6 | +3.34 | 55.6 |  |  | keep collecting (6/30) |
| rlm+rlm_quiet | total | 23-14 | 62.2 | 47.9 | 14.2 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 13-5 | 72.2 | 47.7 | 24.5 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 18-9 | 66.7 | 47.7 | 19.0 | +7.11 | 26.3 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | total | 10-4 | 71.4 | 47.7 | 23.7 | +4.92 | 35.1 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | total | 15-7 | 68.2 | 47.7 | 20.5 | +6.46 | 29.3 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | total | 13-5 | 72.2 | 47.7 | 24.5 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 27-12 | 69.2 | 51.8 | 17.4 | +12.68 | 32.5 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 47.7 | 52.3 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 50.8 | 49.2 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 50.8 | 49.2 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 50.8 | -0.8 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.3 | 49.7 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 47-76-2 | 38.2 | -2.5 | -17.8 |  |
| rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.5 | 0.2 |  |
| rlm_quiet | close | pin $50k+ | 28-59-2 | 32.2 | -6.2 | -25.0 |  |
| pin_move | close | 40k+ bets | 148-131-1 | 53.0 | 3.0 | -1.1 |  |
| pin_move | close | pin $10-50k | 52-33 | 61.2 | 10.6 | 14.4 |  |
| pin_move | close | pin $50k+ | 93-96-1 | 49.2 | -0.7 | -8.4 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 9.5 | 12.3 |  |
| money_delta | close | 40k+ bets | 57-77-1 | 42.5 | -0.4 | -9.4 |  |
| money_delta | close | pin $10-50k | 19-21 | 47.5 | -0.2 | -9.5 |  |
| money_delta | close | pin $50k+ | 38-56-1 | 40.4 | -0.6 | -9.4 |  |
| pin_rlm | close | 40k+ bets | 26-37 | 41.3 | 2.9 | -5.1 |  |
| pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_rlm | close | pin $50k+ | 15-32 | 31.9 | -3.7 | -17.0 |  |
| pre_move | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -3.9 | -24.5 |  |
| pre_move | close | pin $50k+ | 6-8 | 42.9 | -0.3 | -5.2 |  |
| follow_move | close | 40k+ bets | 233-212-3 | 52.4 | 1.5 | -2.6 |  |
| follow_move | close | pin $10-50k | 46-30 | 60.5 | 10.6 | 12.1 |  |
| follow_move | close | pin $50k+ | 113-112-3 | 50.2 | -1.3 | -7.4 |  |
| follow_move | close | pin limit <$10k | 74-70 | 51.4 | 1.3 | -2.8 |  |
| rlm | close | 40k+ bets | 53-83-2 | 39.0 | -1.9 | -16.4 |  |
| rlm | close | pin $10-50k | 22-19 | 53.7 | 7.2 | 1.7 |  |
| rlm | close | pin $50k+ | 31-64-2 | 32.6 | -5.9 | -24.1 |  |
| rlm_ratio | close | 40k+ bets | 24-38 | 38.7 | -0.7 | -18.7 |  |
| rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 20.0 | 25.9 |  |
| rlm_ratio | close | pin $50k+ | 12-32 | 27.3 | -9.1 | -36.9 |  |
| money_level | close | 40k+ bets | 226-157-3 | 59.0 | 2.1 | 2.1 |  |
| money_level | close | pin $10-50k | 67-53 | 55.8 | 2.6 | 2.2 |  |
| money_level | close | pin $50k+ | 159-104-3 | 60.5 | 1.9 | 2.0 |  |
| sharp_gap | close | 40k+ bets | 178-182-3 | 49.4 | 1.3 | -3.2 |  |
| sharp_gap | close | pin $10-50k | 62-52 | 54.4 | 4.1 | 2.2 |  |
| sharp_gap | close | pin $50k+ | 116-130-3 | 47.2 | -0.0 | -5.7 |  |
| money_moving | close | 40k+ bets | 156-184-3 | 45.9 | -3.0 | -11.1 |  |
| money_moving | close | pin $10-50k | 53-54 | 49.5 | -0.4 | -7.4 |  |
| money_moving | close | pin $50k+ | 103-130-3 | 44.2 | -4.2 | -12.8 |  |
| pin_value | close | 40k+ bets | 168-160 | 51.2 | 3.0 | 0.3 |  |
| pin_value | close | pin $10-50k | 30-29 | 50.8 | 1.7 | -4.6 |  |
| pin_value | close | pin $50k+ | 46-49 | 48.4 | 3.9 | 6.9 |  |
| pin_value | close | pin limit <$10k | 92-82 | 52.9 | 2.9 | -1.6 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 12.7 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 12.7 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 2.9 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.5 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 4.3 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 53-83-2 | 39.0 | -1.9 | -16.4 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 47-76-2 | 38.2 | -2.5 | -17.8 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 24-38 | 38.7 | -0.7 | -18.7 |  |
| follow_move+sharp_gap | close | 40k+ bets | 83-78-2 | 51.6 | 2.5 | -2.3 |  |
| money_level+pin_value | close | 40k+ bets | 40-32 | 55.6 | 3.2 | 4.4 |  |
| rlm+rlm_quiet | close | 40k+ bets | 47-74-2 | 38.8 | -1.7 | -16.4 |  |
| rlm+rlm_ratio | close | 40k+ bets | 24-38 | 38.7 | -0.7 | -18.7 |  |
| rlm+sharp_gap | close | 40k+ bets | 33-49-1 | 40.2 | -1.7 | -17.0 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 18-31 | 36.7 | -1.9 | -22.8 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 27-40-1 | 40.3 | -1.3 | -17.2 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 24-38 | 38.7 | -0.7 | -18.7 |  |
| money_level+sharp_gap | close | 40k+ bets | 107-78-2 | 57.8 | 3.0 | 5.3 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.5 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| follow_move+money_level | close | 40k+ bets | 95-52-1 | 64.6 | 5.4 | 8.5 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -13.8 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -12.0 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | 0.7 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 32-23 | 58.2 | 10.3 | 13.7 |  |
| pin_value+rlm | close | 40k+ bets | 9-14 | 39.1 | -1.2 | -14.8 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 9-14 | 39.1 | -1.2 | -14.8 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.7 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 36-39 | 48.0 | 2.8 | -1.6 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 2.9 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | 0.5 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -1.4 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | -0.4 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.9 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.2 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -2.4 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 30-38 | 44.1 | -1.2 | -3.8 |  |
| money_moving+pre_move | close | 40k+ bets | 5-5 | 50.0 | 4.5 | -6.7 |  |
| money_moving+sharp_gap | close | 40k+ bets | 107-119-2 | 47.3 | -0.4 | -5.2 |  |
| follow_move+money_moving | close | 40k+ bets | 68-79-3 | 46.3 | -3.6 | -13.6 |  |
| money_moving+rlm | close | 40k+ bets | 28-49-2 | 36.4 | -4.9 | -24.4 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 22-41-2 | 34.9 | -5.9 | -27.4 |  |
| money_level+money_moving | close | 40k+ bets | 90-71-1 | 55.9 | -0.2 | -0.4 |  |
| money_level+pin_move | close | 40k+ bets | 84-46 | 64.6 | 7.3 | 11.0 |  |
| money_moving+pin_move | close | 40k+ bets | 71-70-1 | 50.4 | 1.4 | -6.6 |  |
| pin_move+pin_value | close | 40k+ bets | 34-37 | 47.9 | 1.9 | -4.5 |  |
| pin_move+sharp_gap | close | 40k+ bets | 80-72-1 | 52.6 | 4.5 | -0.7 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 0.9 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 14.2 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -2.8 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | 0.5 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 24-36-1 | 40.0 | -2.6 | -19.0 |  |
| follow_move+pin_rlm | close | 40k+ bets | 22-30 | 42.3 | 3.3 | -12.3 |  |
| money_delta+money_level | close | 40k+ bets | 11-10 | 52.4 | 12.6 | 15.3 |  |
| money_delta+money_moving | close | 40k+ bets | 52-66-1 | 44.1 | 1.2 | -5.3 |  |
| money_delta+pin_rlm | close | 40k+ bets | 19-21 | 47.5 | 7.9 | 5.9 |  |
| money_delta+rlm | close | 40k+ bets | 21-32-1 | 39.6 | -2.0 | -18.8 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 18-22 | 45.0 | 5.2 | -7.3 |  |
| money_delta+sharp_gap | close | 40k+ bets | 46-56-1 | 45.1 | 3.0 | -1.6 |  |
| money_level+pin_rlm | close | 40k+ bets | 2-4 | 33.3 | -5.6 | -35.2 |  |
| money_level+rlm | close | 40k+ bets | 2-4 | 33.3 | -5.6 | -35.2 |  |
| money_level+rlm_ratio | close | 40k+ bets | 2-4 | 33.3 | -5.6 | -35.2 |  |
| money_moving+pin_rlm | close | 40k+ bets | 25-29 | 46.3 | 7.0 | 6.4 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 22-30 | 42.3 | 2.8 | -11.2 |  |
| pin_rlm+rlm | close | 40k+ bets | 22-30 | 42.3 | 3.3 | -12.3 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 22-30 | 42.3 | 3.3 | -12.3 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 26-37 | 41.3 | 2.9 | -5.1 |  |
| follow_move+pin_move | close | 40k+ bets | 123-101-1 | 54.9 | 4.1 | 1.6 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 39-56-1 | 41.1 | -0.5 | -12.5 |  |
| money_delta+pin_move | close | 40k+ bets | 27-33-1 | 45.0 | 1.5 | -11.3 |  |
| money_delta+pin_value | close | 40k+ bets | 8-15 | 34.8 | -7.7 | -15.8 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 15-25-1 | 37.5 | -3.6 | -23.8 |  |
| pin_move+pin_rlm | close | 40k+ bets | 23-34 | 40.4 | 1.0 | -19.4 |  |
| pin_move+rlm | close | 40k+ bets | 44-61-1 | 41.9 | 0.0 | -11.6 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 21-28 | 42.9 | 3.2 | -13.9 |  |
| pin_rlm+pin_value | close | 40k+ bets | 6-13 | 31.6 | -4.3 | -6.1 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 17-24 | 41.5 | 3.6 | -12.3 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 5-8 | 38.5 | -1.1 | -28.2 |  |
| money_delta+pre_move | close | 40k+ bets | 4-4 | 50.0 | 6.1 | -7.7 |  |
| money_level+pre_move | close | 40k+ bets | 2-1 | 66.7 | 22.9 | 23.4 |  |
| pin_move+pre_move | close | 40k+ bets | 2-2 | 50.0 | 6.9 | -10.2 |  |
| pin_rlm+pre_move | close | 40k+ bets | 1-2 | 33.3 | -9.6 | -41.4 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -56.2 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 39-27 | 59.1 | 6.2 | 10.3 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 17-16 | 51.5 | 2.6 | -3.2 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -3.9 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-13 | 53.6 | 1.4 | 0.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -28.7 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 25-10 | 71.4 | 17.3 | 29.5 |  |
| follow_move+sharp_gap | close | pin $10-50k | 29-19 | 60.4 | 10.4 | 12.6 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -8.0 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 36-31 | 53.7 | 3.8 | 1.7 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 28.7 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.3 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 23-16 | 59.0 | 9.4 | 9.5 |  |
| follow_move+rlm | close | pin $10-50k | 22-19 | 53.7 | 7.2 | 1.7 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.5 | 0.2 |  |
| money_moving+rlm | close | pin $10-50k | 15-8 | 65.2 | 19.0 | 23.3 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 12-6 | 66.7 | 20.8 | 26.2 |  |
| rlm+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.5 | 0.2 |  |
| money_level+money_moving | close | pin $10-50k | 30-22 | 57.7 | 4.4 | 6.7 |  |
| money_level+pin_move | close | pin $10-50k | 29-14 | 67.4 | 14.1 | 24.6 |  |
| money_moving+pin_move | close | pin $10-50k | 29-18 | 61.7 | 11.2 | 14.9 |  |
| money_moving+pin_value | close | pin $10-50k | 14-16 | 46.7 | -3.2 | -12.4 |  |
| pin_move+pin_value | close | pin $10-50k | 18-12 | 60.0 | 10.5 | 13.1 |  |
| pin_move+sharp_gap | close | pin $10-50k | 32-22 | 59.3 | 9.2 | 11.9 |  |
| money_delta+money_level | close | pin $10-50k | 2-0 | 100.0 | 50.0 | 88.9 |  |
| money_delta+money_moving | close | pin $10-50k | 16-17 | 48.5 | 0.8 | -7.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 15-13 | 53.6 | 6.1 | 1.6 |  |
| follow_move+money_delta | close | pin $10-50k | 12-6 | 66.7 | 20.0 | 26.4 |  |
| follow_move+pin_move | close | pin $10-50k | 41-25 | 62.1 | 11.7 | 15.9 |  |
| follow_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| follow_move+pin_value | close | pin $10-50k | 13-8 | 61.9 | 13.1 | 16.8 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 20.0 | 25.9 |  |
| money_delta+pin_move | close | pin $10-50k | 11-8 | 57.9 | 11.0 | 9.8 |  |
| money_delta+pin_rlm | close | pin $10-50k | 8-2 | 80.0 | 34.2 | 51.3 |  |
| money_delta+pin_value | close | pin $10-50k | 5-9 | 35.7 | -11.3 | -33.0 |  |
| money_delta+rlm | close | pin $10-50k | 12-5 | 70.6 | 24.0 | 33.8 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 9-4 | 69.2 | 23.0 | 31.5 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 9-3 | 75.0 | 28.9 | 41.9 |  |
| money_moving+pin_rlm | close | pin $10-50k | 11-3 | 78.6 | 32.2 | 48.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 11-4 | 73.3 | 26.9 | 38.4 |  |
| pin_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_move+rlm | close | pin $10-50k | 19-14 | 57.6 | 10.3 | 9.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 16-12 | 57.1 | 10.0 | 8.5 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_rlm+pin_value | close | pin $10-50k | 4-2 | 66.7 | 22.1 | 24.1 |  |
| pin_rlm+rlm | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 8-4 | 66.7 | 20.6 | 26.0 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 11-5 | 68.8 | 22.2 | 29.8 |  |
| pin_value+rlm | close | pin $10-50k | 7-5 | 58.3 | 11.8 | 9.3 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 11.8 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 5-2 | 71.4 | 26.5 | 33.4 |  |
| rlm+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 20.0 | 25.9 |  |
| rlm+sharp_gap | close | pin $10-50k | 16-10 | 61.5 | 14.6 | 16.4 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 18.0 | 21.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 13-8 | 61.9 | 15.1 | 17.2 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 12-6 | 66.7 | 20.0 | 25.9 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 52.3 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 31-64-2 | 32.6 | -5.9 | -24.1 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 28-59-2 | 32.2 | -6.2 | -25.0 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 12-32 | 27.3 | -9.1 | -36.9 |  |
| follow_move+sharp_gap | close | pin $50k+ | 54-59-2 | 47.8 | -0.9 | -8.6 |  |
| money_level+pin_value | close | pin $50k+ | 25-19 | 56.8 | 4.3 | 6.6 |  |
| rlm+rlm_quiet | close | pin $50k+ | 28-57-2 | 32.9 | -5.2 | -23.3 |  |
| rlm+rlm_ratio | close | pin $50k+ | 12-32 | 27.3 | -9.1 | -36.9 |  |
| rlm+sharp_gap | close | pin $50k+ | 17-39-1 | 30.4 | -9.3 | -32.3 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-26 | 25.7 | -9.8 | -40.5 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-32-1 | 30.4 | -8.8 | -32.6 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 12-32 | 27.3 | -9.1 | -36.9 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 9.9 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 6-8 | 42.9 | -0.3 | -5.2 |  |
| follow_move+money_level | close | pin $50k+ | 70-42-1 | 62.5 | 1.6 | 2.0 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -13.8 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -8.7 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 1.6 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 15-15 | 50.0 | 3.1 | 1.8 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -15.5 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -15.5 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 68-51-2 | 57.1 | 1.3 | 2.5 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 4.2 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 1.8 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | -0.1 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 1.7 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.7 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 19-23 | 45.2 | 2.9 | -0.4 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.9 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.2 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -0.9 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 16-22 | 42.1 | 0.3 | 3.0 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 1.5 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 42-52-1 | 44.7 | -3.5 | -17.3 |  |
| pin_move+pin_value | close | pin $50k+ | 15-24 | 38.5 | -4.5 | -18.0 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 15.8 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -1.8 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 1.8 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 12-30-1 | 28.6 | -12.3 | -38.0 |  |
| follow_move+money_moving | close | pin $50k+ | 45-63-3 | 41.7 | -8.3 | -21.8 |  |
| follow_move+pin_rlm | close | pin $50k+ | 11-25 | 30.6 | -5.1 | -31.0 |  |
| money_delta+money_level | close | pin $50k+ | 9-10 | 47.4 | 8.6 | 7.5 |  |
| money_delta+money_moving | close | pin $50k+ | 36-49-1 | 42.4 | 1.4 | -4.3 |  |
| money_delta+pin_rlm | close | pin $50k+ | 11-19 | 36.7 | -0.8 | -9.2 |  |
| money_delta+rlm | close | pin $50k+ | 9-27-1 | 25.0 | -14.2 | -43.0 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 9-19 | 32.1 | -5.0 | -28.3 |  |
| money_delta+sharp_gap | close | pin $50k+ | 31-43-1 | 41.9 | 1.8 | -2.8 |  |
| money_level+money_moving | close | pin $50k+ | 60-49-1 | 55.0 | -2.4 | -3.8 |  |
| money_level+pin_rlm | close | pin $50k+ | 1-4 | 20.0 | -17.2 | -59.6 |  |
| money_level+rlm | close | pin $50k+ | 1-4 | 20.0 | -17.2 | -59.6 |  |
| money_level+rlm_ratio | close | pin $50k+ | 1-4 | 20.0 | -17.2 | -59.6 |  |
| money_moving+pin_rlm | close | pin $50k+ | 14-26 | 35.0 | -1.8 | -8.3 |  |
| money_moving+rlm | close | pin $50k+ | 13-41-2 | 24.1 | -15.1 | -44.0 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 11-26 | 29.7 | -7.0 | -31.3 |  |
| money_moving+sharp_gap | close | pin $50k+ | 71-88-2 | 44.7 | -2.1 | -8.0 |  |
| pin_rlm+rlm | close | pin $50k+ | 11-25 | 30.6 | -5.1 | -31.0 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 11-25 | 30.6 | -5.1 | -31.0 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 15-32 | 31.9 | -3.7 | -17.0 |  |
| follow_move+pin_move | close | pin $50k+ | 79-75-1 | 51.3 | 0.4 | -5.4 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 23-44-1 | 34.3 | -4.8 | -21.1 |  |
| money_delta+pin_move | close | pin $50k+ | 16-25-1 | 39.0 | -2.9 | -20.8 |  |
| money_delta+pin_value | close | pin $50k+ | 3-6 | 33.3 | -2.2 | 11.1 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-21-1 | 22.2 | -16.4 | -49.5 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-35-2 | 22.2 | -16.6 | -47.9 |  |
| pin_move+pin_rlm | close | pin $50k+ | 12-29 | 29.3 | -7.3 | -38.6 |  |
| pin_move+rlm | close | pin $50k+ | 25-47-1 | 34.7 | -4.7 | -21.0 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 10-23 | 30.3 | -6.0 | -35.1 |  |
| pin_move+sharp_gap | close | pin $50k+ | 48-50-1 | 49.0 | 1.9 | -7.6 |  |
| pin_rlm+pin_value | close | pin $50k+ | 2-11 | 15.4 | -16.6 | -20.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-20 | 31.0 | -3.4 | -28.2 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -33.3 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 3-4 | 42.9 | -0.5 | -22.0 |  |
| money_level+pre_move | close | pin $50k+ | 2-1 | 66.7 | 22.9 | 23.4 |  |
| money_moving+pre_move | close | pin $50k+ | 4-3 | 57.1 | 9.8 | 5.8 |  |
| money_level+pin_move | close | pin $50k+ | 55-32 | 63.2 | 3.9 | 4.3 |  |
| pin_move+pre_move | close | pin $50k+ | 2-2 | 50.0 | 6.9 | -10.2 |  |
| pin_rlm+pre_move | close | pin $50k+ | 1-2 | 33.3 | -9.6 | -41.4 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -56.2 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 24.2 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 4-0 | 100.0 | 49.6 | 86.4 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.3 | -31.4 | 0.26 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.2 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.5 | -57.4 | 0.06 |
| pin_move | early | <10k bets | 66-65 | 50.4 | -2.6 | -5.5 | 0.66 |
| pin_move | early | pin $10-50k | 20-26 | 43.5 | -8.3 | -22.6 | 0.21 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.3 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 46-38 | 54.8 | 1.3 | 4.9 | 0.84 |
| money_delta | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| pin_rlm | early | <10k bets | 9-13 | 40.9 | 10.5 | 21.2 | 0.02 |
| pin_rlm | early | pin $10-50k | 2-6 | 25.0 | -3.7 | -34.0 | 0.5 |
| pin_rlm | early | pin limit <$10k | 7-7 | 50.0 | 18.6 | 52.7 | -0.25 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.3 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 36-60-1 | 37.5 | 1.8 | -6.8 | -0.19 |
| pre_move | early | pin $10-50k | 9-17 | 34.6 | 1.9 | -13.9 | -0.52 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.7 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 23-36-1 | 39.0 | 2.2 | 0.1 | -0.08 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.2 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 37-39-1 | 48.7 | -2.3 | -6.6 | -0.12 |
| follow_move | early | pin $10-50k | 22-22 | 50.0 | -1.4 | -4.2 | 0.09 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.8 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-13-1 | 43.5 | -6.8 | -16.4 | -0.48 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -8.7 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.0 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.8 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.1 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -9.8 | -19.9 | -0.06 |
| money_level | early | <10k bets | 209-138-2 | 60.2 | 3.0 | 3.9 | -0.21 |
| money_level | early | pin $10-50k | 60-52 | 53.6 | -2.8 | -5.3 | -0.08 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | 0.3 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 127-76-2 | 62.6 | 4.9 | 6.7 | -0.36 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 4.3 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.2 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 176-149-1 | 54.2 | 6.5 | 6.6 | 0.0 |
| sharp_gap | early | pin $10-50k | 52-54 | 49.1 | 1.2 | -4.3 | -0.34 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.1 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 106-82-1 | 56.4 | 8.7 | 12.1 | 0.08 |
| money_moving | early | <10k bets | 43-39 | 52.4 | 2.6 | -0.7 | -0.43 |
| money_moving | early | pin $10-50k | 18-14 | 56.2 | 6.7 | 11.4 | -0.12 |
| money_moving | early | pin limit <$10k | 21-22 | 48.8 | -1.7 | -11.2 | -0.63 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.8 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 18.5 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 95-104 | 47.7 | -0.6 | -6.8 | 0.21 |
| pin_value | early | pin $10-50k | 19-16 | 54.3 | 3.4 | 9.8 | 0.09 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.1 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 78-92 | 45.9 | -2.0 | -11.4 | 0.23 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.2 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 9.9 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -1.9 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.5 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 17.6 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 1.8 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 1.4 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.4 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 1.4 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.5 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -4.3 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 21.3 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 21.3 | 23.0 | 0.55 |
| follow_move+rlm | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 6.2 | -8.4 | 0.0 |
| rlm+rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -52.3 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.5 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 2.0 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.2 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -47.7 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.2 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 23-17-1 | 57.5 | 3.2 | 10.3 | -0.27 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.0 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-4 | 60.0 | 5.0 | 13.0 | 0.4 |
| follow_move+sharp_gap | early | <10k bets | 19-14 | 57.6 | 4.4 | 11.2 | 0.03 |
| money_level+money_moving | early | <10k bets | 23-18 | 56.1 | 1.1 | 1.1 | -0.78 |
| money_level+pin_value | early | <10k bets | 26-21 | 55.3 | 3.0 | 4.5 | -0.14 |
| money_level+sharp_gap | early | <10k bets | 118-71 | 62.4 | 8.3 | 13.8 | -0.14 |
| money_moving+pin_value | early | <10k bets | 9-8 | 52.9 | 3.7 | 0.4 | 0.06 |
| money_moving+sharp_gap | early | <10k bets | 21-19 | 52.5 | 4.8 | 3.9 | -0.49 |
| pin_value+sharp_gap | early | <10k bets | 28-30 | 48.3 | 1.6 | -3.1 | 0.36 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.4 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -28.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -28.7 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -8.7 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.3 | -31.4 | 0.26 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.1 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-16 | 44.8 | -3.4 | 0.7 | 0.75 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 6.9 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 6.7 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 37-24 | 60.7 | 9.1 | 21.4 | 0.31 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.4 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 28.6 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-6 | 45.5 | 7.7 | -4.3 | -1.1 |
| pre_move+sharp_gap | early | <10k bets | 36-60-1 | 37.5 | 1.8 | -6.8 | -0.19 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -7.5 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 46-28 | 62.2 | 1.9 | 4.5 | 0.47 |
| money_moving+pin_move | early | <10k bets | 6-7 | 46.2 | -10.4 | -19.9 | -0.19 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 4.7 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 1.5 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -28.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 9-13 | 40.9 | 10.5 | 21.2 | 0.02 |
| pin_rlm+sharp_gap | early | <10k bets | 9-13 | 40.9 | 10.5 | 21.2 | 0.02 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 1.9 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.3 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.0 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.1 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -6.2 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-14 | 22.2 | -13.6 | -39.4 | 1.09 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 15.5 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-7 | 36.4 | -1.0 | -13.6 | 0.56 |
| pin_rlm+pin_value | early | <10k bets | 1-4 | 20.0 | -8.7 | 6.0 | 1.34 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 71.3 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 66.7 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 71.3 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.8 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.8 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 2.1 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.8 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-15 | 42.3 | -11.5 | -18.5 | -0.15 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 22.9 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 6-5 | 54.5 | 22.4 | 59.8 | 0.57 |
| pin_move+pre_move | early | <10k bets | 6-5 | 54.5 | 22.4 | 59.8 | 0.57 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 26.7 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.3 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.2 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -56.2 | -100.0 | 0.0 |
| money_delta+money_moving | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+pin_value | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | <10k bets | 0-1 | 0.0 | -43.8 | -100.0 | -2.0 |
| money_level+pin_value | early | pin $10-50k | 11-8 | 57.9 | 4.6 | 9.3 | 0.06 |
| money_level+sharp_gap | early | pin $10-50k | 35-32 | 52.2 | -1.0 | -2.8 | -0.32 |
| pin_value+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -5.0 | -14.7 | 0.08 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.4 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-17 | 34.6 | 1.9 | -13.9 | -0.52 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 8.2 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 6.9 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 12-11 | 52.2 | -2.4 | 0.6 | 0.0 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.6 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-2 | 75.0 | 20.3 | 41.3 | 0.38 |
| follow_move+sharp_gap | early | pin $10-50k | 12-9 | 57.1 | 3.3 | 9.4 | 0.12 |
| money_level+money_moving | early | pin $10-50k | 6-8 | 42.9 | -12.9 | -22.9 | -0.29 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.0 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 11.4 | 22.4 | 0.16 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 42.8 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 14-14 | 50.0 | -7.8 | -12.9 | 0.1 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.3 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.2 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -2.8 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.6 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 12.0 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.1 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -6.2 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.2 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -2.1 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.3 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.4 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 25.8 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | -0.1 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 71.3 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 21.3 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-6 | 25.0 | -3.7 | -34.0 | 0.5 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-6 | 25.0 | -3.7 | -34.0 | 0.5 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-10 | 44.4 | -9.0 | -14.6 | -0.17 |
| pin_move+pin_value | early | pin $10-50k | 5-5 | 50.0 | -1.0 | -8.0 | 0.44 |
| pin_move+sharp_gap | early | pin $10-50k | 9-11 | 45.0 | -4.7 | -17.6 | -0.86 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -6.2 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 5.4 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.6 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.4 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-3 | 0.0 | -28.7 | -100.0 | -0.43 |
| pin_move+pre_move | early | pin $10-50k | 0-3 | 0.0 | -28.7 | -100.0 | -0.43 |
| pin_value+pre_move | early | pin $10-50k | 0-3 | 0.0 | -33.7 | -100.0 | 1.03 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.2 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -28.7 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.8 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.2 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -56.2 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.8 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.3 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.7 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.7 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -28.7 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -71.3 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -71.3 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 15-14 | 51.7 | -0.0 | -2.2 | -0.26 |
| money_level+sharp_gap | early | pin limit <$10k | 71-35 | 67.0 | 12.2 | 21.0 | -0.2 |
| pin_value+sharp_gap | early | pin limit <$10k | 19-20 | 48.7 | 3.7 | 0.4 | 0.49 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.5 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.7 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -28.7 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.0 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.5 | -57.4 | 0.06 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.6 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-11 | 42.1 | -4.6 | 5.3 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 28.6 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 4.9 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 14-10 | 58.3 | 3.8 | 4.1 | -1.22 |
| pin_move+sharp_gap | early | pin limit <$10k | 28-12 | 70.0 | 18.0 | 43.9 | 0.77 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.6 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -13.8 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 26.9 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-2 | 50.0 | 6.9 | -5.5 | -2.4 |
| pre_move+sharp_gap | early | pin limit <$10k | 23-36-1 | 39.0 | 2.2 | 0.1 | -0.08 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -11.2 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 9-13 | 40.9 | -7.0 | -23.6 | -0.97 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 7.7 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | 1.3 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.7 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 7-7 | 50.0 | 18.6 | 52.7 | -0.25 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 7-7 | 50.0 | 18.6 | 52.7 | -0.25 |
| money_moving+pin_value | early | pin limit <$10k | 4-6 | 40.0 | -5.5 | -24.6 | -0.2 |
| pin_value+pre_move | early | pin limit <$10k | 4-11 | 26.7 | -9.6 | -27.3 | 1.11 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 33.0 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-5 | 16.7 | -24.7 | -68.8 | 0.58 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.5 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-3 | 25.0 | -3.7 | 32.5 | 0.6 |
| money_level+pin_move | early | pin limit <$10k | 32-13 | 71.1 | 9.6 | 17.6 | 0.59 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 5.8 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -17.2 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.2 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 6-2 | 75.0 | 41.6 | 119.8 | 0.95 |
| pin_move+pre_move | early | pin limit <$10k | 6-2 | 75.0 | 41.6 | 119.8 | 0.95 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | 0.4 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.9 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.8 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.5 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -30.9 | -60.0 | -0.47 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 71.3 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 71.3 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_delta+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+pin_value | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | pin limit <$10k | 0-1 | 0.0 | -43.8 | -100.0 | -2.0 |
