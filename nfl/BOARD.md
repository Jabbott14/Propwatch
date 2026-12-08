# NFL board

Generated 2026-12-08 13:34 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 124 | **+0.6** | 118 | 10% | 1.7 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Houston Texans @ Washington Commanders | moneyline | home | Pinnacle | 138 -> 130 | — | 120 | 19% | 1.42 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | Pinnacle | 149 -> 137 | — | 142 | 10% | 2.6 | 5-10 fit · 7-15 fwd |
| FanDuel moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | FanDuel | 120 -> 118 | **+0.6** | 118 | 10% | 1.7 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | FanDuel | 4 -> 3 | — | 3 | 39% | 1.77 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | New Orleans Saints @ Carolina Panthers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 39% | 1.26 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | spread | home | FanDuel | 3.5 -> 3 | — | 3 | 22% | 0.82 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 3.5 | — | 3.5 | 27% | 1.19 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Minnesota Vikings @ New England Patriots | moneyline | home | FanDuel | 198 -> 190 | — | 190 | 13% | 1.15 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away | FanDuel | 7 -> 6.5 | — | 6.5 | 30% | 0.37 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Detroit Lions | spread | away | FanDuel | 9.5 -> 8.5 | — | 8.5 | 21% | 0.67 | 9-32 fit · 24-30-1 fwd |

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
| Sun 13:00 | Denver Broncos @ New York Jets | total | over **SPLIT** | +32.9 | 3-2 | 42.5 (-115) | 42.5 |  | 43 ($3,000) | -0.5 |  | 79% / 73% | 4023 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | total | over **SPLIT** | +32.9 | 3-2 | 43.5 (-104) | 43.5 |  | 43.5 ($3,000) |  |  | 79% / 63% | 1751 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->over (14-13 fit · 28-7 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | spread | home **SPLIT** | +24.9 | 2-2 | 5.5 (-114) | 6 | 0.5 | 5 ($20,000) | +0.5 |  | 46% / 37% | 3448 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); pin_value->home (16-3 fit · 10-10 fwd) |
| Sun 13:00 | Houston Texans @ Washington Commanders | spread | away **SPLIT** | +24.9 | 3-2 | -2.5 (-114) | -3.5 | 1 | -3 ($10,000) | +0.5 |  | 56% / 57% | 1398 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | away **SPLIT** | +14.8 | 3-2 | 7 (-110) | 7 |  |  |  |  | 51% / 40% | 1206 | money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); book_lag->away (4-0 fit · 0-0 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | moneyline | away **SPLIT** | +3.4 | 3-3 | 110 (+110) | 110 |  | 120 ($10,000) |  |  | 34% / 46% | 1484 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | moneyline | away **SPLIT** | +3.4 | 3-2 | 385 (+385) | 385 |  | 348 ($2,000) |  |  | 3% / 2% | 2746 | money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | moneyline | away **SPLIT** | +3.4 | 5-2 | 142 (+142) | 142 |  | 137 ($3,000) |  |  | 10% / 26% | 3170 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | moneyline | away **SPLIT** | +3.4 | 3-2 | 190 (+190) | 190 |  | 191 ($5,000) |  |  | 15% / 25% | 1555 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | away **SPLIT** | +3.4 | 3-2 | 265 (+265) | 265 |  |  |  |  | 8% / 17% | 1206 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | home **SPLIT** | +3.4 | 8-2 | 118 (+118) | 120 | 0.4 | 124 ($10,000) |  | away 90% | 10% / 17% | 2226 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_ratio->home (3-7 fit · 1-7 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | total | over **SPLIT** | +3.3 | 2-2 | 46.5 (-104) | 46.5 |  | 45.5 ($2,000) | +1 |  | 70% / 71% | 1600 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home | +7.6 | 5-1 | 124 (+124) | 124 |  | 129 ($10,000) **retraced +1.1** |  |  | 20% / 57% | 3205 | pre_move->home (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); book_lag->home (1-1 fit · 0-0 fwd) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | moneyline | home | +3.4 | 5-1 | 190 (+190) | 198 | 0.9 | 203 ($10,000) |  | away 87% | 13% / 15% | 3448 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | moneyline | home | +3.4 | 6-1 | 120 (+120) | 120 |  | 130 ($5,000) |  |  | 19% / 27% | 1398 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); book_lag->home (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | moneyline | away | +3.4 | 3-1 | 205 (+205) | 205 |  | 209 ($3,000) |  |  | 5% / 6% | 1600 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | moneyline | home | +3.4 | 4-1 | 1200 (+1200) | 1200 |  | 1081 ($3,000) |  |  | 3% / 5% | 1751 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_value->home (2-7 fit · 4-10 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | +3.4 | 3-1 | 148 (+148) | 148 |  | 158 ($5,000) |  |  | 8% / 9% | 1322 | money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | away | +3.4 | 4-1 | 235 (+235) | 235 |  | 243 ($10,000) |  |  | 10% / 19% | 1736 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | total | under | +3.3 | 4-0 | 55.5 (-120) | 55.5 |  | 54.5 ($2,000) | -1 |  | 48% / 55% | 2746 | money_level->under (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | total | over | +3.3 | 3-0 | 36.5 (-110) | 36.5 |  | 36.5 ($3,000) |  |  | 80% / 84% | 1555 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | +3.3 | 3-0 | 46.5 (-115) | 46.5 |  | 47.5 ($5,000) | -1 |  | 68% / 70% | 2287 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | over | +3.3 | 2-0 | 40.5 (-114) | 40.5 |  |  |  |  | 83% / 90% | 1206 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | total | over | +2.8 | 2-0 | 39.5 (-110) | 39.5 |  | 39.5 ($5,000) |  |  | 80% / 80% | 3448 | money_level->over (23-19 fit · 23-19 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +2.3 | 1-1 | 49.5 (-100) | 49.5 |  | 49.5 ($3,000) |  |  | 68% / 64% | 2226 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | under | +2 | 1-1 | 24.5 (-113) | 25.5 | 1 | 26.5 ($2,000) | +2 |  | 0% / 0% | 2226 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_away | over | +0.3 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 3170 | pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | tt_away | under | +0.3 | 1-0 | 30.5 (-128) | 30.5 |  | 28.5 ($2,000) | -2 |  | 0% / 0% | 1751 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_away | under | +0.3 | 1-0 | 24.5 (-113) | 24.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 3205 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-120) | 20.5 |  | 19.5 ($1,000) | -1 |  | 0% / 0% | 1322 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | over | +0.3 | 1-0 | 20.5 (-100) | 20.5 |  | 21.5 ($1,000) | -1 |  | 0% / 0% | 2287 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | spread | home **SPLIT** | +0 | 3-2 | -2.5 (-105) | -1.5 | 1 | -2.5 ($20,000) |  |  | 45% / 39% | 1484 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | spread | away **SPLIT** | +0 | 5-2 | 8.5 (-110) | 9.5 | 1 | 8.5 ($3,000) |  | home 79% | 21% / 14% | 2746 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | +0 | 4-2 | 3.5 (-120) | 4 | 0.5 | 3.5 ($10,000) |  | home 73% | 27% / 32% | 1322 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 3-2 | 6.5 (-110) | 7 | 0.5 | 6.5 ($20,000) |  | home 70% | 30% / 11% | 1736 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | spread | home **SPLIT** | -3.4 | 4-3 | 3 (-110) | 3.5 | 0.5 | 3 ($20,000) |  | away 78% | 22% / 18% | 4023 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | moneyline | away **SPLIT** | -3.4 | 2-2 | -164 (-164) | -164 |  | -154 ($10,000) |  |  | 94% / 98% | 4023 | money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | spread | away **SPLIT** | -3.4 | 3-2 | -17.5 (-100) | -15.5 | 2 | -17.5 ($10,000) |  |  | 81% / 74% | 1751 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); consensus_gap->home (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home **SPLIT** | -3.4 | 4-2 | -6.5 (-100) | -4 | 2.5 | -6.5 ($20,000) |  |  | 59% / 57% | 2287 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | total | over **SPLIT** | -27.3 | 3-2 | 41.5 (-105) | 41.5 |  | 41 ($2,000) | +0.5 |  | 77% / 78% | 3170 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_home | under | +0 | 1-0 | 19.5 (+104) | 19.5 |  | 18.5 ($1,000) | -1 |  | 0% / 0% | 4023 | pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | tt_home | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 1398 | pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | spread | away | +0 | 4-1 | 5.5 (-110) | 6.5 | 1 | 5.5 ($5,000) |  | home 61% | 39% / 49% | 1600 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_home | over | +0 | 1-0 | 22.5 (-111) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 3170 | pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | spread | home | +0 | 5-0 | -4.5 (-115) | -4 | 0.5 | -4.5 ($10,000) |  |  | 65% / 81% | 1555 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | spread | away | +0 | 4-1 | -2.5 (-115) | -1.5 | 1 | -2.5 ($20,000) |  |  | 66% / 71% | 3205 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | away | +0 | 2-0 | -2.5 (-106) | -2.5 |  | -2.5 ($20,000) |  |  | 74% / 83% | 2226 | money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | total | under | -2.3 | 4-1 | 45.5 (-115) | 45.5 |  | 45 ($2,000) | -0.5 |  | 26% / 36% | 1398 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | total | under | -2.3 | 3-1 | 43.5 (-116) | 43.5 |  | 43.5 ($3,000) |  |  | 30% / 34% | 1484 | money_delta->under (4-7 fit · 8-12 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | under | -2.3 | 4-1 | 44.5 (-115) | 44.5 |  | 44 ($3,000) | -0.5 |  | 29% / 37% | 1322 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | -2.3 | 2-1 | 40.5 (-105) | 40.5 |  | 40.5 ($3,000) |  |  | 22% / 29% | 1736 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | spread | away | -3.4 | 5-1 | 3 (-108) | 4 | 1 | 3 ($5,000) |  | home 61% | 39% / 69% | 3170 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); consensus_gap->home (5-3 fit · 4-5-1 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | home | -3.4 | 3-1 | -270 (-270) | -270 |  | -261 ($10,000) |  |  | 95% / 97% | 2287 | money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | total | over | -27.3 | 3-1 | 47.5 (-110) | 47.5 |  | 47.5 ($2,000) |  |  | 64% / 78% | 3205 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

