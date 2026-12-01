# NFL board

Generated 2026-12-01 20:04 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | Pinnacle | 401 -> 368 | — | 430 | 4% | 3.0 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 284 | — | 290 | 3% | 1.67 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 247 | — | 265 | 11% | 3.45 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 164 | — | 160 | 18% | 1.67 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 17% | 1.35 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | moneyline | away | Pinnacle | 778 -> 760 | — | 900 | 4% | 10.5 | 5-10 fit · 1-10 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 27% | 1.07 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 124 | — | 124 | 31% | 0.94 | 9-32 fit · 14-22-1 fwd |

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
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | away **SPLIT** | +68.6 | 5-2 | -6.5 (-115) | -5.5 | 1 | -7 ($10,000) | +0.5 |  | 73% / 73% | 2398 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | home **SPLIT** | +44.2 | 2-2 | -290 (-290) | -290 |  | -282 ($5,000) |  |  | 96% / 97% | 2080 | money_level->home (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | home | +30 | 2-1 | -350 (-350) | -350 |  | -339 ($3,000) |  |  | 94% / 95% | 1857 | money_level->home (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); consensus_gap->away (13-30 fit · 9-19 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | moneyline | away | +25.9 | 3-1 | -134 (-134) | -134 |  | -135 ($20,000) |  |  | 81% / 83% | 7401 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away | +25.9 | 3-1 | -250 (-250) | -245 |  | -247 ($5,000) |  |  | 97% / 99% | 3771 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | away | +25.9 | 3-1 | -320 (-320) | -320 |  | -324 ($5,000) |  |  | 96% / 98% | 2398 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away | +25.9 | 3-1 | -215 (-215) | -215 |  | -222 ($5,000) |  |  | 93% / 96% | 1570 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away | +21.9 | 4-0 | -5.5 (-120) | -5.5 |  | -6 ($5,000) | +0.5 |  | 74% / 81% | 2625 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | away **SPLIT** | +16 | 3-2 | 15.5 (-110) | 15.5 |  | 15 ($10,000) | +0.5 |  | 34% / 41% | 1847 | pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home | +10.3 | 3-1 | -6.5 (-106) | -5.5 | 1 | -6.5 ($10,000) |  |  | 70% / 79% | 2080 | money_delta->away (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +6.9 | 2-2 | 43.5 (-100) | 43.5 |  | 43.5 ($3,000) |  |  | 84% / 88% | 2988 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | home | +8.3 | 5-0 | -6.5 (-120) | -6.5 |  | -7.5 ($5,000) | +1 |  | 75% / 85% | 1857 | money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | +5.7 | 3-1 | 52.5 (-115) | 52.5 |  | 52.5 ($3,000) |  |  | 57% / 59% | 3771 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | +4.6 | 1-0 | 17.5 (-132) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 5068 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-120) | 18.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 2398 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +4.6 | 1-0 | 25.5 (-122) | 25.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 1847 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-125) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 1570 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | +4.6 | 1-0 | 15.5 (-128) | 15.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 2988 | pin_value->over (17-12 fit · 8-11 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | +4.6 | 1-0 | 30.5 (-122) | 30.5 |  | 29.5 ($2,000) | -1 |  | 0% / 0% | 2251 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 26.5 (-118) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 2352 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 29.5 (-120) | 28.5 | 1 | 28.5 ($2,000) | +1 |  | 0% / 0% | 3771 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 21.5 (-115) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 3513 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 18.5 (-118) | 17.5 | 1 | 17.5 ($2,000) | +1 |  | 0% / 0% | 2080 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 20.5 (-108) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 2741 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-142) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 1847 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 1570 | pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-128) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 2988 | pin_value->over (14-12 fit · 4-13 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | over **SPLIT** | -7 | 3-2 | 47.5 (-100) | 47.5 |  | 47 ($3,000) | +0.5 |  | 74% / 87% | 3513 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | over **SPLIT** | -7 | 3-2 | 40.5 (-105) | 40.5 |  | 40 ($3,000) | +0.5 |  | 80% / 84% | 2741 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under **SPLIT** | -18.5 | 5-2 | 45.5 (-110) | 48.5 | 3 | 46.5 ($3,000) | +1 |  | 41% / 44% | 2352 | follow_move->under (10-9 fit · 18-4 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | under **SPLIT** | -25.1 | 4-3 | 43.5 (-115) | 42.5 | 1 | 43 ($3,000) | -0.5 |  | 31% / 38% | 5068 | money_delta->under (4-7 fit · 4-7 fwd); follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | home **SPLIT** | -40.9 | 3-2 | 225 (+225) | 220 | 0.5 | 240 ($5,000) |  |  | 5% / 6% | 2625 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home **SPLIT** | -50.6 | 3-2 | 240 (+240) | 240 |  | 208 ($5,000) |  |  | 4% / 2% | 2352 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -52.4 | 4-3 | 290 (+290) | 280 | 0.7 | 284 ($5,000) |  |  | 3% / 5% | 5068 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -52.4 | 5-2 | 160 (+160) | 154 | 0.7 | 164 ($5,000) |  |  | 18% / 30% | 3513 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -56.9 | 4-3 | 124 (+124) | 128 | 0.8 | 133 ($5,000) |  | away 69% | 31% / 29% | 2741 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | away **SPLIT** | -65.1 | 5-2 | 900 (+900) | 900 |  | 760 ($5,000) |  |  | 4% / 42% | 1847 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -69.2 | 6-2 | 430 (+430) | 430 |  | 368 ($5,000) |  |  | 4% / 12% | 2988 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -157.4 | 6-2 | 9.5 (-100) | 13 | 3.5 | 10.5 ($10,000) | -1 | away 73% | 27% / 29% | 2988 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over | -0.1 | 2-1 | 46.5 (-105) | 46.5 |  | 46 ($2,000) | +0.5 |  | 74% / 79% | 2625 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | spread | away | -1.4 | 4-1 | -2.5 (-105) | -1.5 | 1 | -2.5 ($30,000) |  |  | 65% / 76% | 7401 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-100) | 20.5 | 1 | 19.5 ($2,000) |  |  | 0% / 0% | 2625 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over | -7.6 | 3-1 | 38.5 (-110) | 38.5 |  | 38 ($3,000) | +0.5 |  | 80% / 87% | 1570 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | home | -8.5 | 4-1 | -3.5 (-110) | -3.5 |  | -4 ($10,000) | +0.5 |  | 44% / 47% | 3513 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | total | over | -8.7 | 3-0 | 43.5 (-108) | 43.5 |  | 43.5 ($10,000) |  |  | 74% / 82% | 7401 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | -9 | 5-0 | 43.5 (-115) | 42.5 | 1 | 43.5 ($3,000) |  |  | 75% / 78% | 2080 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 19.5 (+102) | 21.5 | 2 | 21.5 ($2,000) | +2 |  | 0% / 0% | 2352 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 25.5 (-106) | 26.5 | 1 | 27.5 ($2,000) | +2 |  | 0% / 0% | 3513 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 25.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 2080 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | away | -10.2 | 4-1 | -5.5 (-115) | -5.5 |  | -5.5 ($10,000) |  |  | 81% / 88% | 2352 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->away (4-0 fit · 0-0 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($3,000) |  |  | 17% / 23% | 1847 | money_delta->under (4-7 fit · 4-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -15 | 4-1 | -5.5 (-106) | -4.5 | 1 | -5.5 ($10,000) |  |  | 85% / 84% | 3771 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | under | -15.1 | 2-1 | 40.5 (-110) | 40.5 |  | 40.5 ($2,000) |  |  | 27% / 30% | 1857 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | under | -15.1 | 2-1 | 51.5 (-105) | 51.5 |  | 51.5 ($5,000) |  |  | 30% / 32% | 2251 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under | -16.8 | 4-1 | 44.5 (-110) | 44.5 |  | 44 ($3,000) | -0.5 |  | 35% / 36% | 2398 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home | -23.9 | 5-0 | -6.5 (-115) | -6.5 |  | -6.5 ($20,000) |  |  | 41% / 55% | 2251 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -24.6 | 4-0 | 3 (-115) | 3 |  | 3 ($10,000) |  |  | 57% / 60% | 2741 | money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | away | -31.8 | 4-1 | -7.5 (-100) | -5.5 | 2 | -7.5 ($10,000) |  |  | 69% / 72% | 5068 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away | -44.6 | 5-0 | -4.5 (-110) | -3.5 | 1 | -4.5 ($10,000) |  |  | 72% / 83% | 1570 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away | -65.1 | 6-1 | 265 (+265) | 265 |  | 247 ($10,000) |  |  | 11% / 38% | 2251 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |

