# NFL board

Generated 2026-12-02 16:06 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | Pinnacle | 401 -> 370 | — | 460 | 4% | 2.75 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | spread | home | Pinnacle | 8 -> 7.5 | **+0.5** | 6.5 | 25% | 2.0 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 267 | — | 235 | 5% | 1.4 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 166 | **+0.9** | 158 | 18% | 1.44 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Kansas City Chiefs @ Los Angeles Rams | total | under | Pinnacle | 43.5 -> 42.5 | — | 42.5 | 23% | 1.83 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 15% | 1.53 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 5.5 | — | 4.5 | 23% | 2.04 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | Pinnacle | 225 -> 195 | — | 200 | 5% | 1.6 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | FanDuel | 280 -> 235 | — | 235 | 5% | 1.4 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Los Angeles Rams | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 23% | 1.83 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 4.5 | — | 4.5 | 23% | 2.04 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 200 | — | 200 | 5% | 1.6 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 21% | 1.0 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 34% | 0.94 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 17% | 0.88 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 118 | — | 118 | 31% | 1.03 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 45.5 | — | 45.5 | 23% | 0.57 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Rams | moneyline | home | FanDuel | 114 -> 110 | — | 110 | 20% | 1.15 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 45.5 | — | 45.5 | 37% | 1.03 | 9-32 fit · 14-22-1 fwd |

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
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | home **SPLIT** | +78.4 | 4-2 | -6.5 (-120) | -6.5 |  | -7.5 ($5,000) | +1 |  | 71% / 74% | 2827 | money_delta->away (3-14 fit · 3-4 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | home **SPLIT** | +46.9 | 2-2 | -290 (-290) | -290 |  | -282 ($5,000) |  |  | 95% / 95% | 3210 | money_level->home (35-7 fit · 21-7 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); book_lag->home (1-1 fit · 0-0 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away **SPLIT** | +40.1 | 3-2 | -215 (-215) | -215 |  | -222 ($5,000) |  |  | 92% / 94% | 2292 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | away **SPLIT** | +34.9 | 4-2 | -7 (-105) | -5.5 | 1.5 | -7.5 ($10,000) | +0.5 |  | 77% / 77% | 5038 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +31.9 | 3-2 | -6.5 (-106) | -5.5 | 1 | -6.5 ($10,000) |  |  | 60% / 68% | 3210 | money_delta->away (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +29 | 3-3 | -2000 (-2000) | -1600 | 1.1 | -1348 ($5,000) |  |  | 96% / 68% | 3226 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | spread | away **SPLIT** | +25.5 | 4-2 | -2.5 (-105) | -1.5 | 1 | -2.5 ($30,000) |  |  | 63% / 68% | 12530 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | over **SPLIT** | +13.4 | 3-2 | 42.5 (-115) | 42.5 |  | 43 ($3,000) | -0.5 |  | 72% / 67% | 6780 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +6.9 | 2-2 | 43.5 (-100) | 43.5 |  | 43.5 ($3,000) |  |  | 86% / 88% | 4382 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home **SPLIT** | +2.5 | 3-2 | -6.5 (-114) | -6.5 |  | -6.5 ($20,000) |  |  | 35% / 44% | 3266 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | +4.6 | 1-0 | 17.5 (-118) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 6780 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-115) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 2292 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 25.5 (-113) | 27.5 | 2 | 27.5 ($2,000) | +2 |  | 0% / 0% | 4892 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_away | under | +2 | 1-1 | 24.5 (-118) | 25.5 | 1 | 25.5 ($2,000) | +1 |  | 0% / 0% | 6780 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-111) | 28.5 | 2 | 28.5 ($2,000) | +2 |  | 0% / 0% | 5977 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 20.5 (-108) | 22.5 | 2 | 22.5 ($2,000) | +2 |  | 0% / 0% | 5341 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_away | under | +2 | 1-1 | 25.5 (-113) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 5038 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 18.5 (-115) | 17.5 | 1 | 17.5 ($2,000) | +1 |  | 0% / 0% | 3210 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 20.5 (-125) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 4074 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-122) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 3226 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2292 | pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-128) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 4382 | pin_value->over (14-12 fit · 4-13 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under **SPLIT** | -1.1 | 5-3 | 39.5 (-115) | 40.5 | 1 | 39 ($3,000) | -0.5 | over 83% | 17% / 15% | 4074 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under **SPLIT** | -8.8 | 5-2 | 45.5 (-110) | 48.5 | 3 | 45.5 ($3,000) |  | over 63% | 37% / 38% | 4892 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under **SPLIT** | -13.9 | 5-3 | 45.5 (-105) | 47.5 | 2 | 46 ($3,000) | +0.5 | over 77% | 23% / 13% | 5341 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under **SPLIT** | -16.1 | 6-2 | 43.5 (-115) | 44.5 | 1 | 43 ($3,000) | -0.5 | over 66% | 34% / 32% | 5038 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | -19.9 | 3-2 | -6.5 (-105) | -5.5 | 1 | -6 ($5,000) | -0.5 |  | 73% / 78% | 4124 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | home **SPLIT** | -40.9 | 3-2 | 230 (+230) | 220 | 0.9 | 236 ($5,000) |  |  | 5% / 8% | 4124 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -52.4 | 4-3 | 158 (+158) | 154 | 0.5 | 166 ($5,000) |  |  | 18% / 26% | 5341 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away **SPLIT** | -64.3 | 3-2 | 3.5 (-110) | 3.5 |  | 4 ($10,000) | -0.5 |  | 57% / 68% | 5341 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -65.6 | 5-2 | 6.5 (-110) | 5.5 | 1 | 7.5 ($10,000) | -1 |  | 25% / 50% | 6780 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -68.9 | 5-3 | 460 (+460) | 430 | 1 | 370 ($5,000) |  |  | 4% / 11% | 4382 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home **SPLIT** | -74 | 8-2 | 4.5 (-110) | 5.5 | 1 | 5.5 ($10,000) | -1 | away 77% | 23% / 47% | 4892 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -81.2 | 8-2 | 235 (+235) | 280 | 3.5 | 267 ($5,000) |  | away 95% | 5% / 7% | 6780 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | moneyline | home **SPLIT** | -110.3 | 7-2 | 110 (+110) | 114 | 0.9 | 119 ($20,000) |  | away 80% | 20% / 23% | 12530 | money_delta->home (4-5 fit · 3-3 fwd); follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -115.7 | 4-2 | 9.5 (-104) | 13 | 3.5 | 10.5 ($10,000) | -1 | away 79% | 21% / 21% | 4382 | follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-106) | 25.5 | 1 | 27.5 ($2,000) | -1 |  | 0% / 0% | 3226 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over | -0.1 | 2-1 | 46.5 (-105) | 46.5 |  | 46 ($2,000) | +0.5 |  | 77% / 82% | 4124 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over | -0.1 | 2-1 | 38.5 (-106) | 38.5 |  | 38 ($3,000) | +0.5 |  | 82% / 88% | 2292 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away | -0.2 | 5-1 | -260 (-260) | -245 | 1 | -241 ($5,000) |  |  | 96% / 99% | 5977 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | away | -0.2 | 5-1 | -330 (-330) | -320 | 0.4 | -314 ($5,000) **retraced +2.1** |  |  | 94% / 97% | 5038 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | -1.2 | 2-0 | 51.5 (-112) | 51.5 |  | 51.5 ($5,000) |  |  | 72% / 74% | 3266 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away | -1.4 | 4-1 | -4.5 (-110) | -3.5 | 1 | -4.5 ($10,000) |  |  | 76% / 80% | 2292 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-102) | 20.5 | 1 | 19.5 ($2,000) |  |  | 0% / 0% | 4124 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-104) | 15.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 4382 | follow_move->over (9-10 fit · 10-9 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-100) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 3266 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -7.9 | 5-1 | 54.5 (-110) | 52.5 | 2 | 54 ($3,000) | +0.5 |  | 59% / 66% | 5977 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | -9 | 5-0 | 43.5 (-115) | 42.5 | 1 | 43.5 ($3,000) |  |  | 77% / 82% | 3210 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 20.5 (-125) | 21.5 | 1 | 21.5 ($2,000) | +1 |  | 0% / 0% | 4892 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_home | over | -9.2 | 1-1 | 24.5 (-100) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 5977 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 24.5 (-113) | 26.5 | 2 | 27.5 ($2,000) | +3 |  | 0% / 0% | 5341 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | under | -9.2 | 1-1 | 17.5 (-122) | 18.5 | 1 | 19.5 ($2,000) | +2 |  | 0% / 0% | 5038 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 25.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 3210 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 18.5 (-104) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 4074 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($3,000) |  |  | 15% / 23% | 3226 | money_delta->under (4-7 fit · 4-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | total | under | -11.4 | 9-1 | 42.5 (-104) | 43.5 | 1 | 42.5 ($10,000) |  | over 77% | 23% / 42% | 12530 | money_delta->under (4-7 fit · 4-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | under | -19.2 | 3-1 | 40.5 (-110) | 40.5 |  | 40.5 ($2,000) |  |  | 25% / 30% | 2827 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -5.5 (-110) | -4.5 | 1 | -5.5 ($10,000) |  |  | 86% / 90% | 5977 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -44.6 | 5-0 | 2.5 (-108) | 3 | 0.5 | 2.5 ($10,000) |  |  | 60% / 67% | 4074 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | -52.8 | 3-1 | 280 (+280) | 280 |  | 274 ($3,000) |  |  | 8% / 9% | 2827 | money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -63.1 | 4-1 | -16.5 (-114) | -15.5 | 1 | -15 ($10,000) | -1.5 |  | 62% / 75% | 3226 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away | -67.8 | 6-1 | 265 (+265) | 265 |  | 247 ($10,000) |  |  | 12% / 40% | 3266 | money_delta->away (4-5 fit · 3-3 fwd); pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -79.4 | 10-1 | 200 (+200) | 240 | 3.9 | 195 ($5,000) |  | away 95% | 5% / 8% | 4892 | money_delta->home (4-5 fit · 3-3 fwd); follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home | -120.3 | 7-1 | 118 (+118) | 128 | 2 | 117 ($5,000) |  | away 69% | 31% / 32% | 4074 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |

