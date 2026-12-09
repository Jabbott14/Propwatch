# NFL board

Generated 2026-12-09 11:55 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | Pinnacle | 179 -> 175 | — | 176 | 13% | 1.54 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Buffalo Bills @ Green Bay Packers | moneyline | home | Pinnacle | 131 -> 124 | **+0.6** | 120 | 10% | 2.1 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Houston Texans @ Washington Commanders | moneyline | home | Pinnacle | 138 -> 132 | — | 120 | 19% | 1.26 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | Pinnacle | 3 -> 2.5 | — | 2.5 | 33% | 1.7 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | Pinnacle | 149 -> 124 | — | 124 | 11% | 1.64 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | Pinnacle | 40.5 -> 39.5 | — | 39.5 | 20% | 1.85 | 5-10 fit · 7-15 fwd |
| PINNACLE moved vs public | Tennessee Titans @ Detroit Lions | moneyline | away | Pinnacle | 396 -> 325 | **+0.6** | 350 | 3% | 1.67 | 5-10 fit · 7-15 fwd |
| FanDuel moved vs public | Atlanta Falcons @ Cleveland Browns | moneyline | away | FanDuel | 190 -> 176 | — | 176 | 13% | 1.54 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Chicago Bears @ Miami Dolphins | total | under | FanDuel | 43.5 -> 42.5 | **+1** | 42.5 | 20% | 1.9 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | spread | away | FanDuel | 4 -> 2.5 | — | 2.5 | 33% | 1.7 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Indianapolis Colts @ Philadelphia Eagles | moneyline | away | FanDuel | 142 -> 124 | — | 124 | 11% | 1.64 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 20% | 1.85 | 6-14 fit · 6-12 fwd |
| FanDuel moved vs public | Tennessee Titans @ Detroit Lions | moneyline | away | FanDuel | 385 -> 350 | **+0.6** | 350 | 3% | 1.67 | 6-14 fit · 6-12 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Cleveland Browns | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 20% | 0.75 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 18% | 0.67 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Denver Broncos @ New York Jets | moneyline | home | FanDuel | 138 -> 122 | — | 122 | 6% | 0.33 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Washington Commanders | spread | home | FanDuel | 3.5 -> 2.5 | — | 2.5 | 38% | 0.84 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | spread | away | FanDuel | 4 -> 3 | — | 3 | 27% | 1.0 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away | FanDuel | 148 -> 132 | — | 132 | 8% | 0.75 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Carolina Panthers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 34% | 0.94 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away | FanDuel | 7 -> 6.5 | — | 6.5 | 40% | 0.4 | 9-32 fit · 24-30-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Detroit Lions | spread | away | FanDuel | 9.5 -> 8.5 | — | 8.5 | 21% | 1.05 | 9-32 fit · 24-30-1 fwd |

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
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | total | under **SPLIT** | +27.3 | 3-2 | 47.5 (-110) | 47.5 |  | 46.5 ($2,000) | -1 |  | 33% / 23% | 5795 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | total | under **SPLIT** | +25.3 | 2-2 | 54.5 (-110) | 55.5 | 1 | 54.5 ($3,000) |  |  | 44% / 46% | 5225 | follow_move->under (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | spread | away **SPLIT** | +24.9 | 4-3 | -2.5 (-115) | -3.5 | 1 | -3 ($10,000) | +0.5 | away 62% | 62% / 68% | 2852 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | total | under | +33.6 | 9-1 | 39.5 (-115) | 40.5 | 1 | 39.5 ($3,000) |  | over 80% | 20% / 37% | 3791 | money_delta->under (4-7 fit · 8-12 fwd); follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*); pin_rlm->under (3-1 fit · 4-1 fwd) |
| Sun 13:00 | Denver Broncos @ New York Jets | total | over | +32.9 | 4-1 | 42.5 (-120) | 42.5 |  | 43 ($3,000) | -0.5 |  | 79% / 75% | 6290 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd); pin_move->over (14-13 fit · 28-7 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | moneyline | away **SPLIT** | +5.2 | 5-3 | 225 (+225) | 220 | 0.4 | 213 ($10,000) **retraced +1.8** |  |  | 5% / 17% | 4437 | money_delta->away (4-5 fit · 4-6 fwd); follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | moneyline | home **SPLIT** | +3.4 | 5-2 | 122 (+122) | 138 | 3 | 124 ($10,000) |  | away 94% | 6% / 2% | 6290 | follow_move->home (17-18 fit · 17-22 fwd*); rlm->home (4-16 fit · 6-14 fwd); rlm_quiet->home (2-15 fit · 6-12 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | moneyline | away **SPLIT** | +3.4 | 3-3 | 110 (+110) | 110 |  | 120 ($10,000) |  |  | 37% / 45% | 2711 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | moneyline | away **SPLIT** | +3.4 | 8-2 | 124 (+124) | 142 | 3.3 | 124 ($5,000) |  | home 89% | 11% / 18% | 5018 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | moneyline | home **SPLIT** | +3.4 | 4-2 | 1300 (+1300) | 1200 | 0.5 | 1055 ($10,000) |  |  | 3% / 9% | 3125 | follow_move->away (17-18 fit · 17-22 fwd*); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_value->home (2-7 fit · 4-10 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | moneyline | away **SPLIT** | +3.4 | 7-2 | 176 (+176) | 190 | 2 | 175 ($10,000) |  | home 87% | 13% / 20% | 3498 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | moneyline | home **SPLIT** | +3.4 | 3-3 | 124 (+124) | 124 |  | 134 ($10,000) |  |  | 18% / 43% | 5795 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | spread | away **SPLIT** | +3.4 | 5-2 | 3 (-115) | 4 | 1 | 3 ($10,000) |  | home 73% | 27% / 27% | 2660 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | moneyline | away **SPLIT** | +3.4 | 5-3 | 132 (+132) | 148 | 2.8 | 141 ($5,000) |  | home 92% | 8% / 6% | 2660 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_move->away (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | total | over **SPLIT** | +3.3 | 2-2 | 46.5 (-104) | 46.5 |  | 45.5 ($5,000) | +1 |  | 71% / 73% | 2756 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | total | over **SPLIT** | +2.3 | 2-2 | 44.5 (-105) | 44.5 |  | 44 ($3,000) | +0.5 |  | 72% / 69% | 2660 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | total | under **SPLIT** | +0.5 | 5-3 | 42.5 (-110) | 43.5 | 1 | 42.5 ($3,000) **retraced +1** |  | over 80% | 20% / 38% | 3125 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_ratio->under (3-1 fit · 4-1 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->over (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | total | over **SPLIT** | +0.3 | 4-2 | 42.5 (-105) | 41.5 | 1 | 41 ($3,000) | +1.5 |  | 78% / 81% | 5018 | follow_move->over (10-9 fit · 25-7 fwd*); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd); pin_move->under (14-13 fit · 28-7 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | spread | away | +3.4 | 8-1 | 8.5 (-120) | 9.5 | 1 | 8.5 ($10,000) |  | home 79% | 21% / 22% | 5225 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | moneyline | away | +3.4 | 10-1 | 350 (+350) | 385 | 1.5 | 325 ($5,000) |  | home 97% | 3% / 5% | 5225 | follow_move->away (17-18 fit · 17-22 fwd*); rlm->away (4-16 fit · 6-14 fwd); rlm_ratio->away (3-7 fit · 1-7 fwd); rlm_quiet->away (2-15 fit · 6-12 fwd); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); pin_value->away (2-7 fit · 4-10 fwd); pin_move->away (15-11 fit · 13-21 fwd*); pin_rlm->away (2-7 fit · 1-9 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | moneyline | home | +3.4 | 6-1 | 120 (+120) | 120 |  | 124 ($10,000) |  |  | 10% / 21% | 4281 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | total | over | +3.3 | 3-0 | 39.5 (-106) | 39.5 |  | 39.5 ($10,000) |  |  | 78% / 80% | 7911 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | total | over | +3.3 | 3-0 | 40.5 (-108) | 40.5 |  | 40.5 ($5,000) |  |  | 83% / 91% | 2655 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | tt_away | under | +2.6 | 2-0 | 29.5 (-104) | 30.5 | 1 | 28.5 ($2,000) | -1 |  | 0% / 0% | 3125 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_away | over | +2.3 | 1-0 | 20.5 (+104) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 5018 | follow_move->over (9-7 fit · 17-9 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | total | over | +2.3 | 2-1 | 49.5 (-105) | 49.5 |  | 49.5 ($3,000) |  |  | 70% / 67% | 4281 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_away | under | +2 | 1-1 | 22.5 (-106) | 23.5 | 1 | 23.5 ($1,000) | +1 |  | 0% / 0% | 6290 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | tt_away | under | +2 | 1-1 | 19.5 (+102) | 20.5 | 1 | 21.5 ($1,000) | +2 |  | 0% / 0% | 4437 | follow_move->under (9-7 fit · 17-9 fwd); pin_value->over (14-12 fit · 8-19 fwd) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | tt_away | under | +0.3 | 1-0 | 24.5 (-113) | 24.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 5795 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 16:05 | Los Angeles Chargers @ Las Vegas Raiders | tt_away | under | +0.3 | 1-0 | 20.5 (-111) | 20.5 |  | 19.5 ($1,000) | -1 |  | 0% / 0% | 2660 | pin_value->under (14-12 fit · 8-19 fwd) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | tt_away | over | +0.3 | 1-0 | 25.5 (-115) | 25.5 |  | 26.5 ($2,000) | -1 |  | 0% / 0% | 4281 | pin_value->over (14-12 fit · 8-19 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Denver Broncos @ New York Jets | spread | home **SPLIT** | +0 | 4-3 | 2.5 (-105) | 3.5 | 1 | 2.5 ($20,000) |  | away 82% | 18% / 12% | 6290 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm->home (1-11 fit · 5-12-1 fwd); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | spread | home **SPLIT** | +0 | 4-2 | -2.5 (-105) | -1.5 | 1 | -2.5 ($20,000) |  |  | 44% / 38% | 2711 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | spread | away **SPLIT** | +0 | 3-3 | 5.5 (-110) | 6.5 | 1 | 5.5 ($20,000) |  | home 66% | 34% / 32% | 2756 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | spread | away **SPLIT** | +0 | 4-3 | 6.5 (-110) | 7 | 0.5 | 6.5 ($20,000) |  | home 60% | 40% / 16% | 3791 | money_delta->away (3-14 fit · 6-7 fwd); follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_quiet->away (1-9 fit · 5-11-1 fwd); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | moneyline | away **SPLIT** | -3.4 | 3-2 | -240 (-240) | -240 |  | -229 ($20,000) |  |  | 86% / 88% | 7911 | money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->home (13-30 fit · 15-27 fwd*); pin_move->home (15-11 fit · 13-21 fwd*) |
| Sun 13:00 | Chicago Bears @ Miami Dolphins | spread | away **SPLIT** | -3.4 | 4-2 | -17.5 (-100) | -15.5 | 2 | -17.5 ($20,000) |  |  | 86% / 80% | 3125 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->home (5-3 fit · 4-5-1 fwd); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | spread | home **SPLIT** | -3.4 | 4-2 | -4.5 (-100) | -4 | 0.5 | -4.5 ($20,000) |  |  | 67% / 76% | 3498 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | moneyline | home **SPLIT** | -3.4 | 3-2 | -370 (-370) | -330 | 2 | -344 ($10,000) |  |  | 92% / 88% | 2655 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Mon 20:15 | Pittsburgh Steelers @ Jacksonville Jaguars | moneyline | home **SPLIT** | -3.4 | 3-2 | -300 (-300) | -290 | 0.6 | -286 ($10,000) |  |  | 89% / 86% | 3791 | follow_move->home (17-18 fit · 17-22 fwd*); money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->away (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | moneyline | home **SPLIT** | -7.6 | 5-3 | 120 (+120) | 120 |  | 132 ($5,000) |  |  | 19% / 24% | 2852 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->away (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*); book_lag->home (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 13-21 fwd*); pin_rlm->home (2-7 fit · 1-9 fwd) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | total | over **SPLIT** | -24.3 | 4-3 | 35.5 (-115) | 36.5 | 1 | 36.5 ($5,000) | -1 | over 80% | 80% / 85% | 3498 | follow_move->under (10-9 fit · 25-7 fwd*); rlm->under (4-5 fit · 13-4 fwd); rlm_quiet->under (3-4 fit · 12-3 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_value->over (12-11 fit · 11-9 fwd) |
| Thu 20:15 | Minnesota Vikings @ New England Patriots | spread | home **SPLIT** | -24.9 | 3-3 | 4.5 (-105) | 6 | 1.5 | 5 ($30,000) | -0.5 |  | 44% / 36% | 7911 | follow_move->home (16-21 fit · 16-21-1 fwd*); rlm_quiet->home (1-9 fit · 5-11-1 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_value->away (16-3 fit · 10-10 fwd) |
| Sun 13:00 | Denver Broncos @ New York Jets | tt_home | over | +0 | 1-1 | 20.5 (-106) | 19.5 | 1 | 18.5 ($1,000) | +2 |  | 0% / 0% | 6290 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | tt_home | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 2852 | pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Tennessee Titans @ Detroit Lions | tt_home | under | +0 | 1-1 | 31.5 (-111) | 32.5 | 1 | 32.5 ($1,000) | +1 |  | 0% / 0% | 5225 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | spread | away | +0 | 7-1 | 2.5 (-105) | 4 | 1.5 | 2.5 ($10,000) |  | home 67% | 33% / 56% | 5018 | follow_move->away (16-21 fit · 16-21-1 fwd*); rlm->away (1-11 fit · 5-12-1 fwd); rlm_ratio->away (0-6 fit · 1-4 fwd); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*); pin_rlm->away (0-2 fit · 2-5 fwd) |
| Sun 13:00 | Indianapolis Colts @ Philadelphia Eagles | tt_home | under | +0 | 1-1 | 21.5 (-108) | 22.5 | 1 | 23.5 ($2,000) | +2 |  | 0% / 0% | 5018 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Atlanta Falcons @ Cleveland Browns | tt_home | under | +0 | 1-1 | 19.5 (-102) | 20.5 | 1 | 20.5 ($2,000) | +1 |  | 0% / 0% | 3498 | follow_move->under (9-10 fit · 15-16 fwd*); pin_value->over (17-12 fit · 16-14 fwd*) |
| Sun 13:00 | Kansas City Chiefs @ Cincinnati Bengals | spread | away | +0 | 5-0 | -2.5 (-115) | -1.5 | 1 | -2.5 ($20,000) |  |  | 64% / 76% | 5795 | follow_move->away (16-21 fit · 16-21-1 fwd*); money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*); pin_move->away (8-10 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | tt_home | over | +0 | 1-1 | 24.5 (-102) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 2655 | follow_move->over (9-10 fit · 15-16 fwd*); pin_value->under (17-12 fit · 16-14 fwd*) |
| Sun 20:20 | Buffalo Bills @ Green Bay Packers | spread | away | +0 | 3-0 | -2.5 (-110) | -2.5 |  | -2.5 ($20,000) |  |  | 70% / 80% | 4281 | money_level->away (25-17 fit · 20-20-1 fwd*); sharp_gap->away (17-25 fit · 17-20-1 fwd*); money_moving->away (10-21 fit · 14-22-1 fwd*) |
| Sun 13:00 | Houston Texans @ Washington Commanders | total | under | -2.3 | 4-1 | 45.5 (-116) | 45.5 |  | 45 ($2,000) | -0.5 |  | 26% / 36% | 2852 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*); pin_value->under (12-11 fit · 11-9 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Baltimore Ravens | total | under | -2.3 | 3-1 | 43.5 (-116) | 43.5 |  | 43.5 ($3,000) |  |  | 29% / 34% | 2711 | money_delta->under (4-7 fit · 8-12 fwd); money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->under (21-22 fit · 20-18 fwd*); money_moving->under (15-18 fit · 20-20 fwd*) |
| Sun 13:00 | New Orleans Saints @ Carolina Panthers | moneyline | home | -3.4 | 3-1 | -250 (-250) | -250 |  | -245 ($10,000) |  |  | 94% / 95% | 2756 | money_level->home (35-7 fit · 29-13 fwd*); sharp_gap->home (21-19 fit · 11-27 fwd*); money_moving->home (14-19 fit · 19-20 fwd*); consensus_gap->away (13-30 fit · 15-27 fwd*) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | spread | home | -3.4 | 5-1 | -6.5 (-100) | -4 | 2.5 | -6.5 ($20,000) |  |  | 59% / 64% | 4437 | follow_move->home (16-21 fit · 16-21-1 fwd*); money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd); pin_move->home (8-10 fit · 13-21 fwd*) |
| Sun 16:25 | New York Giants @ Seattle Seahawks | spread | home | -3.4 | 3-1 | -7 (-110) | -7 |  | -7 ($20,000) |  |  | 50% / 70% | 2655 | money_level->home (25-17 fit · 20-20-1 fwd*); sharp_gap->home (17-25 fit · 17-20-1 fwd*); money_moving->home (10-21 fit · 14-22-1 fwd*); consensus_gap->away (5-3 fit · 4-5-1 fwd) |
| Sun 16:25 | Los Angeles Rams @ San Francisco 49ers | total | over | -27.3 | 3-1 | 46.5 (-106) | 46.5 |  | 46.5 ($5,000) |  |  | 73% / 77% | 4437 | money_level->over (23-19 fit · 23-19 fwd*); sharp_gap->over (21-22 fit · 20-18 fwd*); money_moving->over (15-18 fit · 20-20 fwd*); pin_move->under (14-13 fit · 28-7 fwd*) |

