# NFL board

Generated 2026-12-18 01:08 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Washington Commanders | moneyline | away | Pinnacle | 229 -> 219 | — | 225 | 5% | 1.4 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Baltimore Ravens @ Pittsburgh Steelers | moneyline | away | Pinnacle | 127 -> 124 | — | 128 | 21% | 1.38 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Chicago Bears @ Buffalo Bills | spread | home | Pinnacle | -2.5 -> -3 | — | -3 | 34% | 1.29 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Los Angeles Rams | moneyline | away | Pinnacle | 214 -> 172 | **+1.9** | 172 | 13% | 1.54 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 42 | — | 41.5 | 28% | 1.82 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 37.5 | 15% | 1.47 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Los Angeles Chargers | spread | home | Pinnacle | 13.5 -> 9.5 | — | 9.5 | 22% | 1.45 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | Pinnacle | 582 -> 348 | — | 410 | 5% | 3.0 | 5-10 fit · 12-20 fwd |
| FanDuel moved vs public | Chicago Bears @ Buffalo Bills | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 34% | 1.29 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 172 | **+1.9** | 172 | 13% | 1.54 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 41.5 | — | 41.5 | 28% | 1.82 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 37.5 | — | 37.5 | 15% | 1.47 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 260 -> 245 | — | 245 | 5% | 1.8 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Los Angeles Chargers | spread | home | FanDuel | 12.5 -> 9.5 | — | 9.5 | 22% | 1.45 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | FanDuel | 570 -> 410 | — | 410 | 5% | 3.0 | 6-14 fit · 11-18 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | total | under | FanDuel | 56.5 -> 55.5 | — | 55.5 | 27% | 0.81 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | moneyline | home | FanDuel | 168 -> 146 | **+1.4** | 146 | 10% | 1.1 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ New York Giants | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 27% | 1.07 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | — | -4.5 | 23% | 1.04 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 29% | 0.83 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3.5 | — | -3.5 | 21% | 0.67 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 13% | 0.92 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 23% | 0.91 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 42.5 | — | 42.5 | 28% | 0.86 | 9-32 fit · 33-41-1 fwd |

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
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +38.1 | 4-3 | 42.5 (-105) | 43.5 | 1 | 42.5 ($5,000) |  | over 77% | 23% / 21% | 5437 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +38.1 | 4-4 | 42.5 (-105) | 44.5 | 2 | 43.5 ($5,000) | +1 | over 72% | 28% / 24% | 5003 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +29.6 | 7-2 | 37.5 (-115) | 38.5 | 1 | 37.5 ($3,000) |  | over 85% | 15% / 22% | 6714 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over **SPLIT** | +28.9 | 3-2 | 44.5 (-116) | 44.5 |  | 45.5 ($5,000) | -1 |  | 77% / 76% | 9602 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under **SPLIT** | +25.5 | 3-2 | 45.5 (-115) | 45.5 |  | 44.5 ($5,000) | -1 |  | 26% / 29% | 11066 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +72.3 | 5-0 | 41.5 (-105) | 39.5 | 2 | 41.5 ($5,000) |  |  | 81% / 83% | 10511 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | total | over | +64.3 | 4-1 | 50.5 (-110) | 49.5 | 1 | 50.5 ($30,000) |  |  | 73% / 74% | 146427 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | total | over | +64.3 | 4-1 | 56.5 (-112) | 55.5 | 1 | 56.5 ($5,000) |  |  | 65% / 79% | 14459 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +48.3 | 4-0 | 41.5 (-112) | 41.5 |  | 41.5 ($5,000) |  |  | 70% / 76% | 4983 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +44.4 | 9-1 | 41.5 (-110) | 44.5 | 3 | 42 ($3,000) | +0.5 | over 72% | 28% / 51% | 6972 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); money_level->under (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +26.5 | 6-0 | -6.5 (-120) | -4.5 | 2 | -7 ($20,000) | +0.5 |  | 70% / 74% | 9602 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +13 | 4-1 | -10.5 (-110) | -10.5 |  | -10.5 ($10,000) |  |  | 36% / 47% | 6714 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over **SPLIT** | +9.1 | 2-2 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 76% / 80% | 6522 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | moneyline | away **SPLIT** | +2.8 | 4-3 | -820 (-820) | -800 | 0.2 | -604 ($20,000) |  |  | 96% / 85% | 12596 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | moneyline | home **SPLIT** | +2.8 | 4-2 | -154 (-154) | -144 | 1.6 | -163 ($20,000) |  |  | 63% / 58% | 14459 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home **SPLIT** | +2.8 | 3-3 | -152 (-152) | -142 | 1.6 | -140 ($5,000) |  |  | 79% / 71% | 7184 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | away **SPLIT** | +2.8 | 4-3 | 140 (+140) | 102 | 7.9 | 153 ($5,000) |  |  | 59% / 79% | 6972 | follow_move->home (17-18 fit · 26-28 fwd*); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away **SPLIT** | +2.8 | 3-3 | -260 (-260) | -178 | 8.3 | -233 ($10,000) |  |  | 81% / 79% | 5003 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | home **SPLIT** | +2.8 | 3-3 | -700 (-700) | -590 | 2 | -637 ($5,000) |  |  | 96% / 93% | 6714 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | total | over | +9.1 | 2-1 | 39.5 (-105) | 39.5 |  | 39.5 ($5,000) |  |  | 80% / 83% | 12596 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +5.2 | 1-1 | 19.5 (-113) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 10511 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +5.2 | 2-0 | 29.5 (-100) | 30.5 | 1 | 27.5 ($2,000) | -2 |  | 0% / 0% | 10329 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_away | under | +5.2 | 1-1 | 13.5 (-104) | 14.5 | 1 | 14.5 ($2,000) | +1 |  | 0% / 0% | 6144 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +5.2 | 1-1 | 19.5 (-106) | 22.5 | 3 | 24.5 ($1,000) | +5 |  | 0% / 0% | 6972 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | over | +5.2 | 1-1 | 24.5 (-100) | 23.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 8385 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +5.2 | 1-1 | 26.5 (-115) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 9602 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +5.2 | 1-1 | 12.5 (-100) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 6714 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away | +2.8 | 5-1 | -118 (-118) | 100 | 4.1 | -116 ($10,000) |  |  | 51% / 60% | 8385 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +2.8 | 4-1 | -310 (-310) | -295 | 0.8 | -306 ($10,000) |  |  | 97% / 97% | 9602 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under | +2.3 | 5-1 | 39.5 (-110) | 39.5 |  | 39 ($5,000) | -0.5 |  | 27% / 34% | 7184 | money_delta->under (4-7 fit · 10-15 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | spread | away | +1.6 | 4-0 | -11.5 (-106) | -8.5 | 3 | -11.5 ($30,000) |  |  | 88% / 95% | 12596 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +1.6 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($5,000) |  |  | 53% / 65% | 7184 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | +1.6 | 4-0 | -3.5 (+100) | -3.5 |  | -3.5 ($20,000) |  |  | 60% / 62% | 10329 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away | +1.6 | 4-1 | 5.5 (-110) | 5.5 |  | 5.5 ($20,000) |  |  | 28% / 30% | 4983 | money_delta->away (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -1.6 | 3-2 | 13.5 (-112) | 14 | 0.5 | 13.5 ($20,000) |  | home 87% | 13% / 12% | 6144 | follow_move->away (16-21 fit · 23-26-1 fwd*); rlm->away (1-11 fit · 9-14-1 fwd); rlm_quiet->away (1-9 fit · 9-14-1 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away **SPLIT** | -1.6 | 3-2 | 3.5 (-105) | 6 | 2.5 | 3.5 ($30,000) |  |  | 50% / 40% | 6522 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home **SPLIT** | -1.8 | 6-2 | -3 (-105) | -2.5 | 0.5 | -3 ($20,000) |  | away 73% | 27% / 29% | 10511 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | -1.8 | 5-2 | -4.5 (+100) | -2.5 | 2 | -4.5 ($30,000) |  | away 77% | 23% / 24% | 11066 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | home **SPLIT** | -2.8 | 3-3 | -154 (-154) | -146 | 1.3 | -163 ($10,000) |  |  | 50% / 37% | 10511 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | home **SPLIT** | -2.8 | 6-2 | 146 (+146) | 168 | 3.3 | 160 ($10,000) **retraced +1.4** |  | away 90% | 10% / 11% | 10329 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away **SPLIT** | -2.8 | 4-3 | 225 (+225) | 220 | 0.4 | 219 ($10,000) |  |  | 5% / 7% | 4983 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -2.8 | 4-2 | 730 (+730) | 640 | 1.5 | 621 ($10,000) |  |  | 3% / 9% | 6144 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | -2.8 | 3-3 | -205 (-205) | -196 | 1 | -208 ($20,000) **retraced +1.4** |  |  | 63% / 41% | 11066 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | spread | home **SPLIT** | -3.4 | 9-2 | 9.5 (-110) | 12.5 | 3 | 9.5 ($100,000) |  | away 78% | 22% / 32% | 146427 | money_delta->home (3-14 fit · 9-10 fwd); follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_ratio->home (0-6 fit · 3-4 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*); pin_rlm->home (0-2 fit · 4-5 fwd) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | spread | home **SPLIT** | -3.4 | 8-2 | -3 (-105) | -2.5 | 0.5 | -3 ($30,000) |  | away 66% | 34% / 44% | 14459 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_ratio->home (0-6 fit · 3-4 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*); pin_rlm->home (0-2 fit · 4-5 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | -5 | 5-3 | -3.5 (+100) | 1.5 | 5 | -3.5 ($5,000) |  | away 79% | 21% / 14% | 6972 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | away **SPLIT** | -9.8 | 3-2 | 6.5 (-110) | 6.5 |  | 6.5 ($20,000) |  |  | 36% / 40% | 5437 | money_delta->away (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | under **SPLIT** | -16.3 | 4-4 | 55.5 (-106) | 56.5 | 1 | 56 ($5,000) | +0.5 | over 73% | 27% / 22% | 10329 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | under **SPLIT** | -16.3 | 4-4 | 47.5 (-105) | 48.5 | 1 | 48 ($5,000) | +0.5 | over 71% | 29% / 24% | 8385 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away **SPLIT** | -26.7 | 4-3 | -1.5 (-105) | 1.5 | 3 | -1 ($20,000) | -0.5 |  | 50% / 59% | 8385 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); consensus_gap->home (5-3 fit · 5-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | tt_home | over | +0 | 1-1 | 20.5 (+102) | 18.5 | 2 | 16.5 ($5,000) | +4 |  | 0% / 0% | 146427 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 13.5 (-106) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 12596 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_away | under | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 12596 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_home | under | +0 | 1-0 | 29.5 (-102) | 29.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 14459 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_away | under | +0 | 1-0 | 27.5 (-122) | 27.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 14459 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 21.5 (-118) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 10511 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-111) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 10329 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-115) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 4983 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-115) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 5437 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 5437 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 27.5 (-118) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 6144 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | under | +0 | 1-0 | 22.5 (-111) | 22.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 6972 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 23.5 (-104) | 24.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 8385 | follow_move->under (9-10 fit · 18-21 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 18.5 (-106) | 20.5 | 2 | 21.5 ($2,000) | +3 |  | 0% / 0% | 5003 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-128) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 5003 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-122) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 6522 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-108) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 6522 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_home | under | +0 | 1-1 | 18.5 (-108) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 9602 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-106) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 11066 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | -1 | 11-1 | 410 (+410) | 570 | 4.7 | 348 ($100,000) |  | away 95% | 5% / 15% | 146427 | money_delta->home (4-5 fit · 5-10 fwd); follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_ratio->home (3-7 fit · 3-11 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->home (15-11 fit · 19-26 fwd*); pin_rlm->home (2-7 fit · 3-13 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away | -1 | 10-1 | 172 (+172) | 180 | 1 | 172 ($20,000) **retraced +1.9** |  | home 87% | 13% / 20% | 6522 | money_delta->away (4-5 fit · 5-10 fwd); follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_ratio->away (3-7 fit · 3-11 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | -1.8 | 5-1 | -5.5 (-106) | -3 | 2.5 | -5.5 ($20,000) |  |  | 53% / 63% | 5003 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->home (5-3 fit · 5-8-1 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | -2.8 | 7-1 | 245 (+245) | 260 | 1.2 | 250 ($10,000) |  | home 95% | 5% / 9% | 5437 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_ratio->away (3-7 fit · 3-11 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | -14.1 | 3-1 | 42.5 (-110) | 42.5 |  | 42.5 ($5,000) |  |  | 77% / 80% | 6144 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |

