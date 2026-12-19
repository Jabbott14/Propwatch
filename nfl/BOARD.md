# NFL board

Generated 2026-12-19 07:12 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Pittsburgh Steelers | moneyline | away | Pinnacle | 127 -> 126 | — | 126 | 21% | 1.24 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Chicago Bears @ Buffalo Bills | spread | home | Pinnacle | -2.5 -> -3 | — | -3.5 | 31% | 1.26 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | Pinnacle | 2.5 -> -4 | — | -3.5 | 26% | 1.35 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | Pinnacle | 46.5 -> 40 | — | 40.5 | 27% | 2.07 | 5-10 fit · 12-22 fwd |
| PINNACLE moved vs public | New England Patriots @ Kansas City Chiefs | total | under | Pinnacle | 39 -> 37.5 | — | 37.5 | 16% | 1.25 | 5-10 fit · 12-22 fwd |
| FanDuel moved vs public | Chicago Bears @ Buffalo Bills | spread | home | FanDuel | -2.5 -> -3.5 | — | -3.5 | 31% | 1.26 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | spread | home | FanDuel | 1.5 -> -3.5 | — | -3.5 | 26% | 1.35 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Houston Texans | total | under | FanDuel | 44.5 -> 40.5 | — | 40.5 | 27% | 2.07 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | New England Patriots @ Kansas City Chiefs | total | under | FanDuel | 38.5 -> 37.5 | — | 37.5 | 16% | 1.25 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 260 -> 240 | — | 240 | 5% | 2.0 | 6-14 fit · 11-20 fwd |
| FanDuel moved vs public | Seattle Seahawks @ Philadelphia Eagles | moneyline | home | FanDuel | 560 -> 540 | **+1.2** | 540 | 4% | 3.5 | 6-14 fit · 11-20 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Washington Commanders | moneyline | away | FanDuel | 220 -> 215 | — | 215 | 5% | 1.0 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | total | under | FanDuel | 56.5 -> 55.5 | — | 55.5 | 28% | 0.75 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Carolina Panthers | moneyline | home | FanDuel | 168 -> 150 | **+1.4** | 150 | 10% | 0.6 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ New York Giants | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 25% | 1.08 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Dallas Cowboys @ Los Angeles Rams | moneyline | away | FanDuel | 180 -> 176 | **+1.6** | 176 | 16% | 0.88 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | spread | home | FanDuel | -2.5 -> -4.5 | — | -4.5 | 20% | 1.15 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Detroit Lions @ Minnesota Vikings | total | under | FanDuel | 45.5 -> 44.5 | — | 44.5 | 26% | 1.04 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Indianapolis Colts @ Tennessee Titans | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 30% | 0.8 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | Miami Dolphins @ Green Bay Packers | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 13% | 0.85 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Tampa Bay Buccaneers | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 24% | 0.79 | 9-32 fit · 33-43-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Arizona Cardinals | total | under | FanDuel | 44.5 -> 42.5 | — | 42.5 | 28% | 0.75 | 9-32 fit · 33-43-1 fwd |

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
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | total | under **SPLIT** | +52.6 | 5-2 | 44.5 (-104) | 45.5 | 1 | 44.5 ($5,000) |  | over 74% | 26% / 27% | 16620 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->under (14-13 fit · 36-10 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | total | under **SPLIT** | +39 | 4-3 | 42.5 (-105) | 43.5 | 1 | 42.5 ($5,000) |  | over 76% | 24% / 19% | 9723 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->under (14-13 fit · 36-10 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | total | under **SPLIT** | +39 | 4-4 | 42.5 (-105) | 44.5 | 2 | 43.5 ($5,000) | +1 | over 72% | 28% / 21% | 7941 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 36-10 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | total | under **SPLIT** | +29.4 | 7-2 | 37.5 (-115) | 38.5 | 1 | 37.5 ($3,000) |  | over 84% | 16% / 20% | 9602 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->under (14-13 fit · 36-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | total | over **SPLIT** | +22.3 | 4-3 | 47.5 (-115) | 48.5 | 1 | 48 ($5,000) | -0.5 | over 70% | 70% / 76% | 12909 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | spread | home **SPLIT** | +21.5 | 10-2 | -3.5 (-115) | 1.5 | 5 | -4 ($5,000) | +0.5 | away 74% | 26% / 35% | 10859 | money_delta->home (3-14 fit · 9-11 fwd); follow_move->home (16-21 fit · 23-27-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_ratio->home (0-6 fit · 3-5 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-27 fwd*); pin_rlm->home (0-2 fit · 4-6 fwd) |
| Sun 13:00 | Cleveland Browns @ New York Giants | total | over | +74.8 | 5-0 | 41.5 (-108) | 39.5 | 2 | 41.5 ($5,000) |  |  | 79% / 83% | 15403 | follow_move->over (10-9 fit · 32-12 fwd*); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | total | over | +69.4 | 4-1 | 56.5 (-112) | 55.5 | 1 | 56.5 ($10,000) |  |  | 66% / 74% | 28257 | follow_move->over (10-9 fit · 32-12 fwd*); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | total | over | +49.9 | 4-0 | 41.5 (-112) | 41.5 |  | 41.5 ($5,000) |  |  | 71% / 78% | 8128 | money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | total | under | +46.2 | 10-0 | 40.5 (-115) | 44.5 | 4 | 40 ($3,000) | -0.5 | over 73% | 27% / 56% | 10859 | money_delta->under (4-7 fit · 10-15 fwd); follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_ratio->under (3-1 fit · 5-3 fwd); money_level->under (23-19 fit · 34-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_value->under (12-11 fit · 14-12 fwd); pin_move->under (14-13 fit · 36-10 fwd*); pin_rlm->under (3-1 fit · 5-2 fwd) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | total | over | +37.7 | 3-1 | 44.5 (-116) | 44.5 |  | 45.5 ($5,000) | -1 |  | 75% / 75% | 14787 | money_level->over (23-19 fit · 34-24 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | spread | away | +25.2 | 6-0 | -6.5 (-120) | -4.5 | 2 | -7 ($20,000) | +0.5 |  | 72% / 75% | 14787 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->away (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); pin_value->away (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-27 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | total | over **SPLIT** | +12.5 | 2-2 | 51.5 (-108) | 51.5 |  | 51 ($5,000) | +0.5 |  | 76% / 82% | 10743 | money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_value->under (12-11 fit · 14-12 fwd) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | spread | home **SPLIT** | +11.7 | 3-2 | -6.5 (-110) | -6.5 |  | -6.5 ($20,000) |  |  | 62% / 63% | 9723 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | spread | home | +11.7 | 4-1 | -10.5 (-110) | -10.5 |  | -10.5 ($10,000) |  |  | 39% / 49% | 9602 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); book_lag->home (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | moneyline | home **SPLIT** | +3 | 3-3 | -148 (-148) | -142 | 1 | -142 ($10,000) |  |  | 79% / 74% | 11470 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_rlm->away (2-7 fit · 3-14 fwd) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | moneyline | home **SPLIT** | +3 | 4-2 | -200 (-200) | -196 | 0.5 | -213 ($20,000) |  |  | 60% / 55% | 16620 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->home (15-11 fit · 19-27 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | moneyline | home **SPLIT** | +3 | 3-2 | -650 (-650) | -590 | 1.2 | -637 ($5,000) |  |  | 96% / 92% | 9602 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_away | under | +8.5 | 2-0 | 17.5 (-115) | 22.5 | 5 | 17.5 ($1,000) |  |  | 0% / 0% | 10859 | follow_move->under (9-7 fit · 19-14 fwd*); pin_move->under (1-0 fit · 0-0 fwd) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | total | over | +5.7 | 1-1 | 39.5 (-105) | 39.5 |  | 39.5 ($10,000) |  |  | 81% / 81% | 25344 | money_level->over (23-19 fit · 34-24 fwd*); money_moving->under (15-18 fit · 30-25 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_away | under | +5.2 | 1-0 | 26.5 (-102) | 27.5 | 1 | 26.5 ($2,000) |  |  | 0% / 0% | 28257 | follow_move->under (9-7 fit · 19-14 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | tt_away | over | +5.2 | 1-1 | 19.5 (-106) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 11470 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_away | over | +5.2 | 1-1 | 19.5 (-120) | 18.5 | 1 | 18.5 ($2,000) | +1 |  | 0% / 0% | 15403 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_away | under | +5.2 | 2-0 | 29.5 (-100) | 30.5 | 1 | 27.5 ($2,000) | -2 |  | 0% / 0% | 17216 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_away | under | +5.2 | 1-1 | 13.5 (-113) | 14.5 | 1 | 14.5 ($2,000) | +1 |  | 0% / 0% | 9875 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_away | over | +5.2 | 1-1 | 24.5 (-100) | 23.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 12909 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_away | over | +5.2 | 1-1 | 26.5 (-115) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 14787 | follow_move->over (9-7 fit · 19-14 fwd*); pin_value->under (14-12 fit · 15-22 fwd*) |
| Mon 20:15 | New England Patriots @ Kansas City Chiefs | tt_away | under | +5.2 | 1-1 | 12.5 (+104) | 13.5 | 1 | 13.5 ($2,000) | +1 |  | 0% / 0% | 9602 | follow_move->under (9-7 fit · 19-14 fwd*); pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | tt_home | over | +3.4 | 2-0 | 22.5 (-113) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 10859 | pin_value->over (17-12 fit · 20-18 fwd*); pin_move->over (1-0 fit · 0-1 fwd) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | moneyline | home | +3 | 5-1 | -174 (-174) | -144 | 4.5 | -184 ($30,000) |  |  | 64% / 65% | 28257 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->home (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->home (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | moneyline | away | +3 | 5-1 | -116 (-116) | 100 | 3.6 | -116 ($10,000) |  |  | 54% / 59% | 12909 | follow_move->away (17-18 fit · 26-29 fwd*); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | moneyline | away | +3 | 5-1 | -250 (-250) | -178 | 7.2 | -233 ($10,000) |  |  | 79% / 80% | 7941 | follow_move->away (17-18 fit · 26-29 fwd*); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->home (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | moneyline | away | +3 | 4-1 | -310 (-310) | -295 | 0.8 | -301 ($10,000) |  |  | 97% / 97% | 14787 | follow_move->away (17-18 fit · 26-29 fwd*); money_level->away (35-7 fit · 41-17 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->home (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | spread | away | +0.3 | 4-1 | -11.5 (-106) | -8.5 | 3 | -11.5 ($50,000) |  |  | 88% / 93% | 25344 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->away (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); pin_move->away (8-10 fit · 19-27 fwd*) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | spread | home | +0.3 | 3-1 | -2.5 (-115) | -3 | 0.5 | -2.5 ($20,000) |  |  | 54% / 62% | 11470 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->home (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | spread | away | +0.3 | 4-0 | -3.5 (+100) | -3.5 |  | -3.5 ($20,000) |  |  | 62% / 67% | 17216 | money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->away (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); pin_move->away (8-10 fit · 19-27 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | spread | away **SPLIT** | -0.3 | 3-2 | 5.5 (-110) | 5.5 |  | 5.5 ($20,000) |  |  | 27% / 24% | 8128 | money_delta->away (3-14 fit · 9-11 fwd); money_level->home (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); pin_move->away (8-10 fit · 19-27 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | spread | away **SPLIT** | -0.3 | 3-3 | 13.5 (-105) | 14 | 0.5 | 13.5 ($20,000) |  | home 87% | 13% / 11% | 9875 | follow_move->away (16-21 fit · 23-27-1 fwd*); rlm->away (1-11 fit · 9-15-1 fwd); rlm_quiet->away (1-9 fit · 9-15-1 fwd); money_level->home (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | spread | away **SPLIT** | -0.3 | 3-2 | 3.5 (-105) | 6 | 2.5 | 3.5 ($30,000) |  |  | 52% / 49% | 10743 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->home (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); pin_move->away (8-10 fit · 19-27 fwd*) |
| Sun 13:00 | Jacksonville Jaguars @ Houston Texans | moneyline | home **SPLIT** | -1.2 | 4-4 | -205 (-205) | -120 | 12.7 | -195 ($5,000) |  |  | 44% / 30% | 10859 | money_delta->home (4-5 fit · 5-11 fwd); follow_move->home (17-18 fit · 26-29 fwd*); rlm_quiet->home (2-15 fit · 9-17 fwd); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->home (15-11 fit · 19-27 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | moneyline | home **SPLIT** | -3 | 7-3 | 540 (+540) | 560 | 0.5 | 424 ($30,000) **retraced +1.2** |  | away 96% | 4% / 14% | 25344 | follow_move->home (17-18 fit · 26-29 fwd*); rlm->home (4-16 fit · 9-19 fwd); rlm_ratio->home (3-7 fit · 3-12 fwd); rlm_quiet->home (2-15 fit · 9-17 fwd); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->home (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->home (13-30 fit · 20-38 fwd*); pin_value->home (2-7 fit · 4-15 fwd); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | moneyline | home **SPLIT** | -3 | 3-3 | -154 (-154) | -146 | 1.3 | -163 ($10,000) |  |  | 50% / 34% | 15403 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->home (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | moneyline | home **SPLIT** | -3 | 4-4 | 150 (+150) | 168 | 2.7 | 160 ($10,000) **retraced +1.4** |  | away 90% | 10% / 6% | 17216 | follow_move->home (17-18 fit · 26-29 fwd*); rlm->home (4-16 fit · 9-19 fwd); rlm_quiet->home (2-15 fit · 9-17 fwd); money_level->away (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->home (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | moneyline | away **SPLIT** | -3 | 5-2 | 215 (+215) | 220 | 0.8 | 219 ($10,000) |  | home 95% | 5% / 5% | 8128 | follow_move->away (17-18 fit · 26-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 41-17 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | moneyline | away **SPLIT** | -3 | 4-2 | 750 (+750) | 640 | 1.8 | 629 ($10,000) |  |  | 2% / 8% | 9875 | follow_move->home (17-18 fit · 26-29 fwd*); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_value->away (2-7 fit · 4-15 fwd) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | moneyline | away **SPLIT** | -3 | 5-3 | 176 (+176) | 180 | 0.5 | 169 ($20,000) **retraced +1.6** |  | home 84% | 16% / 14% | 10743 | follow_move->away (17-18 fit · 26-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->home (21-19 fit · 18-35 fwd*); money_moving->home (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*); pin_move->away (15-11 fit · 19-27 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | spread | home **SPLIT** | -3.1 | 6-2 | -3 (-105) | -2.5 | 0.5 | -3 ($20,000) |  | away 75% | 25% / 27% | 15403 | follow_move->home (16-21 fit · 23-27-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_move->home (8-10 fit · 19-27 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | spread | home **SPLIT** | -3.1 | 6-2 | -4.5 (+100) | -2.5 | 2 | -4.5 ($30,000) |  | away 80% | 20% / 23% | 16620 | follow_move->home (16-21 fit · 23-27-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_move->home (8-10 fit · 19-27 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | total | under **SPLIT** | -19.6 | 4-4 | 55.5 (-106) | 56.5 | 1 | 56 ($5,000) | +0.5 | over 72% | 28% / 21% | 17216 | follow_move->under (10-9 fit · 32-12 fwd*); rlm->under (4-5 fit · 15-9 fwd); rlm_quiet->under (3-4 fit · 13-8 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | spread | away **SPLIT** | -28 | 4-3 | -1.5 (-105) | 1.5 | 3 | -1 ($20,000) | -0.5 |  | 49% / 57% | 12909 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->away (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); consensus_gap->home (5-3 fit · 6-8-1 fwd); pin_value->home (16-3 fit · 12-14 fwd); pin_move->away (8-10 fit · 19-27 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | spread | home **SPLIT** | -28.3 | 8-3 | -3.5 (+100) | -2.5 | 1 | -3 ($50,000) | -0.5 | away 69% | 31% / 39% | 28257 | follow_move->home (16-21 fit · 23-27-1 fwd*); rlm->home (1-11 fit · 9-15-1 fwd); rlm_ratio->home (0-6 fit · 3-5 fwd); rlm_quiet->home (1-9 fit · 9-15-1 fwd); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->home (17-25 fit · 26-24-1 fwd*); money_moving->home (10-21 fit · 20-32-1 fwd*); consensus_gap->away (5-3 fit · 6-8-1 fwd); pin_value->away (16-3 fit · 12-14 fwd); pin_move->home (8-10 fit · 19-27 fwd*); pin_rlm->home (0-2 fit · 4-6 fwd) |
| Sun 13:00 | Baltimore Ravens @ Pittsburgh Steelers | total | under **SPLIT** | -30.9 | 4-3 | 39.5 (-105) | 39.5 |  | 40 ($5,000) | +0.5 |  | 28% / 36% | 11470 | money_delta->under (4-7 fit · 10-15 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->under (21-22 fit · 31-23 fwd*); money_moving->under (15-18 fit · 30-25 fwd*); pin_value->over (12-11 fit · 14-12 fwd); pin_move->over (14-13 fit · 36-10 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 13.5 (-106) | 13.5 |  | 14.5 ($2,000) | -1 |  | 0% / 0% | 25344 | pin_value->over (17-12 fit · 20-18 fwd*) |
| Sat 17:00 | Seattle Seahawks @ Philadelphia Eagles | tt_away | under | +0 | 1-0 | 25.5 (-111) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 25344 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sat 20:20 | Chicago Bears @ Buffalo Bills | tt_home | over | +0 | 1-1 | 30.5 (-106) | 29.5 | 1 | 27.5 ($2,000) | +3 |  | 0% / 0% | 28257 | follow_move->over (9-10 fit · 19-21 fwd*); pin_value->under (17-12 fit · 20-18 fwd*) |
| Sun 13:00 | Cleveland Browns @ New York Giants | tt_home | over | +0 | 1-1 | 21.5 (-118) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 15403 | follow_move->over (9-10 fit · 19-21 fwd*); pin_value->under (17-12 fit · 20-18 fwd*) |
| Sun 13:00 | Cincinnati Bengals @ Carolina Panthers | tt_home | under | +0 | 1-0 | 26.5 (-111) | 26.5 |  | 24.5 ($2,000) | -2 |  | 0% / 0% | 17216 | pin_value->under (17-12 fit · 20-18 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Washington Commanders | tt_away | under | +0 | 1-0 | 17.5 (-113) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 8128 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_home | under | +0 | 1-1 | 24.5 (-120) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 9723 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 20-18 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | tt_away | over | +0 | 1-0 | 17.5 (-111) | 17.5 |  | 19.5 ($2,000) | -2 |  | 0% / 0% | 9723 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | tt_home | over | +0 | 1-0 | 28.5 (-106) | 27.5 | 1 | 28.5 ($2,000) |  |  | 0% / 0% | 9875 | follow_move->over (9-10 fit · 19-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Tennessee Titans | tt_home | under | +0 | 1-0 | 23.5 (-102) | 24.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 12909 | follow_move->under (9-10 fit · 19-21 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_home | under | +0 | 1-1 | 19.5 (-120) | 20.5 | 1 | 21.5 ($2,000) | +2 |  | 0% / 0% | 7941 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 20-18 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | tt_away | over | +0 | 1-0 | 23.5 (-125) | 23.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 7941 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_home | over | +0 | 1-0 | 27.5 (-120) | 27.5 |  | 28.5 ($2,000) | -1 |  | 0% / 0% | 10743 | pin_value->over (17-12 fit · 20-18 fwd*) |
| Sun 16:25 | Dallas Cowboys @ Los Angeles Rams | tt_away | under | +0 | 1-0 | 23.5 (-108) | 23.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 10743 | pin_value->under (14-12 fit · 15-22 fwd*) |
| Sun 16:25 | Denver Broncos @ Las Vegas Raiders | tt_home | under | +0 | 1-1 | 18.5 (-106) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 14787 | follow_move->under (9-10 fit · 19-21 fwd*); pin_value->over (17-12 fit · 20-18 fwd*) |
| Sun 20:20 | Detroit Lions @ Minnesota Vikings | tt_away | over | +0 | 1-0 | 20.5 (-106) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 16620 | pin_value->over (14-12 fit · 15-22 fwd*) |
| Sun 13:00 | New Orleans Saints @ Tampa Bay Buccaneers | moneyline | away | -3 | 7-1 | 240 (+240) | 260 | 1.5 | 250 ($10,000) |  | home 95% | 5% / 10% | 9723 | follow_move->away (17-18 fit · 26-29 fwd*); rlm->away (4-16 fit · 9-19 fwd); rlm_ratio->away (3-7 fit · 3-12 fwd); rlm_quiet->away (2-15 fit · 9-17 fwd); money_level->home (35-7 fit · 41-17 fwd*); sharp_gap->away (21-19 fit · 18-35 fwd*); money_moving->away (14-19 fit · 22-32 fwd*); consensus_gap->away (13-30 fit · 20-38 fwd*) |
| Sun 16:05 | New York Jets @ Arizona Cardinals | spread | away | -3.1 | 5-1 | -5.5 (-105) | -3 | 2.5 | -5.5 ($20,000) |  |  | 52% / 58% | 7941 | follow_move->away (16-21 fit · 23-27-1 fwd*); money_level->away (25-17 fit · 28-28-1 fwd*); sharp_gap->away (17-25 fit · 26-24-1 fwd*); money_moving->away (10-21 fit · 20-32-1 fwd*); consensus_gap->home (5-3 fit · 6-8-1 fwd); pin_move->away (8-10 fit · 19-27 fwd*) |
| Sun 13:00 | Miami Dolphins @ Green Bay Packers | total | over | -14.1 | 3-1 | 42.5 (-110) | 42.5 |  | 42.5 ($5,000) |  |  | 75% / 82% | 9875 | money_level->over (23-19 fit · 34-24 fwd*); sharp_gap->over (21-22 fit · 31-23 fwd*); money_moving->over (15-18 fit · 30-25 fwd*); pin_move->under (14-13 fit · 36-10 fwd*) |

