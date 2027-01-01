# NFL scorecard

Generated 2027-01-01 17:00 UTC. 133 graded games (0 finished games had no final score and are not graded).

## Read this first: fit vs forward

**43 games before 2026-11-21 (fit) · 90 on or after it (forward).**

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
this sample ran **56.2% favourites** (n=130)
**51.9% overs** (n=133) and **72.0% moneyline favourites** (n=132) and **48.9% team-total overs** (n=266).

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

Games kicking off on or after 2026-11-21. Nothing in the engine was chosen using these. n=90 games.

## EARLY  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 7-11 | 38.9 | 49.1 | -10.2 | -4.51 | -25.1 | 0.33 | 38.9 | keep collecting (18/30) |
| pin_move | both | 54-51 | 51.4 | 51.3 | 0.2 | -1.6 | -1.5 | 0.61 | 47.6 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 9-11 | 45.0 | 34.2 | 10.8 | +6.45 | 32.3 | 0.35 | 50.0 | keep collecting (20/30) |
| pre_move | both | 30-50-1 | 37.5 | 37.6 | -0.1 | -3.67 | -4.5 | -0.16 | 40.7 | no edge shown yet |
| follow_move | both | 26-28-1 | 48.1 | 50.1 | -1.9 | -3.87 | -7.0 | -0.11 | 30.9 | no edge shown yet |
| rlm | both | 8-10 | 44.4 | 48.9 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | both | 150-117-2 | 56.2 | 55.5 | 0.7 | -9.18 | -3.4 | -0.11 | 39.4 | no edge shown yet |
| sharp_gap | both | 125-123-1 | 50.4 | 47.3 | 3.1 | +3.03 | 1.2 | 0.01 | 40.6 | no edge shown yet |
| money_moving | both | 29-31 | 48.3 | 49.4 | -1.1 | -3.97 | -6.6 | -0.56 | 33.3 | no edge shown yet |
| pin_value | both | 68-88 | 43.6 | 48.2 | -4.6 | -21.26 | -13.6 | 0.16 | 38.5 | DROP: below break-even |
| book_lag | both | 12-8 | 60.0 | 48.8 | 11.2 | +6.19 | 31.0 | -1.29 | 40.0 | keep collecting (20/30) |
| consensus_gap | both | 33-55-2 | 37.5 | 35.3 | 2.2 | +0.41 | 0.5 | 0.36 | 46.7 | no edge shown yet |
| consensus_gap+money_level | both | 11-8-1 | 57.9 | 44.8 | 13.1 | +2.8 | 14.0 | 0.55 | 45.0 | keep collecting (19/30) |
| consensus_gap+pin_value | both | 7-14 | 33.3 | 38.1 | -4.7 | -0.3 | -1.4 | 1.19 | 47.6 | keep collecting (21/30) |
| consensus_gap+sharp_gap | both | 23-36-1 | 39.0 | 34.9 | 4.0 | +1.59 | 2.6 | 0.15 | 45.0 | no edge shown yet |
| follow_move+rlm | both | 8-10 | 44.4 | 48.9 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 7-11 | 38.9 | 49.1 | -10.2 | -4.51 | -25.1 | 0.33 | 38.9 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | both | 16-21 | 43.2 | 50.5 | -7.3 | -6.87 | -18.6 | -0.05 | 40.5 | no edge shown yet |
| money_level+sharp_gap | both | 77-60 | 56.2 | 52.4 | 3.8 | +4.04 | 2.9 | -0.04 | 40.1 | no edge shown yet |
| pin_value+sharp_gap | both | 16-30 | 34.8 | 45.9 | -11.1 | -12.56 | -27.3 | 0.16 | 45.7 | DROP: below break-even |
| rlm+rlm_quiet | both | 7-9 | 43.8 | 48.9 | -5.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| money_level+pin_move | both | 34-26 | 56.7 | 57.1 | -0.5 | -3.04 | -5.1 | 0.33 | 45.0 | no edge shown yet |
| pre_move+sharp_gap | both | 30-50-1 | 37.5 | 37.6 | -0.1 | -3.67 | -4.5 | -0.16 | 40.7 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pre_move | both | 13-28-1 | 31.7 | 31.5 | 0.2 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| pin_value+pre_move | both | 3-13 | 18.8 | 38.0 | -19.2 | -7.0 | -43.7 | 0.23 | 50.0 | keep collecting (16/30) |
| follow_move+money_level | both | 14-12-1 | 53.8 | 51.1 | 2.8 | +1.08 | 4.0 | -0.26 | 33.3 | keep collecting (26/30) |
| follow_move+pin_move | both | 9-13 | 40.9 | 50.9 | -10.0 | -4.67 | -21.2 | -0.09 | 27.3 | keep collecting (22/30) |
| follow_move+sharp_gap | both | 10-10 | 50.0 | 50.9 | -0.9 | -0.7 | -3.5 | -0.05 | 45.0 | keep collecting (20/30) |
| pin_move+sharp_gap | both | 29-22 | 56.9 | 50.0 | 6.9 | +8.69 | 17.0 | 0.24 | 47.1 | no edge shown yet |
| book_lag+money_level | both | 6-4 | 60.0 | 53.1 | 6.9 | +1.1 | 11.0 | 0.01 | 40.0 | keep collecting (10/30) |
| book_lag+pin_move | both | 4-1 | 80.0 | 54.4 | 25.6 | +2.32 | 46.3 | -0.38 | 60.0 | keep collecting (5/30) |
| consensus_gap+follow_move | both | 1-2-1 | 33.3 | 51.7 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | both | 3-4 | 42.9 | 51.2 | -8.4 | -1.42 | -20.3 | 0.71 | 57.1 | keep collecting (7/30) |
| follow_move+rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 2-3 | 40.0 | 49.0 | -9.0 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | both | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | both | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| pin_move+pin_rlm | both | 7-4 | 63.6 | 36.4 | 27.2 | +8.45 | 76.8 | 0.57 | 63.6 | keep collecting (11/30) |
| pin_move+pre_move | both | 7-4 | 63.6 | 36.4 | 27.2 | +8.45 | 76.8 | 0.57 | 63.6 | keep collecting (11/30) |
| pin_rlm+pre_move | both | 9-11 | 45.0 | 34.2 | 10.8 | +6.45 | 32.3 | 0.35 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 9-11 | 45.0 | 34.2 | 10.8 | +6.45 | 32.3 | 0.35 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| consensus_gap+pin_rlm | both | 5-8 | 38.5 | 31.5 | 7.0 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | both | 1-4 | 20.0 | 31.5 | -11.5 | +0.3 | 6.0 | 0.6 | 40.0 | keep collecting (5/30) |
| book_lag+consensus_gap | both | 5-2 | 71.4 | 34.4 | 37.1 | +6.24 | 89.2 | 0.24 | 57.1 | keep collecting (7/30) |
| book_lag+pre_move | both | 5-0 | 100.0 | 35.5 | 64.5 | +5.85 | 117.0 | -2.82 | 20.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 8-3 | 72.7 | 44.4 | 28.4 | +5.5 | 50.0 | -1.33 | 27.3 | keep collecting (11/30) |
| book_lag+pin_value | both | 4-0 | 100.0 | 46.7 | 53.3 | +6.24 | 156.0 | 0.65 | 50.0 | keep collecting (4/30) |
| pin_move+pin_value | both | 10-14 | 41.7 | 46.6 | -4.9 | -0.45 | -1.9 | 0.78 | 50.0 | keep collecting (24/30) |
| consensus_gap+pin_move | both | 8-10 | 44.4 | 36.9 | 7.5 | +5.74 | 31.9 | 1.72 | 66.7 | keep collecting (18/30) |
| book_lag+money_moving | both | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | both | 14-16 | 46.7 | 52.0 | -5.4 | -4.15 | -13.8 | -0.82 | 36.7 | no edge shown yet |
| money_moving+sharp_gap | both | 15-17 | 46.9 | 47.4 | -0.5 | -1.62 | -5.1 | -0.59 | 40.6 | no edge shown yet |
| follow_move+money_moving | both | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| money_moving+pin_move | both | 5-7 | 41.7 | 55.3 | -13.6 | -3.54 | -29.5 | -0.04 | 41.7 | keep collecting (12/30) |
| money_moving+pin_value | both | 4-6 | 40.0 | 50.1 | -10.1 | -2.49 | -24.9 | -0.6 | 40.0 | keep collecting (10/30) |
| consensus_gap+money_moving | both | 3-4 | 42.9 | 36.8 | 6.1 | +0.48 | 6.9 | -1.67 | 42.9 | keep collecting (7/30) |
| money_moving+rlm | both | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | both | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_level+pre_move | both | 3-4 | 42.9 | 36.8 | 6.1 | -0.25 | -3.6 | -0.29 | 28.6 | keep collecting (7/30) |
| pin_move+rlm | both | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | both | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_moving+pre_move | both | 2-7 | 22.2 | 41.1 | -18.9 | -3.53 | -39.2 | 0.2 | 55.6 | keep collecting (9/30) |
| book_lag+pin_rlm | both | 1-0 | 100.0 | 31.5 | 68.5 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+rlm | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.51 | -20.7 | 0.41 | 41.2 | keep collecting (17/30) |
| rlm_quiet | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 24-20 | 54.5 | 52.5 | 2.0 | +2.04 | 4.6 | 1.22 | 61.4 | no edge shown yet |
| pin_move | spread | 15-17 | 46.9 | 50.5 | -3.7 | -3.3 | -10.3 | 0.14 | 31.2 | no edge shown yet |
| pin_move | total | 15-14 | 51.7 | 50.1 | 1.6 | -0.34 | -1.2 | 0.21 | 44.8 | keep collecting (29/30) |
| money_delta | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 6-11 | 35.3 | 31.5 | 3.8 | +3.72 | 21.9 | 0.24 | 41.2 | keep collecting (17/30) |
| pin_rlm | total | 3-0 | 100.0 | 49.6 | 50.4 | +2.73 | 91.0 | 1.0 | 100.0 | keep collecting (3/30) |
| pre_move | moneyline | 16-36-1 | 30.8 | 31.5 | -0.7 | -2.34 | -4.4 | -0.46 | 34.0 | no edge shown yet |
| pre_move | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.13 | -37.7 | -0.17 | 33.3 | keep collecting (3/30) |
| pre_move | total | 13-12 | 52.0 | 49.0 | 3.0 | -0.2 | -0.8 | 0.48 | 56.0 | keep collecting (25/30) |
| follow_move | spread | 26-27-1 | 49.1 | 50.1 | -1.0 | -2.87 | -5.3 | -0.09 | 31.5 | no edge shown yet |
| follow_move | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| rlm | spread | 8-10 | 44.4 | 48.9 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | keep collecting (18/30) |
| rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | keep collecting (4/30) |
| money_level | moneyline | 61-28-1 | 68.5 | 64.8 | 3.7 | -1.33 | -1.5 | -0.07 | 48.9 | no edge shown yet |
| money_level | spread | 44-44-1 | 50.0 | 50.8 | -0.8 | -4.47 | -5.0 | -0.02 | 32.6 | no edge shown yet |
| money_level | total | 45-45 | 50.0 | 50.9 | -0.9 | -3.38 | -3.8 | -0.26 | 36.7 | no edge shown yet |
| sharp_gap | moneyline | 35-47-1 | 42.7 | 41.4 | 1.3 | -2.52 | -3.0 | -0.3 | 38.6 | no edge shown yet |
| sharp_gap | spread | 40-39 | 50.6 | 50.3 | 0.3 | -3.2 | -4.1 | -0.04 | 35.4 | no edge shown yet |
| sharp_gap | total | 50-37 | 57.5 | 50.0 | 7.4 | +8.76 | 10.1 | 0.36 | 47.1 | no edge shown yet |
| money_moving | moneyline | 5-7 | 41.7 | 46.9 | -5.2 | -1.93 | -16.1 | -0.94 | 50.0 | keep collecting (12/30) |
| money_moving | spread | 16-12 | 57.1 | 49.9 | 7.3 | +2.66 | 9.5 | -0.23 | 32.1 | keep collecting (28/30) |
| money_moving | total | 8-12 | 40.0 | 50.2 | -10.2 | -4.71 | -23.5 | -0.8 | 25.0 | keep collecting (20/30) |
| pin_value | moneyline | 4-14 | 22.2 | 33.5 | -11.3 | -3.02 | -16.8 | 1.02 | 50.0 | keep collecting (18/30) |
| pin_value | spread | 14-14 | 50.0 | 50.7 | -0.7 | -1.74 | -6.2 | 0.12 | 32.1 | keep collecting (28/30) |
| pin_value | total | 15-23 | 39.5 | 49.8 | -10.4 | -9.64 | -25.4 | 0.03 | 42.1 | DROP: below break-even |
| pin_value | tt_away | 19-13 | 59.4 | 50.1 | 9.3 | +3.16 | 9.9 | 0.06 | 34.4 | no edge shown yet |
| pin_value | tt_home | 16-24 | 40.0 | 49.9 | -9.9 | -10.03 | -25.1 | 0.0 | 37.5 | DROP: below break-even |
| book_lag | moneyline | 7-5 | 58.3 | 46.9 | 11.4 | +4.81 | 40.1 | -2.28 | 41.7 | keep collecting (12/30) |
| book_lag | spread | 5-3 | 62.5 | 51.7 | 10.8 | +1.38 | 17.3 | 0.19 | 37.5 | keep collecting (8/30) |
| consensus_gap | moneyline | 24-48-1 | 33.3 | 32.0 | 1.4 | -0.19 | -0.3 | 0.39 | 45.2 | no edge shown yet |
| consensus_gap | spread | 9-7-1 | 56.2 | 50.4 | 5.8 | +0.6 | 3.5 | 0.24 | 52.9 | keep collecting (16/30) |
| consensus_gap+pin_value | moneyline | 3-11 | 21.4 | 31.5 | -10.0 | -0.7 | -5.0 | 1.53 | 50.0 | keep collecting (14/30) |
| consensus_gap+pre_move | moneyline | 13-28-1 | 31.7 | 31.5 | 0.2 | +0.22 | 0.5 | -0.15 | 38.1 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 16-32-1 | 33.3 | 31.5 | 1.9 | -0.32 | -0.6 | -0.01 | 38.8 | no edge shown yet |
| pin_value+pre_move | moneyline | 1-9 | 10.0 | 31.5 | -21.5 | -4.7 | -47.0 | 0.16 | 40.0 | keep collecting (10/30) |
| pin_value+sharp_gap | moneyline | 1-10 | 9.1 | 31.5 | -22.4 | -5.7 | -51.8 | -0.07 | 36.4 | keep collecting (11/30) |
| pre_move+sharp_gap | moneyline | 16-36-1 | 30.8 | 31.5 | -0.7 | -2.34 | -4.4 | -0.46 | 34.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 56.2 | 10.5 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 56.2 | 10.5 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| money_level+pin_move | moneyline | 16-7 | 69.6 | 66.9 | 2.6 | -0.53 | -2.3 | 1.07 | 60.9 | keep collecting (23/30) |
| consensus_gap+pin_rlm | moneyline | 5-8 | 38.5 | 31.5 | 7.0 | +3.92 | 30.2 | 0.38 | 46.2 | keep collecting (13/30) |
| pin_rlm+pin_value | moneyline | 1-4 | 20.0 | 31.5 | -11.5 | +0.3 | 6.0 | 0.6 | 40.0 | keep collecting (5/30) |
| pin_rlm+pre_move | moneyline | 6-11 | 35.3 | 31.5 | 3.8 | +3.72 | 21.9 | 0.24 | 41.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 6-11 | 35.3 | 31.5 | 3.8 | +3.72 | 21.9 | 0.24 | 41.2 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+consensus_gap | moneyline | 4-2 | 66.7 | 31.5 | 35.2 | +5.38 | 89.7 | -0.05 | 50.0 | keep collecting (6/30) |
| book_lag+pre_move | moneyline | 4-0 | 100.0 | 31.5 | 68.5 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | moneyline | 4-0 | 100.0 | 31.5 | 68.5 | +4.98 | 124.5 | -3.52 | 25.0 | keep collecting (4/30) |
| money_level+sharp_gap | moneyline | 20-11 | 64.5 | 57.8 | 6.7 | +1.22 | 3.9 | -0.37 | 41.9 | no edge shown yet |
| pin_move+sharp_gap | moneyline | 11-8 | 57.9 | 49.0 | 8.9 | +6.31 | 33.2 | 0.08 | 47.4 | keep collecting (19/30) |
| consensus_gap+pin_move | moneyline | 7-8 | 46.7 | 33.9 | 12.7 | +6.88 | 45.9 | 1.8 | 60.0 | keep collecting (15/30) |
| pin_move+pin_rlm | moneyline | 4-4 | 50.0 | 31.5 | 18.5 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| pin_move+pre_move | moneyline | 4-4 | 50.0 | 31.5 | 18.5 | +5.72 | 71.5 | 0.41 | 50.0 | keep collecting (8/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 31.5 | 68.5 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 4-4 | 50.0 | 36.1 | 13.9 | +0.86 | 10.8 | 1.0 | 37.5 | keep collecting (8/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 36.8 | 6.1 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| consensus_gap+money_moving | moneyline | 2-3 | 40.0 | 31.5 | 8.5 | +0.62 | 12.4 | -2.24 | 40.0 | keep collecting (5/30) |
| book_lag+pin_rlm | moneyline | 1-0 | 100.0 | 31.5 | 68.5 | +1.2 | 120.0 | -2.4 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | moneyline | 3-1 | 75.0 | 59.3 | 15.7 | +0.75 | 18.7 | -2.8 | 50.0 | keep collecting (4/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 68.5 | -1.9 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pre_move | moneyline | 2-3 | 40.0 | 31.5 | 8.5 | -0.12 | -2.4 | -0.5 | 20.0 | keep collecting (5/30) |
| money_moving+pre_move | moneyline | 1-3 | 25.0 | 31.5 | -6.5 | -0.4 | -10.0 | 0.57 | 50.0 | keep collecting (4/30) |
| money_moving+sharp_gap | moneyline | 2-3 | 40.0 | 31.5 | 8.5 | +0.62 | 12.4 | -2.08 | 40.0 | keep collecting (5/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 31.5 | -31.5 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | spread | 7-4-1 | 63.6 | 51.1 | 12.5 | +1.93 | 16.1 | 0.25 | 50.0 | keep collecting (11/30) |
| consensus_gap+pin_value | spread | 4-3 | 57.1 | 51.2 | 5.9 | +0.4 | 5.7 | 0.5 | 42.9 | keep collecting (7/30) |
| consensus_gap+sharp_gap | spread | 7-4 | 63.6 | 50.2 | 13.5 | +1.91 | 17.3 | 0.86 | 72.7 | keep collecting (11/30) |
| follow_move+rlm | spread | 8-10 | 44.4 | 48.9 | -4.4 | -2.59 | -14.4 | 0.33 | 38.9 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 7-10 | 41.2 | 49.1 | -7.9 | -3.51 | -20.7 | 0.41 | 41.2 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_level+pin_value | spread | 10-9 | 52.6 | 51.2 | 1.5 | -0.3 | -1.6 | 0.34 | 42.1 | keep collecting (19/30) |
| money_level+sharp_gap | spread | 29-28 | 50.9 | 50.8 | 0.1 | -1.91 | -3.4 | 0.01 | 36.8 | no edge shown yet |
| pin_value+sharp_gap | spread | 8-11 | 42.1 | 50.8 | -8.7 | -4.0 | -21.0 | 0.05 | 36.8 | keep collecting (19/30) |
| rlm+rlm_quiet | spread | 7-9 | 43.8 | 48.9 | -5.2 | -2.51 | -15.7 | 0.41 | 37.5 | keep collecting (16/30) |
| follow_move+money_level | spread | 14-12-1 | 53.8 | 51.1 | 2.8 | +1.08 | 4.0 | -0.26 | 33.3 | keep collecting (26/30) |
| follow_move+pin_move | spread | 9-13 | 40.9 | 50.9 | -10.0 | -4.67 | -21.2 | -0.09 | 27.3 | keep collecting (22/30) |
| follow_move+sharp_gap | spread | 10-10 | 50.0 | 50.9 | -0.9 | -0.7 | -3.5 | -0.05 | 45.0 | keep collecting (20/30) |
| money_level+pin_move | spread | 9-12 | 42.9 | 51.2 | -8.4 | -3.76 | -17.9 | -0.12 | 28.6 | keep collecting (21/30) |
| pin_move+sharp_gap | spread | 8-9 | 47.1 | 50.9 | -3.9 | -1.68 | -9.9 | -0.15 | 29.4 | keep collecting (17/30) |
| consensus_gap+follow_move | spread | 1-2-1 | 33.3 | 51.7 | -18.4 | -1.17 | -29.2 | -0.62 | 50.0 | keep collecting (3/30) |
| follow_move+pin_value | spread | 3-4 | 42.9 | 51.2 | -8.4 | -1.42 | -20.3 | 0.71 | 57.1 | keep collecting (7/30) |
| follow_move+rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+rlm_ratio | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 2-3 | 40.0 | 49.0 | -9.0 | -1.24 | -24.8 | 0.0 | 40.0 | keep collecting (5/30) |
| rlm_quiet+rlm_ratio | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.17 | -8.4 | 0.25 | 50.0 | keep collecting (2/30) |
| rlm_quiet+sharp_gap | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.17 | -38.9 | 0.17 | 33.3 | keep collecting (3/30) |
| rlm_ratio+sharp_gap | spread | 2-2 | 50.0 | 48.3 | 1.7 | -0.24 | -6.0 | 0.0 | 50.0 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| book_lag+money_level | spread | 4-3 | 57.1 | 51.7 | 5.4 | +0.47 | 6.7 | 0.29 | 42.9 | keep collecting (7/30) |
| book_lag+pin_move | spread | 2-0 | 100.0 | 51.7 | 48.3 | +1.73 | 86.6 | 2.0 | 100.0 | keep collecting (2/30) |
| book_lag+pin_value | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 1.17 | 66.7 | keep collecting (3/30) |
| book_lag+sharp_gap | spread | 4-3 | 57.1 | 51.7 | 5.4 | +0.52 | 7.4 | -0.07 | 28.6 | keep collecting (7/30) |
| pin_move+pin_value | spread | 3-5 | 37.5 | 51.3 | -13.8 | -2.4 | -30.0 | 1.0 | 62.5 | keep collecting (8/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 51.7 | -18.4 | -1.14 | -37.9 | 1.33 | 100.0 | keep collecting (3/30) |
| book_lag+money_moving | spread | 3-0 | 100.0 | 51.7 | 48.3 | +2.64 | 88.0 | 0.17 | 33.3 | keep collecting (3/30) |
| money_level+money_moving | spread | 6-8 | 42.9 | 50.7 | -7.9 | -2.5 | -17.9 | -0.04 | 42.9 | keep collecting (14/30) |
| money_moving+sharp_gap | spread | 8-6 | 57.1 | 50.2 | 6.9 | +1.25 | 8.9 | -0.18 | 42.9 | keep collecting (14/30) |
| follow_move+money_moving | spread | 5-3 | 62.5 | 50.4 | 12.1 | +1.65 | 20.6 | 0.0 | 50.0 | keep collecting (8/30) |
| book_lag+consensus_gap | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.86 | 86.2 | 2.0 | 100.0 | keep collecting (1/30) |
| consensus_gap+money_moving | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.14 | -6.9 | -0.25 | 50.0 | keep collecting (2/30) |
| money_moving+pin_move | spread | 3-3 | 50.0 | 51.1 | -1.1 | -0.27 | -4.5 | 0.17 | 33.3 | keep collecting (6/30) |
| money_moving+pin_value | spread | 3-2 | 60.0 | 50.3 | 9.7 | +0.64 | 12.8 | 0.0 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pre_move+sharp_gap | spread | 1-2 | 33.3 | 49.4 | -16.1 | -1.13 | -37.7 | -0.17 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+rlm | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| money_moving+rlm_quiet | spread | 2-0 | 100.0 | 48.3 | 51.7 | +1.83 | 91.6 | 0.75 | 100.0 | keep collecting (2/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 51.7 | 48.3 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.13 | -6.5 | 0.25 | 50.0 | keep collecting (2/30) |
| pin_move+rlm | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| pin_move+rlm_quiet | spread | 3-2 | 60.0 | 49.7 | 10.3 | +0.73 | 14.5 | 0.8 | 40.0 | keep collecting (5/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 48.3 | 1.7 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_moving+pre_move | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_move | total | 9-7 | 56.2 | 50.8 | 5.4 | +1.24 | 7.8 | -0.12 | 43.8 | keep collecting (16/30) |
| pre_move+sharp_gap | total | 13-12 | 52.0 | 49.0 | 3.0 | -0.2 | -0.8 | 0.48 | 56.0 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+sharp_gap | total | 28-21 | 57.1 | 50.9 | 6.3 | +4.73 | 9.7 | 0.1 | 42.9 | no edge shown yet |
| pin_value+pre_move | total | 2-3 | 40.0 | 48.9 | -8.9 | -1.3 | -25.9 | 0.6 | 80.0 | keep collecting (5/30) |
| pin_value+sharp_gap | total | 7-9 | 43.8 | 49.9 | -6.1 | -2.86 | -17.9 | 0.44 | 62.5 | keep collecting (16/30) |
| pin_move+pin_rlm | total | 3-0 | 100.0 | 49.6 | 50.4 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 3-0 | 100.0 | 49.6 | 50.4 | +2.73 | 91.0 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_move+sharp_gap | total | 10-5 | 66.7 | 50.2 | 16.4 | +4.06 | 27.1 | 0.87 | 66.7 | keep collecting (15/30) |
| pin_rlm+pre_move | total | 3-0 | 100.0 | 49.6 | 50.4 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 3-0 | 100.0 | 49.6 | 50.4 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pin_value | total | 4-5 | 44.4 | 50.1 | -5.7 | -1.44 | -15.9 | -0.11 | 22.2 | keep collecting (9/30) |
| money_level+pin_value | total | 6-11 | 35.3 | 50.8 | -15.6 | -5.57 | -32.8 | -0.35 | 41.2 | keep collecting (17/30) |
| money_level+money_moving | total | 5-7 | 41.7 | 51.1 | -9.4 | -2.4 | -20.0 | -1.08 | 25.0 | keep collecting (12/30) |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.4 | -50.4 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| money_moving+pin_value | total | 1-4 | 20.0 | 49.8 | -29.8 | -3.13 | -62.6 | -1.2 | 40.0 | keep collecting (5/30) |
| money_moving+sharp_gap | total | 5-8 | 38.5 | 50.4 | -12.0 | -3.49 | -26.8 | -0.46 | 38.5 | keep collecting (13/30) |
| money_moving+pre_move | total | 1-3 | 25.0 | 48.9 | -23.9 | -2.13 | -53.2 | -0.25 | 50.0 | keep collecting (4/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to follow_move alone, not independent confirmation |

## CLOSE  (fwd)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 41-49-2 | 45.6 | 43.2 | 2.3 | -1.61 | -1.7 |  |  | no edge shown yet |
| pin_move | both | 112-102-2 | 52.3 | 49.9 | 2.4 | -3.38 | -1.6 |  |  | no edge shown yet |
| money_delta | both | 49-53-2 | 48.0 | 45.3 | 2.8 | +2.14 | 2.1 |  |  | no edge shown yet |
| pin_rlm | both | 21-29 | 42.0 | 41.2 | 0.8 | -0.15 | -0.3 |  |  | no edge shown yet |
| pre_move | both | 5-3 | 62.5 | 45.0 | 17.5 | +1.42 | 17.8 |  |  | keep collecting (8/30) |
| follow_move | both | 176-156-4 | 53.0 | 51.0 | 2.0 | -4.03 | -1.2 |  |  | no edge shown yet |
| rlm | both | 44-53-2 | 45.4 | 43.5 | 1.9 | -2.85 | -2.9 |  |  | no edge shown yet |
| rlm_ratio | both | 18-26 | 40.9 | 42.1 | -1.2 | -6.42 | -14.6 |  |  | no edge shown yet |
| money_level | both | 147-118-4 | 55.5 | 55.0 | 0.5 | -11.25 | -4.2 |  |  | no edge shown yet |
| sharp_gap | both | 121-122-4 | 49.8 | 47.6 | 2.2 | -0.03 | -0.0 |  |  | no edge shown yet |
| money_moving | both | 120-130-4 | 48.0 | 50.1 | -2.1 | -15.27 | -6.0 |  |  | no edge shown yet |
| pin_value | both | 112-119-1 | 48.5 | 47.9 | 0.6 | -6.15 | -2.6 |  |  | no edge shown yet |
| book_lag | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | both | 34-56-2 | 37.8 | 35.2 | 2.5 | +3.16 | 3.4 |  |  | no edge shown yet |
| follow_move+money_level | both | 67-41-2 | 62.0 | 57.3 | 4.8 | +3.35 | 3.0 |  |  | no edge shown yet |
| follow_move+money_moving | both | 52-53-3 | 49.5 | 51.3 | -1.8 | -9.2 | -8.5 |  |  | no edge shown yet |
| money_level+money_moving | both | 65-58-1 | 52.8 | 55.0 | -2.2 | -7.68 | -6.2 |  |  | no edge shown yet |
| pin_value+sharp_gap | both | 19-28-1 | 40.4 | 43.6 | -3.2 | -4.59 | -9.6 |  |  | no edge shown yet |
| money_moving+pin_move | both | 52-50-1 | 51.0 | 49.9 | 1.1 | -5.73 | -5.6 |  |  | no edge shown yet |
| money_moving+sharp_gap | both | 81-84-2 | 49.1 | 48.4 | 0.7 | -0.17 | -0.1 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 60-55-2 | 52.2 | 48.1 | 4.1 | -0.93 | -0.8 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 12-19 | 38.7 | 32.7 | 6.1 | +1.52 | 4.9 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 10-18 | 35.7 | 31.5 | 4.3 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | both | 10-17 | 37.0 | 31.5 | 5.6 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 4-11 | 26.7 | 31.5 | -4.8 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | both | 15-34-1 | 30.6 | 33.0 | -2.4 | -5.28 | -10.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 44-53-2 | 45.4 | 43.5 | 1.9 | -2.85 | -2.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 41-49-2 | 45.6 | 43.2 | 2.3 | -1.61 | -1.7 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 18-26 | 40.9 | 42.1 | -1.2 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 59-53-3 | 52.7 | 49.1 | 3.6 | +0.48 | 0.4 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 41-48-2 | 46.1 | 43.1 | 2.9 | -0.61 | -0.7 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 18-26 | 40.9 | 42.1 | -1.2 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 26-32-1 | 44.8 | 44.3 | 0.5 | -4.85 | -8.2 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 15-22 | 40.5 | 41.3 | -0.7 | -5.18 | -14.0 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 23-27-1 | 46.0 | 43.9 | 2.1 | -2.61 | -5.1 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 18-26 | 40.9 | 42.1 | -1.2 | -6.42 | -14.6 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | both | 94-78-2 | 54.7 | 50.5 | 4.1 | +3.71 | 2.1 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 17-22 | 43.6 | 42.2 | 1.4 | -3.31 | -8.5 |  |  | no edge shown yet |
| money_moving+pin_rlm | both | 20-20 | 50.0 | 42.4 | 7.6 | +7.53 | 18.8 |  |  | no edge shown yet |
| money_moving+rlm | both | 22-28-2 | 44.0 | 44.6 | -0.6 | -5.08 | -9.8 |  |  | no edge shown yet |
| money_moving+rlm_quiet | both | 19-25-2 | 43.2 | 44.2 | -1.1 | -4.84 | -10.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 16-19 | 45.7 | 42.9 | 2.8 | -1.63 | -4.7 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 18-28 | 39.1 | 42.1 | -3.0 | -10.01 | -21.8 |  |  | no edge shown yet |
| pin_move+rlm | both | 37-43-1 | 46.2 | 43.9 | 2.4 | -1.77 | -2.2 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 34-39-1 | 46.6 | 43.6 | 3.0 | -0.53 | -0.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 16-22 | 42.1 | 42.5 | -0.4 | -5.76 | -15.2 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 17-22 | 43.6 | 42.2 | 1.4 | -3.31 | -8.5 |  |  | no edge shown yet |
| pin_rlm+rlm_quiet | both | 14-18 | 43.8 | 41.2 | 2.6 | -2.07 | -6.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 17-22 | 43.6 | 42.2 | 1.4 | -3.31 | -8.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 21-29 | 42.0 | 41.2 | 0.8 | -0.15 | -0.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_level+pin_move | both | 61-40-1 | 60.4 | 54.9 | 5.5 | +3.95 | 3.9 |  |  | no edge shown yet |
| money_level+sharp_gap | both | 66-55-3 | 54.5 | 52.5 | 2.1 | +2.11 | 1.7 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 10-23 | 30.3 | 33.2 | -2.9 | -5.25 | -15.9 |  |  | no edge shown yet |
| pin_move+pin_value | both | 22-28-1 | 44.0 | 45.4 | -1.4 | -4.48 | -8.8 |  |  | no edge shown yet |
| follow_move+money_delta | both | 19-24-1 | 44.2 | 45.6 | -1.4 | -5.61 | -12.7 |  |  | no edge shown yet |
| money_delta+pin_move | both | 22-23-1 | 48.9 | 45.7 | 3.2 | -1.82 | -4.0 |  |  | no edge shown yet |
| money_delta+rlm | both | 16-22-1 | 42.1 | 44.5 | -2.4 | -6.13 | -15.7 |  |  | no edge shown yet |
| money_delta+rlm_quiet | both | 13-20-1 | 39.4 | 44.2 | -4.8 | -6.89 | -20.3 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 38-36-1 | 51.4 | 44.2 | 7.2 | +9.29 | 12.4 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 8-11 | 42.1 | 31.5 | 10.6 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | both | 10-26 | 27.8 | 34.5 | -6.7 | -1.66 | -4.6 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | both | 5-14 | 26.3 | 31.5 | -5.1 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 36.2 | -1.8 | +1.95 | 6.1 |  |  | no edge shown yet |
| consensus_gap+pre_move | both | 0-3 | 0.0 | 31.5 | -31.5 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | both | 42-45-2 | 48.3 | 45.0 | 3.2 | +3.72 | 4.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 15-14 | 51.7 | 42.4 | 9.3 | +5.3 | 18.3 |  |  | keep collecting (29/30) |
| money_delta+pin_value | both | 7-11 | 38.9 | 43.4 | -4.5 | -0.46 | -2.6 |  |  | keep collecting (18/30) |
| money_delta+pre_move | both | 3-2 | 60.0 | 45.7 | 14.3 | +0.52 | 10.3 |  |  | keep collecting (5/30) |
| money_moving+pin_value | both | 19-29 | 39.6 | 44.8 | -5.2 | -2.83 | -5.9 |  |  | no edge shown yet |
| money_moving+pre_move | both | 4-2 | 66.7 | 46.7 | 19.9 | +1.46 | 24.3 |  |  | keep collecting (6/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 44.9 | 5.1 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pin_value | both | 5-10 | 33.3 | 37.4 | -4.1 | +0.97 | 6.5 |  |  | keep collecting (15/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 43.8 | -10.5 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_value+pre_move | both | 0-1 | 0.0 | 31.5 | -31.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pre_move+sharp_gap | both | 5-3 | 62.5 | 45.0 | 17.5 | +1.42 | 17.8 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | both | 24-27-1 | 47.1 | 50.2 | -3.1 | -5.73 | -11.0 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 11-13-1 | 45.8 | 42.8 | 3.0 | +0.12 | 0.5 |  |  | keep collecting (24/30) |
| follow_move+pin_value | both | 20-17-1 | 54.1 | 46.5 | 7.6 | +3.25 | 8.5 |  |  | no edge shown yet |
| pin_value+rlm | both | 7-8 | 46.7 | 40.9 | 5.7 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| pin_value+rlm_quiet | both | 7-8 | 46.7 | 40.9 | 5.7 | +0.85 | 5.7 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | both | 13-14 | 48.1 | 43.1 | 5.0 | -0.86 | -3.2 |  |  | keep collecting (27/30) |
| pin_value+rlm_ratio | both | 4-5 | 44.4 | 41.5 | 3.0 | -1.53 | -17.0 |  |  | keep collecting (9/30) |
| money_delta+money_level | both | 9-5 | 64.3 | 41.6 | 22.7 | +5.92 | 42.3 |  |  | keep collecting (14/30) |
| money_level+pin_rlm | both | 2-2 | 50.0 | 40.0 | 10.0 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| money_level+rlm | both | 2-2 | 50.0 | 40.0 | 10.0 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| money_level+rlm_ratio | both | 2-2 | 50.0 | 40.0 | 10.0 | -0.11 | -2.7 |  |  | keep collecting (4/30) |
| book_lag+money_level | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | both | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_level+pre_move | both | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 10-22 | 31.2 | 32.6 | -1.4 | -3.23 | -10.1 |  |  | no edge shown yet |
| rlm_quiet | spread | 11-17-2 | 39.3 | 49.1 | -9.9 | -6.44 | -21.5 |  |  | keep collecting (28/30) |
| rlm_quiet | total | 20-10 | 66.7 | 49.0 | 17.7 | +8.06 | 26.9 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | moneyline | 33-37 | 47.1 | 49.5 | -2.3 | -10.29 | -14.7 |  |  | no edge shown yet |
| pin_move | spread | 29-40-2 | 42.0 | 50.1 | -8.1 | -13.25 | -18.7 |  |  | DROP: below break-even |
| pin_move | total | 49-23 | 68.1 | 50.1 | 18.0 | +21.28 | 29.6 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 1-0 | 100.0 | 51.1 | 48.9 | +0.89 | 88.5 |  |  | keep collecting (1/30) |
| pin_move | tt_home | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta | moneyline | 11-19 | 36.7 | 36.4 | 0.3 | +1.55 | 5.2 |  |  | no edge shown yet |
| money_delta | spread | 18-18-2 | 50.0 | 48.9 | 1.1 | -1.59 | -4.2 |  |  | no edge shown yet |
| money_delta | total | 20-16 | 55.6 | 49.1 | 6.5 | +2.17 | 6.0 |  |  | no edge shown yet |
| pin_rlm | moneyline | 8-18 | 30.8 | 34.3 | -3.5 | -0.95 | -3.7 |  |  | keep collecting (26/30) |
| pin_rlm | spread | 4-8 | 33.3 | 48.6 | -15.2 | -4.19 | -34.9 |  |  | keep collecting (12/30) |
| pin_rlm | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pre_move | moneyline | 1-3 | 25.0 | 40.7 | -15.7 | -2.24 | -56.0 |  |  | keep collecting (4/30) |
| pre_move | spread | 3-0 | 100.0 | 49.4 | 50.6 | +2.74 | 91.3 |  |  | keep collecting (3/30) |
| pre_move | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move | moneyline | 45-40-1 | 52.9 | 53.7 | -0.8 | -6.72 | -7.8 |  |  | no edge shown yet |
| follow_move | spread | 31-37-3 | 45.6 | 50.2 | -4.6 | -8.18 | -11.5 |  |  | no edge shown yet |
| follow_move | total | 43-22 | 66.2 | 49.9 | 16.2 | +16.97 | 26.1 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 29-25 | 53.7 | 50.1 | 3.6 | +0.77 | 1.4 |  |  | no edge shown yet |
| follow_move | tt_home | 28-32 | 46.7 | 50.0 | -3.3 | -6.86 | -11.4 |  |  | no edge shown yet |
| rlm | moneyline | 11-24 | 31.4 | 33.6 | -2.2 | -4.21 | -12.0 |  |  | no edge shown yet |
| rlm | spread | 11-18-2 | 37.9 | 49.2 | -11.3 | -7.44 | -24.0 |  |  | keep collecting (29/30) |
| rlm | total | 22-11 | 66.7 | 49.0 | 17.7 | +8.8 | 26.7 |  |  | PROMOTE: beats break-even and its own base rate |
| rlm_ratio | moneyline | 5-14 | 26.3 | 33.4 | -7.1 | -6.11 | -32.2 |  |  | keep collecting (19/30) |
| rlm_ratio | spread | 3-8 | 27.3 | 48.6 | -21.3 | -5.19 | -47.2 |  |  | keep collecting (11/30) |
| rlm_ratio | total | 10-4 | 71.4 | 48.9 | 22.5 | +4.88 | 34.8 |  |  | keep collecting (14/30) |
| money_level | moneyline | 62-27-1 | 69.7 | 63.1 | 6.5 | +3.01 | 3.3 |  |  | no edge shown yet |
| money_level | spread | 38-48-3 | 44.2 | 50.8 | -6.6 | -13.96 | -15.7 |  |  | DROP: below break-even |
| money_level | total | 47-43 | 52.2 | 50.9 | 1.3 | -0.3 | -0.3 |  |  | no edge shown yet |
| sharp_gap | moneyline | 30-53-1 | 36.1 | 42.6 | -6.5 | -14.46 | -17.2 |  |  | no edge shown yet |
| sharp_gap | spread | 42-35-3 | 54.5 | 50.1 | 4.5 | +3.77 | 4.7 |  |  | no edge shown yet |
| sharp_gap | total | 49-34 | 59.0 | 50.2 | 8.9 | +10.66 | 12.8 |  |  | no edge shown yet |
| money_moving | moneyline | 39-44-1 | 47.0 | 50.7 | -3.7 | -2.92 | -3.5 |  |  | no edge shown yet |
| money_moving | spread | 35-47-3 | 42.7 | 49.6 | -6.9 | -14.82 | -17.4 |  |  | DROP: below break-even |
| money_moving | total | 46-39 | 54.1 | 50.1 | 4.0 | +2.47 | 2.9 |  |  | no edge shown yet |
| pin_value | moneyline | 7-20 | 25.9 | 31.5 | -5.5 | +1.67 | 6.2 |  |  | keep collecting (27/30) |
| pin_value | spread | 18-20-1 | 47.4 | 50.6 | -3.3 | -4.09 | -10.5 |  |  | no edge shown yet |
| pin_value | total | 21-20 | 51.2 | 50.1 | 1.1 | -1.58 | -3.9 |  |  | no edge shown yet |
| pin_value | tt_away | 33-28 | 54.1 | 50.0 | 4.1 | +0.6 | 1.0 |  |  | no edge shown yet |
| pin_value | tt_home | 33-31 | 51.6 | 49.9 | 1.7 | -2.74 | -4.3 |  |  | no edge shown yet |
| book_lag | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap | moneyline | 26-46-1 | 36.1 | 31.5 | 4.7 | +6.14 | 8.4 |  |  | no edge shown yet |
| consensus_gap | spread | 8-10-1 | 44.4 | 50.4 | -5.9 | -2.98 | -15.7 |  |  | keep collecting (18/30) |
| consensus_gap+follow_move | moneyline | 10-19 | 34.5 | 31.5 | 3.0 | -0.23 | -0.8 |  |  | keep collecting (29/30) |
| consensus_gap+rlm | moneyline | 10-18 | 35.7 | 31.5 | 4.3 | +0.77 | 2.7 |  |  | keep collecting (28/30) |
| consensus_gap+rlm_quiet | moneyline | 10-17 | 37.0 | 31.5 | 5.6 | +1.77 | 6.6 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 4-11 | 26.7 | 31.5 | -4.8 | -4.13 | -27.5 |  |  | keep collecting (15/30) |
| consensus_gap+sharp_gap | moneyline | 14-31 | 31.1 | 31.5 | -0.3 | -3.17 | -7.0 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 11-24 | 31.4 | 33.6 | -2.2 | -4.21 | -12.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 10-22 | 31.2 | 32.6 | -1.4 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | moneyline | 5-14 | 26.3 | 33.4 | -7.1 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | moneyline | 13-19-1 | 40.6 | 46.5 | -5.9 | -7.6 | -23.0 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 28-16-1 | 63.6 | 62.6 | 1.0 | +0.91 | 2.0 |  |  | no edge shown yet |
| rlm+rlm_quiet | moneyline | 10-22 | 31.2 | 32.6 | -1.4 | -3.23 | -10.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 5-14 | 26.3 | 33.4 | -7.1 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 5-15 | 25.0 | 35.2 | -10.2 | -7.11 | -35.5 |  |  | keep collecting (20/30) |
| rlm_quiet+rlm_ratio | moneyline | 4-12 | 25.0 | 31.5 | -6.5 | -5.13 | -32.1 |  |  | keep collecting (16/30) |
| rlm_quiet+sharp_gap | moneyline | 4-13 | 23.5 | 33.6 | -10.1 | -6.13 | -36.1 |  |  | keep collecting (17/30) |
| rlm_ratio+sharp_gap | moneyline | 5-14 | 26.3 | 33.4 | -7.1 | -6.11 | -32.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 9-21 | 30.0 | 31.5 | -1.5 | -4.14 | -13.8 |  |  | no edge shown yet |
| follow_move+pin_move | moneyline | 30-28 | 51.7 | 51.3 | 0.4 | -4.76 | -8.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 18-14-1 | 56.2 | 57.0 | -0.7 | -0.55 | -1.7 |  |  | no edge shown yet |
| money_moving+sharp_gap | moneyline | 22-36-1 | 37.9 | 45.5 | -7.6 | -5.84 | -9.9 |  |  | no edge shown yet |
| pin_move+rlm | moneyline | 9-19 | 32.1 | 34.1 | -2.0 | -3.42 | -12.2 |  |  | keep collecting (28/30) |
| pin_move+rlm_quiet | moneyline | 8-17 | 32.0 | 32.9 | -0.9 | -2.44 | -9.8 |  |  | keep collecting (25/30) |
| consensus_gap+money_delta | moneyline | 8-11 | 42.1 | 31.5 | 10.6 | +7.09 | 37.3 |  |  | keep collecting (19/30) |
| consensus_gap+money_moving | moneyline | 10-20 | 33.3 | 31.5 | 1.9 | +4.34 | 14.5 |  |  | no edge shown yet |
| consensus_gap+pin_rlm | moneyline | 5-14 | 26.3 | 31.5 | -5.1 | -1.83 | -9.6 |  |  | keep collecting (19/30) |
| consensus_gap+pin_value | moneyline | 6-18 | 25.0 | 31.5 | -6.5 | +0.57 | 2.4 |  |  | keep collecting (24/30) |
| consensus_gap+pre_move | moneyline | 0-3 | 0.0 | 31.5 | -31.5 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | moneyline | 11-17 | 39.3 | 36.8 | 2.5 | +3.55 | 12.7 |  |  | keep collecting (28/30) |
| money_delta+pin_move | moneyline | 4-11 | 26.7 | 38.9 | -12.2 | -6.12 | -40.8 |  |  | keep collecting (15/30) |
| money_delta+pin_rlm | moneyline | 5-10 | 33.3 | 36.4 | -3.1 | +0.18 | 1.2 |  |  | keep collecting (15/30) |
| money_delta+pin_value | moneyline | 1-5 | 16.7 | 31.5 | -14.8 | +0.3 | 5.0 |  |  | keep collecting (6/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 43.8 | -10.5 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_delta+sharp_gap | moneyline | 10-17 | 37.0 | 35.6 | 1.5 | +2.87 | 10.6 |  |  | keep collecting (27/30) |
| money_moving+pin_move | moneyline | 13-19 | 40.6 | 50.0 | -9.4 | -10.21 | -31.9 |  |  | no edge shown yet |
| money_moving+pin_rlm | moneyline | 7-12 | 36.8 | 35.4 | 1.5 | +3.73 | 19.6 |  |  | keep collecting (19/30) |
| money_moving+pin_value | moneyline | 3-11 | 21.4 | 31.5 | -10.0 | +1.2 | 8.6 |  |  | keep collecting (14/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 43.8 | -10.5 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pin_rlm | moneyline | 5-17 | 22.7 | 34.8 | -12.1 | -10.8 | -49.1 |  |  | keep collecting (22/30) |
| pin_move+pin_value | moneyline | 2-11 | 15.4 | 31.5 | -16.1 | -5.1 | -39.2 |  |  | keep collecting (13/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 43.8 | -10.5 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+sharp_gap | moneyline | 9-21 | 30.0 | 42.6 | -12.6 | -13.42 | -44.7 |  |  | DROP: below break-even |
| pin_rlm+pin_value | moneyline | 2-8 | 20.0 | 31.5 | -11.5 | +0.4 | 4.0 |  |  | keep collecting (10/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 43.8 | -10.5 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+sharp_gap | moneyline | 8-18 | 30.8 | 34.3 | -3.5 | -0.95 | -3.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+pre_move | moneyline | 0-1 | 0.0 | 31.5 | -31.5 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | moneyline | 2-15 | 11.8 | 31.5 | -19.7 | -6.6 | -38.8 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 1-3 | 25.0 | 40.7 | -15.7 | -2.24 | -56.0 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | moneyline | 32-13-1 | 71.1 | 66.1 | 5.0 | -0.52 | -1.1 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 19-21-1 | 47.5 | 53.7 | -6.2 | -7.31 | -17.8 |  |  | no edge shown yet |
| money_level+pin_move | moneyline | 21-8 | 72.4 | 64.7 | 7.7 | -0.26 | -0.9 |  |  | keep collecting (29/30) |
| consensus_gap+money_level | moneyline | 6-4 | 60.0 | 31.5 | 28.5 | +4.74 | 47.4 |  |  | keep collecting (10/30) |
| follow_move+pin_value | moneyline | 1-7 | 12.5 | 31.5 | -19.0 | -3.4 | -42.5 |  |  | keep collecting (8/30) |
| money_level+pin_value | moneyline | 1-1 | 50.0 | 31.5 | 18.5 | +0.12 | 6.0 |  |  | keep collecting (2/30) |
| pin_value+rlm | moneyline | 1-6 | 14.3 | 31.5 | -17.2 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | moneyline | 1-6 | 14.3 | 31.5 | -17.2 | -2.4 | -34.3 |  |  | keep collecting (7/30) |
| follow_move+pin_rlm | moneyline | 5-12 | 29.4 | 33.6 | -4.2 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| pin_move+rlm_ratio | moneyline | 4-12 | 25.0 | 33.8 | -8.8 | -6.56 | -41.0 |  |  | keep collecting (16/30) |
| pin_rlm+rlm | moneyline | 5-12 | 29.4 | 33.6 | -4.2 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| pin_rlm+rlm_quiet | moneyline | 4-10 | 28.6 | 31.5 | -2.9 | -3.13 | -22.4 |  |  | keep collecting (14/30) |
| pin_rlm+rlm_ratio | moneyline | 5-12 | 29.4 | 33.6 | -4.2 | -4.11 | -24.2 |  |  | keep collecting (17/30) |
| money_moving+rlm | moneyline | 4-13 | 23.5 | 35.8 | -12.3 | -6.43 | -37.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_quiet | moneyline | 3-11 | 21.4 | 34.1 | -12.7 | -5.45 | -38.9 |  |  | keep collecting (14/30) |
| money_moving+rlm_ratio | moneyline | 4-10 | 28.6 | 34.1 | -5.5 | -3.43 | -24.5 |  |  | keep collecting (14/30) |
| pin_value+rlm_ratio | moneyline | 0-4 | 0.0 | 31.5 | -31.5 | -4.0 | -100.0 |  |  | keep collecting (4/30) |
| follow_move+money_delta | moneyline | 4-11 | 26.7 | 38.9 | -12.2 | -6.2 | -41.3 |  |  | keep collecting (15/30) |
| money_delta+rlm | moneyline | 3-11 | 21.4 | 36.8 | -15.3 | -6.88 | -49.1 |  |  | keep collecting (14/30) |
| money_delta+rlm_ratio | moneyline | 3-8 | 27.3 | 34.8 | -7.6 | -3.88 | -35.3 |  |  | keep collecting (11/30) |
| money_delta+money_level | moneyline | 4-2 | 66.7 | 31.5 | 35.2 | +4.5 | 75.0 |  |  | keep collecting (6/30) |
| money_delta+rlm_quiet | moneyline | 2-9 | 18.2 | 34.8 | -16.6 | -5.9 | -53.6 |  |  | keep collecting (11/30) |
| money_level+pin_rlm | moneyline | 1-1 | 50.0 | 31.5 | 18.5 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm | moneyline | 1-1 | 50.0 | 31.5 | 18.5 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| money_level+rlm_ratio | moneyline | 1-1 | 50.0 | 31.5 | 18.5 | +0.02 | 1.0 |  |  | keep collecting (2/30) |
| follow_move+money_level | spread | 13-17-1 | 43.3 | 51.1 | -7.8 | -5.16 | -16.7 |  |  | no edge shown yet |
| follow_move+money_moving | spread | 12-23-2 | 34.3 | 49.9 | -15.6 | -11.77 | -31.8 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_level+money_moving | spread | 12-23 | 34.3 | 50.4 | -16.2 | -12.2 | -34.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_value+sharp_gap | spread | 8-5-1 | 61.5 | 51.2 | 10.3 | +2.07 | 14.8 |  |  | keep collecting (13/30) |
| follow_move+pin_move | spread | 24-30-2 | 44.4 | 50.3 | -5.8 | -7.8 | -13.9 |  |  | no edge shown yet |
| follow_move+pin_rlm | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| follow_move+rlm | spread | 11-18-2 | 37.9 | 49.2 | -11.3 | -7.44 | -24.0 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 11-17-2 | 39.3 | 49.1 | -9.9 | -6.44 | -21.5 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-8 | 27.3 | 48.6 | -21.3 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 19-20-2 | 48.7 | 50.2 | -1.5 | -2.36 | -5.7 |  |  | no edge shown yet |
| money_moving+pin_move | spread | 14-22-1 | 38.9 | 49.6 | -10.7 | -8.91 | -24.1 |  |  | DROP: below break-even |
| money_moving+pin_rlm | spread | 4-7 | 36.4 | 48.6 | -12.2 | -3.19 | -29.0 |  |  | keep collecting (11/30) |
| money_moving+rlm | spread | 5-13-2 | 27.8 | 49.2 | -21.5 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_quiet | spread | 5-13-2 | 27.8 | 49.0 | -21.3 | -8.23 | -41.2 |  |  | keep collecting (18/30) |
| money_moving+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 27-29-1 | 48.2 | 49.8 | -1.6 | -4.27 | -7.5 |  |  | no edge shown yet |
| pin_move+pin_rlm | spread | 4-8 | 33.3 | 48.6 | -15.2 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | spread | 9-16-1 | 36.0 | 49.4 | -13.4 | -7.48 | -28.8 |  |  | keep collecting (25/30) |
| pin_move+rlm_quiet | spread | 9-15-1 | 37.5 | 49.3 | -11.8 | -6.48 | -25.9 |  |  | keep collecting (24/30) |
| pin_move+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_move+sharp_gap | spread | 21-19-2 | 52.5 | 50.0 | 2.5 | +0.42 | 1.0 |  |  | no edge shown yet |
| pin_rlm+rlm | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 48.7 | -15.3 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| pin_rlm+sharp_gap | spread | 4-8 | 33.3 | 48.6 | -15.2 | -4.19 | -34.9 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_quiet | spread | 11-16-2 | 40.7 | 49.2 | -8.4 | -5.44 | -18.8 |  |  | keep collecting (27/30) |
| rlm+rlm_ratio | spread | 3-8 | 27.3 | 48.6 | -21.3 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-11-1 | 38.9 | 49.4 | -10.5 | -4.28 | -22.5 |  |  | keep collecting (18/30) |
| rlm_quiet+rlm_ratio | spread | 3-7 | 30.0 | 48.6 | -18.6 | -4.19 | -41.9 |  |  | keep collecting (10/30) |
| rlm_quiet+sharp_gap | spread | 7-9-1 | 43.8 | 49.4 | -5.6 | -2.28 | -13.4 |  |  | keep collecting (16/30) |
| rlm_ratio+sharp_gap | spread | 3-8 | 27.3 | 48.6 | -21.3 | -5.19 | -47.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | spread | 18-21-2 | 46.2 | 50.8 | -4.6 | -4.76 | -11.6 |  |  | no edge shown yet |
| pin_move+pin_value | spread | 5-11-1 | 31.2 | 50.6 | -19.4 | -6.59 | -38.7 |  |  | keep collecting (16/30) |
| money_level+pin_value | spread | 13-15-1 | 46.4 | 50.9 | -4.4 | -3.63 | -12.5 |  |  | keep collecting (28/30) |
| money_moving+pin_value | spread | 3-7 | 30.0 | 50.7 | -20.7 | -4.43 | -44.3 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 14-19-1 | 42.4 | 50.9 | -8.5 | -6.36 | -18.7 |  |  | no edge shown yet |
| consensus_gap+money_level | spread | 5-9-1 | 35.7 | 51.0 | -15.3 | -4.62 | -30.8 |  |  | keep collecting (14/30) |
| consensus_gap+money_moving | spread | 0-6 | 0.0 | 49.4 | -49.4 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| pre_move+sharp_gap | spread | 3-0 | 100.0 | 49.4 | 50.6 | +2.74 | 91.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+pin_value | spread | 5-3 | 62.5 | 50.4 | 12.1 | +1.38 | 17.2 |  |  | keep collecting (8/30) |
| consensus_gap+sharp_gap | spread | 1-3-1 | 25.0 | 50.9 | -25.9 | -2.11 | -42.1 |  |  | keep collecting (4/30) |
| money_delta+money_moving | spread | 16-17-2 | 48.5 | 48.9 | -0.4 | -2.37 | -6.8 |  |  | no edge shown yet |
| money_delta+sharp_gap | spread | 13-11-1 | 54.2 | 49.1 | 5.0 | +0.83 | 3.3 |  |  | keep collecting (24/30) |
| follow_move+money_delta | spread | 3-11-1 | 21.4 | 49.3 | -27.8 | -8.2 | -54.7 |  |  | keep collecting (14/30) |
| money_delta+pin_move | spread | 6-10-1 | 37.5 | 49.1 | -11.6 | -4.46 | -26.2 |  |  | keep collecting (16/30) |
| money_delta+rlm | spread | 2-9-1 | 18.2 | 49.2 | -31.0 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+rlm_quiet | spread | 2-9-1 | 18.2 | 48.9 | -30.7 | -7.1 | -59.1 |  |  | keep collecting (11/30) |
| money_delta+pin_rlm | spread | 3-4 | 42.9 | 48.8 | -5.9 | -1.1 | -15.7 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | spread | 2-5 | 28.6 | 48.8 | -20.2 | -3.1 | -44.2 |  |  | keep collecting (7/30) |
| follow_move+pin_value | spread | 5-5-1 | 50.0 | 51.7 | -1.7 | -0.59 | -5.3 |  |  | keep collecting (10/30) |
| consensus_gap+follow_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.75 | 87.8 |  |  | keep collecting (2/30) |
| consensus_gap+pin_move | spread | 1-2 | 33.3 | 50.6 | -17.2 | -1.11 | -36.9 |  |  | keep collecting (3/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| money_delta+money_level | spread | 3-3 | 50.0 | 48.9 | 1.1 | -0.4 | -6.7 |  |  | keep collecting (6/30) |
| book_lag+money_level | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_move | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| book_lag+pin_value | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| money_delta+pin_value | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_quiet | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 51.7 | -51.7 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pre_move | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_moving+pre_move | spread | 2-0 | 100.0 | 50.0 | 50.0 | +1.78 | 88.8 |  |  | keep collecting (2/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 48.3 | 51.7 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+pin_rlm | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 0-1 | 0.0 | 48.3 | -48.3 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_moving+pin_move | total | 25-9 | 73.5 | 50.1 | 23.5 | +13.39 | 39.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+sharp_gap | total | 32-19 | 62.7 | 50.2 | 12.5 | +9.94 | 19.5 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 30-15 | 66.7 | 50.1 | 16.5 | +12.07 | 26.8 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+money_level | total | 22-11 | 66.7 | 50.8 | 15.8 | +9.04 | 27.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_move | total | 39-19 | 67.2 | 50.0 | 17.2 | +16.39 | 28.3 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+sharp_gap | total | 27-14 | 65.9 | 49.9 | 15.9 | +10.43 | 25.4 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_move | total | 26-13 | 66.7 | 50.9 | 15.8 | +10.57 | 27.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+sharp_gap | total | 30-20 | 60.0 | 50.9 | 9.1 | +7.42 | 14.8 |  |  | no edge shown yet |
| follow_move+money_delta | total | 12-2 | 85.7 | 49.0 | 36.7 | +8.79 | 62.8 |  |  | keep collecting (14/30) |
| follow_move+rlm | total | 22-11 | 66.7 | 49.0 | 17.7 | +8.8 | 26.7 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 20-10 | 66.7 | 49.0 | 17.7 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| money_delta+pin_move | total | 12-2 | 85.7 | 49.0 | 36.7 | +8.76 | 62.6 |  |  | keep collecting (14/30) |
| money_delta+rlm | total | 11-2 | 84.6 | 48.9 | 35.7 | +7.84 | 60.3 |  |  | keep collecting (13/30) |
| money_delta+rlm_quiet | total | 9-2 | 81.8 | 48.9 | 32.9 | +6.1 | 55.5 |  |  | keep collecting (11/30) |
| money_delta+sharp_gap | total | 15-8 | 65.2 | 49.1 | 16.1 | +5.59 | 24.3 |  |  | keep collecting (23/30) |
| money_level+money_moving | total | 25-19 | 56.8 | 51.0 | 5.8 | +3.61 | 8.2 |  |  | no edge shown yet |
| pin_move+rlm | total | 19-8 | 70.4 | 49.0 | 21.4 | +9.13 | 33.8 |  |  | keep collecting (27/30) |
| pin_move+rlm_quiet | total | 17-7 | 70.8 | 49.0 | 21.9 | +8.39 | 35.0 |  |  | keep collecting (24/30) |
| rlm+rlm_quiet | total | 20-10 | 66.7 | 49.0 | 17.7 | +8.06 | 26.9 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+sharp_gap | total | 14-6 | 70.0 | 48.9 | 21.1 | +6.55 | 32.7 |  |  | keep collecting (20/30) |
| rlm_quiet+sharp_gap | total | 12-5 | 70.6 | 48.9 | 21.7 | +5.81 | 34.2 |  |  | keep collecting (17/30) |
| money_level+pin_value | total | 10-11 | 47.6 | 51.0 | -3.4 | -2.22 | -10.6 |  |  | keep collecting (21/30) |
| money_moving+pin_value | total | 13-11 | 54.2 | 50.2 | 4.0 | +0.4 | 1.6 |  |  | keep collecting (24/30) |
| pin_move+pin_value | total | 15-5 | 75.0 | 50.1 | 24.9 | +8.21 | 41.0 |  |  | keep collecting (20/30) |
| pin_value+sharp_gap | total | 9-8 | 52.9 | 49.9 | 3.0 | -0.07 | -0.4 |  |  | keep collecting (17/30) |
| follow_move+money_moving | total | 21-9 | 70.0 | 49.9 | 20.1 | +9.87 | 32.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_moving | total | 15-11 | 57.7 | 49.1 | 8.6 | +2.53 | 9.7 |  |  | keep collecting (26/30) |
| money_moving+rlm | total | 13-2 | 86.7 | 48.9 | 37.8 | +9.58 | 63.9 |  |  | keep collecting (15/30) |
| money_moving+rlm_quiet | total | 11-1 | 91.7 | 48.9 | 42.8 | +8.84 | 73.7 |  |  | keep collecting (12/30) |
| follow_move+pin_value | total | 12-5 | 70.6 | 50.1 | 20.5 | +5.59 | 32.9 |  |  | keep collecting (17/30) |
| pin_value+rlm | total | 6-1 | 85.7 | 48.9 | 36.8 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| pin_value+rlm_quiet | total | 6-1 | 85.7 | 48.9 | 36.8 | +4.25 | 60.7 |  |  | keep collecting (7/30) |
| money_delta+pin_value | total | 6-5 | 54.5 | 49.1 | 5.5 | +0.24 | 2.2 |  |  | keep collecting (11/30) |
| follow_move+pin_rlm | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+rlm_ratio | total | 10-4 | 71.4 | 48.9 | 22.5 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_moving+pin_rlm | total | 9-1 | 90.0 | 48.9 | 41.1 | +6.98 | 69.8 |  |  | keep collecting (10/30) |
| money_moving+rlm_ratio | total | 9-2 | 81.8 | 48.9 | 32.9 | +5.98 | 54.4 |  |  | keep collecting (11/30) |
| pin_move+pin_rlm | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | keep collecting (12/30) |
| pin_rlm+pin_value | total | 3-0 | 100.0 | 48.9 | 51.1 | +2.57 | 85.8 |  |  | keep collecting (3/30) |
| pin_rlm+rlm | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 7-2 | 77.8 | 48.9 | 28.9 | +4.24 | 47.2 |  |  | keep collecting (9/30) |
| pin_rlm+rlm_ratio | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 9-3 | 75.0 | 48.9 | 26.1 | +4.98 | 41.5 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm_ratio | total | 4-0 | 100.0 | 48.9 | 51.1 | +3.47 | 86.7 |  |  | keep collecting (4/30) |
| rlm+rlm_ratio | total | 10-4 | 71.4 | 48.9 | 22.5 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm_quiet+rlm_ratio | total | 8-3 | 72.7 | 48.9 | 23.8 | +4.14 | 37.6 |  |  | keep collecting (11/30) |
| rlm_ratio+sharp_gap | total | 10-4 | 71.4 | 48.9 | 22.5 | +4.88 | 34.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | total | 2-0 | 100.0 | 50.0 | 50.0 | +1.82 | 91.1 |  |  | keep collecting (2/30) |
| money_delta+pin_rlm | total | 7-0 | 100.0 | 48.9 | 51.1 | +6.22 | 88.9 |  |  | keep collecting (7/30) |
| money_delta+rlm_ratio | total | 8-1 | 88.9 | 48.9 | 40.0 | +6.11 | 67.9 |  |  | keep collecting (9/30) |
| money_level+pin_rlm | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_moving+pre_move | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| pre_move+sharp_gap | total | 1-0 | 100.0 | 48.9 | 51.1 | +0.93 | 92.6 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_move | tt_away | 1-0 | 100.0 | 51.1 | 48.9 | +0.89 | 88.5 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 51.1 | 48.9 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 0-1 | 0.0 | 51.1 | -51.1 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| follow_move+pin_value | tt_home | 1-0 | 100.0 | 48.9 | 51.1 | +0.8 | 80.0 |  |  | keep collecting (1/30) |
| pin_move+pin_value | tt_home | 0-1 | 0.0 | 48.9 | -48.9 | -1.0 | -100.0 |  |  | keep collecting (1/30) |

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
| pin_move | both | 68-66 | 50.7 | 53.2 | -2.4 | -7.17 | -5.4 | 0.7 | 49.3 | no edge shown yet |
| money_delta | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | both | 10-15 | 40.0 | 30.6 | 9.4 | +3.53 | 14.1 | 0.12 | 56.0 | keep collecting (25/30) |
| pre_move | both | 38-66-1 | 36.5 | 35.4 | 1.1 | -10.27 | -9.8 | -0.19 | 41.9 | no edge shown yet |
| follow_move | both | 39-41-1 | 48.8 | 50.9 | -2.2 | -5.42 | -6.7 | -0.09 | 28.4 | no edge shown yet |
| rlm | both | 9-16 | 36.0 | 46.2 | -10.2 | -7.75 | -31.0 | 0.26 | 36.0 | keep collecting (25/30) |
| rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | both | 220-150-2 | 59.5 | 57.3 | 2.1 | +8.33 | 2.2 | -0.18 | 35.8 | no edge shown yet |
| sharp_gap | both | 185-164-1 | 53.0 | 47.7 | 5.3 | +14.02 | 4.0 | 0.02 | 38.9 | no edge shown yet |
| money_moving | both | 44-40 | 52.4 | 49.8 | 2.6 | -0.59 | -0.7 | -0.41 | 33.3 | no edge shown yet |
| pin_value | both | 102-113 | 47.4 | 48.2 | -0.8 | -16.74 | -7.8 | 0.17 | 36.3 | no edge shown yet |
| book_lag | both | 14-11 | 56.0 | 48.7 | 7.3 | +5.14 | 20.6 | -0.88 | 48.0 | keep collecting (25/30) |
| consensus_gap | both | 50-86-2 | 36.8 | 33.8 | 2.9 | -12.18 | -8.8 | 0.28 | 48.6 | no edge shown yet |
| follow_move+rlm | both | 9-16 | 36.0 | 46.2 | -10.2 | -7.75 | -31.0 | 0.26 | 36.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 9-17 | 34.6 | 47.2 | -12.6 | -8.85 | -34.0 | 0.25 | 34.6 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 21-16 | 56.8 | 52.8 | 3.9 | +3.36 | 9.1 | 0.08 | 35.1 | no edge shown yet |
| rlm+rlm_quiet | both | 8-15 | 34.8 | 46.4 | -11.6 | -7.68 | -33.4 | 0.3 | 34.8 | keep collecting (23/30) |
| rlm+rlm_ratio | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 3-4 | 42.9 | 47.4 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | both | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | both | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | both | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+pin_value | both | 27-24 | 52.9 | 52.3 | 0.6 | -0.06 | -0.1 | -0.05 | 35.3 | no edge shown yet |
| money_level+sharp_gap | both | 123-80 | 60.6 | 54.2 | 6.4 | +20.42 | 10.1 | -0.1 | 35.5 | PROMOTE: beats break-even and its own base rate |
| pin_value+sharp_gap | both | 30-35 | 46.2 | 46.4 | -0.2 | -5.13 | -7.9 | 0.27 | 43.1 | no edge shown yet |
| consensus_gap+pin_value | both | 11-21 | 34.4 | 37.9 | -3.5 | -3.96 | -12.4 | 1.13 | 53.1 | no edge shown yet |
| money_level+pre_move | both | 5-8 | 38.5 | 38.8 | -0.3 | -2.47 | -19.0 | -0.89 | 23.1 | keep collecting (13/30) |
| pre_move+sharp_gap | both | 38-66-1 | 36.5 | 35.4 | 1.1 | -10.27 | -9.8 | -0.19 | 41.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+pin_value | both | 8-5 | 61.5 | 54.3 | 7.3 | +1.96 | 15.0 | 0.46 | 38.5 | keep collecting (13/30) |
| consensus_gap+follow_move | both | 2-3-1 | 40.0 | 50.5 | -10.5 | -1.35 | -22.4 | -0.33 | 50.0 | keep collecting (5/30) |
| consensus_gap+money_level | both | 18-9-1 | 66.7 | 47.2 | 19.5 | +7.12 | 25.4 | 0.09 | 46.4 | keep collecting (27/30) |
| consensus_gap+sharp_gap | both | 35-51-1 | 40.7 | 33.4 | 7.3 | -0.49 | -0.6 | 0.21 | 50.6 | no edge shown yet |
| follow_move+money_level | both | 24-18-1 | 57.1 | 54.4 | 2.8 | +4.03 | 9.4 | -0.21 | 30.2 | no edge shown yet |
| consensus_gap+pre_move | both | 17-38-1 | 30.9 | 28.0 | 2.9 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| follow_move+money_moving | both | 8-5 | 61.5 | 53.6 | 8.0 | +2.02 | 15.5 | -0.24 | 30.8 | keep collecting (13/30) |
| money_level+money_moving | both | 24-19 | 55.8 | 54.7 | 1.1 | +0.41 | 1.0 | -0.72 | 34.9 | no edge shown yet |
| money_moving+pin_value | both | 9-8 | 52.9 | 49.2 | 3.7 | +0.07 | 0.4 | 0.06 | 41.2 | keep collecting (17/30) |
| money_moving+sharp_gap | both | 22-20 | 52.4 | 47.6 | 4.8 | +1.53 | 3.6 | -0.44 | 38.1 | no edge shown yet |
| consensus_gap+rlm | both | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm_quiet | both | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_move+pin_value | both | 13-17 | 43.3 | 48.3 | -5.0 | -0.8 | -2.7 | 0.79 | 53.3 | no edge shown yet |
| consensus_gap+pin_move | both | 9-12 | 42.9 | 35.5 | 7.4 | +4.61 | 22.0 | 1.46 | 66.7 | keep collecting (21/30) |
| pin_move+sharp_gap | both | 38-25 | 60.3 | 51.6 | 8.7 | +12.9 | 20.5 | 0.35 | 49.2 | no edge shown yet |
| book_lag+consensus_gap | both | 7-4 | 63.6 | 34.6 | 29.1 | +6.19 | 56.3 | 0.68 | 72.7 | keep collecting (11/30) |
| money_level+pin_move | both | 47-29 | 61.8 | 60.5 | 1.4 | +2.52 | 3.3 | 0.56 | 47.4 | no edge shown yet |
| money_moving+pin_move | both | 6-7 | 46.2 | 56.6 | -10.5 | -2.59 | -19.9 | -0.19 | 38.5 | keep collecting (13/30) |
| consensus_gap+pin_rlm | both | 6-12 | 33.3 | 28.0 | 5.3 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | both | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| pin_rlm+pre_move | both | 10-15 | 40.0 | 30.6 | 9.4 | +3.53 | 14.1 | 0.12 | 56.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | both | 10-15 | 40.0 | 30.6 | 9.4 | +3.53 | 14.1 | 0.12 | 56.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| book_lag+money_level | both | 7-5 | 58.3 | 56.4 | 1.9 | +0.97 | 8.1 | -0.08 | 41.7 | keep collecting (12/30) |
| book_lag+money_moving | both | 4-1 | 80.0 | 50.5 | 29.5 | +2.72 | 54.4 | 0.08 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | both | 10-4 | 71.4 | 46.1 | 25.3 | +6.45 | 46.1 | -0.98 | 35.7 | keep collecting (14/30) |
| money_moving+rlm_quiet | both | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | both | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| pin_value+pre_move | both | 4-16 | 20.0 | 34.8 | -14.8 | -9.09 | -45.4 | 0.64 | 55.0 | keep collecting (20/30) |
| consensus_gap+money_moving | both | 5-5 | 50.0 | 34.0 | 16.0 | +1.43 | 14.3 | -0.38 | 60.0 | keep collecting (10/30) |
| money_moving+pre_move | both | 4-8 | 33.3 | 37.7 | -4.4 | -2.5 | -20.8 | 0.56 | 58.3 | keep collecting (12/30) |
| pin_rlm+pin_value | both | 1-5 | 16.7 | 28.0 | -11.4 | -0.7 | -11.7 | 0.8 | 50.0 | keep collecting (6/30) |
| book_lag+pin_rlm | both | 2-0 | 100.0 | 28.0 | 72.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | both | 6-0 | 100.0 | 32.7 | 67.3 | +6.93 | 115.5 | -2.03 | 33.3 | keep collecting (6/30) |
| money_moving+pin_rlm | both | 1-0 | 100.0 | 28.0 | 72.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| follow_move+pin_move | both | 11-16 | 40.7 | 53.9 | -13.1 | -5.81 | -21.5 | -0.07 | 25.9 | keep collecting (27/30) |
| money_moving+rlm | both | 2-1 | 66.7 | 43.8 | 22.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | both | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+pin_rlm | both | 7-5 | 58.3 | 33.4 | 25.0 | +7.45 | 62.1 | 0.61 | 66.7 | keep collecting (12/30) |
| pin_move+pre_move | both | 7-5 | 58.3 | 33.4 | 25.0 | +7.45 | 62.1 | 0.61 | 66.7 | keep collecting (12/30) |
| book_lag+pin_move | both | 5-1 | 83.3 | 56.7 | 26.6 | +3.19 | 53.1 | -0.15 | 66.7 | keep collecting (6/30) |
| book_lag+pin_value | both | 5-0 | 100.0 | 50.5 | 49.5 | +7.11 | 142.2 | 0.72 | 60.0 | keep collecting (5/30) |
| money_level+rlm | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | both | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | both | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | both | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| rlm_quiet | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm_quiet | spread | 9-15 | 37.5 | 47.9 | -10.4 | -6.85 | -28.5 | 0.29 | 33.3 | keep collecting (24/30) |
| rlm_quiet | total | 0-1 | 0.0 | 48.1 | -48.1 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| pin_move | moneyline | 31-26 | 54.4 | 55.8 | -1.4 | -0.9 | -1.6 | 1.33 | 61.4 | no edge shown yet |
| pin_move | spread | 19-20 | 48.7 | 52.4 | -3.6 | -2.62 | -6.7 | 0.09 | 30.8 | no edge shown yet |
| pin_move | total | 18-20 | 47.4 | 50.1 | -2.7 | -3.65 | -9.6 | 0.39 | 50.0 | no edge shown yet |
| money_delta | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | keep collecting (2/30) |
| pin_rlm | moneyline | 7-15 | 31.8 | 28.0 | 3.8 | +0.8 | 3.6 | 0.0 | 50.0 | keep collecting (22/30) |
| pin_rlm | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.73 | 91.0 | 1.0 | 100.0 | keep collecting (3/30) |
| pre_move | moneyline | 20-46-1 | 30.3 | 28.0 | 2.3 | -6.58 | -9.8 | -0.43 | 40.3 | no edge shown yet |
| pre_move | spread | 2-4 | 33.3 | 47.9 | -14.6 | -2.22 | -37.0 | -0.33 | 33.3 | keep collecting (6/30) |
| pre_move | total | 16-16 | 50.0 | 48.4 | 1.6 | -1.47 | -4.6 | 0.34 | 46.9 | no edge shown yet |
| follow_move | moneyline | 1-1 | 50.0 | 50.0 | 0.0 | -0.44 | -21.9 | -1.3 | 50.0 | keep collecting (2/30) |
| follow_move | spread | 38-38-1 | 50.0 | 51.0 | -1.0 | -2.98 | -3.9 | -0.01 | 28.6 | no edge shown yet |
| follow_move | total | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 | -2.0 | 0.0 | keep collecting (2/30) |
| rlm | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | keep collecting (24/30) |
| rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | keep collecting (6/30) |
| money_level | moneyline | 88-35-1 | 71.5 | 68.0 | 3.5 | +2.86 | 2.3 | -0.24 | 45.2 | no edge shown yet |
| money_level | spread | 68-54-1 | 55.7 | 52.6 | 3.1 | +7.67 | 6.2 | -0.04 | 28.5 | no edge shown yet |
| money_level | total | 64-61 | 51.2 | 51.4 | -0.2 | -2.21 | -1.8 | -0.25 | 33.6 | no edge shown yet |
| sharp_gap | moneyline | 52-63-1 | 45.2 | 41.4 | 3.8 | -5.58 | -4.8 | -0.14 | 42.2 | no edge shown yet |
| sharp_gap | spread | 62-52 | 54.4 | 51.4 | 3.0 | +3.85 | 3.4 | -0.01 | 32.5 | no edge shown yet |
| sharp_gap | total | 71-49 | 59.2 | 50.2 | 9.0 | +15.75 | 13.1 | 0.2 | 41.7 | no edge shown yet |
| money_moving | moneyline | 10-9 | 52.6 | 48.8 | 3.8 | -0.83 | -4.4 | -0.47 | 52.6 | keep collecting (19/30) |
| money_moving | spread | 21-17 | 55.3 | 50.0 | 5.3 | +2.25 | 5.9 | -0.17 | 31.6 | no edge shown yet |
| money_moving | total | 13-14 | 48.1 | 50.2 | -2.1 | -2.01 | -7.4 | -0.7 | 22.2 | keep collecting (27/30) |
| pin_value | moneyline | 4-20 | 16.7 | 29.9 | -13.2 | -9.02 | -37.6 | 1.19 | 58.3 | keep collecting (24/30) |
| pin_value | spread | 27-18 | 60.0 | 52.3 | 7.7 | +5.68 | 12.6 | 0.11 | 31.1 | no edge shown yet |
| pin_value | total | 21-29 | 42.0 | 49.8 | -7.8 | -10.24 | -20.5 | 0.02 | 36.0 | DROP: below break-even |
| pin_value | tt_away | 27-17 | 61.4 | 50.1 | 11.3 | +6.04 | 13.7 | 0.05 | 31.8 | no edge shown yet |
| pin_value | tt_home | 23-29 | 44.2 | 50.0 | -5.8 | -9.2 | -17.7 | -0.02 | 34.6 | no edge shown yet |
| book_lag | moneyline | 8-6 | 57.1 | 43.7 | 13.4 | +4.89 | 34.9 | -1.65 | 50.0 | keep collecting (14/30) |
| book_lag | spread | 6-5 | 54.5 | 55.0 | -0.5 | +0.25 | 2.3 | 0.09 | 45.5 | keep collecting (11/30) |
| consensus_gap | moneyline | 34-73-1 | 31.8 | 29.3 | 2.5 | -12.79 | -11.8 | 0.28 | 49.1 | no edge shown yet |
| consensus_gap | spread | 16-13-1 | 55.2 | 50.6 | 4.5 | +0.61 | 2.0 | 0.27 | 46.7 | keep collecting (29/30) |
| money_level+sharp_gap | moneyline | 32-14 | 69.6 | 61.5 | 8.1 | +3.56 | 7.7 | -0.42 | 39.1 | no edge shown yet |
| consensus_gap+pre_move | moneyline | 17-38-1 | 30.9 | 28.0 | 2.9 | -4.02 | -7.2 | -0.19 | 44.6 | no edge shown yet |
| consensus_gap+sharp_gap | moneyline | 24-46-1 | 34.3 | 29.3 | 5.0 | -4.82 | -6.8 | 0.09 | 46.5 | no edge shown yet |
| pre_move+sharp_gap | moneyline | 20-46-1 | 30.3 | 28.0 | 2.3 | -6.58 | -9.8 | -0.43 | 40.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| consensus_gap+follow_move | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| consensus_gap+rlm | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+rlm_quiet | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 0.5 | 100.0 | redundant -- identical record to rlm alone, not independent confirmation |
| consensus_gap+pin_move | moneyline | 7-10 | 41.2 | 30.6 | 10.6 | +4.88 | 28.7 | 1.51 | 58.8 | keep collecting (17/30) |
| money_level+money_moving | moneyline | 7-1 | 87.5 | 66.5 | 21.0 | +2.76 | 34.5 | -1.79 | 50.0 | keep collecting (8/30) |
| pin_move+sharp_gap | moneyline | 14-11 | 56.0 | 50.9 | 5.1 | +5.1 | 20.4 | 0.26 | 48.0 | keep collecting (25/30) |
| follow_move+money_level | moneyline | 1-0 | 100.0 | 72.0 | 28.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| follow_move+money_moving | moneyline | 1-0 | 100.0 | 72.0 | 28.0 | +0.56 | 56.2 | -3.1 | 0.0 | keep collecting (1/30) |
| consensus_gap+money_level | moneyline | 7-5 | 58.3 | 39.0 | 19.3 | +1.76 | 14.7 | -0.2 | 41.7 | keep collecting (12/30) |
| consensus_gap+pin_value | moneyline | 3-16 | 15.8 | 28.0 | -12.2 | -5.7 | -30.0 | 1.56 | 57.9 | keep collecting (19/30) |
| consensus_gap+pin_rlm | moneyline | 6-12 | 33.3 | 28.0 | 5.3 | +1.0 | 5.6 | 0.05 | 55.6 | keep collecting (18/30) |
| money_level+pin_rlm | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | -10.6 | 0.0 | keep collecting (1/30) |
| money_level+pre_move | moneyline | 2-4 | 33.3 | 28.0 | 5.3 | -1.12 | -18.7 | -2.18 | 16.7 | keep collecting (6/30) |
| pin_rlm+pre_move | moneyline | 7-15 | 31.8 | 28.0 | 3.8 | +0.8 | 3.6 | 0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | moneyline | 7-15 | 31.8 | 28.0 | 3.8 | +0.8 | 3.6 | 0.0 | 50.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+sharp_gap | moneyline | 4-4 | 50.0 | 33.5 | 16.5 | +1.09 | 13.7 | -0.89 | 50.0 | keep collecting (8/30) |
| pin_value+pre_move | moneyline | 1-12 | 7.7 | 28.0 | -20.3 | -7.7 | -59.2 | 0.82 | 53.8 | keep collecting (13/30) |
| pin_value+sharp_gap | moneyline | 1-13 | 7.1 | 28.0 | -20.9 | -8.7 | -62.1 | 0.59 | 50.0 | keep collecting (14/30) |
| consensus_gap+money_moving | moneyline | 3-4 | 42.9 | 28.0 | 14.8 | +0.7 | 10.0 | -0.61 | 57.1 | keep collecting (7/30) |
| money_moving+pin_value | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | 5.0 | 100.0 | keep collecting (1/30) |
| money_moving+pre_move | moneyline | 2-4 | 33.3 | 28.0 | 5.3 | -0.32 | -5.3 | 1.53 | 66.7 | keep collecting (6/30) |
| pin_rlm+pin_value | moneyline | 1-5 | 16.7 | 28.0 | -11.4 | -0.7 | -11.7 | 0.8 | 50.0 | keep collecting (6/30) |
| money_level+pin_move | moneyline | 23-9 | 71.9 | 70.6 | 1.3 | +0.53 | 1.7 | 1.43 | 62.5 | no edge shown yet |
| book_lag+consensus_gap | moneyline | 5-3 | 62.5 | 28.0 | 34.5 | +5.46 | 68.3 | 0.5 | 62.5 | keep collecting (8/30) |
| book_lag+money_moving | moneyline | 1-0 | 100.0 | 28.0 | 72.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| book_lag+pin_rlm | moneyline | 2-0 | 100.0 | 28.0 | 72.0 | +2.28 | 114.0 | -0.25 | 50.0 | keep collecting (2/30) |
| book_lag+pre_move | moneyline | 5-0 | 100.0 | 28.0 | 72.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| book_lag+sharp_gap | moneyline | 5-0 | 100.0 | 28.0 | 72.0 | +6.06 | 121.2 | -2.44 | 40.0 | keep collecting (5/30) |
| money_moving+pin_rlm | moneyline | 1-0 | 100.0 | 28.0 | 72.0 | +1.08 | 108.0 | 1.9 | 100.0 | keep collecting (1/30) |
| pin_move+pin_rlm | moneyline | 4-5 | 44.4 | 28.0 | 16.4 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| pin_move+pre_move | moneyline | 4-5 | 44.4 | 28.0 | 16.4 | +4.72 | 52.4 | 0.48 | 55.6 | keep collecting (9/30) |
| book_lag+money_level | moneyline | 2-1 | 66.7 | 57.3 | 9.3 | +0.62 | 20.8 | -0.63 | 33.3 | keep collecting (3/30) |
| book_lag+pin_move | moneyline | 2-1 | 66.7 | 57.3 | 9.3 | +0.58 | 19.5 | -1.97 | 33.3 | keep collecting (3/30) |
| book_lag+pin_value | moneyline | 1-0 | 100.0 | 28.0 | 72.0 | +3.6 | 360.0 | -0.9 | 0.0 | keep collecting (1/30) |
| pin_move+pin_value | moneyline | 3-4 | 42.9 | 34.3 | 8.5 | +3.38 | 48.4 | 1.69 | 71.4 | keep collecting (7/30) |
| money_moving+pin_move | moneyline | 2-1 | 66.7 | 72.0 | -5.3 | -0.27 | -9.1 | 0.5 | 66.7 | keep collecting (3/30) |
| money_level+pin_value | moneyline | 0-1 | 0.0 | 28.0 | -28.0 | -1.0 | -100.0 | -2.4 | 0.0 | keep collecting (1/30) |
| follow_move+rlm | spread | 9-15 | 37.5 | 46.9 | -9.4 | -6.75 | -28.1 | 0.25 | 33.3 | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 9-15 | 37.5 | 47.9 | -10.4 | -6.85 | -28.5 | 0.29 | 33.3 | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 21-16 | 56.8 | 52.8 | 3.9 | +3.36 | 9.1 | 0.08 | 35.1 | no edge shown yet |
| rlm+rlm_quiet | spread | 8-14 | 36.4 | 47.2 | -10.8 | -6.68 | -30.4 | 0.3 | 31.8 | keep collecting (22/30) |
| rlm+rlm_ratio | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 3-4 | 42.9 | 47.4 | -4.5 | -1.41 | -20.1 | 0.0 | 28.6 | keep collecting (7/30) |
| rlm_quiet+rlm_ratio | spread | 2-2 | 50.0 | 46.9 | 3.1 | -0.33 | -8.4 | 0.12 | 25.0 | keep collecting (4/30) |
| rlm_quiet+sharp_gap | spread | 2-3 | 40.0 | 48.8 | -8.8 | -1.33 | -26.7 | 0.1 | 20.0 | keep collecting (5/30) |
| rlm_ratio+sharp_gap | spread | 3-3 | 50.0 | 45.9 | 4.1 | -0.41 | -6.8 | 0.0 | 33.3 | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| consensus_gap+pin_value | spread | 8-5 | 61.5 | 52.4 | 9.2 | +1.74 | 13.4 | 0.5 | 46.2 | keep collecting (13/30) |
| money_level+sharp_gap | spread | 48-36 | 57.1 | 52.8 | 4.4 | +7.52 | 9.0 | 0.0 | 32.1 | no edge shown yet |
| follow_move+pin_value | spread | 8-5 | 61.5 | 54.3 | 7.3 | +1.96 | 15.0 | 0.46 | 38.5 | keep collecting (13/30) |
| pin_value+sharp_gap | spread | 17-11 | 60.7 | 52.6 | 8.1 | +3.94 | 14.1 | 0.09 | 35.7 | keep collecting (28/30) |
| consensus_gap+follow_move | spread | 2-2-1 | 50.0 | 56.2 | -6.2 | -0.35 | -6.9 | -0.5 | 40.0 | keep collecting (4/30) |
| consensus_gap+money_level | spread | 11-4-1 | 73.3 | 53.7 | 19.6 | +5.36 | 33.5 | 0.31 | 50.0 | keep collecting (15/30) |
| consensus_gap+sharp_gap | spread | 11-5 | 68.8 | 51.5 | 17.2 | +4.34 | 27.1 | 0.75 | 68.8 | keep collecting (16/30) |
| follow_move+money_level | spread | 23-17-1 | 57.5 | 54.0 | 3.5 | +4.46 | 10.9 | -0.07 | 31.7 | no edge shown yet |
| money_level+pin_value | spread | 18-10 | 64.3 | 54.0 | 10.3 | +5.81 | 20.7 | 0.29 | 39.3 | keep collecting (28/30) |
| follow_move+money_moving | spread | 7-5 | 58.3 | 52.1 | 6.3 | +1.46 | 12.2 | 0.0 | 33.3 | keep collecting (12/30) |
| money_level+money_moving | spread | 9-10 | 47.4 | 52.3 | -4.9 | -1.7 | -9.0 | -0.18 | 36.8 | keep collecting (19/30) |
| money_moving+pin_value | spread | 7-3 | 70.0 | 51.2 | 18.8 | +3.28 | 32.8 | 0.2 | 40.0 | keep collecting (10/30) |
| money_moving+sharp_gap | spread | 10-8 | 55.6 | 51.4 | 4.2 | +1.1 | 6.1 | -0.19 | 38.9 | keep collecting (18/30) |
| book_lag+consensus_gap | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.73 | 24.4 | 1.17 | 100.0 | keep collecting (3/30) |
| money_level+pre_move | spread | 2-2 | 50.0 | 46.9 | 3.1 | -0.22 | -5.5 | -0.38 | 25.0 | keep collecting (4/30) |
| pre_move+sharp_gap | spread | 2-4 | 33.3 | 47.9 | -14.6 | -2.22 | -37.0 | -0.33 | 33.3 | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_move | spread | 13-13 | 50.0 | 54.3 | -4.3 | -1.07 | -4.1 | -0.1 | 30.8 | keep collecting (26/30) |
| money_moving+pin_move | spread | 4-3 | 57.1 | 52.6 | 4.5 | +0.68 | 9.8 | -0.14 | 28.6 | keep collecting (7/30) |
| book_lag+money_level | spread | 5-4 | 55.6 | 56.2 | -0.6 | +0.34 | 3.8 | 0.11 | 44.4 | keep collecting (9/30) |
| book_lag+money_moving | spread | 3-1 | 75.0 | 56.2 | 18.8 | +1.64 | 41.0 | -0.38 | 25.0 | keep collecting (4/30) |
| book_lag+sharp_gap | spread | 5-4 | 55.6 | 56.2 | -0.6 | +0.39 | 4.3 | -0.17 | 33.3 | keep collecting (9/30) |
| money_moving+rlm_quiet | spread | 3-1 | 75.0 | 46.9 | 28.1 | +1.67 | 41.6 | 0.38 | 50.0 | keep collecting (4/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 | 0.0 | 0.0 | keep collecting (2/30) |
| follow_move+pin_move | spread | 11-16 | 40.7 | 53.9 | -13.1 | -5.81 | -21.5 | -0.07 | 25.9 | keep collecting (27/30) |
| pin_move+pin_value | spread | 5-6 | 45.5 | 55.0 | -9.6 | -1.62 | -14.7 | 0.91 | 63.6 | keep collecting (11/30) |
| pin_move+sharp_gap | spread | 11-9 | 55.0 | 53.7 | 1.3 | +1.05 | 5.3 | -0.03 | 35.0 | keep collecting (20/30) |
| money_moving+rlm | spread | 2-1 | 66.7 | 43.8 | 22.8 | +0.83 | 27.8 | 0.5 | 66.7 | keep collecting (3/30) |
| pin_move+rlm | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| pin_move+rlm_quiet | spread | 3-4 | 42.9 | 50.9 | -8.0 | -1.27 | -18.2 | 0.43 | 28.6 | keep collecting (7/30) |
| book_lag+pin_move | spread | 3-0 | 100.0 | 56.2 | 43.8 | +2.6 | 86.7 | 1.67 | 100.0 | keep collecting (3/30) |
| book_lag+pin_value | spread | 4-0 | 100.0 | 56.2 | 43.8 | +3.51 | 87.8 | 1.12 | 75.0 | keep collecting (4/30) |
| consensus_gap+pin_move | spread | 2-2 | 50.0 | 56.2 | -6.2 | -0.27 | -6.7 | 1.25 | 100.0 | keep collecting (4/30) |
| consensus_gap+money_moving | spread | 2-1 | 66.7 | 47.9 | 18.7 | +0.73 | 24.4 | 0.17 | 66.7 | keep collecting (3/30) |
| pin_value+pre_move | spread | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -1.0 | 0.0 | keep collecting (1/30) |
| book_lag+pre_move | spread | 1-0 | 100.0 | 56.2 | 43.8 | +0.87 | 87.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_level+rlm | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+rlm_ratio | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.93 | 92.6 | 0.5 | 100.0 | keep collecting (1/30) |
| money_moving+rlm_ratio | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 | 0.5 | 100.0 | keep collecting (1/30) |
| pin_value+rlm | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 | 0.0 | 0.0 | keep collecting (1/30) |
| money_delta+money_moving | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+pin_value | spread | 1-1 | 50.0 | 43.8 | 6.2 | -0.13 | -6.5 | -1.0 | 0.0 | redundant -- identical record to money_delta alone, not independent confirmation |
| money_delta+sharp_gap | spread | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | -2.0 | 0.0 | keep collecting (1/30) |
| money_moving+pre_move | spread | 0-1 | 0.0 | 43.8 | -43.8 | -1.0 | -100.0 | 0.5 | 100.0 | keep collecting (1/30) |
| money_level+pin_value | total | 9-13 | 40.9 | 51.4 | -10.5 | -4.86 | -22.1 | -0.36 | 31.8 | keep collecting (22/30) |
| money_level+sharp_gap | total | 43-30 | 58.9 | 51.4 | 7.5 | +9.34 | 12.8 | -0.01 | 37.0 | no edge shown yet |
| pin_value+sharp_gap | total | 12-11 | 52.2 | 49.9 | 2.3 | -0.38 | -1.6 | 0.3 | 47.8 | keep collecting (23/30) |
| money_level+pre_move | total | 1-2 | 33.3 | 49.4 | -16.0 | -1.13 | -37.7 | 1.0 | 33.3 | keep collecting (3/30) |
| pre_move+sharp_gap | total | 16-16 | 50.0 | 48.4 | 1.6 | -1.47 | -4.6 | 0.34 | 46.9 | redundant -- identical record to pre_move alone, not independent confirmation |
| pin_move+pin_value | total | 5-7 | 41.7 | 50.3 | -8.6 | -2.56 | -21.4 | 0.17 | 33.3 | keep collecting (12/30) |
| follow_move+money_level | total | 0-1 | 0.0 | 51.9 | -51.9 | -1.0 | -100.0 | -3.0 | 0.0 | keep collecting (1/30) |
| money_level+money_moving | total | 8-8 | 50.0 | 51.6 | -1.6 | -0.65 | -4.1 | -0.81 | 25.0 | keep collecting (16/30) |
| money_moving+sharp_gap | total | 8-8 | 50.0 | 50.5 | -0.5 | -0.66 | -4.1 | -0.5 | 31.2 | keep collecting (16/30) |
| money_moving+pin_value | total | 2-4 | 33.3 | 49.4 | -16.0 | -2.2 | -36.7 | -1.0 | 33.3 | keep collecting (6/30) |
| money_level+pin_move | total | 11-7 | 61.1 | 51.5 | 9.6 | +3.06 | 17.0 | -0.06 | 44.4 | keep collecting (18/30) |
| pin_move+sharp_gap | total | 13-5 | 72.2 | 50.4 | 21.8 | +6.75 | 37.5 | 0.89 | 66.7 | keep collecting (18/30) |
| money_moving+pre_move | total | 2-3 | 40.0 | 48.1 | -8.1 | -1.18 | -23.6 | -0.6 | 40.0 | keep collecting (5/30) |
| pin_value+pre_move | total | 3-3 | 50.0 | 48.1 | 1.9 | -0.39 | -6.5 | 0.5 | 66.7 | keep collecting (6/30) |
| pin_move+pin_rlm | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+pre_move | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.73 | 91.0 | 1.0 | 100.0 | keep collecting (3/30) |
| pin_rlm+pre_move | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 3-0 | 100.0 | 49.4 | 50.6 | +2.73 | 91.0 | 1.0 | 100.0 | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_moving+pin_move | total | 0-3 | 0.0 | 50.6 | -50.6 | -3.0 | -100.0 | -1.0 | 33.3 | keep collecting (3/30) |
| follow_move+rlm_quiet | total | 0-1 | 0.0 | 48.1 | -48.1 | -1.0 | -100.0 | -1.0 | 0.0 | redundant -- identical record to rlm_quiet alone, not independent confirmation |

## CLOSE  (pooled)

| signal | market | record | hit % | expected % | edge | units | ROI % | CLV avg | CLV + % | status |
|---|---|---|---|---|---|---|---|---|---|---|
| rlm_quiet | both | 47-77-2 | 37.9 | 40.5 | -2.6 | -23.19 | -18.4 |  |  | DROP: below break-even |
| pin_move | both | 151-136-2 | 52.6 | 50.2 | 2.5 | -6.79 | -2.3 |  |  | no edge shown yet |
| money_delta | both | 60-79-2 | 43.2 | 42.9 | 0.3 | -11.88 | -8.4 |  |  | no edge shown yet |
| pin_rlm | both | 26-39 | 40.0 | 38.1 | 1.9 | -5.23 | -8.0 |  |  | no edge shown yet |
| pre_move | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | keep collecting (19/30) |
| follow_move | both | 237-221-4 | 51.7 | 50.9 | 0.9 | -18.41 | -4.0 |  |  | no edge shown yet |
| rlm | both | 53-85-2 | 38.4 | 40.7 | -2.3 | -24.62 | -17.6 |  |  | DROP: below break-even |
| rlm_ratio | both | 24-40 | 37.5 | 39.1 | -1.6 | -13.59 | -21.2 |  |  | no edge shown yet |
| money_level | both | 230-161-4 | 58.8 | 57.0 | 1.8 | +5.91 | 1.5 |  |  | no edge shown yet |
| sharp_gap | both | 180-188-4 | 48.9 | 47.9 | 1.0 | -15.71 | -4.2 |  |  | no edge shown yet |
| money_moving | both | 159-188-4 | 45.8 | 48.9 | -3.0 | -39.89 | -11.4 |  |  | DROP: below break-even |
| pin_value | both | 173-164-1 | 51.3 | 48.2 | 3.2 | +1.34 | 0.4 |  |  | no edge shown yet |
| book_lag | both | 5-2 | 71.4 | 58.9 | 12.5 | +1.86 | 26.6 |  |  | keep collecting (7/30) |
| consensus_gap | both | 52-89-2 | 36.9 | 33.5 | 3.4 | -9.5 | -6.6 |  |  | no edge shown yet |
| follow_move+rlm | both | 53-85-2 | 38.4 | 40.7 | -2.3 | -24.62 | -17.6 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | both | 47-77-2 | 37.9 | 40.5 | -2.6 | -23.19 | -18.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | both | 24-40 | 37.5 | 39.1 | -1.6 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | both | 84-82-3 | 50.6 | 49.0 | 1.6 | -6.88 | -4.1 |  |  | no edge shown yet |
| money_level+pin_value | both | 40-33-1 | 54.8 | 52.2 | 2.6 | +2.14 | 2.9 |  |  | no edge shown yet |
| rlm+rlm_quiet | both | 47-75-2 | 38.5 | 40.3 | -1.8 | -21.19 | -17.1 |  |  | no edge shown yet |
| rlm+rlm_ratio | both | 24-40 | 37.5 | 39.1 | -1.6 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | both | 33-51-1 | 39.3 | 41.8 | -2.5 | -16.15 | -19.0 |  |  | no edge shown yet |
| rlm_quiet+rlm_ratio | both | 18-32 | 36.0 | 38.3 | -2.3 | -12.16 | -24.3 |  |  | no edge shown yet |
| rlm_quiet+sharp_gap | both | 27-41-1 | 39.7 | 41.4 | -1.7 | -12.72 | -18.4 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | both | 24-40 | 37.5 | 39.1 | -1.6 | -13.59 | -21.2 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_level+sharp_gap | both | 108-81-3 | 57.1 | 54.7 | 2.5 | +7.79 | 4.1 |  |  | no edge shown yet |
| consensus_gap+money_level | both | 18-14-1 | 56.2 | 45.6 | 10.7 | +4.98 | 15.1 |  |  | no edge shown yet |
| pre_move+sharp_gap | both | 8-11 | 42.1 | 43.4 | -1.3 | -1.96 | -10.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_level | both | 98-56-2 | 63.6 | 59.3 | 4.4 | +10.02 | 6.4 |  |  | no edge shown yet |
| book_lag+money_level | both | 2-2 | 50.0 | 64.1 | -14.1 | -0.6 | -15.0 |  |  | keep collecting (4/30) |
| consensus_gap+pre_move | both | 1-5 | 16.7 | 28.0 | -11.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | both | 24-49-1 | 32.9 | 31.6 | 1.2 | -9.12 | -12.3 |  |  | no edge shown yet |
| follow_move+pin_value | both | 32-24-1 | 57.1 | 47.9 | 9.3 | +6.52 | 11.4 |  |  | no edge shown yet |
| pin_value+rlm | both | 9-14 | 39.1 | 40.2 | -1.1 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+rlm_quiet | both | 9-14 | 39.1 | 40.2 | -1.1 | -3.41 | -14.8 |  |  | keep collecting (23/30) |
| pin_value+pre_move | both | 1-2 | 33.3 | 34.7 | -1.4 | -1.15 | -38.4 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | both | 36-40-1 | 47.4 | 44.8 | 2.6 | -2.23 | -2.9 |  |  | no edge shown yet |
| consensus_gap+follow_move | both | 18-34 | 34.6 | 31.1 | 3.5 | -6.14 | -11.8 |  |  | no edge shown yet |
| consensus_gap+rlm | both | 14-33 | 29.8 | 28.6 | 1.2 | -8.43 | -17.9 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | both | 12-31 | 27.9 | 28.7 | -0.8 | -9.33 | -21.7 |  |  | no edge shown yet |
| consensus_gap+pin_value | both | 14-28 | 33.3 | 33.3 | 0.1 | -2.48 | -5.9 |  |  | no edge shown yet |
| book_lag+consensus_gap | both | 3-0 | 100.0 | 52.1 | 47.9 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| book_lag+money_moving | both | 1-0 | 100.0 | 43.8 | 56.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | both | 2-1 | 66.7 | 52.1 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | both | 17-41 | 29.3 | 31.1 | -1.8 | -8.39 | -14.5 |  |  | no edge shown yet |
| money_moving+pin_value | both | 30-39 | 43.5 | 44.9 | -1.4 | -3.58 | -5.2 |  |  | no edge shown yet |
| money_moving+pre_move | both | 5-5 | 50.0 | 45.6 | 4.4 | -0.67 | -6.7 |  |  | keep collecting (10/30) |
| money_moving+sharp_gap | both | 108-123-2 | 46.8 | 47.5 | -0.8 | -14.74 | -6.3 |  |  | no edge shown yet |
| follow_move+money_moving | both | 69-82-3 | 45.7 | 49.9 | -4.2 | -23.17 | -15.0 |  |  | no edge shown yet |
| money_moving+rlm | both | 28-50-2 | 35.9 | 41.0 | -5.1 | -20.26 | -25.3 |  |  | DROP: below break-even |
| money_moving+rlm_quiet | both | 22-42-2 | 34.4 | 40.5 | -6.1 | -18.83 | -28.5 |  |  | DROP: below break-even |
| money_level+money_moving | both | 91-73-1 | 55.5 | 56.2 | -0.7 | -2.43 | -1.5 |  |  | no edge shown yet |
| money_level+pin_move | both | 87-50-1 | 63.5 | 57.4 | 6.2 | +11.69 | 8.5 |  |  | no edge shown yet |
| money_moving+pin_move | both | 72-73-1 | 49.7 | 49.0 | 0.7 | -12.1 | -8.3 |  |  | no edge shown yet |
| pin_move+pin_value | both | 34-38-1 | 47.2 | 45.9 | 1.3 | -4.21 | -5.8 |  |  | no edge shown yet |
| pin_move+sharp_gap | both | 81-76-2 | 51.6 | 48.0 | 3.6 | -4.18 | -2.6 |  |  | no edge shown yet |
| consensus_gap+pin_move | both | 15-31 | 32.6 | 31.2 | 1.4 | -7.77 | -16.9 |  |  | no edge shown yet |
| consensus_gap+money_delta | both | 12-16 | 42.9 | 28.0 | 14.8 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | both | 7-20 | 25.9 | 28.0 | -2.1 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | both | 7-17 | 29.2 | 28.0 | 1.1 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | both | 25-37-1 | 40.3 | 42.5 | -2.1 | -11.65 | -18.5 |  |  | no edge shown yet |
| follow_move+pin_rlm | both | 22-32 | 40.7 | 38.8 | 2.0 | -8.38 | -15.5 |  |  | no edge shown yet |
| money_delta+money_level | both | 12-10 | 54.5 | 40.1 | 14.4 | +4.16 | 18.9 |  |  | keep collecting (22/30) |
| money_delta+money_moving | both | 53-68-2 | 43.8 | 42.6 | 1.2 | -7.3 | -5.9 |  |  | no edge shown yet |
| money_delta+pin_rlm | both | 19-22 | 46.3 | 39.1 | 7.2 | +1.36 | 3.3 |  |  | no edge shown yet |
| money_delta+rlm | both | 21-33-1 | 38.9 | 41.3 | -2.4 | -11.18 | -20.3 |  |  | no edge shown yet |
| money_delta+rlm_ratio | both | 18-23 | 43.9 | 39.4 | 4.5 | -3.9 | -9.5 |  |  | no edge shown yet |
| money_delta+sharp_gap | both | 48-58-1 | 45.3 | 41.9 | 3.4 | -1.68 | -1.6 |  |  | no edge shown yet |
| money_level+pin_rlm | both | 2-5 | 28.6 | 39.4 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_level+rlm | both | 2-5 | 28.6 | 39.4 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_level+rlm_ratio | both | 2-5 | 28.6 | 39.4 | -10.9 | -3.11 | -44.4 |  |  | keep collecting (7/30) |
| money_moving+pin_rlm | both | 25-30 | 45.5 | 38.9 | 6.5 | +2.45 | 4.5 |  |  | no edge shown yet |
| money_moving+rlm_ratio | both | 22-31 | 41.5 | 39.2 | 2.3 | -6.8 | -12.8 |  |  | no edge shown yet |
| pin_rlm+rlm | both | 22-32 | 40.7 | 38.8 | 2.0 | -8.38 | -15.5 |  |  | no edge shown yet |
| pin_rlm+rlm_ratio | both | 22-32 | 40.7 | 38.8 | 2.0 | -8.38 | -15.5 |  |  | no edge shown yet |
| pin_rlm+sharp_gap | both | 26-39 | 40.0 | 38.1 | 1.9 | -5.23 | -8.0 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_move | both | 126-106-2 | 54.3 | 50.9 | 3.4 | +0.06 | 0.0 |  |  | no edge shown yet |
| pin_move+rlm_quiet | both | 39-57-1 | 40.6 | 41.3 | -0.7 | -12.98 | -13.4 |  |  | no edge shown yet |
| money_delta+pin_move | both | 28-34-1 | 45.2 | 43.4 | 1.7 | -6.93 | -11.0 |  |  | no edge shown yet |
| money_delta+pin_value | both | 8-16 | 33.3 | 41.9 | -8.6 | -4.63 | -19.3 |  |  | keep collecting (24/30) |
| money_delta+rlm_quiet | both | 15-26-1 | 36.6 | 40.7 | -4.1 | -10.75 | -25.6 |  |  | no edge shown yet |
| pin_move+pin_rlm | both | 23-36 | 39.0 | 39.1 | -0.2 | -13.08 | -22.2 |  |  | no edge shown yet |
| pin_move+rlm | both | 44-63-1 | 41.1 | 41.7 | -0.6 | -14.31 | -13.3 |  |  | no edge shown yet |
| pin_move+rlm_ratio | both | 21-30 | 41.2 | 39.4 | 1.8 | -8.83 | -17.3 |  |  | no edge shown yet |
| pin_rlm+pin_value | both | 6-13 | 31.6 | 35.6 | -4.1 | -1.16 | -6.1 |  |  | keep collecting (19/30) |
| pin_rlm+rlm_quiet | both | 17-25 | 40.5 | 37.5 | 3.0 | -6.05 | -14.4 |  |  | no edge shown yet |
| pin_value+rlm_ratio | both | 5-8 | 38.5 | 39.5 | -1.0 | -3.66 | -28.2 |  |  | keep collecting (13/30) |
| money_delta+pre_move | both | 4-4 | 50.0 | 43.9 | 6.1 | -0.61 | -7.7 |  |  | keep collecting (8/30) |
| money_level+pre_move | both | 2-1 | 66.7 | 43.8 | 22.8 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | both | 2-2 | 50.0 | 43.0 | 7.0 | -0.41 | -10.2 |  |  | keep collecting (4/30) |
| pin_rlm+pre_move | both | 1-2 | 33.3 | 42.7 | -9.3 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| book_lag+pin_move | both | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| rlm_quiet | moneyline | 12-37 | 24.5 | 28.9 | -4.4 | -15.33 | -31.3 |  |  | no edge shown yet |
| rlm_quiet | spread | 12-26-2 | 31.6 | 47.7 | -16.2 | -14.57 | -36.4 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm_quiet | total | 23-14 | 62.2 | 48.3 | 13.8 | +6.71 | 18.1 |  |  | no edge shown yet |
| pin_move | moneyline | 48-48 | 50.0 | 49.5 | 0.5 | -12.37 | -12.9 |  |  | no edge shown yet |
| pin_move | spread | 37-50-2 | 42.5 | 50.8 | -8.2 | -16.0 | -18.0 |  |  | DROP: below break-even |
| pin_move | total | 63-36 | 63.6 | 50.2 | 13.5 | +20.98 | 21.2 |  |  | PROMOTE: beats break-even and its own base rate |
| pin_move | tt_away | 2-0 | 100.0 | 51.1 | 48.9 | +1.73 | 86.6 |  |  | keep collecting (2/30) |
| pin_move | tt_home | 1-2 | 33.3 | 50.4 | -17.0 | -1.11 | -37.2 |  |  | keep collecting (3/30) |
| money_delta | moneyline | 15-24 | 38.5 | 32.5 | 5.9 | +2.15 | 5.5 |  |  | no edge shown yet |
| money_delta | spread | 21-32-2 | 39.6 | 45.5 | -5.8 | -12.88 | -23.4 |  |  | DROP: below break-even |
| money_delta | total | 24-23 | 51.1 | 48.5 | 2.5 | -1.15 | -2.4 |  |  | no edge shown yet |
| pin_rlm | moneyline | 10-25 | 28.6 | 30.5 | -2.0 | -5.71 | -16.3 |  |  | no edge shown yet |
| pin_rlm | spread | 4-10 | 28.6 | 45.6 | -17.0 | -6.19 | -44.2 |  |  | keep collecting (14/30) |
| pin_rlm | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pre_move | moneyline | 2-6 | 25.0 | 39.0 | -14.0 | -2.34 | -29.3 |  |  | keep collecting (8/30) |
| pre_move | spread | 4-3 | 57.1 | 45.6 | 11.5 | +0.61 | 8.7 |  |  | keep collecting (7/30) |
| pre_move | total | 2-2 | 50.0 | 48.1 | 1.9 | -0.23 | -5.7 |  |  | keep collecting (4/30) |
| follow_move | moneyline | 62-58-1 | 51.7 | 52.2 | -0.5 | -13.85 | -11.4 |  |  | no edge shown yet |
| follow_move | spread | 47-58-3 | 44.8 | 51.2 | -6.5 | -14.51 | -13.4 |  |  | no edge shown yet |
| follow_move | total | 53-31 | 63.1 | 49.9 | 13.2 | +17.12 | 20.4 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move | tt_away | 38-32 | 54.3 | 50.2 | 4.1 | +1.73 | 2.5 |  |  | no edge shown yet |
| follow_move | tt_home | 37-42 | 46.8 | 50.0 | -3.2 | -8.9 | -11.3 |  |  | no edge shown yet |
| rlm | moneyline | 15-40 | 27.3 | 29.6 | -2.4 | -14.41 | -26.2 |  |  | no edge shown yet |
| rlm | spread | 12-29-2 | 29.3 | 47.7 | -18.5 | -17.57 | -40.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| rlm | total | 26-16 | 61.9 | 48.3 | 13.6 | +7.36 | 17.5 |  |  | no edge shown yet |
| rlm_ratio | moneyline | 8-21 | 27.6 | 29.5 | -2.0 | -8.97 | -30.9 |  |  | keep collecting (29/30) |
| rlm_ratio | spread | 3-14 | 17.6 | 46.0 | -28.4 | -11.19 | -65.8 |  |  | keep collecting (17/30) |
| rlm_ratio | total | 13-5 | 72.2 | 48.1 | 24.1 | +6.57 | 36.5 |  |  | keep collecting (18/30) |
| money_level | moneyline | 97-34-1 | 74.0 | 66.6 | 7.4 | +12.38 | 9.4 |  |  | no edge shown yet |
| money_level | spread | 63-65-3 | 49.2 | 52.7 | -3.5 | -8.34 | -6.4 |  |  | no edge shown yet |
| money_level | total | 70-62 | 53.0 | 51.6 | 1.4 | +1.86 | 1.4 |  |  | no edge shown yet |
| sharp_gap | moneyline | 51-72-1 | 41.5 | 44.1 | -2.6 | -17.25 | -13.9 |  |  | no edge shown yet |
| sharp_gap | spread | 59-60-3 | 49.6 | 49.4 | 0.1 | -6.14 | -5.0 |  |  | no edge shown yet |
| sharp_gap | total | 70-56 | 55.6 | 50.3 | 5.3 | +7.68 | 6.1 |  |  | no edge shown yet |
| money_moving | moneyline | 53-63-1 | 45.7 | 48.1 | -2.4 | -11.13 | -9.5 |  |  | no edge shown yet |
| money_moving | spread | 45-68-3 | 39.8 | 48.3 | -8.5 | -26.91 | -23.2 |  |  | DROP: below break-even |
| money_moving | total | 61-57 | 51.7 | 50.2 | 1.5 | -1.85 | -1.6 |  |  | no edge shown yet |
| pin_value | moneyline | 9-27 | 25.0 | 29.3 | -4.3 | -3.92 | -10.9 |  |  | no edge shown yet |
| pin_value | spread | 34-23-1 | 59.6 | 52.3 | 7.4 | +6.85 | 11.8 |  |  | no edge shown yet |
| pin_value | total | 33-31 | 51.6 | 50.1 | 1.4 | -2.09 | -3.3 |  |  | no edge shown yet |
| pin_value | tt_away | 47-40 | 54.0 | 50.0 | 4.1 | +0.74 | 0.9 |  |  | no edge shown yet |
| pin_value | tt_home | 50-43 | 53.8 | 50.0 | 3.8 | -0.24 | -0.3 |  |  | no edge shown yet |
| book_lag | moneyline | 1-1 | 50.0 | 72.0 | -22.0 | -0.43 | -21.6 |  |  | keep collecting (2/30) |
| book_lag | spread | 4-1 | 80.0 | 53.7 | 26.3 | +2.29 | 45.9 |  |  | keep collecting (5/30) |
| consensus_gap | moneyline | 39-76-1 | 33.9 | 29.6 | 4.4 | -7.65 | -6.6 |  |  | no edge shown yet |
| consensus_gap | spread | 13-13-1 | 50.0 | 50.9 | -0.9 | -1.85 | -6.9 |  |  | keep collecting (26/30) |
| consensus_gap+money_level | moneyline | 12-5 | 70.6 | 38.4 | 32.2 | +8.76 | 51.5 |  |  | keep collecting (17/30) |
| pre_move+sharp_gap | moneyline | 2-6 | 25.0 | 39.0 | -14.0 | -2.34 | -29.3 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| book_lag+money_level | moneyline | 1-1 | 50.0 | 72.0 | -22.0 | -0.43 | -21.6 |  |  | redundant -- identical record to book_lag alone, not independent confirmation |
| consensus_gap+pre_move | moneyline | 1-5 | 16.7 | 28.0 | -11.4 | -2.1 | -35.0 |  |  | keep collecting (6/30) |
| consensus_gap+sharp_gap | moneyline | 22-45 | 32.8 | 30.0 | 2.8 | -6.85 | -10.2 |  |  | no edge shown yet |
| money_level+sharp_gap | moneyline | 35-18-1 | 66.0 | 62.0 | 4.0 | +4.62 | 8.6 |  |  | no edge shown yet |
| consensus_gap+follow_move | moneyline | 16-33 | 32.7 | 29.8 | 2.8 | -6.89 | -14.1 |  |  | no edge shown yet |
| consensus_gap+rlm | moneyline | 14-32 | 30.4 | 28.0 | 2.4 | -7.43 | -16.2 |  |  | no edge shown yet |
| consensus_gap+rlm_quiet | moneyline | 12-30 | 28.6 | 28.0 | 0.5 | -8.33 | -19.8 |  |  | no edge shown yet |
| follow_move+rlm | moneyline | 15-40 | 27.3 | 29.6 | -2.4 | -14.41 | -26.2 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | moneyline | 12-37 | 24.5 | 28.9 | -4.4 | -15.33 | -31.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_quiet | moneyline | 12-37 | 24.5 | 28.9 | -4.4 | -15.33 | -31.3 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| consensus_gap+pin_value | moneyline | 7-25 | 21.9 | 28.0 | -6.2 | -5.47 | -17.1 |  |  | no edge shown yet |
| pin_value+pre_move | moneyline | 0-2 | 0.0 | 28.0 | -28.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| pin_value+sharp_gap | moneyline | 3-20 | 13.0 | 29.9 | -16.9 | -11.16 | -48.5 |  |  | keep collecting (23/30) |
| follow_move+money_level | moneyline | 45-15-1 | 75.0 | 69.0 | 6.0 | +2.55 | 4.2 |  |  | no edge shown yet |
| follow_move+sharp_gap | moneyline | 22-27-1 | 44.9 | 46.0 | -1.1 | -8.49 | -17.0 |  |  | no edge shown yet |
| follow_move+money_moving | moneyline | 27-33-1 | 45.0 | 50.0 | -5.0 | -12.64 | -20.7 |  |  | no edge shown yet |
| money_moving+rlm | moneyline | 7-24 | 22.6 | 30.9 | -8.3 | -13.29 | -42.9 |  |  | no edge shown yet |
| money_moving+rlm_quiet | moneyline | 4-21 | 16.0 | 29.8 | -13.8 | -14.21 | -56.8 |  |  | keep collecting (25/30) |
| consensus_gap+money_moving | moneyline | 16-35 | 31.4 | 28.9 | 2.5 | -3.17 | -6.2 |  |  | no edge shown yet |
| consensus_gap+pin_move | moneyline | 14-28 | 33.3 | 29.1 | 4.3 | -5.67 | -13.5 |  |  | no edge shown yet |
| money_moving+pin_move | moneyline | 20-25 | 44.4 | 47.6 | -3.1 | -11.4 | -25.3 |  |  | no edge shown yet |
| money_moving+pin_value | moneyline | 5-15 | 25.0 | 30.2 | -5.2 | -1.39 | -7.0 |  |  | keep collecting (20/30) |
| pin_move+pin_value | moneyline | 4-14 | 22.2 | 30.5 | -8.2 | -6.69 | -37.2 |  |  | keep collecting (18/30) |
| consensus_gap+money_delta | moneyline | 12-16 | 42.9 | 28.0 | 14.8 | +7.69 | 27.5 |  |  | keep collecting (28/30) |
| consensus_gap+pin_rlm | moneyline | 7-20 | 25.9 | 28.0 | -2.1 | -5.59 | -20.7 |  |  | keep collecting (27/30) |
| consensus_gap+rlm_ratio | moneyline | 7-17 | 29.2 | 28.0 | 1.1 | -5.99 | -25.0 |  |  | keep collecting (24/30) |
| follow_move+money_delta | moneyline | 7-16 | 30.4 | 33.8 | -3.3 | -7.05 | -30.7 |  |  | keep collecting (23/30) |
| follow_move+pin_rlm | moneyline | 7-19 | 26.9 | 29.7 | -2.8 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| follow_move+rlm_ratio | moneyline | 8-21 | 27.6 | 29.5 | -2.0 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| money_delta+money_level | moneyline | 5-3 | 62.5 | 28.0 | 34.5 | +4.96 | 62.0 |  |  | keep collecting (8/30) |
| money_delta+money_moving | moneyline | 15-22 | 40.5 | 32.8 | 7.8 | +4.15 | 11.2 |  |  | no edge shown yet |
| money_delta+pin_rlm | moneyline | 7-15 | 31.8 | 32.0 | -0.2 | -2.58 | -11.7 |  |  | keep collecting (22/30) |
| money_delta+rlm | moneyline | 6-16 | 27.3 | 32.0 | -4.8 | -7.74 | -35.2 |  |  | keep collecting (22/30) |
| money_delta+rlm_ratio | moneyline | 6-13 | 31.6 | 30.3 | 1.2 | -4.74 | -24.9 |  |  | keep collecting (19/30) |
| money_delta+sharp_gap | moneyline | 14-22 | 38.9 | 31.7 | 7.2 | +3.47 | 9.6 |  |  | no edge shown yet |
| money_level+money_moving | moneyline | 38-18-1 | 67.9 | 64.9 | 2.9 | +4.6 | 8.1 |  |  | no edge shown yet |
| money_level+pin_rlm | moneyline | 1-2 | 33.3 | 28.0 | 5.3 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm | moneyline | 1-2 | 33.3 | 28.0 | 5.3 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | moneyline | 1-2 | 33.3 | 28.0 | 5.3 | -0.98 | -32.7 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | moneyline | 9-19 | 32.1 | 31.2 | 1.0 | -1.03 | -3.7 |  |  | keep collecting (28/30) |
| money_moving+rlm_ratio | moneyline | 7-17 | 29.2 | 29.9 | -0.7 | -6.29 | -26.2 |  |  | keep collecting (24/30) |
| money_moving+sharp_gap | moneyline | 32-48-1 | 40.0 | 44.0 | -4.0 | -8.8 | -10.9 |  |  | no edge shown yet |
| pin_rlm+rlm | moneyline | 7-19 | 26.9 | 29.7 | -2.8 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| pin_rlm+rlm_ratio | moneyline | 7-19 | 26.9 | 29.7 | -2.8 | -8.87 | -34.1 |  |  | keep collecting (26/30) |
| pin_rlm+sharp_gap | moneyline | 10-25 | 28.6 | 30.5 | -2.0 | -5.71 | -16.3 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| rlm+rlm_ratio | moneyline | 8-21 | 27.6 | 29.5 | -2.0 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | moneyline | 8-22 | 26.7 | 31.0 | -4.3 | -9.97 | -33.2 |  |  | no edge shown yet |
| rlm_ratio+sharp_gap | moneyline | 8-21 | 27.6 | 29.5 | -2.0 | -8.97 | -30.9 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+pin_move | moneyline | 44-37 | 54.3 | 51.4 | 3.0 | -5.8 | -7.2 |  |  | no edge shown yet |
| follow_move+pin_value | moneyline | 2-10 | 16.7 | 31.7 | -15.0 | -5.96 | -49.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | moneyline | 6-14 | 30.0 | 34.6 | -4.6 | -6.88 | -34.4 |  |  | keep collecting (20/30) |
| money_delta+pin_value | moneyline | 1-7 | 12.5 | 28.0 | -15.5 | -1.7 | -21.3 |  |  | keep collecting (8/30) |
| money_delta+rlm_quiet | moneyline | 3-13 | 18.8 | 30.8 | -12.0 | -8.66 | -54.1 |  |  | keep collecting (16/30) |
| pin_move+pin_rlm | moneyline | 7-22 | 24.1 | 31.1 | -6.9 | -13.56 | -46.8 |  |  | keep collecting (29/30) |
| pin_move+rlm | moneyline | 12-27 | 30.8 | 30.3 | 0.5 | -7.52 | -19.3 |  |  | no edge shown yet |
| pin_move+rlm_quiet | moneyline | 10-25 | 28.6 | 29.3 | -0.7 | -7.54 | -21.5 |  |  | no edge shown yet |
| pin_move+rlm_ratio | moneyline | 6-17 | 26.1 | 29.9 | -3.9 | -9.32 | -40.5 |  |  | keep collecting (23/30) |
| pin_move+sharp_gap | moneyline | 15-26 | 36.6 | 42.0 | -5.4 | -14.23 | -34.7 |  |  | no edge shown yet |
| pin_rlm+pin_value | moneyline | 2-10 | 16.7 | 28.0 | -11.4 | -1.6 | -13.3 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_quiet | moneyline | 5-16 | 23.8 | 28.0 | -4.2 | -7.89 | -37.6 |  |  | keep collecting (21/30) |
| pin_value+rlm | moneyline | 1-9 | 10.0 | 28.0 | -18.0 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_quiet | moneyline | 1-9 | 10.0 | 28.0 | -18.0 | -5.4 | -54.0 |  |  | keep collecting (10/30) |
| pin_value+rlm_ratio | moneyline | 0-6 | 0.0 | 28.0 | -28.0 | -6.0 | -100.0 |  |  | keep collecting (6/30) |
| rlm_quiet+rlm_ratio | moneyline | 5-18 | 21.7 | 28.0 | -6.3 | -9.89 | -43.0 |  |  | keep collecting (23/30) |
| rlm_quiet+sharp_gap | moneyline | 5-19 | 20.8 | 29.9 | -9.0 | -10.89 | -45.4 |  |  | keep collecting (24/30) |
| money_level+pin_move | moneyline | 32-9 | 78.0 | 68.8 | 9.3 | +2.8 | 6.8 |  |  | no edge shown yet |
| money_level+pin_value | moneyline | 2-1 | 66.7 | 42.7 | 24.0 | +0.56 | 18.8 |  |  | keep collecting (3/30) |
| money_delta+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.3 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.3 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_move+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.3 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| pin_rlm+pre_move | moneyline | 1-2 | 33.3 | 42.7 | -9.3 | -1.24 | -41.4 |  |  | keep collecting (3/30) |
| follow_move+rlm | spread | 12-29-2 | 29.3 | 47.7 | -18.5 | -17.57 | -40.9 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | spread | 12-26-2 | 31.6 | 47.7 | -16.2 | -14.57 | -36.4 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | spread | 3-14 | 17.6 | 46.0 | -28.4 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | spread | 28-34-2 | 45.2 | 50.6 | -5.4 | -8.18 | -12.8 |  |  | no edge shown yet |
| money_level+pin_value | spread | 22-17-1 | 56.4 | 53.3 | 3.1 | +2.47 | 6.2 |  |  | no edge shown yet |
| rlm+rlm_quiet | spread | 12-24-2 | 33.3 | 47.6 | -14.3 | -12.57 | -33.1 |  |  | DROP: below break-even |
| rlm+rlm_ratio | spread | 3-14 | 17.6 | 46.0 | -28.4 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | spread | 7-20-1 | 25.9 | 47.5 | -21.6 | -13.28 | -47.4 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | spread | 3-10 | 23.1 | 45.7 | -22.7 | -7.19 | -55.3 |  |  | keep collecting (13/30) |
| rlm_quiet+sharp_gap | spread | 7-15-1 | 31.8 | 47.2 | -15.4 | -8.28 | -36.0 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | spread | 3-14 | 17.6 | 46.0 | -28.4 | -11.19 | -65.8 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | spread | 25-27-1 | 48.1 | 54.3 | -6.2 | -4.17 | -7.9 |  |  | no edge shown yet |
| follow_move+pin_value | spread | 12-6-1 | 66.7 | 55.5 | 11.2 | +4.61 | 24.2 |  |  | keep collecting (18/30) |
| pin_value+rlm | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| pin_value+rlm_quiet | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.13 | -6.5 |  |  | keep collecting (2/30) |
| money_level+sharp_gap | spread | 29-31-2 | 48.3 | 52.1 | -3.7 | -4.99 | -8.1 |  |  | no edge shown yet |
| consensus_gap+sharp_gap | spread | 2-4-1 | 33.3 | 50.0 | -16.7 | -2.27 | -32.5 |  |  | keep collecting (6/30) |
| book_lag+consensus_gap | spread | 3-0 | 100.0 | 52.1 | 47.9 | +2.46 | 82.0 |  |  | keep collecting (3/30) |
| pin_value+sharp_gap | spread | 16-6-1 | 72.7 | 52.8 | 19.9 | +7.99 | 34.7 |  |  | keep collecting (22/30) |
| book_lag+money_moving | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.78 | 78.1 |  |  | keep collecting (1/30) |
| book_lag+pin_value | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.61 | 20.5 |  |  | keep collecting (3/30) |
| consensus_gap+money_moving | spread | 1-6 | 14.3 | 47.4 | -33.1 | -5.22 | -74.6 |  |  | keep collecting (7/30) |
| consensus_gap+pin_value | spread | 7-3 | 70.0 | 50.0 | 20.0 | +2.99 | 29.9 |  |  | keep collecting (10/30) |
| money_moving+pin_value | spread | 8-7 | 53.3 | 52.1 | 1.3 | -0.09 | -0.6 |  |  | keep collecting (15/30) |
| follow_move+pin_move | spread | 30-40-2 | 42.9 | 51.2 | -8.4 | -12.29 | -17.1 |  |  | DROP: below break-even |
| money_level+money_moving | spread | 19-29 | 39.6 | 51.5 | -12.0 | -11.9 | -24.8 |  |  | DROP: below break-even |
| money_moving+sharp_gap | spread | 34-44-1 | 43.6 | 48.6 | -5.0 | -12.91 | -16.3 |  |  | DROP: below break-even |
| pin_move+rlm_quiet | spread | 9-21-1 | 30.0 | 47.9 | -17.9 | -12.48 | -40.3 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_delta+money_moving | spread | 19-29-2 | 39.6 | 45.6 | -6.1 | -11.66 | -23.3 |  |  | DROP: below break-even |
| money_delta+sharp_gap | spread | 16-23-1 | 41.0 | 46.1 | -5.0 | -8.47 | -21.2 |  |  | no edge shown yet |
| money_delta+money_level | spread | 4-7 | 36.4 | 46.1 | -9.7 | -3.53 | -32.1 |  |  | keep collecting (11/30) |
| money_delta+pre_move | spread | 2-2 | 50.0 | 43.8 | 6.2 | -0.3 | -7.4 |  |  | keep collecting (4/30) |
| money_level+pre_move | spread | 2-1 | 66.7 | 43.8 | 22.8 | +0.7 | 23.4 |  |  | keep collecting (3/30) |
| money_moving+pre_move | spread | 3-2 | 60.0 | 46.3 | 13.7 | +0.65 | 12.9 |  |  | keep collecting (5/30) |
| pre_move+sharp_gap | spread | 4-3 | 57.1 | 45.6 | 11.5 | +0.61 | 8.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| follow_move+money_moving | spread | 15-33-2 | 31.2 | 49.7 | -18.5 | -18.95 | -37.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| money_moving+pin_move | spread | 17-29-1 | 37.0 | 48.9 | -12.0 | -13.17 | -28.0 |  |  | DROP: below break-even |
| money_moving+rlm | spread | 5-20-2 | 20.0 | 47.3 | -27.3 | -15.23 | -56.4 |  |  | keep collecting (25/30) |
| money_moving+rlm_quiet | spread | 5-17-2 | 22.7 | 46.6 | -23.9 | -12.23 | -51.0 |  |  | keep collecting (22/30) |
| pin_move+rlm | spread | 9-23-1 | 28.1 | 48.1 | -20.0 | -14.48 | -43.9 |  |  | INVERT candidate: wrong well beyond its base rate |
| pin_move+sharp_gap | spread | 26-26-2 | 50.0 | 50.0 | 0.0 | -2.06 | -3.8 |  |  | no edge shown yet |
| follow_move+money_delta | spread | 4-16-1 | 20.0 | 46.9 | -26.9 | -12.2 | -58.1 |  |  | keep collecting (20/30) |
| follow_move+pin_rlm | spread | 3-9 | 25.0 | 45.9 | -20.9 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| money_delta+pin_move | spread | 8-13-1 | 38.1 | 46.8 | -8.7 | -5.63 | -25.6 |  |  | keep collecting (21/30) |
| money_delta+pin_rlm | spread | 3-6 | 33.3 | 46.6 | -13.2 | -3.1 | -34.4 |  |  | keep collecting (9/30) |
| money_delta+rlm | spread | 2-13-1 | 13.3 | 47.1 | -33.8 | -11.1 | -69.3 |  |  | keep collecting (15/30) |
| money_delta+rlm_ratio | spread | 2-8 | 20.0 | 46.3 | -26.3 | -6.1 | -61.0 |  |  | keep collecting (10/30) |
| money_level+pin_move | spread | 20-23-1 | 46.5 | 53.6 | -7.1 | -4.95 | -11.2 |  |  | no edge shown yet |
| money_level+pin_rlm | spread | 0-3 | 0.0 | 47.9 | -47.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm | spread | 0-3 | 0.0 | 47.9 | -47.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_level+rlm_ratio | spread | 0-3 | 0.0 | 47.9 | -47.9 | -3.0 | -100.0 |  |  | keep collecting (3/30) |
| money_moving+pin_rlm | spread | 4-9 | 30.8 | 45.7 | -15.0 | -5.19 | -39.9 |  |  | keep collecting (13/30) |
| money_moving+rlm_ratio | spread | 3-11 | 21.4 | 45.6 | -24.2 | -8.19 | -58.5 |  |  | keep collecting (14/30) |
| pin_move+pin_rlm | spread | 4-10 | 28.6 | 45.6 | -17.0 | -6.19 | -44.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm_ratio | spread | 3-9 | 25.0 | 45.9 | -20.9 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+rlm | spread | 3-9 | 25.0 | 45.9 | -20.9 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | spread | 3-9 | 25.0 | 45.9 | -20.9 | -6.19 | -51.6 |  |  | keep collecting (12/30) |
| pin_rlm+sharp_gap | spread | 4-10 | 28.6 | 45.6 | -17.0 | -6.19 | -44.2 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| money_delta+rlm_quiet | spread | 2-10-1 | 16.7 | 45.9 | -29.2 | -8.1 | -62.3 |  |  | keep collecting (12/30) |
| consensus_gap+follow_move | spread | 2-1 | 66.7 | 52.1 | 14.6 | +0.76 | 25.2 |  |  | keep collecting (3/30) |
| consensus_gap+pin_move | spread | 1-3 | 25.0 | 53.1 | -28.1 | -2.11 | -52.7 |  |  | keep collecting (4/30) |
| consensus_gap+rlm | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| consensus_gap+rlm_quiet | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| money_delta+pin_value | spread | 1-1 | 50.0 | 50.0 | 0.0 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| pin_move+pin_value | spread | 9-11-1 | 45.0 | 52.5 | -7.5 | -3.06 | -14.6 |  |  | keep collecting (20/30) |
| book_lag+money_level | spread | 1-1 | 50.0 | 56.2 | -6.2 | -0.17 | -8.4 |  |  | keep collecting (2/30) |
| consensus_gap+money_level | spread | 6-9-1 | 40.0 | 53.7 | -13.7 | -3.79 | -23.7 |  |  | keep collecting (15/30) |
| pin_rlm+rlm_quiet | spread | 3-6 | 33.3 | 45.2 | -11.9 | -3.19 | -35.4 |  |  | keep collecting (9/30) |
| pin_rlm+pin_value | spread | 0-2 | 0.0 | 50.0 | -50.0 | -2.0 | -100.0 |  |  | keep collecting (2/30) |
| book_lag+pin_move | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_value+rlm_ratio | spread | 0-1 | 0.0 | 56.2 | -56.2 | -1.0 | -100.0 |  |  | keep collecting (1/30) |
| pin_move+pre_move | spread | 1-0 | 100.0 | 43.8 | 56.2 | +0.83 | 83.3 |  |  | keep collecting (1/30) |
| money_level+sharp_gap | total | 44-32 | 57.9 | 51.6 | 6.3 | +8.17 | 10.7 |  |  | no edge shown yet |
| pin_value+pre_move | total | 1-0 | 100.0 | 48.1 | 51.9 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| pin_value+sharp_gap | total | 17-14 | 54.8 | 50.2 | 4.7 | +0.94 | 3.0 |  |  | no edge shown yet |
| pre_move+sharp_gap | total | 2-2 | 50.0 | 48.1 | 1.9 | -0.23 | -5.7 |  |  | redundant -- identical record to pre_move alone, not independent confirmation |
| money_level+pin_value | total | 16-15 | 51.6 | 51.8 | -0.1 | -0.89 | -2.9 |  |  | no edge shown yet |
| money_moving+pre_move | total | 1-1 | 50.0 | 48.1 | 1.9 | -0.07 | -3.7 |  |  | keep collecting (2/30) |
| money_moving+sharp_gap | total | 42-31 | 57.5 | 50.3 | 7.3 | +6.97 | 9.6 |  |  | no edge shown yet |
| money_level+money_moving | total | 34-26 | 56.7 | 51.8 | 4.9 | +4.87 | 8.1 |  |  | no edge shown yet |
| money_level+pin_move | total | 35-18 | 66.0 | 51.6 | 14.4 | +13.83 | 26.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_move | total | 35-19 | 64.8 | 50.1 | 14.7 | +12.48 | 23.1 |  |  | PROMOTE: beats break-even and its own base rate |
| money_moving+pin_value | total | 17-17 | 50.0 | 50.3 | -0.3 | -2.1 | -6.2 |  |  | no edge shown yet |
| pin_move+pin_value | total | 20-12 | 62.5 | 50.2 | 12.3 | +5.66 | 17.7 |  |  | no edge shown yet |
| pin_move+sharp_gap | total | 40-24 | 62.5 | 50.2 | 12.3 | +12.11 | 18.9 |  |  | PROMOTE: beats break-even and its own base rate |
| money_delta+money_level | total | 3-0 | 100.0 | 50.6 | 49.4 | +2.73 | 91.0 |  |  | keep collecting (3/30) |
| money_delta+money_moving | total | 19-17 | 52.8 | 48.5 | 4.2 | +0.21 | 0.6 |  |  | no edge shown yet |
| money_delta+sharp_gap | total | 18-13 | 58.1 | 48.6 | 9.5 | +3.32 | 10.7 |  |  | no edge shown yet |
| follow_move+money_delta | total | 14-5 | 73.7 | 48.3 | 25.4 | +7.61 | 40.1 |  |  | keep collecting (19/30) |
| follow_move+money_moving | total | 27-16 | 62.8 | 49.9 | 12.9 | +8.42 | 19.6 |  |  | no edge shown yet |
| follow_move+pin_move | total | 49-28 | 63.6 | 50.0 | 13.6 | +16.54 | 21.5 |  |  | PROMOTE: beats break-even and its own base rate |
| follow_move+pin_rlm | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| follow_move+pin_value | total | 14-8 | 63.6 | 50.0 | 13.6 | +4.41 | 20.0 |  |  | keep collecting (22/30) |
| follow_move+rlm | total | 26-16 | 61.9 | 48.3 | 13.6 | +7.36 | 17.5 |  |  | redundant -- identical record to rlm alone, not independent confirmation |
| follow_move+rlm_quiet | total | 23-14 | 62.2 | 48.3 | 13.8 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| follow_move+rlm_ratio | total | 13-5 | 72.2 | 48.1 | 24.1 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+sharp_gap | total | 34-21 | 61.8 | 49.8 | 12.0 | +9.8 | 17.8 |  |  | no edge shown yet |
| money_delta+pin_move | total | 14-7 | 66.7 | 48.5 | 18.2 | +5.58 | 26.6 |  |  | keep collecting (21/30) |
| money_delta+pin_rlm | total | 9-1 | 90.0 | 48.1 | 41.9 | +7.04 | 70.4 |  |  | keep collecting (10/30) |
| money_delta+pin_value | total | 6-8 | 42.9 | 48.7 | -5.8 | -2.76 | -19.7 |  |  | keep collecting (14/30) |
| money_delta+rlm | total | 13-4 | 76.5 | 48.1 | 28.4 | +7.66 | 45.1 |  |  | keep collecting (17/30) |
| money_delta+rlm_quiet | total | 10-3 | 76.9 | 48.1 | 28.8 | +6.01 | 46.2 |  |  | keep collecting (13/30) |
| money_delta+rlm_ratio | total | 10-2 | 83.3 | 48.1 | 35.2 | +6.93 | 57.8 |  |  | keep collecting (12/30) |
| money_moving+pin_rlm | total | 12-2 | 85.7 | 48.1 | 37.6 | +8.67 | 61.9 |  |  | keep collecting (14/30) |
| money_moving+rlm | total | 16-6 | 72.7 | 48.3 | 24.4 | +8.27 | 37.6 |  |  | keep collecting (22/30) |
| money_moving+rlm_quiet | total | 13-4 | 76.5 | 48.3 | 28.1 | +7.62 | 44.8 |  |  | keep collecting (17/30) |
| money_moving+rlm_ratio | total | 12-3 | 80.0 | 48.1 | 31.9 | +7.67 | 51.1 |  |  | keep collecting (15/30) |
| pin_move+pin_rlm | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_move+rlm | total | 23-13 | 63.9 | 48.3 | 15.6 | +7.69 | 21.4 |  |  | no edge shown yet |
| pin_move+rlm_quiet | total | 20-11 | 64.5 | 48.4 | 16.2 | +7.04 | 22.7 |  |  | no edge shown yet |
| pin_move+rlm_ratio | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | keep collecting (16/30) |
| pin_rlm+pin_value | total | 4-1 | 80.0 | 48.1 | 31.9 | +2.44 | 48.9 |  |  | keep collecting (5/30) |
| pin_rlm+rlm | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+rlm_quiet | total | 9-3 | 75.0 | 48.1 | 26.9 | +5.02 | 41.9 |  |  | keep collecting (12/30) |
| pin_rlm+rlm_ratio | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_rlm+sharp_gap | total | 12-4 | 75.0 | 48.1 | 26.9 | +6.67 | 41.7 |  |  | redundant -- identical record to pin_rlm alone, not independent confirmation |
| pin_value+rlm | total | 7-4 | 63.6 | 48.5 | 15.2 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_quiet | total | 7-4 | 63.6 | 48.5 | 15.2 | +2.12 | 19.3 |  |  | keep collecting (11/30) |
| pin_value+rlm_ratio | total | 5-1 | 83.3 | 48.1 | 35.2 | +3.34 | 55.6 |  |  | keep collecting (6/30) |
| rlm+rlm_quiet | total | 23-14 | 62.2 | 48.3 | 13.8 | +6.71 | 18.1 |  |  | redundant -- identical record to rlm_quiet alone, not independent confirmation |
| rlm+rlm_ratio | total | 13-5 | 72.2 | 48.1 | 24.1 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| rlm+sharp_gap | total | 18-9 | 66.7 | 48.1 | 18.5 | +7.11 | 26.3 |  |  | keep collecting (27/30) |
| rlm_quiet+rlm_ratio | total | 10-4 | 71.4 | 48.1 | 23.3 | +4.92 | 35.1 |  |  | keep collecting (14/30) |
| rlm_quiet+sharp_gap | total | 15-7 | 68.2 | 48.1 | 20.1 | +6.46 | 29.3 |  |  | keep collecting (22/30) |
| rlm_ratio+sharp_gap | total | 13-5 | 72.2 | 48.1 | 24.1 | +6.57 | 36.5 |  |  | redundant -- identical record to rlm_ratio alone, not independent confirmation |
| follow_move+money_level | total | 28-14 | 66.7 | 51.5 | 15.1 | +11.63 | 27.7 |  |  | PROMOTE: beats break-even and its own base rate |
| money_level+pin_rlm | total | 1-0 | 100.0 | 48.1 | 51.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm | total | 1-0 | 100.0 | 48.1 | 51.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_level+rlm_ratio | total | 1-0 | 100.0 | 48.1 | 51.9 | +0.87 | 87.0 |  |  | keep collecting (1/30) |
| money_delta+pre_move | total | 1-0 | 100.0 | 48.1 | 51.9 | +0.93 | 92.6 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_away | 2-0 | 100.0 | 51.1 | 48.9 | +1.73 | 86.6 |  |  | redundant -- identical record to pin_move alone, not independent confirmation |
| follow_move+pin_value | tt_away | 1-0 | 100.0 | 51.1 | 48.9 | +0.85 | 84.7 |  |  | keep collecting (1/30) |
| follow_move+pin_move | tt_home | 1-1 | 50.0 | 51.1 | -1.1 | -0.11 | -5.8 |  |  | keep collecting (2/30) |
| follow_move+pin_value | tt_home | 3-0 | 100.0 | 50.4 | 49.6 | +2.61 | 87.0 |  |  | keep collecting (3/30) |
| pin_move+pin_value | tt_home | 1-1 | 50.0 | 50.0 | 0.0 | -0.11 | -5.8 |  |  | keep collecting (2/30) |

## By ticket volume and Pinnacle limit (both markets, pooled)

| signal | checkpoint | slice | record | hit % | edge | ROI % | CLV avg |
|---|---|---|---|---|---|---|---|
| rlm_quiet | close | 40k+ bets | 47-77-2 | 37.9 | -2.6 | -18.4 |  |
| rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.2 | 0.2 |  |
| rlm_quiet | close | pin $50k+ | 28-60-2 | 31.8 | -6.2 | -25.8 |  |
| pin_move | close | 40k+ bets | 151-136-2 | 52.6 | 2.5 | -2.3 |  |
| pin_move | close | pin $10-50k | 53-34 | 60.9 | 10.3 | 14.0 |  |
| pin_move | close | pin $50k+ | 95-100-2 | 48.7 | -1.2 | -9.9 |  |
| pin_move | close | pin limit <$10k | 3-2 | 60.0 | 9.3 | 12.3 |  |
| money_delta | close | 40k+ bets | 60-79-2 | 43.2 | 0.3 | -8.4 |  |
| money_delta | close | pin $10-50k | 21-21 | 50.0 | 1.9 | -4.6 |  |
| money_delta | close | pin $50k+ | 39-58-2 | 40.2 | -0.4 | -10.1 |  |
| pin_rlm | close | 40k+ bets | 26-39 | 40.0 | 1.9 | -8.0 |  |
| pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_rlm | close | pin $50k+ | 15-34 | 30.6 | -4.6 | -20.4 |  |
| pre_move | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| pre_move | close | pin $10-50k | 2-3 | 40.0 | -4.1 | -24.5 |  |
| pre_move | close | pin $50k+ | 6-8 | 42.9 | -0.2 | -5.2 |  |
| follow_move | close | 40k+ bets | 237-221-4 | 51.7 | 0.9 | -4.0 |  |
| follow_move | close | pin $10-50k | 47-31 | 60.3 | 10.2 | 11.7 |  |
| follow_move | close | pin $50k+ | 115-116-4 | 49.8 | -1.9 | -8.7 |  |
| follow_move | close | pin limit <$10k | 75-74 | 50.3 | 0.2 | -4.8 |  |
| rlm | close | 40k+ bets | 53-85-2 | 38.4 | -2.3 | -17.6 |  |
| rlm | close | pin $10-50k | 22-19 | 53.7 | 6.9 | 1.7 |  |
| rlm | close | pin $50k+ | 31-66-2 | 32.0 | -6.2 | -25.6 |  |
| rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.6 | -21.2 |  |
| rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.7 | 25.9 |  |
| rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| money_level | close | 40k+ bets | 230-161-4 | 58.8 | 1.8 | 1.5 |  |
| money_level | close | pin $10-50k | 68-54 | 55.7 | 2.8 | 2.2 |  |
| money_level | close | pin $50k+ | 162-107-4 | 60.2 | 1.4 | 1.2 |  |
| sharp_gap | close | 40k+ bets | 180-188-4 | 48.9 | 1.0 | -4.2 |  |
| sharp_gap | close | pin $10-50k | 63-53 | 54.3 | 4.0 | 2.1 |  |
| sharp_gap | close | pin $50k+ | 117-135-4 | 46.4 | -0.4 | -7.1 |  |
| money_moving | close | 40k+ bets | 159-188-4 | 45.8 | -3.0 | -11.4 |  |
| money_moving | close | pin $10-50k | 53-55 | 49.1 | -0.9 | -8.2 |  |
| money_moving | close | pin $50k+ | 106-133-4 | 44.4 | -4.0 | -12.8 |  |
| pin_value | close | 40k+ bets | 173-164-1 | 51.3 | 3.2 | 0.4 |  |
| pin_value | close | pin $10-50k | 30-30 | 50.0 | 0.9 | -6.2 |  |
| pin_value | close | pin $50k+ | 46-51-1 | 47.4 | 3.1 | 4.6 |  |
| pin_value | close | pin limit <$10k | 97-83 | 53.9 | 3.9 | 0.3 |  |
| book_lag | close | 40k+ bets | 5-2 | 71.4 | 12.5 | 26.6 |  |
| book_lag | close | pin $50k+ | 5-2 | 71.4 | 12.5 | 26.6 |  |
| consensus_gap | close | 40k+ bets | 52-89-2 | 36.9 | 3.4 | -6.6 |  |
| consensus_gap | close | pin $10-50k | 1-7 | 12.5 | -21.0 | -83.9 |  |
| consensus_gap | close | pin $50k+ | 51-82-2 | 38.3 | 4.8 | -2.1 |  |
| follow_move+rlm | close | 40k+ bets | 53-85-2 | 38.4 | -2.3 | -17.6 |  |
| follow_move+rlm_quiet | close | 40k+ bets | 47-77-2 | 37.9 | -2.6 | -18.4 |  |
| follow_move+rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.6 | -21.2 |  |
| follow_move+sharp_gap | close | 40k+ bets | 84-82-3 | 50.6 | 1.6 | -4.1 |  |
| money_level+pin_value | close | 40k+ bets | 40-33-1 | 54.8 | 2.6 | 2.9 |  |
| rlm+rlm_quiet | close | 40k+ bets | 47-75-2 | 38.5 | -1.8 | -17.1 |  |
| rlm+rlm_ratio | close | 40k+ bets | 24-40 | 37.5 | -1.6 | -21.2 |  |
| rlm+sharp_gap | close | 40k+ bets | 33-51-1 | 39.3 | -2.5 | -19.0 |  |
| rlm_quiet+rlm_ratio | close | 40k+ bets | 18-32 | 36.0 | -2.3 | -24.3 |  |
| rlm_quiet+sharp_gap | close | 40k+ bets | 27-41-1 | 39.7 | -1.7 | -18.4 |  |
| rlm_ratio+sharp_gap | close | 40k+ bets | 24-40 | 37.5 | -1.6 | -21.2 |  |
| money_level+sharp_gap | close | 40k+ bets | 108-81-3 | 57.1 | 2.5 | 4.1 |  |
| consensus_gap+money_level | close | 40k+ bets | 18-14-1 | 56.2 | 10.7 | 15.1 |  |
| pre_move+sharp_gap | close | 40k+ bets | 8-11 | 42.1 | -1.3 | -10.3 |  |
| follow_move+money_level | close | 40k+ bets | 98-56-2 | 63.6 | 4.4 | 6.4 |  |
| book_lag+money_level | close | 40k+ bets | 2-2 | 50.0 | -14.1 | -15.0 |  |
| consensus_gap+pre_move | close | 40k+ bets | 1-5 | 16.7 | -11.4 | -35.0 |  |
| consensus_gap+sharp_gap | close | 40k+ bets | 24-49-1 | 32.9 | 1.2 | -12.3 |  |
| follow_move+pin_value | close | 40k+ bets | 32-24-1 | 57.1 | 9.3 | 11.4 |  |
| pin_value+rlm | close | 40k+ bets | 9-14 | 39.1 | -1.1 | -14.8 |  |
| pin_value+rlm_quiet | close | 40k+ bets | 9-14 | 39.1 | -1.1 | -14.8 |  |
| pin_value+pre_move | close | 40k+ bets | 1-2 | 33.3 | -1.4 | -38.4 |  |
| pin_value+sharp_gap | close | 40k+ bets | 36-40-1 | 47.4 | 2.6 | -2.9 |  |
| consensus_gap+follow_move | close | 40k+ bets | 18-34 | 34.6 | 3.5 | -11.8 |  |
| consensus_gap+rlm | close | 40k+ bets | 14-33 | 29.8 | 1.2 | -17.9 |  |
| consensus_gap+rlm_quiet | close | 40k+ bets | 12-31 | 27.9 | -0.8 | -21.7 |  |
| consensus_gap+pin_value | close | 40k+ bets | 14-28 | 33.3 | 0.1 | -5.9 |  |
| book_lag+consensus_gap | close | 40k+ bets | 3-0 | 100.0 | 47.9 | 82.0 |  |
| book_lag+money_moving | close | 40k+ bets | 1-0 | 100.0 | 56.2 | 78.1 |  |
| book_lag+pin_value | close | 40k+ bets | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | 40k+ bets | 17-41 | 29.3 | -1.8 | -14.5 |  |
| money_moving+pin_value | close | 40k+ bets | 30-39 | 43.5 | -1.4 | -5.2 |  |
| money_moving+pre_move | close | 40k+ bets | 5-5 | 50.0 | 4.4 | -6.7 |  |
| money_moving+sharp_gap | close | 40k+ bets | 108-123-2 | 46.8 | -0.8 | -6.3 |  |
| follow_move+money_moving | close | 40k+ bets | 69-82-3 | 45.7 | -4.2 | -15.0 |  |
| money_moving+rlm | close | 40k+ bets | 28-50-2 | 35.9 | -5.1 | -25.3 |  |
| money_moving+rlm_quiet | close | 40k+ bets | 22-42-2 | 34.4 | -6.1 | -28.5 |  |
| money_level+money_moving | close | 40k+ bets | 91-73-1 | 55.5 | -0.7 | -1.5 |  |
| money_level+pin_move | close | 40k+ bets | 87-50-1 | 63.5 | 6.2 | 8.5 |  |
| money_moving+pin_move | close | 40k+ bets | 72-73-1 | 49.7 | 0.7 | -8.3 |  |
| pin_move+pin_value | close | 40k+ bets | 34-38-1 | 47.2 | 1.3 | -5.8 |  |
| pin_move+sharp_gap | close | 40k+ bets | 81-76-2 | 51.6 | 3.6 | -2.6 |  |
| consensus_gap+pin_move | close | 40k+ bets | 15-31 | 32.6 | 1.4 | -16.9 |  |
| consensus_gap+money_delta | close | 40k+ bets | 12-16 | 42.9 | 14.8 | 27.5 |  |
| consensus_gap+pin_rlm | close | 40k+ bets | 7-20 | 25.9 | -2.1 | -20.7 |  |
| consensus_gap+rlm_ratio | close | 40k+ bets | 7-17 | 29.2 | 1.1 | -25.0 |  |
| follow_move+money_delta | close | 40k+ bets | 25-37-1 | 40.3 | -2.1 | -18.5 |  |
| follow_move+pin_rlm | close | 40k+ bets | 22-32 | 40.7 | 2.0 | -15.5 |  |
| money_delta+money_level | close | 40k+ bets | 12-10 | 54.5 | 14.4 | 18.9 |  |
| money_delta+money_moving | close | 40k+ bets | 53-68-2 | 43.8 | 1.2 | -5.9 |  |
| money_delta+pin_rlm | close | 40k+ bets | 19-22 | 46.3 | 7.2 | 3.3 |  |
| money_delta+rlm | close | 40k+ bets | 21-33-1 | 38.9 | -2.4 | -20.3 |  |
| money_delta+rlm_ratio | close | 40k+ bets | 18-23 | 43.9 | 4.5 | -9.5 |  |
| money_delta+sharp_gap | close | 40k+ bets | 48-58-1 | 45.3 | 3.4 | -1.6 |  |
| money_level+pin_rlm | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_level+rlm | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_level+rlm_ratio | close | 40k+ bets | 2-5 | 28.6 | -10.9 | -44.4 |  |
| money_moving+pin_rlm | close | 40k+ bets | 25-30 | 45.5 | 6.5 | 4.5 |  |
| money_moving+rlm_ratio | close | 40k+ bets | 22-31 | 41.5 | 2.3 | -12.8 |  |
| pin_rlm+rlm | close | 40k+ bets | 22-32 | 40.7 | 2.0 | -15.5 |  |
| pin_rlm+rlm_ratio | close | 40k+ bets | 22-32 | 40.7 | 2.0 | -15.5 |  |
| pin_rlm+sharp_gap | close | 40k+ bets | 26-39 | 40.0 | 1.9 | -8.0 |  |
| follow_move+pin_move | close | 40k+ bets | 126-106-2 | 54.3 | 3.4 | 0.0 |  |
| pin_move+rlm_quiet | close | 40k+ bets | 39-57-1 | 40.6 | -0.7 | -13.4 |  |
| money_delta+pin_move | close | 40k+ bets | 28-34-1 | 45.2 | 1.7 | -11.0 |  |
| money_delta+pin_value | close | 40k+ bets | 8-16 | 33.3 | -8.6 | -19.3 |  |
| money_delta+rlm_quiet | close | 40k+ bets | 15-26-1 | 36.6 | -4.1 | -25.6 |  |
| pin_move+pin_rlm | close | 40k+ bets | 23-36 | 39.0 | -0.2 | -22.2 |  |
| pin_move+rlm | close | 40k+ bets | 44-63-1 | 41.1 | -0.6 | -13.3 |  |
| pin_move+rlm_ratio | close | 40k+ bets | 21-30 | 41.2 | 1.8 | -17.3 |  |
| pin_rlm+pin_value | close | 40k+ bets | 6-13 | 31.6 | -4.1 | -6.1 |  |
| pin_rlm+rlm_quiet | close | 40k+ bets | 17-25 | 40.5 | 3.0 | -14.4 |  |
| pin_value+rlm_ratio | close | 40k+ bets | 5-8 | 38.5 | -1.0 | -28.2 |  |
| money_delta+pre_move | close | 40k+ bets | 4-4 | 50.0 | 6.1 | -7.7 |  |
| money_level+pre_move | close | 40k+ bets | 2-1 | 66.7 | 22.8 | 23.4 |  |
| pin_move+pre_move | close | 40k+ bets | 2-2 | 50.0 | 7.0 | -10.2 |  |
| pin_rlm+pre_move | close | 40k+ bets | 1-2 | 33.3 | -9.3 | -41.4 |  |
| book_lag+pin_move | close | 40k+ bets | 0-1 | 0.0 | -56.2 | -100.0 |  |
| money_level+sharp_gap | close | pin $10-50k | 40-28 | 58.8 | 6.3 | 9.9 |  |
| pin_value+pre_move | close | pin $10-50k | 1-0 | 100.0 | 51.9 | 84.7 |  |
| pin_value+sharp_gap | close | pin $10-50k | 17-16 | 51.5 | 2.7 | -3.2 |  |
| pre_move+sharp_gap | close | pin $10-50k | 2-3 | 40.0 | -4.1 | -24.5 |  |
| money_level+pin_value | close | pin $10-50k | 15-13 | 53.6 | 1.8 | 0.8 |  |
| consensus_gap+pin_value | close | pin $10-50k | 0-3 | 0.0 | -28.0 | -100.0 |  |
| follow_move+money_level | close | pin $10-50k | 26-11 | 70.3 | 16.5 | 27.8 |  |
| follow_move+sharp_gap | close | pin $10-50k | 30-20 | 60.0 | 9.8 | 12.0 |  |
| money_moving+pre_move | close | pin $10-50k | 1-2 | 33.3 | -8.1 | -35.8 |  |
| money_moving+sharp_gap | close | pin $10-50k | 36-32 | 52.9 | 3.0 | 0.2 |  |
| consensus_gap+money_level | close | pin $10-50k | 1-0 | 100.0 | 28.0 | 28.6 |  |
| consensus_gap+sharp_gap | close | pin $10-50k | 1-3 | 25.0 | -14.0 | -67.8 |  |
| follow_move+money_moving | close | pin $10-50k | 23-17 | 57.5 | 7.8 | 6.8 |  |
| follow_move+rlm | close | pin $10-50k | 22-19 | 53.7 | 6.9 | 1.7 |  |
| follow_move+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.2 | 0.2 |  |
| money_moving+rlm | close | pin $10-50k | 15-8 | 65.2 | 18.7 | 23.3 |  |
| money_moving+rlm_quiet | close | pin $10-50k | 12-6 | 66.7 | 20.6 | 26.2 |  |
| rlm+rlm_quiet | close | pin $10-50k | 19-17 | 52.8 | 6.2 | 0.2 |  |
| money_level+money_moving | close | pin $10-50k | 30-23 | 56.6 | 3.7 | 4.7 |  |
| money_level+pin_move | close | pin $10-50k | 30-15 | 66.7 | 13.7 | 23.4 |  |
| money_moving+pin_move | close | pin $10-50k | 29-19 | 60.4 | 9.9 | 12.5 |  |
| money_moving+pin_value | close | pin $10-50k | 14-16 | 46.7 | -3.0 | -12.4 |  |
| pin_move+pin_value | close | pin $10-50k | 18-12 | 60.0 | 10.5 | 13.1 |  |
| pin_move+sharp_gap | close | pin $10-50k | 33-23 | 58.9 | 8.8 | 11.4 |  |
| money_delta+money_level | close | pin $10-50k | 3-0 | 100.0 | 49.4 | 91.0 |  |
| money_delta+money_moving | close | pin $10-50k | 16-17 | 48.5 | 0.5 | -7.8 |  |
| money_delta+sharp_gap | close | pin $10-50k | 16-13 | 55.2 | 7.2 | 4.9 |  |
| follow_move+money_delta | close | pin $10-50k | 13-6 | 68.4 | 21.2 | 30.0 |  |
| follow_move+pin_move | close | pin $10-50k | 42-26 | 61.8 | 11.2 | 15.4 |  |
| follow_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| follow_move+pin_value | close | pin $10-50k | 13-8 | 61.9 | 13.1 | 16.8 |  |
| follow_move+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.7 | 25.9 |  |
| money_delta+pin_move | close | pin $10-50k | 12-8 | 60.0 | 12.5 | 14.0 |  |
| money_delta+pin_rlm | close | pin $10-50k | 8-2 | 80.0 | 33.9 | 51.3 |  |
| money_delta+pin_value | close | pin $10-50k | 5-9 | 35.7 | -11.5 | -33.0 |  |
| money_delta+rlm | close | pin $10-50k | 12-5 | 70.6 | 23.6 | 33.8 |  |
| money_delta+rlm_quiet | close | pin $10-50k | 9-4 | 69.2 | 22.7 | 31.5 |  |
| money_delta+rlm_ratio | close | pin $10-50k | 9-3 | 75.0 | 28.6 | 41.9 |  |
| money_moving+pin_rlm | close | pin $10-50k | 11-3 | 78.6 | 31.9 | 48.3 |  |
| money_moving+rlm_ratio | close | pin $10-50k | 11-4 | 73.3 | 26.6 | 38.4 |  |
| pin_move+pin_rlm | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_move+rlm | close | pin $10-50k | 19-14 | 57.6 | 10.0 | 9.2 |  |
| pin_move+rlm_quiet | close | pin $10-50k | 16-12 | 57.1 | 9.6 | 8.5 |  |
| pin_move+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_rlm+pin_value | close | pin $10-50k | 4-2 | 66.7 | 21.9 | 24.1 |  |
| pin_rlm+rlm | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_rlm+rlm_quiet | close | pin $10-50k | 8-4 | 66.7 | 20.2 | 26.0 |  |
| pin_rlm+rlm_ratio | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_rlm+sharp_gap | close | pin $10-50k | 11-5 | 68.8 | 21.9 | 29.8 |  |
| pin_value+rlm | close | pin $10-50k | 7-5 | 58.3 | 11.6 | 9.3 |  |
| pin_value+rlm_quiet | close | pin $10-50k | 7-5 | 58.3 | 11.6 | 9.3 |  |
| pin_value+rlm_ratio | close | pin $10-50k | 5-2 | 71.4 | 26.2 | 33.4 |  |
| rlm+rlm_ratio | close | pin $10-50k | 12-6 | 66.7 | 19.7 | 25.9 |  |
| rlm+sharp_gap | close | pin $10-50k | 16-10 | 61.5 | 14.2 | 16.4 |  |
| rlm_quiet+rlm_ratio | close | pin $10-50k | 9-5 | 64.3 | 17.6 | 21.5 |  |
| rlm_quiet+sharp_gap | close | pin $10-50k | 13-8 | 61.9 | 14.7 | 17.2 |  |
| rlm_ratio+sharp_gap | close | pin $10-50k | 12-6 | 66.7 | 19.7 | 25.9 |  |
| consensus_gap+follow_move | close | pin $10-50k | 0-2 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+rlm | close | pin $10-50k | 0-2 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+rlm_quiet | close | pin $10-50k | 0-2 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+money_delta | close | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+money_moving | close | pin $10-50k | 0-3 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+pin_move | close | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+pin_rlm | close | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+rlm_ratio | close | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 |  |
| consensus_gap+pre_move | close | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 |  |
| money_level+pin_rlm | close | pin $10-50k | 1-0 | 100.0 | 51.9 | 87.0 |  |
| money_level+rlm | close | pin $10-50k | 1-0 | 100.0 | 51.9 | 87.0 |  |
| money_level+rlm_ratio | close | pin $10-50k | 1-0 | 100.0 | 51.9 | 87.0 |  |
| money_delta+pre_move | close | pin $10-50k | 1-0 | 100.0 | 51.9 | 92.6 |  |
| follow_move+rlm | close | pin $50k+ | 31-66-2 | 32.0 | -6.2 | -25.6 |  |
| follow_move+rlm_quiet | close | pin $50k+ | 28-60-2 | 31.8 | -6.2 | -25.8 |  |
| follow_move+rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| follow_move+sharp_gap | close | pin $50k+ | 54-62-3 | 46.6 | -1.9 | -10.8 |  |
| money_level+pin_value | close | pin $50k+ | 25-20-1 | 55.6 | 3.0 | 4.1 |  |
| rlm+rlm_quiet | close | pin $50k+ | 28-58-2 | 32.6 | -5.2 | -24.2 |  |
| rlm+rlm_ratio | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| rlm+sharp_gap | close | pin $50k+ | 17-41-1 | 29.3 | -10.0 | -34.6 |  |
| rlm_quiet+rlm_ratio | close | pin $50k+ | 9-27 | 25.0 | -10.0 | -42.1 |  |
| rlm_quiet+sharp_gap | close | pin $50k+ | 14-33-1 | 29.8 | -9.0 | -34.0 |  |
| rlm_ratio+sharp_gap | close | pin $50k+ | 12-34 | 26.1 | -10.0 | -39.7 |  |
| consensus_gap+money_level | close | pin $50k+ | 17-14-1 | 54.8 | 10.1 | 14.7 |  |
| pre_move+sharp_gap | close | pin $50k+ | 6-8 | 42.9 | -0.2 | -5.2 |  |
| follow_move+money_level | close | pin $50k+ | 72-45-2 | 61.5 | 0.5 | -0.2 |  |
| book_lag+money_level | close | pin $50k+ | 2-2 | 50.0 | -14.1 | -15.0 |  |
| consensus_gap+pre_move | close | pin $50k+ | 1-4 | 20.0 | -8.0 | -22.0 |  |
| consensus_gap+sharp_gap | close | pin $50k+ | 23-46-1 | 33.3 | 2.1 | -9.2 |  |
| follow_move+pin_value | close | pin $50k+ | 15-16-1 | 48.4 | 1.5 | -1.5 |  |
| pin_value+rlm | close | pin $50k+ | 2-9 | 18.2 | -15.0 | -41.2 |  |
| pin_value+rlm_quiet | close | pin $50k+ | 2-9 | 18.2 | -15.0 | -41.2 |  |
| money_level+sharp_gap | close | pin $50k+ | 68-53-3 | 56.2 | 0.4 | 0.8 |  |
| consensus_gap+follow_move | close | pin $50k+ | 18-32 | 36.0 | 4.8 | -8.3 |  |
| consensus_gap+rlm | close | pin $50k+ | 14-31 | 31.1 | 2.5 | -14.3 |  |
| consensus_gap+rlm_quiet | close | pin $50k+ | 12-29 | 29.3 | 0.6 | -17.9 |  |
| consensus_gap+pin_value | close | pin $50k+ | 14-25 | 35.9 | 2.2 | 1.3 |  |
| pin_value+pre_move | close | pin $50k+ | 0-2 | 0.0 | -28.0 | -100.0 |  |
| pin_value+sharp_gap | close | pin $50k+ | 19-24-1 | 44.2 | 2.5 | -2.7 |  |
| book_lag+consensus_gap | close | pin $50k+ | 3-0 | 100.0 | 47.9 | 82.0 |  |
| book_lag+money_moving | close | pin $50k+ | 1-0 | 100.0 | 56.2 | 78.1 |  |
| book_lag+pin_value | close | pin $50k+ | 2-1 | 66.7 | 14.6 | 20.5 |  |
| consensus_gap+money_moving | close | pin $50k+ | 17-38 | 30.9 | -0.4 | -9.8 |  |
| money_moving+pin_value | close | pin $50k+ | 16-23 | 41.0 | -0.1 | 0.3 |  |
| consensus_gap+pin_move | close | pin $50k+ | 15-30 | 33.3 | 2.1 | -15.1 |  |
| money_moving+pin_move | close | pin $50k+ | 43-54-1 | 44.3 | -3.9 | -18.5 |  |
| pin_move+pin_value | close | pin $50k+ | 15-25-1 | 37.5 | -5.5 | -19.6 |  |
| consensus_gap+money_delta | close | pin $50k+ | 12-15 | 44.4 | 16.4 | 32.2 |  |
| consensus_gap+pin_rlm | close | pin $50k+ | 7-19 | 26.9 | -1.1 | -17.7 |  |
| consensus_gap+rlm_ratio | close | pin $50k+ | 7-16 | 30.4 | 2.4 | -21.7 |  |
| follow_move+money_delta | close | pin $50k+ | 12-31-1 | 27.9 | -12.4 | -39.4 |  |
| follow_move+money_moving | close | pin $50k+ | 46-65-3 | 41.4 | -8.5 | -22.7 |  |
| follow_move+pin_rlm | close | pin $50k+ | 11-27 | 28.9 | -6.4 | -34.6 |  |
| money_delta+money_level | close | pin $50k+ | 9-10 | 47.4 | 8.9 | 7.5 |  |
| money_delta+money_moving | close | pin $50k+ | 37-51-2 | 42.0 | 1.5 | -5.3 |  |
| money_delta+pin_rlm | close | pin $50k+ | 11-20 | 35.5 | -1.4 | -12.2 |  |
| money_delta+rlm | close | pin $50k+ | 9-28-1 | 24.3 | -14.4 | -44.5 |  |
| money_delta+rlm_ratio | close | pin $50k+ | 9-20 | 31.0 | -5.5 | -30.8 |  |
| money_delta+sharp_gap | close | pin $50k+ | 32-45-1 | 41.6 | 1.9 | -4.0 |  |
| money_level+money_moving | close | pin $50k+ | 61-50-1 | 55.0 | -2.8 | -4.4 |  |
| money_level+pin_rlm | close | pin $50k+ | 1-5 | 16.7 | -21.3 | -66.3 |  |
| money_level+rlm | close | pin $50k+ | 1-5 | 16.7 | -21.3 | -66.3 |  |
| money_level+rlm_ratio | close | pin $50k+ | 1-5 | 16.7 | -21.3 | -66.3 |  |
| money_moving+pin_rlm | close | pin $50k+ | 14-27 | 34.1 | -2.1 | -10.5 |  |
| money_moving+rlm | close | pin $50k+ | 13-42-2 | 23.6 | -15.1 | -44.9 |  |
| money_moving+rlm_ratio | close | pin $50k+ | 11-27 | 28.9 | -7.2 | -33.1 |  |
| money_moving+sharp_gap | close | pin $50k+ | 72-91-2 | 44.2 | -2.3 | -9.0 |  |
| pin_rlm+rlm | close | pin $50k+ | 11-27 | 28.9 | -6.4 | -34.6 |  |
| pin_rlm+rlm_ratio | close | pin $50k+ | 11-27 | 28.9 | -6.4 | -34.6 |  |
| pin_rlm+sharp_gap | close | pin $50k+ | 15-34 | 30.6 | -4.6 | -20.4 |  |
| follow_move+pin_move | close | pin $50k+ | 81-79-2 | 50.6 | -0.4 | -7.4 |  |
| pin_move+rlm_quiet | close | pin $50k+ | 23-45-1 | 33.8 | -4.9 | -22.3 |  |
| money_delta+pin_move | close | pin $50k+ | 16-26-1 | 38.1 | -3.4 | -22.6 |  |
| money_delta+pin_value | close | pin $50k+ | 3-7 | 30.0 | -4.4 | -0.0 |  |
| money_delta+rlm_quiet | close | pin $50k+ | 6-22-1 | 21.4 | -16.5 | -51.2 |  |
| money_moving+rlm_quiet | close | pin $50k+ | 10-36-2 | 21.7 | -16.6 | -49.0 |  |
| pin_move+pin_rlm | close | pin $50k+ | 12-31 | 27.9 | -8.4 | -41.5 |  |
| pin_move+rlm | close | pin $50k+ | 25-49-1 | 33.8 | -5.2 | -23.1 |  |
| pin_move+rlm_ratio | close | pin $50k+ | 10-25 | 28.6 | -7.4 | -38.9 |  |
| pin_move+sharp_gap | close | pin $50k+ | 48-53-2 | 47.5 | 0.7 | -10.3 |  |
| pin_rlm+pin_value | close | pin $50k+ | 2-11 | 15.4 | -16.0 | -20.0 |  |
| pin_rlm+rlm_quiet | close | pin $50k+ | 9-21 | 30.0 | -3.9 | -30.6 |  |
| pin_value+rlm_ratio | close | pin $50k+ | 0-6 | 0.0 | -32.7 | -100.0 |  |
| money_delta+pre_move | close | pin $50k+ | 3-4 | 42.9 | -0.5 | -22.0 |  |
| money_level+pre_move | close | pin $50k+ | 2-1 | 66.7 | 22.8 | 23.4 |  |
| money_moving+pre_move | close | pin $50k+ | 4-3 | 57.1 | 9.8 | 5.8 |  |
| money_level+pin_move | close | pin $50k+ | 57-35-1 | 62.0 | 2.5 | 1.2 |  |
| pin_move+pre_move | close | pin $50k+ | 2-2 | 50.0 | 7.0 | -10.2 |  |
| pin_rlm+pre_move | close | pin $50k+ | 1-2 | 33.3 | -9.3 | -41.4 |  |
| book_lag+pin_move | close | pin $50k+ | 0-1 | 0.0 | -56.2 | -100.0 |  |
| follow_move+pin_move | close | pin limit <$10k | 3-1 | 75.0 | 23.9 | 40.4 |  |
| follow_move+pin_value | close | pin limit <$10k | 4-0 | 100.0 | 49.4 | 86.4 |  |
| pin_move+pin_value | close | pin limit <$10k | 1-1 | 50.0 | 0.0 | -5.8 |  |
| rlm_quiet | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.3 | -31.4 | 0.26 |
| rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.3 | -11.2 | 0.4 |
| rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.4 | -57.4 | 0.06 |
| pin_move | early | <10k bets | 68-66 | 50.7 | -2.4 | -5.4 | 0.7 |
| pin_move | early | pin $10-50k | 21-27 | 43.8 | -8.5 | -23.3 | 0.35 |
| pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.0 | -100.0 | 5.4 |
| pin_move | early | pin limit <$10k | 47-38 | 55.3 | 1.8 | 5.9 | 0.85 |
| money_delta | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| pin_rlm | early | <10k bets | 10-15 | 40.0 | 9.4 | 14.1 | 0.12 |
| pin_rlm | early | pin $10-50k | 2-6 | 25.0 | -3.0 | -34.0 | 0.5 |
| pin_rlm | early | pin limit <$10k | 8-9 | 47.1 | 15.3 | 36.8 | -0.06 |
| pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.0 | 23.0 | 0.55 |
| pre_move | early | 40k+ bets | 0-1 | 0.0 | -48.1 | -100.0 | 0.0 |
| pre_move | early | <10k bets | 37-64-1 | 36.6 | 1.2 | -9.5 | -0.2 |
| pre_move | early | pin $10-50k | 9-18 | 33.3 | 1.3 | -17.1 | -0.69 |
| pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.0 | -100.0 | 2.1 |
| pre_move | early | pin limit <$10k | 24-39-1 | 38.1 | 1.5 | -3.3 | -0.02 |
| follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move | early | 40k+ bets | 1-1 | 50.0 | 6.2 | -8.4 | 0.0 |
| follow_move | early | <10k bets | 37-40-1 | 48.1 | -3.0 | -7.8 | -0.1 |
| follow_move | early | pin $10-50k | 22-23 | 48.9 | -2.6 | -6.3 | 0.13 |
| follow_move | early | pin $50k+ | 2-1 | 66.7 | 18.7 | 21.8 | 0.0 |
| follow_move | early | pin limit <$10k | 10-13-1 | 43.5 | -6.8 | -16.4 | -0.48 |
| rlm | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm | early | <10k bets | 9-15 | 37.5 | -8.8 | -28.1 | 0.27 |
| rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| rlm | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.0 | -42.4 | 0.1 |
| rlm_ratio | early | 40k+ bets | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| money_level | early | 10-40k bets | 3-3 | 50.0 | -7.3 | -13.8 | -0.28 |
| money_level | early | 40k+ bets | 4-4 | 50.0 | -10.0 | -19.9 | -0.06 |
| money_level | early | <10k bets | 213-143-2 | 59.8 | 2.5 | 3.0 | -0.18 |
| money_level | early | pin $10-50k | 61-53 | 53.5 | -3.1 | -5.9 | -0.01 |
| money_level | early | pin $50k+ | 5-3 | 62.5 | -0.0 | 5.1 | 0.36 |
| money_level | early | pin limit <$10k | 130-80-2 | 61.9 | 4.3 | 5.5 | -0.33 |
| sharp_gap | early | 10-40k bets | 3-3 | 50.0 | 4.6 | 3.1 | 0.27 |
| sharp_gap | early | 40k+ bets | 4-5 | 44.4 | -12.4 | -29.5 | -0.06 |
| sharp_gap | early | <10k bets | 178-156-1 | 53.3 | 5.8 | 4.9 | 0.02 |
| sharp_gap | early | pin $10-50k | 52-56 | 48.1 | 0.5 | -6.1 | -0.36 |
| sharp_gap | early | pin $50k+ | 3-6 | 33.3 | -22.2 | -44.5 | 0.89 |
| sharp_gap | early | pin limit <$10k | 108-87-1 | 55.4 | 7.9 | 10.0 | 0.11 |
| money_moving | early | <10k bets | 44-40 | 52.4 | 2.6 | -0.7 | -0.41 |
| money_moving | early | pin $10-50k | 18-14 | 56.2 | 6.7 | 11.4 | -0.12 |
| money_moving | early | pin limit <$10k | 22-23 | 48.9 | -1.6 | -10.8 | -0.58 |
| pin_value | early | 10-40k bets | 1-2 | 33.3 | -18.7 | -39.3 | 0.0 |
| pin_value | early | 40k+ bets | 4-2 | 66.7 | 18.6 | 22.5 | 0.0 |
| pin_value | early | <10k bets | 97-109 | 47.1 | -1.1 | -8.2 | 0.17 |
| pin_value | early | pin $10-50k | 19-18 | 51.4 | 1.1 | 3.9 | 0.0 |
| pin_value | early | pin $50k+ | 3-0 | 100.0 | 52.1 | 81.1 | 0.0 |
| pin_value | early | pin limit <$10k | 80-95 | 45.7 | -2.1 | -11.8 | 0.2 |
| book_lag | early | <10k bets | 14-11 | 56.0 | 7.3 | 20.6 | -0.88 |
| book_lag | early | pin $10-50k | 9-6 | 60.0 | 10.1 | 36.5 | -0.26 |
| book_lag | early | pin limit <$10k | 3-4 | 42.9 | -1.7 | -22.1 | -0.33 |
| consensus_gap | early | 10-40k bets | 2-2 | 50.0 | 7.9 | 7.0 | 0.4 |
| consensus_gap | early | 40k+ bets | 2-2 | 50.0 | 18.0 | -6.4 | 0.17 |
| consensus_gap | early | <10k bets | 46-82-2 | 35.9 | 2.3 | -9.4 | 0.28 |
| consensus_gap | early | pin $10-50k | 19-30 | 38.8 | 1.8 | -8.0 | 0.53 |
| consensus_gap | early | pin $50k+ | 4-3 | 57.1 | 18.8 | 11.8 | -0.37 |
| consensus_gap | early | pin limit <$10k | 22-44-2 | 33.3 | 2.0 | -8.6 | -0.04 |
| consensus_gap+follow_move | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | 10-40k bets | 2-2 | 50.0 | 7.9 | 7.0 | 0.4 |
| follow_move+money_level | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| follow_move+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+pin_value | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | -4.0 | -9.0 | 0.0 |
| pin_value+sharp_gap | early | 10-40k bets | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | 10-40k bets | 1-1 | 50.0 | 22.0 | 23.0 | 0.55 |
| pre_move+sharp_gap | early | 10-40k bets | 1-1 | 50.0 | 22.0 | 23.0 | 0.55 |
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
| money_level+pin_value | early | 40k+ bets | 0-1 | 0.0 | -51.9 | -100.0 | 0.0 |
| money_level+sharp_gap | early | 40k+ bets | 3-4 | 42.9 | -17.7 | -35.5 | -0.07 |
| pin_value+sharp_gap | early | 40k+ bets | 1-1 | 50.0 | 2.1 | -8.4 | 0.0 |
| consensus_gap+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.2 | 78.1 | 0.0 |
| money_level+pre_move | early | 40k+ bets | 0-1 | 0.0 | -48.1 | -100.0 | 0.0 |
| pre_move+sharp_gap | early | 40k+ bets | 0-1 | 0.0 | -48.1 | -100.0 | 0.0 |
| follow_move+pin_value | early | 40k+ bets | 1-0 | 100.0 | 56.2 | 83.3 | 0.0 |
| follow_move+money_level | early | <10k bets | 23-18-1 | 56.1 | 1.8 | 7.6 | -0.22 |
| follow_move+money_moving | early | <10k bets | 8-5 | 61.5 | 8.0 | 15.5 | -0.24 |
| follow_move+pin_value | early | <10k bets | 6-5 | 54.5 | -0.5 | 2.7 | 0.55 |
| follow_move+sharp_gap | early | <10k bets | 19-15 | 55.9 | 2.6 | 8.0 | 0.09 |
| money_level+money_moving | early | <10k bets | 24-19 | 55.8 | 1.1 | 1.0 | -0.72 |
| money_level+pin_value | early | <10k bets | 26-23 | 53.1 | 0.8 | 0.3 | -0.05 |
| money_level+sharp_gap | early | <10k bets | 119-75 | 61.3 | 7.3 | 11.9 | -0.1 |
| money_moving+pin_value | early | <10k bets | 9-8 | 52.9 | 3.7 | 0.4 | 0.06 |
| money_moving+sharp_gap | early | <10k bets | 22-20 | 52.4 | 4.8 | 3.6 | -0.44 |
| pin_value+sharp_gap | early | <10k bets | 28-34 | 45.2 | -1.0 | -9.3 | 0.29 |
| consensus_gap+follow_move | early | <10k bets | 1-3-1 | 25.0 | -24.1 | -43.3 | -0.4 |
| consensus_gap+rlm | early | <10k bets | 0-1 | 0.0 | -28.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | <10k bets | 0-1 | 0.0 | -28.0 | -100.0 | 0.5 |
| follow_move+rlm | early | <10k bets | 9-15 | 37.5 | -8.8 | -28.1 | 0.27 |
| follow_move+rlm_quiet | early | <10k bets | 9-16 | 36.0 | -11.3 | -31.4 | 0.26 |
| rlm+rlm_quiet | early | <10k bets | 8-14 | 36.4 | -10.1 | -30.4 | 0.32 |
| pin_move+pin_value | early | <10k bets | 13-17 | 43.3 | -5.0 | -2.7 | 0.79 |
| consensus_gap+pin_move | early | <10k bets | 9-12 | 42.9 | 7.4 | 22.0 | 1.46 |
| consensus_gap+sharp_gap | early | <10k bets | 33-49-1 | 40.2 | 7.2 | -0.9 | 0.2 |
| pin_move+sharp_gap | early | <10k bets | 38-25 | 60.3 | 8.7 | 20.5 | 0.35 |
| consensus_gap+money_level | early | <10k bets | 17-9-1 | 65.4 | 18.6 | 23.3 | 0.1 |
| book_lag+consensus_gap | early | <10k bets | 7-4 | 63.6 | 29.1 | 56.3 | 0.68 |
| money_level+pre_move | early | <10k bets | 5-7 | 41.7 | 3.7 | -12.3 | -0.97 |
| pre_move+sharp_gap | early | <10k bets | 37-64-1 | 36.6 | 1.2 | -9.5 | -0.2 |
| consensus_gap+pin_value | early | <10k bets | 9-21 | 30.0 | -7.1 | -18.5 | 1.2 |
| money_level+pin_move | early | <10k bets | 47-29 | 61.8 | 1.4 | 3.3 | 0.56 |
| money_moving+pin_move | early | <10k bets | 6-7 | 46.2 | -10.5 | -19.9 | -0.19 |
| consensus_gap+pin_rlm | early | <10k bets | 6-12 | 33.3 | 5.3 | 5.6 | 0.05 |
| consensus_gap+pre_move | early | <10k bets | 16-37-1 | 30.2 | 2.2 | -8.3 | -0.21 |
| money_level+pin_rlm | early | <10k bets | 0-1 | 0.0 | -28.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | <10k bets | 10-15 | 40.0 | 9.4 | 14.1 | 0.12 |
| pin_rlm+sharp_gap | early | <10k bets | 10-15 | 40.0 | 9.4 | 14.1 | 0.12 |
| book_lag+money_level | early | <10k bets | 7-5 | 58.3 | 1.9 | 8.1 | -0.08 |
| book_lag+money_moving | early | <10k bets | 4-1 | 80.0 | 29.5 | 54.4 | 0.08 |
| book_lag+sharp_gap | early | <10k bets | 10-4 | 71.4 | 25.3 | 46.1 | -0.98 |
| money_moving+rlm_quiet | early | <10k bets | 3-1 | 75.0 | 28.1 | 41.6 | 0.38 |
| pin_value+rlm_quiet | early | <10k bets | 1-1 | 50.0 | -6.2 | -8.4 | 0.0 |
| pin_value+pre_move | early | <10k bets | 4-16 | 20.0 | -14.8 | -45.4 | 0.64 |
| consensus_gap+money_moving | early | <10k bets | 5-5 | 50.0 | 16.0 | 14.3 | -0.38 |
| money_moving+pre_move | early | <10k bets | 4-8 | 33.3 | -4.4 | -20.8 | 0.56 |
| pin_rlm+pin_value | early | <10k bets | 1-5 | 16.7 | -11.4 | -11.7 | 0.8 |
| book_lag+pin_rlm | early | <10k bets | 2-0 | 100.0 | 72.0 | 114.0 | -0.25 |
| book_lag+pre_move | early | <10k bets | 6-0 | 100.0 | 67.3 | 115.5 | -2.03 |
| money_moving+pin_rlm | early | <10k bets | 1-0 | 100.0 | 72.0 | 108.0 | 1.9 |
| follow_move+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm+rlm_ratio | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| rlm+sharp_gap | early | <10k bets | 3-3 | 50.0 | 2.1 | -6.8 | 0.0 |
| rlm_quiet+rlm_ratio | early | <10k bets | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | <10k bets | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | <10k bets | 3-2 | 60.0 | 13.7 | 11.8 | 0.0 |
| follow_move+pin_move | early | <10k bets | 11-16 | 40.7 | -13.1 | -21.5 | -0.07 |
| money_moving+rlm | early | <10k bets | 2-1 | 66.7 | 22.8 | 27.8 | 0.5 |
| pin_move+rlm | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+rlm_quiet | early | <10k bets | 3-4 | 42.9 | -8.0 | -18.2 | 0.43 |
| pin_move+pin_rlm | early | <10k bets | 7-5 | 58.3 | 25.0 | 62.1 | 0.61 |
| pin_move+pre_move | early | <10k bets | 7-5 | 58.3 | 25.0 | 62.1 | 0.61 |
| book_lag+pin_move | early | <10k bets | 5-1 | 83.3 | 26.6 | 53.1 | -0.15 |
| book_lag+pin_value | early | <10k bets | 5-0 | 100.0 | 49.5 | 142.2 | 0.72 |
| money_level+rlm | early | <10k bets | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_moving+rlm_ratio | early | <10k bets | 1-0 | 100.0 | 56.2 | 83.3 | 0.5 |
| pin_value+rlm | early | <10k bets | 0-1 | 0.0 | -56.2 | -100.0 | 0.0 |
| money_delta+money_moving | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+pin_value | early | <10k bets | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | <10k bets | 0-1 | 0.0 | -43.8 | -100.0 | -2.0 |
| money_level+pin_value | early | pin $10-50k | 11-9 | 55.0 | 1.7 | 3.8 | 0.15 |
| money_level+sharp_gap | early | pin $10-50k | 35-33 | 51.5 | -1.8 | -4.3 | -0.28 |
| pin_value+sharp_gap | early | pin $10-50k | 9-13 | 40.9 | -8.3 | -22.4 | -0.06 |
| money_level+pre_move | early | pin $10-50k | 3-4 | 42.9 | 5.7 | -3.6 | -0.36 |
| pre_move+sharp_gap | early | pin $10-50k | 9-18 | 33.3 | 1.3 | -17.1 | -0.69 |
| consensus_gap+pre_move | early | pin $10-50k | 7-12 | 36.8 | 8.8 | -3.6 | 0.01 |
| consensus_gap+sharp_gap | early | pin $10-50k | 13-18 | 41.9 | 7.3 | -5.1 | -0.13 |
| follow_move+money_level | early | pin $10-50k | 12-12 | 50.0 | -4.6 | -3.6 | 0.08 |
| follow_move+money_moving | early | pin $10-50k | 6-3 | 66.7 | 14.6 | 28.0 | -0.06 |
| follow_move+pin_value | early | pin $10-50k | 6-3 | 66.7 | 11.9 | 25.6 | 0.56 |
| follow_move+sharp_gap | early | pin $10-50k | 12-10 | 54.5 | 0.6 | 4.4 | 0.2 |
| money_level+money_moving | early | pin $10-50k | 6-8 | 42.9 | -12.9 | -22.9 | -0.29 |
| money_moving+pin_value | early | pin $10-50k | 5-2 | 71.4 | 17.0 | 36.2 | 0.43 |
| money_moving+sharp_gap | early | pin $10-50k | 8-6 | 57.1 | 11.7 | 22.4 | 0.16 |
| book_lag+consensus_gap | early | pin $10-50k | 4-1 | 80.0 | 43.2 | 115.6 | 1.38 |
| money_level+pin_move | early | pin $10-50k | 15-15 | 50.0 | -8.3 | -14.7 | 0.34 |
| money_moving+pin_move | early | pin $10-50k | 5-4 | 55.6 | -1.4 | -2.1 | -0.07 |
| follow_move+rlm | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| follow_move+rlm_quiet | early | pin $10-50k | 7-8 | 46.7 | -1.3 | -11.2 | 0.4 |
| rlm+rlm_quiet | early | pin $10-50k | 6-7 | 46.2 | -0.5 | -11.7 | 0.42 |
| book_lag+money_level | early | pin $10-50k | 4-4 | 50.0 | -2.6 | -2.0 | 0.55 |
| book_lag+money_moving | early | pin $10-50k | 3-1 | 75.0 | 25.9 | 46.3 | 0.35 |
| book_lag+sharp_gap | early | pin $10-50k | 6-4 | 60.0 | 12.3 | 21.7 | -0.89 |
| money_moving+rlm_quiet | early | pin $10-50k | 3-0 | 100.0 | 52.1 | 88.9 | 0.5 |
| pin_value+rlm_quiet | early | pin $10-50k | 1-1 | 50.0 | -6.2 | -8.4 | 0.0 |
| consensus_gap+money_level | early | pin $10-50k | 9-7 | 56.2 | 9.4 | 11.6 | 0.84 |
| consensus_gap+pin_value | early | pin $10-50k | 5-7 | 41.7 | -1.7 | -0.0 | 0.32 |
| book_lag+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.0 | 108.0 | 1.9 |
| book_lag+pre_move | early | pin $10-50k | 4-0 | 100.0 | 64.9 | 109.8 | -1.85 |
| consensus_gap+money_moving | early | pin $10-50k | 3-2 | 60.0 | 26.3 | 50.8 | 1.34 |
| consensus_gap+pin_rlm | early | pin $10-50k | 2-5 | 28.6 | 0.5 | -24.6 | 0.64 |
| money_moving+pin_rlm | early | pin $10-50k | 1-0 | 100.0 | 72.0 | 108.0 | 1.9 |
| money_moving+pre_move | early | pin $10-50k | 2-2 | 50.0 | 22.0 | 42.0 | 1.17 |
| pin_rlm+pre_move | early | pin $10-50k | 2-6 | 25.0 | -3.0 | -34.0 | 0.5 |
| pin_rlm+sharp_gap | early | pin $10-50k | 2-6 | 25.0 | -3.0 | -34.0 | 0.5 |
| follow_move+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_quiet+rlm_ratio | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| rlm_quiet+sharp_gap | early | pin $10-50k | 2-2 | 50.0 | 0.0 | -8.4 | 0.12 |
| rlm_ratio+sharp_gap | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 22.2 | 0.17 |
| follow_move+pin_move | early | pin $10-50k | 8-11 | 42.1 | -11.5 | -19.1 | -0.05 |
| pin_move+pin_value | early | pin $10-50k | 5-6 | 45.5 | -5.9 | -16.4 | 0.58 |
| pin_move+sharp_gap | early | pin $10-50k | 9-12 | 42.9 | -7.1 | -21.5 | -0.73 |
| consensus_gap+follow_move | early | pin $10-50k | 1-1 | 50.0 | -6.2 | -8.4 | 0.5 |
| book_lag+pin_move | early | pin $10-50k | 2-1 | 66.7 | 5.2 | 24.4 | 1.67 |
| book_lag+pin_value | early | pin $10-50k | 4-0 | 100.0 | 50.9 | 156.0 | 0.65 |
| consensus_gap+pin_move | early | pin $10-50k | 1-7 | 12.5 | -28.1 | -76.7 | 1.46 |
| pin_move+pin_rlm | early | pin $10-50k | 0-3 | 0.0 | -28.0 | -100.0 | -0.43 |
| pin_move+pre_move | early | pin $10-50k | 0-3 | 0.0 | -28.0 | -100.0 | -0.43 |
| pin_value+pre_move | early | pin $10-50k | 0-4 | 0.0 | -32.0 | -100.0 | -0.5 |
| money_moving+rlm | early | pin $10-50k | 2-0 | 100.0 | 56.2 | 91.6 | 0.75 |
| pin_rlm+pin_value | early | pin $10-50k | 0-1 | 0.0 | -28.0 | -100.0 | 4.3 |
| pin_move+rlm | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 27.3 | 0.67 |
| pin_move+rlm_quiet | early | pin $10-50k | 2-1 | 66.7 | 18.7 | 27.3 | 0.67 |
| money_moving+rlm_ratio | early | pin $10-50k | 1-0 | 100.0 | 56.2 | 83.3 | 0.5 |
| pin_value+rlm | early | pin $10-50k | 0-1 | 0.0 | -56.2 | -100.0 | 0.0 |
| follow_move+rlm | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| follow_move+sharp_gap | early | pin $50k+ | 2-1 | 66.7 | 18.7 | 21.8 | 0.0 |
| rlm+rlm_quiet | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+rlm_ratio | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_quiet+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| rlm_ratio+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -43.8 | -100.0 | 0.0 |
| money_level+sharp_gap | early | pin $50k+ | 2-3 | 40.0 | -25.6 | -36.7 | 1.08 |
| consensus_gap+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 80.0 | 0.0 |
| follow_move+pin_value | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| pin_value+sharp_gap | early | pin $50k+ | 2-0 | 100.0 | 50.0 | 82.7 | 0.0 |
| consensus_gap+follow_move | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+sharp_gap | early | pin $50k+ | 1-2 | 33.3 | -13.4 | -39.3 | 0.87 |
| follow_move+money_level | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| money_level+pin_value | early | pin $50k+ | 1-0 | 100.0 | 43.8 | 82.0 | 0.0 |
| consensus_gap+pre_move | early | pin $50k+ | 0-1 | 0.0 | -28.0 | -100.0 | 2.1 |
| pre_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -28.0 | -100.0 | 2.1 |
| money_level+pin_move | early | pin $50k+ | 0-1 | 0.0 | -72.0 | -100.0 | 5.4 |
| pin_move+sharp_gap | early | pin $50k+ | 0-1 | 0.0 | -72.0 | -100.0 | 5.4 |
| money_level+pin_value | early | pin limit <$10k | 15-15 | 50.0 | -1.6 | -5.5 | -0.18 |
| money_level+sharp_gap | early | pin limit <$10k | 72-38 | 65.5 | 10.9 | 18.4 | -0.15 |
| pin_value+sharp_gap | early | pin limit <$10k | 19-22 | 46.3 | 1.6 | -4.5 | 0.47 |
| consensus_gap+follow_move | early | pin limit <$10k | 0-2-1 | 0.0 | -42.1 | -66.7 | -1.0 |
| consensus_gap+rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.0 | -100.0 | 0.5 |
| consensus_gap+rlm_quiet | early | pin limit <$10k | 0-1 | 0.0 | -28.0 | -100.0 | 0.5 |
| follow_move+rlm | early | pin limit <$10k | 3-7 | 30.0 | -16.0 | -42.4 | 0.1 |
| follow_move+rlm_quiet | early | pin limit <$10k | 2-7 | 22.2 | -24.4 | -57.4 | 0.06 |
| rlm+rlm_quiet | early | pin limit <$10k | 2-6 | 25.0 | -21.5 | -52.1 | 0.19 |
| pin_move+pin_value | early | pin limit <$10k | 8-11 | 42.1 | -4.4 | 5.3 | 0.92 |
| consensus_gap+pin_move | early | pin limit <$10k | 8-5 | 61.5 | 29.2 | 82.7 | 1.45 |
| consensus_gap+sharp_gap | early | pin limit <$10k | 16-27-1 | 37.2 | 5.5 | 1.0 | 0.03 |
| money_level+money_moving | early | pin limit <$10k | 15-11 | 57.7 | 3.6 | 3.6 | -1.08 |
| pin_move+sharp_gap | early | pin limit <$10k | 29-12 | 70.7 | 18.7 | 44.9 | 0.78 |
| follow_move+money_level | early | pin limit <$10k | 7-4-1 | 63.6 | 8.7 | 19.1 | -0.92 |
| follow_move+money_moving | early | pin limit <$10k | 1-1 | 50.0 | -14.1 | -21.9 | -1.55 |
| consensus_gap+money_level | early | pin limit <$10k | 6-2-1 | 75.0 | 27.0 | 29.5 | -2.73 |
| money_level+pre_move | early | pin limit <$10k | 2-3 | 40.0 | -3.1 | -24.4 | -1.82 |
| pre_move+sharp_gap | early | pin limit <$10k | 24-39-1 | 38.1 | 1.5 | -3.3 | -0.02 |
| consensus_gap+pin_value | early | pin limit <$10k | 4-14 | 22.2 | -10.7 | -30.9 | 1.79 |
| money_moving+sharp_gap | early | pin limit <$10k | 10-14 | 41.7 | -6.3 | -21.9 | -0.85 |
| consensus_gap+pin_rlm | early | pin limit <$10k | 4-7 | 36.4 | 8.3 | 24.7 | -0.33 |
| consensus_gap+pre_move | early | pin limit <$10k | 9-21-1 | 30.0 | 2.0 | 1.0 | -0.19 |
| money_level+pin_rlm | early | pin limit <$10k | 0-1 | 0.0 | -28.0 | -100.0 | -10.6 |
| pin_rlm+pre_move | early | pin limit <$10k | 8-9 | 47.1 | 15.3 | 36.8 | -0.06 |
| pin_rlm+sharp_gap | early | pin limit <$10k | 8-9 | 47.1 | 15.3 | 36.8 | -0.06 |
| money_moving+pin_value | early | pin limit <$10k | 4-6 | 40.0 | -5.6 | -24.6 | -0.2 |
| pin_value+pre_move | early | pin limit <$10k | 4-12 | 25.0 | -10.6 | -31.8 | 0.92 |
| consensus_gap+money_moving | early | pin limit <$10k | 2-1 | 66.7 | 33.4 | 29.7 | -2.23 |
| money_moving+pre_move | early | pin limit <$10k | 1-6 | 14.3 | -27.5 | -73.3 | 0.57 |
| follow_move+sharp_gap | early | pin limit <$10k | 5-4 | 55.6 | 3.5 | 8.7 | 0.06 |
| pin_rlm+pin_value | early | pin limit <$10k | 1-4 | 20.0 | -8.0 | 6.0 | 0.1 |
| money_level+pin_move | early | pin limit <$10k | 32-13 | 71.1 | 9.5 | 17.6 | 0.59 |
| book_lag+consensus_gap | early | pin limit <$10k | 2-3 | 40.0 | 6.3 | -18.6 | 0.6 |
| follow_move+pin_move | early | pin limit <$10k | 3-5 | 37.5 | -17.1 | -27.3 | -0.12 |
| follow_move+pin_value | early | pin limit <$10k | 0-2 | 0.0 | -56.2 | -100.0 | 0.5 |
| pin_move+rlm | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+rlm_quiet | early | pin limit <$10k | 1-3 | 25.0 | -28.1 | -52.3 | 0.25 |
| pin_move+pin_rlm | early | pin limit <$10k | 7-2 | 77.8 | 42.6 | 116.1 | 0.96 |
| pin_move+pre_move | early | pin limit <$10k | 7-2 | 77.8 | 42.6 | 116.1 | 0.96 |
| book_lag+money_level | early | pin limit <$10k | 2-1 | 66.7 | -0.0 | 8.5 | -1.43 |
| book_lag+pin_move | early | pin limit <$10k | 3-0 | 100.0 | 47.9 | 81.8 | -1.97 |
| book_lag+pin_value | early | pin limit <$10k | 1-0 | 100.0 | 43.8 | 87.0 | 1.0 |
| book_lag+sharp_gap | early | pin limit <$10k | 2-0 | 100.0 | 57.9 | 103.5 | -0.7 |
| money_moving+pin_move | early | pin limit <$10k | 1-3 | 25.0 | -31.0 | -60.0 | -0.47 |
| book_lag+pin_rlm | early | pin limit <$10k | 1-0 | 100.0 | 72.0 | 120.0 | -2.4 |
| book_lag+pre_move | early | pin limit <$10k | 1-0 | 100.0 | 72.0 | 120.0 | -2.4 |
| follow_move+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm+rlm_ratio | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| rlm_ratio+sharp_gap | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -3.7 | -0.25 |
| money_level+rlm | early | pin limit <$10k | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_level+rlm_ratio | early | pin limit <$10k | 1-0 | 100.0 | 56.2 | 92.6 | 0.5 |
| money_delta+money_moving | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+pin_value | early | pin limit <$10k | 1-1 | 50.0 | 6.2 | -6.5 | -1.0 |
| money_delta+sharp_gap | early | pin limit <$10k | 0-1 | 0.0 | -43.8 | -100.0 | -2.0 |
