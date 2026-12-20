# NFL board

Generated 2026-12-20 19:33 UTC. Upcoming games with a FanDuel line, grouped by how many signals
agree on each market. Every game is listed; nothing is cut. Each call shows that
signal's graded CLOSE record so far, so you can see which ones are earning.

`Pin` is Pinnacle's number and the size it will take — **Gate A, a price floor and
a guide to which book to use. It is not a veto.** `gap` is FanDuel minus Pinnacle in
points. `public` names the ticket majority when it is over 60% — when the line has
moved the other way, `rlm` fires.

This is analysis, not picks.

## FLAGGED — reverse line movement with split confirmation

The crowd holds the tickets on the other side, the money on this side is
outsized relative to its ticket count (>= 1.2x), and the number moved
here anyway. Pinnacle tier first: that is the sharp book moving, not a retail
book reacting to its own flow.


`moved` is **that tier's own book** moving — Pinnacle's number for the Pinnacle
tier, FanDuel's for the FanDuel tier. `FD now` is what you would actually be
buying. Those are two different books and this table used to print one next to
the other in a single row.

`retraced` is how far Pinnacle's number has already come BACK against the move
in the `moved` column. `moved` compares first-seen with current, so a number
that went 136.5 -> 131 -> 135 prints as a drop while it is actually climbing.
A large `retraced` means the move is finished and reversing, and you would be
buying the wrong end of it. This is shown, not gated -- it is not a signal.

| tier | game | market | side | book | moved | retraced | FD now | tickets | money/tix | record |
|---|---|---|---|---|---|---|---|---|---|---|
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 36.5 | 20% | 2.15 | 5-10 fit · 12-22 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 36.5 | — | 36.5 | 20% | 2.15 | 6-14 fit · 11-20 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 172 | **+1.9** | 172 | 17% | 0.76 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -3.5 | **+0.5** | -3.5 | 21% | 1.14 | 9-32 fit · 34-43-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 25% | 0.76 | 9-32 fit · 34-43-1 fwd |

Ranked by **weighted ROI**: each agreeing signal contributes its own return per
unit risked, and contributes nothing until it has 30 decided outcomes. A signal
earns positive weight only if it **both** beats its own base rate and makes
money. Hit-rate edge alone is blind to price — `money_level` on CBB moneylines
beats its base rate by 3.6 points while returning −3.5%, because it lays −880
favourites, and on 2026-11-17 that ranked a −880 chalk first on the board.
Raw agreement count is shown too, but it is the weaker number — a
market can have seven signals agreeing where four of them have losing records.

**SPLIT** marks a market where at least two signals point each way. Those average
to a weak score and land in band D looking empty, when in fact our inputs are
in conflict — usually the markets worth the most attention. They sort first
inside whatever band they fall in.

Each call shows **two** records: `fit` (the games the signal was chosen on —
before 2026-11-21, so a good number there proves nothing) and `fwd` (games
since, which it had no hand in choosing). A `*` means the weight came from the
forward record, which happens once that record reaches 30 decided
outcomes. No asterisk means the lean rests on fitted numbers only.

## A  weighted ROI >= +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +41.2 | 4-3 | 43.5 (-116) | 44.5 | 1 | 43.5 ($20,000) |  | over 75% | 25% / 19% | 38925 | follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->under (14-13 fit · 38-10 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +29.1 | 9-2 | 36.5 (-105) | 38.5 | 2 | 37.5 ($10,000) | +1 | over 80% | 20% / 43% | 19341 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->under (10-9 fit · 33-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->under (15-18 fit · 30-27 fwd*); pin_value->over (12-11 fit · 14-13 fwd); pin_move->under (14-13 fit · 38-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away **SPLIT** | +24.2 | 5-2 | -4.5 (-110) | -3 | 1.5 | -5 ($100,000) | +0.5 |  | 53% / 55% | 38925 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); consensus_gap->home (5-3 fit · 6-9-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over | +51.8 | 4-0 | 51.5 (-114) | 51.5 |  | 51.5 ($20,000) |  |  | 81% / 89% | 50451 | money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +51.7 | 3-0 | 44.5 (-112) | 44.5 |  | 44.5 ($20,000) **retraced +1** |  |  | 75% / 78% | 56863 | money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->over (21-22 fit · 32-23 fwd*); pin_move->over (14-13 fit · 38-10 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +27.6 | 5-0 | -6.5 (-120) | -4.5 | 2 | -7 ($100,000) | +0.5 |  | 73% / 74% | 56863 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->away (17-25 fit · 28-24-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home | +27.6 | 7-1 | -3.5 (-115) | -2.5 | 1 | -4 ($100,000) | +0.5 | away 79% | 21% / 24% | 59645 | follow_move->home (16-21 fit · 24-28-1 fwd*); rlm->home (1-11 fit · 10-15-1 fwd); rlm_quiet->home (1-9 fit · 10-15-1 fwd); money_level->away (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->home (10-21 fit · 21-33-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 20-28 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +14.1 | 3-1 | -10.5 (-110) | -10.5 |  | -10.5 ($30,000) |  |  | 51% / 54% | 19341 | money_level->home (25-17 fit · 28-30-1 fwd*); sharp_gap->home (17-25 fit · 28-24-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | away **SPLIT** | +3.7 | 5-2 | 168 (+168) | 164 | 0.5 | 164 ($75,000) **retraced +4.2** |  |  | 37% / 72% | 59645 | money_delta->away (4-5 fit · 5-12 fwd); follow_move->home (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_move->home (15-11 fit · 21-27 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away **SPLIT** | +1.9 | 4-3 | -225 (-225) | -178 | 5.3 | -201 ($75,000) **retraced +3.4** |  |  | 83% / 82% | 38925 | follow_move->away (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->home (13-30 fit · 20-40 fwd*); pin_value->home (2-7 fit · 4-16 fwd); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | over | +2.6 | 3-1 | 45.5 (-112) | 45.5 |  | 46 ($20,000) **retraced +1.5** | -0.5 |  | 73% / 72% | 59645 | money_level->over (23-19 fit · 36-24 fwd*); sharp_gap->under (21-22 fit · 32-23 fwd*); money_moving->over (15-18 fit · 30-27 fwd*); pin_value->over (12-11 fit · 14-13 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +1.9 | 5-1 | -310 (-310) | -295 | 0.8 | -283 ($75,000) **retraced +1.2** |  |  | 97% / 98% | 56863 | follow_move->away (17-18 fit · 28-29 fwd*); money_level->away (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->home (13-30 fit · 20-40 fwd*); pin_move->away (15-11 fit · 21-27 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +1.8 | 1-1 | 26.5 (-111) | 25.5 | 1 | 24.5 ($3,000) | +2 |  | 0% / 0% | 56863 | follow_move->over (9-7 fit · 19-16 fwd*); pin_value->under (14-12 fit · 16-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +1.8 | 1-1 | 12.5 (-104) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 19341 | follow_move->under (9-7 fit · 19-16 fwd*); pin_value->over (14-12 fit · 16-22 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -1.9 | 5-3 | 172 (+172) | 180 | 1 | 175 ($75,000) **retraced +1.9** |  | home 83% | 17% / 13% | 50451 | follow_move->away (17-18 fit · 28-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->home (21-19 fit · 18-37 fwd*); money_moving->home (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*); pin_move->away (15-11 fit · 21-27 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | away **SPLIT** | -1.9 | 3-2 | 460 (+460) | 440 | 0.6 | 470 ($20,000) |  |  | 4% / 10% | 19341 | follow_move->home (17-18 fit · 28-29 fwd*); money_level->home (35-7 fit · 42-18 fwd*); sharp_gap->away (21-19 fit · 18-37 fwd*); money_moving->away (14-19 fit · 23-33 fwd*); consensus_gap->away (13-30 fit · 20-40 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (-113) | 20.5 | 1 | 21.5 ($3,000) | +2 |  | 0% / 0% | 38925 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-19 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-128) | 23.5 |  | 24.5 ($3,000) | -1 |  | 0% / 0% | 38925 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away | +0 | 4-0 | 3.5 (-105) | 6 | 2.5 | 3.5 ($100,000) |  |  | 53% / 53% | 50451 | follow_move->away (16-21 fit · 24-28-1 fwd*); money_level->away (25-17 fit · 28-30-1 fwd*); money_moving->away (10-21 fit · 21-33-1 fwd*); pin_move->away (8-10 fit · 20-28 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 28.5 (-108) | 27.5 | 1 | 28.5 ($3,000) |  |  | 0% / 0% | 50451 | follow_move->over (9-10 fit · 19-21 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-100) | 23.5 |  | 22.5 ($3,000) | -1 |  | 0% / 0% | 50451 | pin_value->under (14-12 fit · 16-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_home | under | +0 | 1-1 | 18.5 (-106) | 19.5 | 1 | 19.5 ($3,000) | +1 |  | 0% / 0% | 56863 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-19 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-113) | 20.5 |  | 21.5 ($3,000) | -1 |  | 0% / 0% | 59645 | pin_value->over (14-12 fit · 16-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_home | under | +0 | 1-1 | 23.5 (-106) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 19341 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 21-19 fwd*) |

