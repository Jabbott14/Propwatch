# NFL board

Generated 2026-12-06 15:38 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | Pinnacle | 42 -> 39.5 | — | 39.5 | 39% | 1.54 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Green Bay Packers @ New Orleans Saints | spread | home | Pinnacle | 6.5 -> 6 | — | 6.5 | 14% | 1.36 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 36.5 | — | 36.5 | 24% | 1.58 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | Pinnacle | 49.5 -> 43 | — | 42.5 | 24% | 1.38 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 3.5 | — | 3.5 | 25% | 1.36 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | total | under | Pinnacle | 48.5 -> 41.5 | — | 41.5 | 32% | 1.53 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | Pinnacle | 225 -> 170 | — | 172 | 5% | 1.6 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | FanDuel | 42.5 -> 39.5 | — | 39.5 | 39% | 1.54 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 36.5 | — | 36.5 | 24% | 1.58 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 42.5 | — | 42.5 | 24% | 1.38 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 3.5 | — | 3.5 | 25% | 1.36 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 41.5 | — | 41.5 | 32% | 1.53 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 172 | — | 172 | 5% | 1.6 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 26% | 0.77 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | moneyline | home | FanDuel | 430 -> 380 | **+0.6** | 380 | 4% | 0.5 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Cleveland Browns | moneyline | home | FanDuel | 280 -> 275 | **+2.8** | 275 | 4% | 0.75 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | moneyline | home | FanDuel | 260 -> 250 | — | 250 | 5% | 0.2 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 108 | — | 108 | 30% | 0.53 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Chicago Bears | moneyline | away | FanDuel | 154 -> 138 | — | 138 | 17% | 0.88 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 25% | 0.96 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 280 -> 240 | — | 240 | 6% | 0.83 | 9-32 fit · 14-24-1 fwd |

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
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away **SPLIT** | +64 | 5-2 | -3.5 (-120) | -3.5 |  | -4 ($75,000) | +0.5 |  | 74% / 75% | 24380 | money_delta->home (3-14 fit · 3-5 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | +53.8 | 6-2 | -7 (-115) | -5.5 | 1.5 | -7.5 ($75,000) | +0.5 |  | 70% / 73% | 41737 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away **SPLIT** | +30.5 | 4-2 | -320 (-320) | -245 | 5 | -288 ($50,000) |  |  | 97% / 99% | 57075 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +29 | 3-3 | -2500 (-2500) | -1600 | 2 | -1382 ($50,000) |  |  | 97% / 84% | 28934 | follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | home **SPLIT** | +29 | 3-3 | -335 (-335) | -330 | 0.3 | -305 ($30,000) |  |  | 85% / 65% | 17241 | follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home **SPLIT** | +28.3 | 4-2 | -6.5 (-116) | -6.5 |  | -7 ($50,000) | +0.5 |  | 35% / 39% | 17241 | money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +22.1 | 4-3 | -7 (-105) | -5.5 | 1.5 | -7 ($75,000) |  |  | 51% / 53% | 30034 | money_delta->away (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_move->home (8-10 fit · 5-16 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away | +11.7 | 4-1 | -215 (-215) | -215 |  | -205 ($50,000) **retraced +1.2** |  |  | 92% / 97% | 24380 | money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | home **SPLIT** | +6.1 | 6-2 | 6.5 (-115) | 5.5 | 1 | 6 ($75,000) | +0.5 |  | 14% / 19% | 44453 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over | +6 | 4-1 | 47.5 (-110) | 46.5 | 1 | 47.5 ($10,000) |  |  | 76% / 79% | 41737 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-115) | 16.5 |  | 17.5 ($3,000) | -1 |  | 0% / 0% | 24380 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +2.3 | 1-0 | 27.5 (-100) | 26.5 | 1 | 27.5 ($3,000) |  |  | 0% / 0% | 34765 | follow_move->over (9-7 fit · 12-4 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | tt_away | over | +2 | 1-1 | 17.5 (-108) | 16.5 | 1 | 16.5 ($3,000) | +1 |  | 0% / 0% | 31074 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under | +2 | 7-1 | 41.5 (-110) | 48.5 | 7 | 41.5 ($10,000) |  | over 68% | 32% / 49% | 46660 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 23.5 (-125) | 27.5 | 4 | 27.5 ($3,000) | +4 |  | 0% / 0% | 46660 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_away | under | +2 | 1-1 | 23.5 (-108) | 25.5 | 2 | 25.5 ($3,000) | +2 |  | 0% / 0% | 50224 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-128) | 28.5 | 2 | 28.5 ($3,000) | +2 |  | 0% / 0% | 57075 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 19.5 (+102) | 22.5 | 3 | 22.5 ($3,000) | +3 |  | 0% / 0% | 53607 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_away | over | +2 | 1-1 | 27.5 (-115) | 26.5 | 1 | 26.5 ($3,000) | +1 |  | 0% / 0% | 41737 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 18.5 (-118) | 17.5 | 1 | 17.5 ($3,000) | +1 |  | 0% / 0% | 30034 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 19.5 (-122) | 21.5 | 2 | 22.5 ($3,000) | +3 |  | 0% / 0% | 28838 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_away | under | +2 | 1-1 | 21.5 (-108) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 17241 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-125) | 9.5 |  | 10.5 ($3,000) | -1 |  | 0% / 0% | 28934 | pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-120) | 21.5 |  | 20.5 ($3,000) | -1 |  | 0% / 0% | 24380 | pin_value->under (14-12 fit · 4-14 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under **SPLIT** | -10.3 | 9-2 | 42.5 (-105) | 47.5 | 5 | 43 ($10,000) | +0.5 | over 76% | 24% / 33% | 53607 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -10.9 | 6-3 | 9.5 (-115) | 13 | 3.5 | 8.5 ($75,000) | +1 | away 74% | 26% / 20% | 34765 | follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | under **SPLIT** | -20.2 | 2-2 | 44.5 (-110) | 43.5 | 1 | 44.5 ($10,000) **retraced +1** |  |  | 23% / 23% | 34765 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); money_moving->under (15-18 fit · 17-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under **SPLIT** | -23.8 | 4-2 | 36.5 (-105) | 36.5 |  | 37 ($10,000) | +0.5 |  | 22% / 24% | 28934 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | under **SPLIT** | -24 | 3-3 | 44.5 (-110) | 42.5 | 2 | 44.5 ($10,000) |  |  | 34% / 37% | 30034 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -39.1 | 4-2 | 245 (+245) | 235 | 0.6 | 253 ($50,000) **retraced +1.6** |  |  | 6% / 10% | 30034 | money_delta->away (4-5 fit · 3-4 fwd); follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away **SPLIT** | -64.8 | 4-2 | 3 (-110) | 3.5 | 0.5 | 3 ($75,000) |  |  | 44% / 48% | 53607 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -83.3 | 5-3 | 275 (+275) | 280 | 0.4 | 301 ($50,000) **retraced +2.8** |  | away 96% | 4% / 3% | 50224 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -83.3 | 5-3 | 138 (+138) | 154 | 2.7 | 144 ($50,000) |  | home 83% | 17% / 15% | 53607 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -83.3 | 5-3 | 108 (+108) | 128 | 4.2 | 115 ($50,000) |  | away 70% | 30% / 16% | 28838 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | home **SPLIT** | -95.7 | 5-3 | 250 (+250) | 260 | 0.8 | 237 ($50,000) |  | away 95% | 5% / 1% | 44453 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -96.2 | 4-4 | 7 (-110) | 5.5 | 1.5 | 7.5 ($75,000) **retraced +1** | -0.5 |  | 36% / 41% | 50224 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away **SPLIT** | -97.5 | 5-2 | 240 (+240) | 280 | 3.1 | 233 ($50,000) |  | home 94% | 6% / 5% | 31074 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -99.8 | 6-3 | 380 (+380) | 430 | 2 | 332 ($50,000) |  | away 96% | 4% / 2% | 34765 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away **SPLIT** | -134.2 | 6-3 | 5.5 (-100) | 6.5 | 1 | 6 ($75,000) | -0.5 | home 75% | 25% / 24% | 31074 | money_delta->away (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); rlm->away (1-11 fit · 3-11-1 fwd); rlm_quiet->away (1-9 fit · 3-10-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-125) | 25.5 | 1 | 27.5 ($3,000) | -1 |  | 0% / 0% | 28934 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | away | -0.2 | 5-1 | -360 (-360) | -270 | 5.6 | -332 ($50,000) |  |  | 95% / 96% | 41737 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | under | -0.8 | 9-0 | 39.5 (-105) | 42.5 | 3 | 39.5 ($10,000) |  | over 61% | 39% / 60% | 50224 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); money_level->under (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | -1.2 | 2-0 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 77% / 79% | 17241 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | -4.6 | 1-0 | 16.5 (-128) | 17.5 | 1 | 16.5 ($3,000) |  |  | 0% / 0% | 50224 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-104) | 20.5 | 1 | 19.5 ($3,000) |  |  | 0% / 0% | 41737 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | -4.6 | 1-0 | 19.5 (-111) | 18.5 | 1 | 19.5 ($3,000) |  |  | 0% / 0% | 44453 | follow_move->over (9-10 fit · 10-10 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-130) | 15.5 | 1 | 16.5 ($3,000) |  |  | 0% / 0% | 34765 | follow_move->over (9-10 fit · 10-10 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-102) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 17241 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -7.9 | 5-1 | 54.5 (-110) | 52.5 | 2 | 54 ($10,000) **retraced +1** | +0.5 |  | 62% / 75% | 57075 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | over | -9 | 5-0 | 41.5 (-110) | 40.5 | 1 | 41.5 ($10,000) |  |  | 70% / 74% | 31074 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 19.5 (-122) | 21.5 | 2 | 21.5 ($3,000) | +2 |  | 0% / 0% | 46660 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 22.5 (-100) | 26.5 | 4 | 27.5 ($3,000) | +5 |  | 0% / 0% | 53607 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-111) | 24.5 | 2 | 24.5 ($3,000) | +2 |  | 0% / 0% | 30034 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->under (17-12 fit · 9-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 17.5 (-122) | 19.5 | 2 | 19.5 ($3,000) | +2 |  | 0% / 0% | 28838 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under | -11.4 | 9-1 | 36.5 (-110) | 40.5 | 4 | 36.5 ($10,000) |  | over 76% | 24% / 38% | 28838 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -16.3 | 7-0 | -16.5 (-120) | -15.5 | 1 | -17.5 ($75,000) | +1 |  | 62% / 73% | 28934 | follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under | -24.9 | 4-1 | 44.5 (-105) | 44.5 |  | 44.5 ($10,000) **retraced +1.5** |  |  | 39% / 41% | 44453 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | under | -25.4 | 4-1 | 38.5 (-115) | 38.5 |  | 38 ($10,000) | -0.5 |  | 20% / 22% | 24380 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -6.5 (-115) | -4.5 | 2 | -6.5 ($50,000) |  |  | 86% / 89% | 57075 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -44.6 | 5-0 | 2.5 (-115) | 3 | 0.5 | 2.5 ($75,000) |  |  | 44% / 52% | 28838 | follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home | -72.3 | 9-1 | 3.5 (-105) | 5.5 | 2 | 3.5 ($75,000) |  | away 75% | 25% / 34% | 46660 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->home (8-10 fit · 5-16 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -79.4 | 10-1 | 172 (+172) | 240 | 7.4 | 170 ($50,000) |  | away 95% | 5% / 8% | 46660 | money_delta->home (4-5 fit · 3-4 fwd); follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |

