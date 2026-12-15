# NFL board

Generated 2026-12-15 12:37 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Washington Commanders | moneyline | away | Pinnacle | 229 -> 220 | — | 220 | 5% | 1.8 | 5-10 fit · 12-20 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 176 | — | 176 | 11% | 0.91 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -3.5 | — | -3.5 | 25% | 1.0 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 32% | 0.78 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -1.5 | — | -1.5 | 32% | 0.75 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 18% | 0.94 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Los Angeles Chargers | spread | home | FanDuel | 12.5 -> 11.5 | — | 11.5 | 17% | 0.65 | 9-32 fit · 33-41-1 fwd |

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
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | over **SPLIT** | +40.3 | 3-2 | 56.5 (+100) | 56.5 |  | 56 ($5,000) | +0.5 |  | 57% / 65% | 2564 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | +24.9 | 5-2 | -3.5 (-105) | -2.5 | 1 | -4 ($20,000) | +0.5 | away 75% | 25% / 25% | 2887 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | over **SPLIT** | +24.3 | 5-3 | 47.5 (-115) | 48.5 | 1 | 48 ($5,000) | -0.5 | over 68% | 68% / 75% | 2504 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | total | over | +44.3 | 4-0 | 49.5 (-110) | 49.5 |  | 50.5 ($5,000) | -1 |  | 69% / 77% | 4856 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | total | over | +40.3 | 4-1 | 55.5 (-114) | 55.5 |  | 56.5 ($5,000) | -1 |  | 56% / 71% | 3776 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +40.3 | 3-1 | 44.5 (-112) | 44.5 |  | 44.5 ($5,000) |  |  | 72% / 74% | 1570 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +32.9 | 2-1 | 39.5 (-110) | 39.5 |  | 39.5 ($5,000) |  |  | 81% / 79% | 2494 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +32.9 | 2-1 | 41.5 (-110) | 41.5 |  | 41.5 ($5,000) |  |  | 68% / 66% | 1216 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | spread | away | +29.9 | 6-1 | -10.5 (-115) | -8.5 | 2 | -11.5 ($20,000) | +1 |  | 81% / 87% | 2877 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | home | +26.5 | 3-1 | -5.5 (-116) | -5.5 |  | -6 ($20,000) | +0.5 |  | 74% / 80% | 1216 | money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away | +26.5 | 4-1 | 1.5 (-120) | 1.5 |  | -1 ($20,000) | +2.5 |  | 52% / 62% | 2504 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | over | +17.1 | 3-1 | 39.5 (-108) | 39.5 |  | 39 ($5,000) | +0.5 |  | 71% / 73% | 1418 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over | +13.1 | 2-1 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 62% / 69% | 1822 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | home | +13 | 3-1 | -6.5 (-110) | -6.5 |  | -6.5 ($20,000) |  |  | 66% / 74% | 1514 | money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +13 | 3-1 | -10.5 (-110) | -10.5 |  | -10.5 ($10,000) |  |  | 54% / 55% | 1691 | money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | over **SPLIT** | +5.7 | 3-2 | 38.5 (-105) | 38.5 |  | 39 ($3,000) | -0.5 |  | 81% / 70% | 1691 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | away **SPLIT** | +2.8 | 4-3 | 124 (+124) | 124 |  | 139 ($10,000) |  |  | 40% / 76% | 2494 | pre_move->away (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away **SPLIT** | +2.8 | 2-2 | -178 (-178) | -178 |  | -179 ($10,000) |  |  | 80% / 78% | 1494 | money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | away **SPLIT** | +2.8 | 4-2 | 164 (+164) | 164 |  | 179 ($10,000) |  |  | 39% / 68% | 2887 | pre_move->away (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); book_lag->home (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | under **SPLIT** | +2.3 | 3-2 | 42.5 (-105) | 42.5 |  | 43.5 ($5,000) | +1 |  | 18% / 32% | 1363 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home **SPLIT** | +1.6 | 3-2 | -2.5 (-112) | -3 | 0.5 | -2.5 ($5,000) |  |  | 56% / 58% | 1418 | follow_move->away (16-21 fit · 23-26-1 fwd*); rlm_quiet->away (1-9 fit · 9-14-1 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | total | over | +9.1 | 2-1 | 39.5 (-105) | 39.5 |  | 39.5 ($5,000) |  |  | 74% / 82% | 2877 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | moneyline | away | +2.8 | 2-1 | -800 (-800) | -800 |  | -767 ($10,000) |  |  | 96% / 96% | 4856 | money_level->away (35-7 fit · 40-17 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | moneyline | away | +2.8 | 4-1 | 122 (+122) | 122 |  | 131 ($10,000) |  |  | 33% / 54% | 3776 | pre_move->away (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | away | +2.8 | 2-1 | -200 (-200) | -200 |  | -195 ($10,000) |  |  | 90% / 90% | 2564 | money_level->away (35-7 fit · 40-17 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | away | +2.8 | 4-1 | 102 (+102) | 102 |  | 102 ($5,000) |  |  | 79% / 82% | 1862 | money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away | +2.8 | 5-1 | -104 (-104) | 100 | 1.3 | -107 ($10,000) |  |  | 49% / 60% | 2504 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | away | +1.6 | 3-0 | 2.5 (+100) | 2.5 |  | 2.5 ($20,000) |  |  | 67% / 72% | 2494 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | +1.6 | 4-0 | -3.5 (+100) | -3 | 0.5 | -3.5 ($20,000) |  |  | 51% / 56% | 1494 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | spread | home **SPLIT** | -1.6 | 4-2 | 11.5 (-110) | 12.5 | 1 | 11.5 ($20,000) |  | away 83% | 17% / 11% | 4856 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -1.6 | 3-2 | 13.5 (-112) | 14 | 0.5 | 13.5 ($20,000) |  | home 82% | 18% / 17% | 1363 | follow_move->away (16-21 fit · 23-26-1 fwd*); rlm->away (1-11 fit · 9-14-1 fwd); rlm_quiet->away (1-9 fit · 9-14-1 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away **SPLIT** | -1.6 | 2-2 | 3.5 (-105) | 6 | 2.5 | 3.5 ($20,000) |  |  | 56% / 41% | 1822 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away **SPLIT** | -1.6 | 3-2 | -6.5 (-105) | -4.5 | 2 | -6.5 ($20,000) |  |  | 62% / 61% | 1570 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under **SPLIT** | -1.7 | 2-2 | 45.5 (-115) | 45.5 |  | 46 ($5,000) | +0.5 |  | 38% / 49% | 2887 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | moneyline | home **SPLIT** | -2.8 | 4-3 | 560 (+560) | 560 |  | 439 ($10,000) |  |  | 5% / 26% | 2877 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | away **SPLIT** | -2.8 | 3-2 | 120 (+120) | 120 |  | 127 ($5,000) |  |  | 18% / 35% | 1418 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -2.8 | 6-2 | 176 (+176) | 180 | 0.5 | 167 ($10,000) |  | home 89% | 11% / 10% | 1822 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | home **SPLIT** | -2.8 | 4-2 | 240 (+240) | 240 |  | 244 ($10,000) |  |  | 3% / 5% | 1570 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | over **SPLIT** | -14.1 | 3-2 | 43.5 (-105) | 43.5 |  | 42.5 ($5,000) | +1 |  | 76% / 77% | 1514 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | -26.5 | 4-3 | -1.5 (-110) | 1.5 | 3 | 1 ($5,000) | -2.5 | away 68% | 32% / 24% | 1862 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | over **SPLIT** | -29.5 | 2-2 | 44.5 (-110) | 44.5 |  | 45 ($3,000) | -0.5 |  | 61% / 57% | 1862 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | tt_home | under | +0 | 1-0 | 18.5 (-111) | 18.5 |  | 16.5 ($2,000) | -2 |  | 0% / 0% | 4856 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 13.5 (-106) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 2877 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_away | under | +0 | 1-0 | 25.5 (-113) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 2877 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_home | under | +0 | 1-0 | 29.5 (-118) | 29.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 3776 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_away | under | +0 | 1-0 | 27.5 (-130) | 27.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 3776 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-120) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 2564 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +0 | 1-0 | 30.5 (-118) | 30.5 |  | 27.5 ($2,000) | -3 |  | 0% / 0% | 2564 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-125) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 1216 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | over | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 1514 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-113) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 1514 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 1363 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | under | +0 | 1-0 | 22.5 (-102) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 1862 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | over | +0 | 1-0 | 22.5 (-108) | 22.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 1862 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 24.5 (-130) | 24.5 |  | 23.5 ($2,000) | -1 |  | 0% / 0% | 2504 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | under | +0 | 1-0 | 23.5 (-100) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 2504 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | over | +0 | 1-0 | 20.5 (-106) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 1494 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-120) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 1494 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 1822 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-104) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 1822 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | under | +0 | 1-0 | 25.5 (-106) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 1570 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-113) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 2887 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | spread | away | -1.6 | 2-1 | 2.5 (-105) | 2.5 |  | 2.5 ($20,000) |  |  | 59% / 55% | 3776 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | -1.6 | 3-1 | -3.5 (-110) | -3.5 |  | -3.5 ($20,000) |  |  | 59% / 55% | 2564 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away | -2.8 | 4-1 | 220 (+220) | 220 |  | 220 ($10,000) |  |  | 5% / 9% | 1216 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | -2.8 | 4-1 | 260 (+260) | 260 |  | 250 ($10,000) |  |  | 5% / 7% | 1514 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away | -2.8 | 3-1 | 640 (+640) | 640 |  | 620 ($10,000) |  |  | 3% / 8% | 1363 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | away | -2.8 | 3-1 | 440 (+440) | 440 |  | 462 ($5,000) |  |  | 5% / 10% | 1691 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | over | -19.8 | 2-1 | 44.5 (-104) | 44.5 |  | 44.5 ($5,000) |  |  | 74% / 74% | 1494 | money_level->over (23-19 fit · 33-24 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |

