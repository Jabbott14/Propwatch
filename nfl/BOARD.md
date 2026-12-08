# NFL board

Generated 2026-12-08 23:35 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 124 | **+0.6** | 126 | 11% | 1.91 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Houston Texans @ Washington Commanders | moneyline | home | Pinnacle | 138 -> 130 | — | 120 | 19% | 1.47 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | Pinnacle | 149 -> 134 | — | 142 | 10% | 2.4 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | Pinnacle | 236 -> 232 | — | 250 | 10% | 1.5 | 5-10 fit · 7-15 fwd |
| FanDuel moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | FanDuel | 190 -> 172 | **+1** | 172 | 14% | 1.64 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 20% | 1.8 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | FanDuel | 4 -> 3 | — | 3 | 35% | 1.91 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home | FanDuel | 124 -> 122 | **+1.1** | 122 | 19% | 2.68 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | New Orleans Saints @ Carolina Panthers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 36% | 1.22 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 19% | 0.74 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 20% | 0.75 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | moneyline | home | FanDuel | 138 -> 124 | — | 124 | 6% | 0.33 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 2.5 | — | 2.5 | 26% | 1.08 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | FanDuel | 148 -> 132 | — | 132 | 8% | 1.0 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New England Patriots | moneyline | home | FanDuel | 198 -> 194 | — | 194 | 14% | 0.86 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away | FanDuel | 7 -> 6.5 | — | 6.5 | 37% | 0.41 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Detroit Lions | spread | away | FanDuel | 9.5 -> 8.5 | — | 8.5 | 21% | 0.71 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Detroit Lions | moneyline | away | FanDuel | 385 -> 350 | **+0.6** | 350 | 3% | 1.0 | 9-32 fit · 24-30-1 fwd |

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
| Sun 13:00 | Houston Texans @ Washington Commanders | spread | away **SPLIT** | +24.9 | 4-2 | -2.5 (-115) | -3.5 | 1 | -3 ($10,000) | +0.5 |  | 58% / 63% | 2155 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |
| Sun 13:00 | Denver Broncos @ New York Jets | total | over | +32.9 | 4-1 | 42.5 (-120) | 42.5 |  | 43 ($3,000) | -0.5 |  | 80% / 78% | 5432 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | spread | away | +24.9 | 3-1 | -4.5 (-115) | -6 | 1.5 | -5 ($20,000) | +0.5 |  | 54% / 63% | 5578 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +5.2 | 5-2 | 220 (+220) | 220 |  | 222 ($10,000) |  |  | 5% / 19% | 3296 | money_delta->away (4-5 fit · 4-6 fwd); pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | moneyline | home **SPLIT** | +3.4 | 4-3 | 194 (+194) | 198 | 0.5 | 203 ($10,000) |  | away 86% | 14% / 12% | 5578 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | moneyline | home **SPLIT** | +3.4 | 5-2 | 124 (+124) | 138 | 2.6 | 124 ($10,000) |  | away 94% | 6% / 2% | 5432 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | moneyline | away **SPLIT** | +3.4 | 3-3 | 110 (+110) | 110 |  | 120 ($10,000) |  |  | 36% / 49% | 2236 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | spread | away **SPLIT** | +3.4 | 6-2 | 8.5 (-120) | 9.5 | 1 | 8.5 ($3,000) |  | home 79% | 21% / 15% | 4109 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | moneyline | away **SPLIT** | +3.4 | 6-2 | 142 (+142) | 142 |  | 134 ($3,000) |  |  | 10% / 24% | 3958 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | moneyline | home **SPLIT** | +3.4 | 4-2 | 1300 (+1300) | 1200 | 0.5 | 1075 ($3,000) |  |  | 3% / 8% | 2478 | follow_move->away (17-18 fit · 17-22 fwd*); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_value->home (2-7 fit · 4-10 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | moneyline | away **SPLIT** | +3.4 | 6-2 | 172 (+172) | 190 | 2.5 | 183 ($5,000) **retraced +1** |  | home 86% | 14% / 23% | 2246 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away **SPLIT** | +3.4 | 5-2 | 132 (+132) | 148 | 2.8 | 141 ($5,000) |  | home 92% | 8% / 8% | 1999 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | away **SPLIT** | +3.4 | 3-2 | 265 (+265) | 265 |  | 285 ($3,000) |  |  | 8% / 15% | 1974 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | home **SPLIT** | +3.4 | 5-2 | 126 (+126) | 120 | 1.2 | 124 ($10,000) |  |  | 11% / 21% | 3483 | follow_move->away (17-18 fit · 17-22 fwd*); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away **SPLIT** | +3.4 | 4-3 | 250 (+250) | 235 | 1.3 | 232 ($10,000) |  |  | 10% / 15% | 2786 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Houston Texans @ Washington Commanders | total | over **SPLIT** | +2.3 | 2-2 | 45.5 (-105) | 45.5 |  | 45 ($2,000) | +0.5 |  | 74% / 71% | 2155 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | total | over **SPLIT** | +2.3 | 2-2 | 55.5 (-100) | 55.5 |  | 54.5 ($2,000) | +1 |  | 55% / 52% | 4109 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | over **SPLIT** | +2.3 | 2-2 | 44.5 (-105) | 44.5 |  | 44 ($3,000) | +0.5 |  | 73% / 68% | 1999 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | total | under **SPLIT** | +0.5 | 5-4 | 42.5 (-110) | 43.5 | 1 | 43.5 ($3,000) | +1 | over 80% | 20% / 36% | 2478 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home | +7.6 | 6-1 | 122 (+122) | 124 | 0.4 | 129 ($10,000) **retraced +1.1** |  | away 81% | 19% / 51% | 4765 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | moneyline | home | +3.4 | 7-1 | 120 (+120) | 120 |  | 130 ($5,000) |  |  | 19% / 28% | 2155 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); book_lag->home (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | moneyline | away | +3.4 | 7-1 | 350 (+350) | 385 | 1.5 | 325 ($2,000) |  | home 97% | 3% / 3% | 4109 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | +3.3 | 3-0 | 46.5 (-110) | 46.5 |  | 47.5 ($5,000) | -1 |  | 72% / 74% | 3296 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | over | +3.3 | 3-0 | 40.5 (-114) | 40.5 |  | 40.5 ($2,000) |  |  | 84% / 92% | 1974 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | tt_away | under | +2.6 | 2-0 | 29.5 (-104) | 30.5 | 1 | 28.5 ($2,000) | -1 |  | 0% / 0% | 2478 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->under (14-12 fit · 8-19 fwd) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | total | over | +2.3 | 1-1 | 39.5 (-110) | 39.5 |  | 39.5 ($5,000) |  |  | 80% / 79% | 5578 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_away | under | +2 | 1-1 | 22.5 (-102) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 5432 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_away | over | +0.3 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 3958 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_away | under | +0.3 | 1-0 | 24.5 (-115) | 24.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 4765 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-108) | 20.5 |  | 19.5 ($1,000) | -1 |  | 0% / 0% | 1999 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0.3 | 1-0 | 20.5 (+104) | 20.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 3296 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0.3 | 1-0 | 25.5 (-113) | 25.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 3483 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Denver Broncos @ New York Jets | spread | home **SPLIT** | +0 | 4-3 | 2.5 (-105) | 3.5 | 1 | 2.5 ($20,000) |  | away 80% | 20% / 15% | 5432 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | spread | home **SPLIT** | +0 | 3-3 | -2.5 (-105) | -1.5 | 1 | -2.5 ($20,000) |  |  | 44% / 35% | 2236 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | spread | away **SPLIT** | +0 | 5-2 | 5.5 (-110) | 6.5 | 1 | 5.5 ($5,000) |  | home 64% | 36% / 44% | 2221 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 3-3 | 6.5 (-110) | 7 | 0.5 | 6.5 ($20,000) |  | home 63% | 37% / 15% | 2786 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | spread | away **SPLIT** | -3.4 | 4-2 | -17.5 (-100) | -15.5 | 2 | -17.5 ($10,000) |  |  | 84% / 78% | 2478 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->home (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | total | over **SPLIT** | -24.3 | 4-3 | 35.5 (-115) | 36.5 | 1 | 36.5 ($3,000) | -1 | over 81% | 81% / 86% | 2246 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | -24.9 | 5-3 | 2.5 (-100) | 4 | 1.5 | 3 ($10,000) | -0.5 | home 74% | 26% / 28% | 1999 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | total | over **SPLIT** | -27.3 | 3-2 | 41.5 (-105) | 41.5 |  | 41 ($2,000) | +0.5 |  | 78% / 79% | 3958 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_home | over | +0 | 1-1 | 20.5 (-104) | 19.5 | 1 | 18.5 ($1,000) | +2 |  | 0% / 0% | 5432 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | tt_home | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 2155 | pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | spread | away | +0 | 6-0 | 3 (-108) | 4 | 1 | 3 ($5,000) |  | home 65% | 35% / 67% | 3958 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 22.5 (-111) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 3958 | pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | spread | home | +0 | 4-0 | -4.5 (-100) | -4 | 0.5 | -4.5 ($10,000) |  |  | 65% / 80% | 2246 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_home | under | +0 | 1-1 | 19.5 (-102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 2246 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | spread | away | +0 | 5-0 | -2.5 (-115) | -1.5 | 1 | -2.5 ($20,000) |  |  | 66% / 77% | 4765 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | away | +0 | 3-0 | -2.5 (-110) | -2.5 |  | -2.5 ($20,000) |  |  | 72% / 82% | 3483 | money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | total | under | -2.3 | 2-1 | 43.5 (-116) | 43.5 |  | 43.5 ($3,000) |  |  | 28% / 30% | 2236 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | under | -2.3 | 3-1 | 49.5 (-120) | 49.5 |  | 49.5 ($3,000) |  |  | 29% / 38% | 3483 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | -2.3 | 3-1 | 40.5 (-115) | 40.5 |  | 40.5 ($3,000) |  |  | 20% / 34% | 2786 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | total | under | -2.8 | 2-1 | 46.5 (-116) | 46.5 |  | 45.5 ($2,000) | -1 |  | 29% / 29% | 2221 | money_level->over (23-19 fit · 23-19 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | moneyline | home | -3.4 | 2-1 | -250 (-250) | -250 |  | -245 ($3,000) |  |  | 94% / 94% | 2221 | money_level->home (35-7 fit · 29-13 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home | -3.4 | 5-1 | -6.5 (-100) | -4 | 2.5 | -6.5 ($20,000) |  |  | 61% / 64% | 3296 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home | -3.4 | 3-1 | -7 (-110) | -7 |  | -7 ($5,000) |  |  | 51% / 72% | 1974 | money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | total | over | -27.3 | 3-1 | 47.5 (-110) | 47.5 |  | 47.5 ($2,000) |  |  | 67% / 81% | 4765 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

