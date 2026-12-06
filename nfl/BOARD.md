# NFL board

Generated 2026-12-06 21:04 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 36.5 | — | 36.5 | 28% | 1.36 | 5-10 fit · 1-11 fwd |
| FanDuel moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | FanDuel | 265 -> 260 | — | 260 | 14% | 2.29 | 6-14 fit · 1-9 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 36.5 | — | 36.5 | 28% | 1.36 | 6-14 fit · 1-9 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 8.5 | — | 8.5 | 26% | 0.88 | 9-32 fit · 14-26-1 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | moneyline | home | FanDuel | 430 -> 360 | — | 360 | 4% | 0.75 | 9-32 fit · 14-26-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 106 | — | 106 | 29% | 0.62 | 9-32 fit · 14-26-1 fwd |
| line moved off the public (no ratio test) | Philadelphia Eagles @ Arizona Cardinals | moneyline | home | FanDuel | 180 -> 176 | **+0.7** | 176 | 8% | 0.5 | 9-32 fit · 14-26-1 fwd |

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
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away **SPLIT** | +64 | 5-2 | -3.5 (-120) | -3.5 |  | -4 ($100,000) | +0.5 |  | 73% / 77% | 48977 | money_delta->home (3-14 fit · 3-6 fwd); money_level->away (25-17 fit · 15-13-1 fwd); sharp_gap->away (17-25 fit · 10-15-1 fwd); money_moving->home (10-21 fit · 9-17-1 fwd); consensus_gap->away (5-3 fit · 2-2-1 fwd); pin_value->away (16-3 fit · 8-4 fwd); pin_move->away (8-10 fit · 5-17 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home **SPLIT** | +16.9 | 3-2 | -6.5 (-116) | -6.5 |  | -7 ($50,000) | +0.5 |  | 35% / 40% | 22865 | money_level->away (25-17 fit · 15-13-1 fwd); sharp_gap->home (17-25 fit · 10-15-1 fwd); money_moving->away (10-21 fit · 9-17-1 fwd); pin_value->home (16-3 fit · 8-4 fwd); pin_move->home (8-10 fit · 5-17 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over **SPLIT** | +10.8 | 3-2 | 44.5 (-110) | 42.5 | 2 | 44.5 ($20,000) |  |  | 65% / 64% | 59322 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-5 fwd); money_level->over (23-19 fit · 15-15 fwd*); sharp_gap->under (21-22 fit · 13-13 fwd); pin_move->over (14-13 fit · 22-4 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +10.1 | 3-2 | 44.5 (-110) | 43.5 | 1 | 44.5 ($20,000) **retraced +1** |  |  | 78% / 80% | 68021 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-5 fwd); money_level->over (23-19 fit · 15-15 fwd*); sharp_gap->over (21-22 fit · 13-13 fwd); money_moving->under (15-18 fit · 17-12 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +5 | 3-3 | -2500 (-2500) | -1600 | 2 | -1393 ($75,000) |  |  | 96% / 80% | 52309 | follow_move->home (17-18 fit · 8-19 fwd); money_level->home (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-14 fwd); consensus_gap->away (13-30 fit · 10-20 fwd*); pin_value->away (2-7 fit · 3-8 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | +5 | 1-1 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 77% / 77% | 22865 | money_level->over (23-19 fit · 15-15 fwd*); money_moving->under (15-18 fit · 17-12 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-120) | 16.5 |  | 17.5 ($5,000) | -1 |  | 0% / 0% | 48977 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +2.3 | 1-0 | 20.5 (-111) | 21.5 | 1 | 20.5 ($5,000) |  |  | 0% / 0% | 48977 | follow_move->under (9-7 fit · 12-5 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +2.3 | 1-0 | 27.5 (-102) | 26.5 | 1 | 27.5 ($5,000) |  |  | 0% / 0% | 68021 | follow_move->over (9-7 fit · 12-5 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 18.5 (-115) | 17.5 | 1 | 17.5 ($5,000) | +1 |  | 0% / 0% | 59322 | follow_move->over (9-7 fit · 12-5 fwd); pin_value->under (14-12 fit · 5-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 18.5 (-108) | 21.5 | 3 | 22.5 ($5,000) | +4 |  | 0% / 0% | 47407 | follow_move->under (9-7 fit · 12-5 fwd); pin_value->over (14-12 fit · 5-14 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-128) | 9.5 |  | 10.5 ($5,000) | -1 |  | 0% / 0% | 52309 | pin_value->over (14-12 fit · 5-14 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | away **SPLIT** | -8 | 4-2 | 7 (-115) | 5.5 | 1.5 | 7 ($100,000) |  |  | 51% / 52% | 59322 | follow_move->home (16-21 fit · 8-19-1 fwd); money_level->away (25-17 fit · 15-13-1 fwd); sharp_gap->away (17-25 fit · 10-15-1 fwd); money_moving->away (10-21 fit · 9-17-1 fwd); consensus_gap->away (5-3 fit · 2-2-1 fwd); pin_move->home (8-10 fit · 5-17 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | under **SPLIT** | -10.9 | 3-2 | 38.5 (-120) | 38.5 |  | 38 ($20,000) | -0.5 |  | 21% / 19% | 48977 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-15 fwd*); sharp_gap->over (21-22 fit · 13-13 fwd); money_moving->under (15-18 fit · 17-12 fwd); pin_value->under (12-11 fit · 9-6 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -15.1 | 4-2 | 250 (+250) | 235 | 1.3 | 248 ($75,000) **retraced +2** |  |  | 7% / 11% | 59322 | money_delta->away (4-5 fit · 3-4 fwd); follow_move->home (17-18 fit · 8-19 fwd); money_level->home (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-14 fwd); consensus_gap->away (13-30 fit · 10-20 fwd*) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under **SPLIT** | -18.1 | 4-2 | 36.5 (-100) | 36.5 |  | 37 ($20,000) | +0.5 |  | 27% / 29% | 52309 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-15 fwd*); sharp_gap->under (21-22 fit · 13-13 fwd); money_moving->under (15-18 fit · 17-12 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-4 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | home **SPLIT** | -51.1 | 4-4 | 176 (+176) | 180 | 0.5 | 186 ($75,000) |  | away 92% | 8% / 4% | 48977 | follow_move->home (17-18 fit · 8-19 fwd); rlm->home (4-16 fit · 1-11 fwd); rlm_quiet->home (2-15 fit · 1-10 fwd); money_level->away (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-14 fwd); consensus_gap->home (13-30 fit · 10-20 fwd*); pin_move->away (15-11 fit · 7-18 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -59.3 | 5-3 | 106 (+106) | 128 | 4.7 | 115 ($75,000) |  | away 71% | 29% / 18% | 47407 | follow_move->home (17-18 fit · 8-19 fwd); rlm->home (4-16 fit · 1-11 fwd); rlm_quiet->home (2-15 fit · 1-10 fwd); money_level->away (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-14 fwd); consensus_gap->home (13-30 fit · 10-20 fwd*); pin_move->home (15-11 fit · 7-18 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -60.8 | 4-2 | 8.5 (-110) | 13 | 4.5 | 8.5 ($100,000) |  | away 74% | 26% / 23% | 68021 | follow_move->home (16-21 fit · 8-19-1 fwd); rlm->home (1-11 fit · 3-12-1 fwd); rlm_quiet->home (1-9 fit · 3-11-1 fwd); money_level->away (25-17 fit · 15-13-1 fwd); sharp_gap->away (17-25 fit · 10-15-1 fwd); pin_move->home (8-10 fit · 5-17 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away **SPLIT** | -72 | 6-2 | 260 (+260) | 265 | 0.6 | 255 ($30,000) |  | home 86% | 14% / 32% | 22865 | follow_move->away (17-18 fit · 8-19 fwd); rlm->away (4-16 fit · 1-11 fwd); rlm_ratio->away (3-7 fit · 0-5 fwd); rlm_quiet->away (2-15 fit · 1-10 fwd); money_level->home (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-14 fwd); consensus_gap->away (13-30 fit · 10-20 fwd*) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -75.8 | 6-3 | 360 (+360) | 430 | 2.9 | 309 ($100,000) |  | away 96% | 4% / 3% | 68021 | follow_move->home (17-18 fit · 8-19 fwd); rlm->home (4-16 fit · 1-11 fwd); rlm_quiet->home (2-15 fit · 1-10 fwd); money_level->away (35-7 fit · 23-7 fwd*); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-14 fwd); consensus_gap->home (13-30 fit · 10-20 fwd*); pin_value->home (2-7 fit · 3-8 fwd); pin_move->home (15-11 fit · 7-18 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-125) | 25.5 | 1 | 27.5 ($5,000) | -1 |  | 0% / 0% | 52309 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-102) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 22865 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under | -5.7 | 9-1 | 36.5 (-115) | 40.5 | 4 | 36.5 ($20,000) |  | over 72% | 28% / 38% | 47407 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-5 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-15 fwd*); sharp_gap->under (21-22 fit · 13-13 fwd); money_moving->under (15-18 fit · 17-12 fwd); pin_move->under (14-13 fit · 22-4 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -9.2 | 1-1 | 17.5 (+102) | 15.5 | 2 | 16.5 ($5,000) | +1 |  | 0% / 0% | 68021 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->under (17-12 fit · 9-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-113) | 24.5 | 2 | 24.5 ($5,000) | +2 |  | 0% / 0% | 59322 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->under (17-12 fit · 9-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 17.5 (-125) | 19.5 | 2 | 19.5 ($5,000) | +2 |  | 0% / 0% | 47407 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -16.3 | 7-0 | -16.5 (-120) | -15.5 | 1 | -17.5 ($100,000) | +1 |  | 60% / 68% | 52309 | follow_move->home (16-21 fit · 8-19-1 fwd); money_level->home (25-17 fit · 15-13-1 fwd); sharp_gap->home (17-25 fit · 10-15-1 fwd); money_moving->home (10-21 fit · 9-17-1 fwd); consensus_gap->home (5-3 fit · 2-2-1 fwd); pin_value->home (16-3 fit · 8-4 fwd); pin_move->home (8-10 fit · 5-17 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -41.2 | 6-0 | 2.5 (-120) | 3 | 0.5 | 2.5 ($100,000) |  |  | 46% / 51% | 47407 | follow_move->home (16-21 fit · 8-19-1 fwd); money_level->home (25-17 fit · 15-13-1 fwd); sharp_gap->home (17-25 fit · 10-15-1 fwd); money_moving->home (10-21 fit · 9-17-1 fwd); consensus_gap->home (5-3 fit · 2-2-1 fwd); pin_move->home (8-10 fit · 5-17 fwd) |

