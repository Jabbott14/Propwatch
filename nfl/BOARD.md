# NFL board

Generated 2026-12-16 18:40 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Washington Commanders | moneyline | away | Pinnacle | 229 -> 218 | — | 198 | 6% | 1.33 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Baltimore Ravens @ Pittsburgh Steelers | moneyline | away | Pinnacle | 127 -> 124 | — | 130 | 22% | 1.23 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Los Angeles Rams | moneyline | away | Pinnacle | 214 -> 159 | — | 162 | 13% | 1.77 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 43 | — | 42.5 | 32% | 1.66 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Green Bay Packers | moneyline | away | Pinnacle | 620 -> 617 | — | 730 | 3% | 2.33 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 37.5 | 19% | 1.74 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | moneyline | away | Pinnacle | 462 -> 459 | — | 430 | 5% | 1.2 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | Pinnacle | 582 -> 516 | — | 540 | 4% | 1.5 | 5-10 fit · 12-20 fwd |
| FanDuel moved vs public | Atlanta Falcons @ Washington Commanders | moneyline | away | FanDuel | 220 -> 198 | — | 198 | 6% | 1.33 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 162 | — | 162 | 13% | 1.77 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 42.5 | — | 42.5 | 32% | 1.66 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 37.5 | — | 37.5 | 19% | 1.74 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | FanDuel | 570 -> 540 | — | 540 | 4% | 1.5 | 6-14 fit · 11-18 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | total | under | FanDuel | 56.5 -> 55.5 | — | 55.5 | 39% | 0.9 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | **+0.5** | -4.5 | 26% | 0.92 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 29% | 0.69 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3 | — | -3 | 19% | 0.63 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | moneyline | home | FanDuel | -120 -> -172 | **+1.4** | -172 | 30% | 0.53 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 20% | 0.8 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 22% | 0.82 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 260 -> 245 | — | 245 | 6% | 1.17 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 26% | 0.92 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Los Angeles Chargers | spread | home | FanDuel | 12.5 -> 10.5 | — | 10.5 | 17% | 1.18 | 9-32 fit · 33-41-1 fwd |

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
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +38.1 | 4-3 | 42.5 (-108) | 43.5 | 1 | 42.5 ($5,000) |  | over 78% | 22% / 18% | 2696 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +38.1 | 4-3 | 43.5 (-110) | 44.5 | 1 | 43.5 ($5,000) |  | over 74% | 26% / 24% | 2408 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | away **SPLIT** | +29.9 | 5-4 | 4.5 (-116) | 2.5 | 2 | 4 ($30,000) | +0.5 | away 74% | 74% / 76% | 5957 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | over **SPLIT** | +24.3 | 5-3 | 47.5 (-115) | 48.5 | 1 | 48 ($5,000) | -0.5 | over 71% | 71% / 80% | 4665 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | total | over | +72.3 | 5-0 | 50.5 (-108) | 49.5 | 1 | 50.5 ($5,000) |  |  | 69% / 79% | 11884 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | total | over | +72.3 | 5-0 | 56.5 (-110) | 55.5 | 1 | 56.5 ($5,000) |  |  | 58% / 75% | 7583 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +72.3 | 5-0 | 41.5 (-105) | 39.5 | 2 | 41.5 ($5,000) |  |  | 81% / 82% | 5629 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +48.3 | 4-0 | 41.5 (-112) | 41.5 |  | 41.5 ($5,000) |  |  | 70% / 75% | 2443 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +44.4 | 9-1 | 42.5 (-110) | 44.5 | 2 | 43 ($2,000) | +0.5 | over 68% | 32% / 53% | 3624 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); money_level->under (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +44.3 | 4-0 | 44.5 (-112) | 44.5 |  | 45.5 ($5,000) | -1 |  | 70% / 73% | 3766 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under | +29.6 | 8-1 | 37.5 (-115) | 38.5 | 1 | 37.5 ($3,000) |  | over 81% | 19% / 33% | 3594 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away | +26.5 | 5-0 | 1.5 (-120) | 1.5 |  | -1 ($20,000) | +2.5 |  | 56% / 70% | 4665 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +26.5 | 6-0 | -6.5 (-120) | -4.5 | 2 | -7 ($20,000) | +0.5 |  | 65% / 71% | 3766 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home | +24.9 | 3-1 | -2.5 (-120) | -2.5 |  | -3 ($20,000) | +0.5 |  | 31% / 31% | 5629 | money_level->away (25-17 fit · 27-28-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | +23.1 | 6-1 | -4.5 (-105) | -3 | 1.5 | -5 ($20,000) | +0.5 |  | 50% / 57% | 2408 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->home (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | +19.9 | 6-3 | -3 (-115) | 1.5 | 4.5 | -3.5 ($3,000) | +0.5 | away 81% | 19% / 12% | 3624 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | home **SPLIT** | +13 | 3-2 | -6.5 (-110) | -6.5 |  | -6.5 ($20,000) |  |  | 63% / 65% | 2696 | money_delta->away (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over | +17.1 | 3-1 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 64% / 74% | 3332 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | moneyline | away **SPLIT** | +2.8 | 4-3 | -820 (-820) | -800 | 0.2 | -583 ($20,000) |  |  | 95% / 84% | 6083 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home **SPLIT** | +2.8 | 3-3 | -154 (-154) | -142 | 2 | -140 ($5,000) |  |  | 78% / 73% | 3150 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away **SPLIT** | +2.8 | 3-2 | -205 (-205) | -178 | 3.2 | -220 ($10,000) |  |  | 81% / 79% | 2408 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | total | over | +9.1 | 2-1 | 39.5 (-105) | 39.5 |  | 39.5 ($5,000) |  |  | 74% / 80% | 6083 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | over | +5.7 | 3-1 | 45.5 (-105) | 45.5 |  | 46 ($5,000) | -0.5 |  | 64% / 59% | 5957 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +5.2 | 1-1 | 19.5 (-120) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 5629 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_away | under | +5.2 | 1-1 | 13.5 (-106) | 14.5 | 1 | 14.5 ($2,000) | +1 |  | 0% / 0% | 2791 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +5.2 | 1-1 | 19.5 (-102) | 22.5 | 3 | 24.5 ($1,000) | +5 |  | 0% / 0% | 3624 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +5.2 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 3766 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +5.2 | 1-1 | 12.5 (+102) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 3594 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | away | +2.8 | 2-1 | -200 (-200) | -200 |  | -188 ($10,000) |  |  | 88% / 88% | 5573 | money_level->away (35-7 fit · 40-17 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away | +2.8 | 6-0 | -104 (-104) | 100 | 1.3 | -110 ($10,000) |  |  | 54% / 69% | 4665 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +2.8 | 5-1 | -320 (-320) | -295 | 1.6 | -310 ($10,000) |  |  | 96% / 97% | 3766 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under | +2.3 | 3-1 | 39.5 (-110) | 39.5 |  | 39 ($5,000) | -0.5 |  | 26% / 27% | 3150 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | spread | away | +1.6 | 4-0 | -11.5 (-110) | -8.5 | 3 | -11.5 ($30,000) |  |  | 84% / 91% | 6083 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | spread | home | +1.6 | 3-1 | -2.5 (-120) | -2.5 |  | -2.5 ($30,000) |  |  | 36% / 48% | 7583 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +1.6 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($5,000) |  |  | 54% / 70% | 3150 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -1.6 | 3-3 | 13.5 (-112) | 14 | 0.5 | 13.5 ($20,000) |  | home 80% | 20% / 16% | 2791 | follow_move->away (16-21 fit · 23-26-1 fwd*); rlm->away (1-11 fit · 9-14-1 fwd); rlm_quiet->away (1-9 fit · 9-14-1 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away **SPLIT** | -1.6 | 3-2 | 3.5 (-110) | 6 | 2.5 | 3.5 ($30,000) |  |  | 49% / 36% | 3332 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | moneyline | home **SPLIT** | -2.8 | 3-3 | -152 (-152) | -144 | 1.3 | -152 ($20,000) |  |  | 67% / 49% | 7583 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | home **SPLIT** | -2.8 | 3-3 | -154 (-154) | -146 | 1.3 | -159 ($10,000) |  |  | 57% / 30% | 5629 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away **SPLIT** | -2.8 | 8-2 | 198 (+198) | 220 | 2.4 | 218 ($10,000) |  | home 94% | 6% / 8% | 2443 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_ratio->away (3-7 fit · 3-11 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -2.8 | 4-3 | 730 (+730) | 640 | 1.5 | 617 ($10,000) |  |  | 3% / 7% | 2791 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | home **SPLIT** | -2.8 | 4-4 | -172 (-172) | -120 | 8.7 | -171 ($2,000) **retraced +1.4** |  | away 70% | 30% / 16% | 3624 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | -2.8 | 3-3 | -205 (-205) | -196 | 1 | -206 ($20,000) **retraced +1.6** |  |  | 63% / 41% | 5957 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | away **SPLIT** | -2.8 | 4-2 | 430 (+430) | 440 |  | 459 ($5,000) |  |  | 5% / 6% | 3594 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | under **SPLIT** | -16.3 | 4-4 | 55.5 (-106) | 56.5 | 1 | 56 ($5,000) | +0.5 | over 61% | 39% / 35% | 5573 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away **SPLIT** | -23.3 | 4-2 | 5.5 (-110) | 5.5 |  | 6 ($20,000) | -0.5 |  | 29% / 38% | 2443 | money_delta->away (3-14 fit · 9-10 fwd); pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | spread | home **SPLIT** | -26.7 | 7-3 | 10.5 (-105) | 12.5 | 2 | 11.5 ($30,000) | -1 | away 83% | 17% / 20% | 11884 | money_delta->home (3-14 fit · 9-10 fwd); follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | tt_home | over | +0 | 1-1 | 19.5 (-113) | 18.5 | 1 | 16.5 ($2,000) | +3 |  | 0% / 0% | 11884 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 13.5 (-102) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 6083 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_away | under | +0 | 1-0 | 25.5 (-104) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 6083 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_home | under | +0 | 1-0 | 29.5 (-104) | 29.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 7583 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_away | under | +0 | 1-0 | 27.5 (-125) | 27.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 7583 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 21.5 (-115) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 5629 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | +0 | 3-0 | -3.5 (-114) | -3.5 |  | -3.5 ($20,000) |  |  | 55% / 55% | 5573 | money_level->away (25-17 fit · 27-28-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-115) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 5573 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +0 | 1-0 | 30.5 (-113) | 30.5 |  | 27.5 ($2,000) | -3 |  | 0% / 0% | 5573 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 2443 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-118) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 2696 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-104) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 2696 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 27.5 (-113) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 2791 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | under | +0 | 1-0 | 22.5 (-102) | 22.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 3624 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 23.5 (+102) | 24.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 4665 | follow_move->under (9-10 fit · 18-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | under | +0 | 1-0 | 23.5 (-102) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 4665 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (-106) | 20.5 | 1 | 21.5 ($2,000) | +2 |  | 0% / 0% | 2408 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-130) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 2408 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-115) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 3332 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-102) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 3332 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_home | under | +0 | 1-1 | 18.5 (-106) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 3766 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-106) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 5957 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away | -1 | 10-1 | 162 (+162) | 180 | 2.3 | 159 ($20,000) |  | home 87% | 13% / 23% | 3332 | money_delta->away (4-5 fit · 5-10 fwd); follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_ratio->away (3-7 fit · 3-11 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | -2.8 | 10-1 | 540 (+540) | 570 | 0.7 | 516 ($10,000) |  | away 96% | 4% / 6% | 11884 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_ratio->home (3-7 fit · 3-11 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->home (15-11 fit · 19-26 fwd*); pin_rlm->home (2-7 fit · 3-13 fwd) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | -2.8 | 5-1 | 245 (+245) | 260 | 1.2 | 248 ($10,000) |  | home 94% | 6% / 7% | 2696 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | away | -9.8 | 3-1 | 10.5 (-110) | 10.5 |  | 10.5 ($10,000) |  |  | 48% / 50% | 3594 | money_delta->away (3-14 fit · 9-10 fwd); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | -14.1 | 3-1 | 42.5 (-110) | 42.5 |  | 42.5 ($5,000) |  |  | 80% / 82% | 2791 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |

