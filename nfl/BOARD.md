# NFL board

Generated 2026-12-16 03:37 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Pittsburgh Steelers | moneyline | away | Pinnacle | 127 -> 125 | — | 128 | 21% | 1.48 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 43 | — | 42.5 | 36% | 1.61 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Green Bay Packers | moneyline | away | Pinnacle | 620 -> 617 | — | 730 | 3% | 3.0 | 5-10 fit · 12-20 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | Pinnacle | 582 -> 533 | — | 540 | 4% | 1.25 | 5-10 fit · 12-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 42.5 | — | 42.5 | 36% | 1.61 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 260 -> 245 | — | 245 | 5% | 1.6 | 6-14 fit · 11-18 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | FanDuel | 570 -> 540 | — | 540 | 4% | 1.25 | 6-14 fit · 11-18 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Washington Commanders | moneyline | away | FanDuel | 220 -> 198 | — | 198 | 6% | 1.17 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Baltimore Ravens @ Pittsburgh Steelers | total | under | FanDuel | 39.5 -> 38.5 | — | 38.5 | 28% | 1.11 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | moneyline | home | FanDuel | 168 -> 158 | **+0.8** | 158 | 11% | 1.18 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 168 | — | 168 | 12% | 0.83 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ Las Vegas Raiders | moneyline | home | FanDuel | 240 -> 215 | — | 215 | 4% | 1.0 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | — | -4.5 | 27% | 0.89 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 31% | 0.68 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3.5 | — | -3.5 | 22% | 0.59 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Houston Texans | moneyline | home | FanDuel | -120 -> -180 | — | -180 | 26% | 0.69 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 20% | 0.75 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 23% | 0.83 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 27% | 0.96 | 9-32 fit · 33-41-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Los Angeles Chargers | spread | home | FanDuel | 12.5 -> 10.5 | — | 10.5 | 18% | 0.67 | 9-32 fit · 33-41-1 fwd |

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
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over **SPLIT** | +60.9 | 4-2 | 41.5 (-105) | 39.5 | 2 | 40.5 ($5,000) | +1 |  | 81% / 80% | 4291 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +38.1 | 4-3 | 42.5 (-108) | 43.5 | 1 | 42.5 ($5,000) |  | over 77% | 23% / 19% | 2130 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +38.1 | 4-3 | 43.5 (-110) | 44.5 | 1 | 43.5 ($5,000) |  | over 73% | 27% / 26% | 1994 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under **SPLIT** | +26.3 | 5-2 | 38.5 (-110) | 39.5 | 1 | 39 ($5,000) | +0.5 | over 72% | 28% / 31% | 2408 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | over **SPLIT** | +24.3 | 5-3 | 47.5 (-115) | 48.5 | 1 | 48 ($5,000) | -0.5 | over 69% | 69% / 79% | 3680 | follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | total | over | +72.3 | 5-0 | 50.5 (-108) | 49.5 | 1 | 50.5 ($5,000) |  |  | 69% / 79% | 8310 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | total | over | +72.3 | 5-0 | 56.5 (-110) | 55.5 | 1 | 56.5 ($5,000) |  |  | 57% / 74% | 5760 | follow_move->over (10-9 fit · 31-12 fwd*); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +48.3 | 4-0 | 41.5 (-112) | 41.5 |  | 41.5 ($5,000) |  |  | 70% / 74% | 1827 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +44.4 | 9-1 | 42.5 (-110) | 44.5 | 2 | 43 ($2,000) | +0.5 | over 64% | 36% / 58% | 2827 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->under (10-9 fit · 31-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); money_level->under (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 35-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +40.3 | 3-1 | 44.5 (-112) | 44.5 |  | 44.5 ($5,000) |  |  | 70% / 72% | 2670 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_move->over (14-13 fit · 35-10 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | spread | away | +29.9 | 7-0 | -10.5 (-115) | -8.5 | 2 | -11.5 ($20,000) | +1 |  | 82% / 91% | 4695 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home | +26.5 | 4-1 | -2.5 (-120) | -2.5 |  | -3 ($20,000) | +0.5 |  | 31% / 34% | 4291 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away | +26.5 | 5-0 | 1.5 (-120) | 1.5 |  | -1 ($20,000) | +2.5 |  | 53% / 71% | 3680 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | over **SPLIT** | +16.3 | 4-3 | 55.5 (-110) | 56.5 | 1 | 56 ($5,000) | -0.5 |  | 58% / 64% | 4008 | follow_move->under (10-9 fit · 31-12 fwd*); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 35-10 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home **SPLIT** | +13 | 3-2 | -10.5 (-110) | -10.5 |  | -10.5 ($10,000) |  |  | 51% / 52% | 2827 | money_delta->away (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over | +17.1 | 3-1 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 63% / 72% | 2504 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under | +17.1 | 4-1 | 45.5 (-115) | 45.5 |  | 46 ($5,000) | +0.5 |  | 38% / 53% | 4892 | pre_move->under (1-2 fit · 0-0 fwd); money_level->under (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | over **SPLIT** | +5.7 | 3-2 | 38.5 (-105) | 38.5 |  | 39 ($3,000) | -0.5 |  | 81% / 72% | 2827 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->under (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_value->over (12-11 fit · 14-12 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home **SPLIT** | +2.8 | 3-3 | -152 (-152) | -142 | 1.6 | -141 ($5,000) |  |  | 79% / 69% | 2408 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | home **SPLIT** | +2.8 | 3-2 | -620 (-620) | -590 | 0.6 | -616 ($5,000) |  |  | 95% / 94% | 2827 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | total | over | +9.1 | 2-1 | 39.5 (-105) | 39.5 |  | 39.5 ($5,000) |  |  | 73% / 80% | 4695 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->under (15-18 fit · 30-24 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | tt_away | under | +5.2 | 1-1 | 17.5 (-113) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 2408 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +5.2 | 1-1 | 19.5 (-120) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 4291 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_away | under | +5.2 | 1-1 | 13.5 (-106) | 14.5 | 1 | 14.5 ($2,000) | +1 |  | 0% / 0% | 2100 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +5.2 | 1-1 | 19.5 (-104) | 22.5 | 3 | 24.5 ($1,000) | +5 |  | 0% / 0% | 2827 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away | +2.8 | 6-0 | -104 (-104) | 100 | 1.3 | -109 ($10,000) |  |  | 54% / 69% | 3680 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away | +2.8 | 4-1 | -205 (-205) | -178 | 3.2 | -224 ($10,000) |  |  | 80% / 80% | 1994 | follow_move->away (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | spread | home | +1.6 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($20,000) |  |  | 40% / 46% | 5760 | money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +1.6 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($5,000) |  |  | 55% / 71% | 2408 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | home | +1.6 | 3-1 | 3.5 (-110) | 3.5 |  | 3.5 ($20,000) |  |  | 45% / 53% | 4008 | money_delta->home (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +1.6 | 5-0 | -6.5 (-105) | -4.5 | 2 | -6.5 ($20,000) |  |  | 64% / 70% | 2670 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -1.6 | 3-3 | 13.5 (-112) | 14 | 0.5 | 13.5 ($20,000) |  | home 80% | 20% / 15% | 2100 | follow_move->away (16-21 fit · 23-26-1 fwd*); rlm->away (1-11 fit · 9-14-1 fwd); rlm_quiet->away (1-9 fit · 9-14-1 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); money_moving->home (10-21 fit · 20-31-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away **SPLIT** | -1.6 | 2-2 | 3.5 (-105) | 6 | 2.5 | 3.5 ($20,000) |  |  | 52% / 37% | 2504 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->home (17-25 fit · 26-23-1 fwd*); pin_move->away (8-10 fit · 19-26 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | moneyline | home **SPLIT** | -2.8 | 4-3 | 560 (+560) | 560 |  | 441 ($10,000) |  |  | 5% / 18% | 4695 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_value->home (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | moneyline | home **SPLIT** | -2.8 | 3-3 | -148 (-148) | -144 | 0.7 | -152 ($10,000) |  |  | 66% / 49% | 5760 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | home **SPLIT** | -2.8 | 3-3 | -154 (-154) | -146 | 1.3 | -159 ($10,000) |  |  | 57% / 24% | 4291 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | home **SPLIT** | -2.8 | 6-2 | 158 (+158) | 168 | 1.4 | 164 ($10,000) |  | away 89% | 11% / 13% | 4008 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away **SPLIT** | -2.8 | 6-2 | 198 (+198) | 220 | 2.4 | 217 ($10,000) |  | home 94% | 6% / 7% | 1827 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -2.8 | 5-2 | 730 (+730) | 640 | 1.5 | 617 ($10,000) |  |  | 3% / 9% | 2100 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd); pin_rlm->away (2-7 fit · 3-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | home **SPLIT** | -2.8 | 4-4 | -180 (-180) | -120 | 9.7 | -182 ($2,000) |  | away 74% | 26% / 18% | 2827 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -2.8 | 6-3 | 168 (+168) | 180 | 1.6 | 160 ($10,000) |  | home 88% | 12% / 10% | 2504 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_value->away (2-7 fit · 4-14 fwd); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | home **SPLIT** | -2.8 | 4-3 | 215 (+215) | 240 | 2.3 | 241 ($10,000) |  | away 96% | 4% / 4% | 2670 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->away (15-11 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | -2.8 | 3-3 | -220 (-220) | -196 | 2.5 | -222 ($10,000) |  |  | 62% / 37% | 4892 | follow_move->home (17-18 fit · 26-28 fwd*); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->home (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | -5 | 4-4 | -3.5 (-108) | 1.5 | 5 | -3.5 ($3,000) |  | away 78% | 22% / 13% | 2827 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | -5 | 4-4 | -4.5 (-110) | -2.5 | 2 | -4.5 ($20,000) |  | away 73% | 27% / 24% | 4892 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | away **SPLIT** | -9.8 | 3-2 | 6.5 (-110) | 6.5 |  | 6.5 ($20,000) |  |  | 38% / 45% | 2130 | money_delta->away (3-14 fit · 9-10 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away **SPLIT** | -23.3 | 4-2 | 5.5 (-110) | 5.5 |  | 6 ($20,000) | -0.5 |  | 30% / 45% | 1827 | money_delta->away (3-14 fit · 9-10 fwd); pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); pin_value->home (16-3 fit · 12-14 fwd) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | spread | home **SPLIT** | -29.9 | 4-4 | 10.5 (-105) | 12.5 | 2 | 11.5 ($20,000) | -1 | away 82% | 18% / 12% | 8310 | follow_move->home (16-21 fit · 23-26-1 fwd*); rlm->home (1-11 fit · 9-14-1 fwd); rlm_quiet->home (1-9 fit · 9-14-1 fwd); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); consensus_gap->away (5-3 fit · 5-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-26 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | tt_home | over | +0 | 1-1 | 19.5 (-113) | 18.5 | 1 | 16.5 ($2,000) | +3 |  | 0% / 0% | 8310 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 13.5 (-106) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 4695 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_away | under | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 4695 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_home | under | +0 | 1-0 | 29.5 (-108) | 29.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 5760 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_away | under | +0 | 1-0 | 27.5 (-122) | 27.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 5760 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 21.5 (-115) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 4291 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-120) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 4008 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +0 | 1-0 | 30.5 (-125) | 30.5 |  | 27.5 ($2,000) | -3 |  | 0% / 0% | 4008 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 1827 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-118) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 2130 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-104) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 2130 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 27.5 (-113) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 2100 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | over | +0 | 1-1 | 23.5 (-102) | 22.5 | 1 | 21.5 ($1,000) | +2 |  | 0% / 0% | 2827 | follow_move->over (9-10 fit · 18-21 fwd*); pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 24.5 (-130) | 24.5 |  | 23.5 ($2,000) | -1 |  | 0% / 0% | 3680 | pin_value->under (17-12 fit · 20-17 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | under | +0 | 1-0 | 23.5 (-100) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 3680 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (-104) | 20.5 | 1 | 21.5 ($2,000) | +2 |  | 0% / 0% | 1994 | follow_move->under (9-10 fit · 18-21 fwd*); pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-128) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 1994 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 2504 | pin_value->over (17-12 fit · 20-17 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-104) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 2504 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | under | +0 | 1-0 | 25.5 (-106) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 2670 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-100) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 4892 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | -1.8 | 5-1 | -4.5 (-105) | -3 | 1.5 | -4.5 ($20,000) |  |  | 48% / 55% | 1994 | follow_move->away (16-21 fit · 23-26-1 fwd*); money_level->away (25-17 fit · 27-28-1 fwd*); sharp_gap->away (17-25 fit · 26-23-1 fwd*); money_moving->away (10-21 fit · 20-31-1 fwd*); consensus_gap->home (5-3 fit · 5-8-1 fwd); pin_move->away (8-10 fit · 19-26 fwd*) |
| Thu 20:15 | San Francisco 49ers @ Los Angeles Chargers | moneyline | home | -2.8 | 8-1 | 540 (+540) | 570 | 0.7 | 533 ($10,000) |  | away 96% | 4% / 5% | 8310 | follow_move->home (17-18 fit · 26-28 fwd*); rlm->home (4-16 fit · 9-18 fwd); rlm_ratio->home (3-7 fit · 3-11 fwd); rlm_quiet->home (2-15 fit · 9-16 fwd); money_level->away (35-7 fit · 40-17 fwd*); sharp_gap->home (21-19 fit · 18-34 fwd*); consensus_gap->home (13-30 fit · 20-37 fwd*); pin_move->home (15-11 fit · 19-26 fwd*); pin_rlm->home (2-7 fit · 3-13 fwd) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | -2.8 | 7-1 | 245 (+245) | 260 | 1.2 | 250 ($10,000) |  | home 95% | 5% / 8% | 2130 | follow_move->away (17-18 fit · 26-28 fwd*); rlm->away (4-16 fit · 9-18 fwd); rlm_ratio->away (3-7 fit · 3-11 fwd); rlm_quiet->away (2-15 fit · 9-16 fwd); money_level->home (35-7 fit · 40-17 fwd*); sharp_gap->away (21-19 fit · 18-34 fwd*); money_moving->away (14-19 fit · 22-31 fwd*); consensus_gap->away (13-30 fit · 20-37 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | -14.1 | 3-1 | 42.5 (-110) | 42.5 |  | 42.5 ($5,000) |  |  | 80% / 82% | 2100 | money_level->over (23-19 fit · 33-24 fwd*); sharp_gap->over (21-22 fit · 30-23 fwd*); money_moving->over (15-18 fit · 30-24 fwd*); pin_move->under (14-13 fit · 35-10 fwd*) |

