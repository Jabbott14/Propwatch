# NFL board

Generated 2026-12-05 18:22 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | spread | home | Pinnacle | 8 -> 7.5 | **+1** | 7 | 37% | 1.32 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | Pinnacle | 42 -> 41 | — | 40.5 | 34% | 1.5 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 284 | **+1.7** | 280 | 4% | 1.25 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 246 | **+0.6** | 265 | 14% | 2.43 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 37 | — | 37.5 | 17% | 1.65 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | Pinnacle | 49.5 -> 43 | — | 43.5 | 20% | 1.45 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 147 | **+0.6** | 140 | 17% | 1.24 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 20% | 1.4 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 3.5 | — | 3.5 | 22% | 1.45 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | total | under | Pinnacle | 48.5 -> 43.5 | — | 42.5 | 29% | 1.41 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | Pinnacle | 225 -> 180 | — | 166 | 5% | 1.2 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | FanDuel | 42.5 -> 40.5 | — | 40.5 | 34% | 1.5 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 37.5 | — | 37.5 | 17% | 1.65 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 43.5 | — | 43.5 | 20% | 1.45 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | FanDuel | 154 -> 140 | **+0.6** | 140 | 17% | 1.24 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 3.5 | — | 3.5 | 22% | 1.45 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 42.5 | — | 42.5 | 29% | 1.41 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 166 | — | 166 | 5% | 1.2 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 29% | 0.62 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | moneyline | home | FanDuel | 430 -> 370 | — | 370 | 5% | 1.0 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | total | under | FanDuel | 44.5 -> 43.5 | **+0.5** | 43.5 | 38% | 0.89 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | moneyline | home | FanDuel | 260 -> 220 | — | 220 | 6% | 0.33 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 108 | — | 108 | 31% | 0.61 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 21% | 0.76 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 280 -> 240 | — | 240 | 6% | 1.17 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Philadelphia Eagles @ Arizona Cardinals | moneyline | home | FanDuel | 180 -> 168 | **+2** | 168 | 9% | 0.67 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ New York Giants | total | under | FanDuel | 46.5 -> 45.5 | — | 45.5 | 22% | 0.86 | 9-32 fit · 14-24-1 fwd |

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
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +80 | 4-3 | -6.5 (-115) | -5.5 | 1 | -7 ($30,000) | +0.5 |  | 60% / 56% | 13692 | money_delta->away (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | +50.4 | 5-2 | -6.5 (-110) | -5.5 | 1 | -7 ($10,000) | +0.5 |  | 68% / 73% | 15873 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | away **SPLIT** | +36.8 | 3-3 | -295 (-295) | -270 | 1.8 | -290 ($5,000) **retraced +1.5** |  |  | 95% / 92% | 15873 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away **SPLIT** | +30.5 | 4-2 | -330 (-330) | -245 | 5.4 | -290 ($3,000) |  |  | 96% / 98% | 21911 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +24.9 | 4-3 | -2500 (-2500) | -1600 | 2 | -1405 ($10,000) |  |  | 96% / 70% | 13581 | follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away | +33.7 | 4-1 | -3.5 (-115) | -3.5 |  | -4.5 ($20,000) | +1 |  | 78% / 79% | 10738 | money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | home **SPLIT** | +16.9 | 4-3 | 6.5 (-116) | 5.5 | 1 | 6 ($20,000) | +0.5 |  | 15% / 11% | 18018 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over **SPLIT** | +7.4 | 2-2 | 38.5 (-105) | 38.5 |  | 38 ($3,000) | +0.5 |  | 80% / 84% | 10738 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-120) | 18.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 18018 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-118) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 10738 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +2.3 | 1-0 | 20.5 (-113) | 21.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 10738 | follow_move->under (9-7 fit · 12-4 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | tt_away | over | +2 | 1-1 | 17.5 (-106) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 10970 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 23.5 (-115) | 27.5 | 4 | 27.5 ($2,000) | +4 |  | 0% / 0% | 19765 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_away | under | +2 | 1-1 | 24.5 (-128) | 25.5 | 1 | 25.5 ($2,000) | +1 |  | 0% / 0% | 21007 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-115) | 28.5 | 2 | 28.5 ($2,000) | +2 |  | 0% / 0% | 21911 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 20.5 (-128) | 22.5 | 2 | 22.5 ($2,000) | +2 |  | 0% / 0% | 21744 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_away | under | +2 | 1-1 | 25.5 (-115) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 18018 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 19.5 (-104) | 17.5 | 2 | 17.5 ($2,000) | +2 |  | 0% / 0% | 13692 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 19.5 (-113) | 21.5 | 2 | 22.5 ($2,000) | +3 |  | 0% / 0% | 15237 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | under | +0.3 | 9-1 | 40.5 (-105) | 42.5 | 2 | 41 ($3,000) | +0.5 | over 66% | 34% / 51% | 21007 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); money_level->under (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-120) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 13581 | pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-130) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 15499 | pin_value->over (14-12 fit · 4-14 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under **SPLIT** | -1.1 | 8-2 | 42.5 (-105) | 48.5 | 6 | 43.5 ($3,000) | +1 | over 71% | 29% / 41% | 19765 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under **SPLIT** | -7.5 | 4-2 | 43.5 (-106) | 44.5 | 1 | 43.5 ($5,000) |  | over 62% | 38% / 34% | 18018 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home **SPLIT** | -8.4 | 4-3 | 2.5 (-115) | 3 | 0.5 | 2.5 ($30,000) |  |  | 42% / 40% | 15237 | follow_move->home (16-21 fit · 8-18-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | under **SPLIT** | -13.3 | 4-3 | 45.5 (-104) | 46.5 | 1 | 46 ($3,000) | +0.5 | over 78% | 22% / 19% | 15873 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | under **SPLIT** | -24 | 3-3 | 41.5 (-110) | 40.5 | 1 | 41.5 ($5,000) |  |  | 32% / 37% | 10970 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -35 | 4-3 | 265 (+265) | 235 | 2.4 | 263 ($20,000) |  |  | 6% / 8% | 13692 | money_delta->away (4-5 fit · 3-4 fwd); follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -51.1 | 5-3 | 280 (+280) | 280 |  | 284 ($10,000) **retraced +1.7** |  |  | 4% / 5% | 21007 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); book_lag->away (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 7-17 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -60.7 | 5-4 | 9.5 (-115) | 13 | 3.5 | 10 ($20,000) | -0.5 | away 71% | 29% / 18% | 15499 | follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away **SPLIT** | -65.1 | 5-2 | 265 (+265) | 265 |  | 246 ($10,000) |  |  | 14% / 34% | 10814 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -77.4 | 5-4 | 7 (-106) | 5.5 | 1.5 | 7.5 ($20,000) **retraced +1** | -0.5 |  | 37% / 49% | 21007 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | home **SPLIT** | -79.2 | 4-3 | 220 (+220) | 260 | 3.5 | 234 ($10,000) |  | away 94% | 6% / 2% | 18018 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -81.2 | 8-2 | 140 (+140) | 154 | 2.4 | 147 ($10,000) |  | home 83% | 17% / 21% | 21744 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_ratio->away (3-7 fit · 0-5 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -83.3 | 5-3 | 108 (+108) | 128 | 4.2 | 113 ($20,000) |  | away 69% | 31% / 19% | 15237 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -87.6 | 5-2 | 370 (+370) | 430 | 2.4 | 363 ($10,000) |  | away 95% | 5% / 5% | 15499 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | home **SPLIT** | -89.3 | 4-3 | 168 (+168) | 180 | 1.6 | 176 ($10,000) **retraced +2** |  | away 91% | 9% / 6% | 10738 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away **SPLIT** | -107.3 | 5-3 | 5.5 (-100) | 6.5 | 1 | 6 ($20,000) | -0.5 | home 79% | 21% / 16% | 10970 | follow_move->away (16-21 fit · 8-18-1 fwd); rlm->away (1-11 fit · 3-11-1 fwd); rlm_quiet->away (1-9 fit · 3-10-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-113) | 25.5 | 1 | 27.5 ($2,000) | -1 |  | 0% / 0% | 13581 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | -4.6 | 1-0 | 16.5 (-113) | 17.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 21007 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-108) | 20.5 | 1 | 19.5 ($2,000) |  |  | 0% / 0% | 15873 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-122) | 15.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 15499 | follow_move->over (9-10 fit · 10-10 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-106) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 10814 | follow_move->under (9-10 fit · 10-10 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | -8.7 | 3-0 | 51.5 (-105) | 51.5 |  | 51.5 ($5,000) |  |  | 76% / 79% | 10814 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | -9 | 5-0 | 44.5 (-112) | 42.5 | 2 | 44.5 ($5,000) |  |  | 67% / 71% | 13692 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 19.5 (-108) | 21.5 | 2 | 21.5 ($2,000) | +2 |  | 0% / 0% | 19765 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 23.5 (-118) | 26.5 | 3 | 27.5 ($2,000) | +4 |  | 0% / 0% | 21744 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-115) | 24.5 | 2 | 24.5 ($2,000) | +2 |  | 0% / 0% | 13692 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->under (17-12 fit · 9-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 17.5 (-118) | 19.5 | 2 | 19.5 ($2,000) | +2 |  | 0% / 0% | 15237 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -10.1 | 6-0 | 53.5 (-110) | 52.5 | 1 | 54 ($3,000) **retraced +1** | -0.5 |  | 62% / 77% | 21911 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($3,000) |  |  | 20% / 28% | 13581 | money_delta->under (4-7 fit · 5-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under | -12.5 | 10-1 | 43.5 (-110) | 47.5 | 4 | 43 ($3,000) | -0.5 | over 80% | 20% / 29% | 21744 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under | -12.5 | 10-1 | 37.5 (-120) | 40.5 | 3 | 37 ($5,000) | -0.5 | over 83% | 17% / 28% | 15237 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -19.7 | 6-0 | -16.5 (-120) | -15.5 | 1 | -17 ($20,000) | +0.5 |  | 64% / 79% | 13581 | follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | under | -24.9 | 4-1 | 43.5 (-100) | 43.5 |  | 43.5 ($5,000) |  |  | 20% / 22% | 15499 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | away | -39.4 | 3-1 | 6.5 (-106) | 6.5 |  | 6.5 ($20,000) |  |  | 67% / 70% | 10814 | money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -6.5 (-115) | -4.5 | 2 | -6.5 ($5,000) |  |  | 86% / 91% | 21911 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away | -44.6 | 5-0 | 3 (-106) | 3.5 | 0.5 | 3 ($20,000) |  |  | 46% / 51% | 21744 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home | -72.3 | 9-1 | 3.5 (-106) | 5.5 | 2 | 3.5 ($20,000) |  | away 78% | 22% / 32% | 19765 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->home (8-10 fit · 5-16 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -81.2 | 9-1 | 166 (+166) | 240 | 8.2 | 180 ($10,000) |  | away 95% | 5% / 6% | 19765 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | -120.3 | 7-1 | 240 (+240) | 280 | 3.1 | 232 ($10,000) |  | home 94% | 6% / 7% | 10970 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |

