# NFL board

Generated 2026-12-24 22:16 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Philadelphia Eagles | total | under | Pinnacle | 37 -> 36 | — | 35.5 | 26% | 1.65 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 175 | **+0.8** | 180 | 6% | 3.17 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | total | under | Pinnacle | 40.5 -> 39 | — | 39.5 | 16% | 1.38 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | Pinnacle | 207 -> 166 | **+0.5** | 176 | 18% | 1.78 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 224 | **+1.3** | 225 | 2% | 3.5 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 145 | — | 154 | 9% | 2.0 | 5-10 fit · 15-25 fwd |
| FanDuel moved vs public | Green Bay Packers @ Chicago Bears | total | under | FanDuel | 49.5 -> 48.5 | **+1.5** | 48.5 | 14% | 1.36 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Houston Texans @ Philadelphia Eagles | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 26% | 1.65 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Los Angeles Rams @ Seattle Seahawks | total | under | FanDuel | 40.5 -> 39.5 | — | 39.5 | 16% | 1.38 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | **+1.3** | 225 | 2% | 3.5 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home | FanDuel | 140 -> 130 | **+0.5** | 130 | 18% | 2.06 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | — | 270 | 4% | 1.25 | 6-14 fit · 13-21 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Denver Broncos | moneyline | home | FanDuel | 142 -> 140 | **+1.3** | 140 | 14% | 0.93 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 130 | **+0.7** | 130 | 19% | 0.53 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 15% | 0.93 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ Chicago Bears | moneyline | away | FanDuel | 168 -> 152 | — | 152 | 12% | 1.17 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Philadelphia Eagles | spread | home | FanDuel | 7 -> 6.5 | — | 6.5 | 37% | 0.92 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Philadelphia Eagles | moneyline | home | FanDuel | 295 -> 250 | — | 250 | 23% | 0.96 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | — | -146 | 35% | 0.34 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 27% | 0.89 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 20% | 0.9 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 126 | — | 126 | 14% | 0.93 | 9-32 fit · 36-49-1 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over **SPLIT** | +46.2 | 4-2 | 54.5 (-115) | 54.5 |  | 55 ($3,000) | -0.5 |  | 59% / 67% | 8486 | money_delta->under (4-7 fit · 11-15 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | over **SPLIT** | +41.6 | 4-3 | 42.5 (-110) | 41.5 | 1 | 43 ($3,000) | -0.5 |  | 78% / 68% | 11692 | money_delta->under (4-7 fit · 11-15 fwd); follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over **SPLIT** | +41.6 | 4-2 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 77% / 75% | 6260 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +35.1 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 89% / 81% | 9537 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | total | over | +53.3 | 4-1 | 52.5 (-115) | 51.5 | 1 | 52.5 ($5,000) |  |  | 81% / 84% | 33003 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | total | under | +27.3 | 10-1 | 39.5 (-115) | 40.5 | 1 | 39 ($5,000) | -0.5 | over 84% | 16% / 22% | 19321 | money_delta->under (4-7 fit · 11-15 fwd); follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_ratio->under (3-1 fit · 6-3 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 19-13 fwd*); pin_move->under (14-13 fit · 43-18 fwd*); pin_rlm->under (3-1 fit · 6-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 13:00 | Green Bay Packers @ Chicago Bears | total | under **SPLIT** | +17.1 | 5-2 | 48.5 (-115) | 49.5 | 1 | 48.5 ($5,000) **retraced +1.5** |  | over 86% | 14% / 19% | 36254 | follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_ratio->under (3-1 fit · 6-3 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | total | under **SPLIT** | +14.3 | 9-2 | 35.5 (-108) | 36.5 | 1 | 36 ($20,000) | +0.5 | over 74% | 26% / 43% | 83248 | money_delta->under (4-7 fit · 11-15 fwd); follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_ratio->under (3-1 fit · 6-3 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->under (14-13 fit · 43-18 fwd*); pin_rlm->under (3-1 fit · 6-3 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | over | +18.1 | 2-0 | 42.5 (-115) | 42.5 |  | 42.5 ($3,000) |  |  | 83% / 85% | 4548 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +15.7 | 2-1 | 53.5 (-116) | 53.5 |  | 53.5 ($3,000) |  |  | 76% / 84% | 14838 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +15.7 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 63% / 73% | 10743 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +1.8 | 3-3 | 240 (+240) | 225 | 1.4 | 229 ($10,000) |  |  | 5% / 11% | 5089 | money_delta->away (4-5 fit · 8-13 fwd); follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +1.8 | 5-3 | 130 (+130) | 134 | 0.7 | 136 ($10,000) |  | away 81% | 19% / 10% | 10556 | money_delta->home (4-5 fit · 8-13 fwd); follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home **SPLIT** | +0.9 | 3-2 | -7 (-108) | -6.5 | 0.5 | -7 ($30,000) |  |  | 73% / 77% | 11692 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0.9 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 45% / 49% | 4432 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0.9 | 3-2 | 6.5 (-115) | 5.5 | 1 | 6.5 ($20,000) |  |  | 44% / 50% | 5089 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | home **SPLIT** | +0.9 | 2-2 | -3 (-105) | -2.5 | 0.5 | -2.5 ($30,000) | -0.5 |  | 47% / 50% | 10743 | follow_move->home (16-21 fit · 26-34-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | +2.5 | 3-1 | 41.5 (-110) | 41.5 |  | 41.5 ($3,000) |  |  | 24% / 25% | 4432 | money_delta->under (4-7 fit · 11-15 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | under | +2.5 | 2-1 | 44.5 (-110) | 44.5 |  | 44.5 ($3,000) |  |  | 11% / 13% | 5089 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | tt_away | under | +1 | 1-1 | 20.5 (-108) | 22.5 | 2 | 22.5 ($3,000) | +2 |  | 0% / 0% | 83248 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->over (14-12 fit · 25-24 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_away | under | +1 | 2-0 | 22.5 (-113) | 23.5 | 1 | 21.5 ($1,000) | -1 |  | 0% / 0% | 36254 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_away | under | +1 | 1-0 | 17.5 (-128) | 18.5 | 1 | 17.5 ($1,000) |  |  | 0% / 0% | 19321 | follow_move->under (9-7 fit · 23-20 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_away | over | +1 | 1-1 | 31.5 (+102) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 14838 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +1 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 4432 | follow_move->over (9-7 fit · 23-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +1 | 1-1 | 30.5 (-104) | 29.5 | 1 | 29.5 ($2,000) | +1 |  | 0% / 0% | 8486 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | spread | home | +0.9 | 3-1 | -3.5 (-104) | -3.5 |  | -3.5 ($30,000) |  |  | 59% / 65% | 36254 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | spread | home | +0.9 | 5-0 | 3 (-105) | 3 |  | 3 ($30,000) |  |  | 48% / 58% | 33003 | money_delta->home (3-14 fit · 13-14 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | spread | away | +0.9 | 3-1 | 3.5 (-105) | 3.5 |  | 3.5 ($30,000) |  |  | 49% / 60% | 19321 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away | +0.9 | 3-1 | -7.5 (-105) | -7 | 0.5 | -7.5 ($30,000) |  |  | 82% / 86% | 14838 | follow_move->away (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | home | +0.9 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($30,000) |  |  | 12% / 13% | 10794 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +0.9 | 3-0 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 63% / 65% | 4548 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +0.9 | 3-1 | 3 (-105) | 3 |  | 3 ($30,000) |  |  | 32% / 38% | 9415 | money_delta->home (3-14 fit · 13-14 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +0.9 | 2-0 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 45% / 59% | 8486 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | moneyline | home **SPLIT** | +0 | 5-2 | 250 (+250) | 295 | 3.3 | 244 ($50,000) |  | away 77% | 23% / 22% | 83248 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | moneyline | home **SPLIT** | +0 | 5-2 | 140 (+140) | 142 | 0.3 | 154 ($20,000) **retraced +1.3** |  | away 86% | 14% / 13% | 33003 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | moneyline | away **SPLIT** | +0 | 5-2 | 176 (+176) | 168 | 1.1 | 166 ($20,000) |  |  | 18% / 32% | 19321 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->away (2-7 fit · 9-18 fwd); pin_move->away (15-11 fit · 25-32 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | +0 | 5-3 | -146 (-146) | -132 | 2.5 | -158 ($20,000) |  | away 65% | 35% / 12% | 10794 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | +0 | 5-2 | -158 (-158) | -138 | 3.3 | -177 ($20,000) |  |  | 43% / 16% | 9537 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | home **SPLIT** | +0 | 3-2 | 184 (+184) | 184 |  | 192 ($10,000) |  |  | 10% / 20% | 4432 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home **SPLIT** | +0 | 5-3 | 130 (+130) | 140 | 1.8 | 138 ($10,000) |  | away 82% | 18% / 37% | 4548 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_ratio->home (3-7 fit · 4-11 fwd); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | +0 | 4-3 | 126 (+126) | 132 | 1.3 | 138 ($20,000) |  | home 86% | 14% / 13% | 10743 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | away **SPLIT** | +0 | 3-3 | -180 (-180) | -172 | 1.6 | -165 ($10,000) |  |  | 91% / 82% | 9415 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | +0 | 3-2 | 180 (+180) | 166 | 1.9 | 175 ($10,000) |  |  | 6% / 19% | 8486 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | +0 | 6-2 | 225 (+225) | 250 | 1.7 | 224 ($20,000) **retraced +1.3** |  | home 98% | 2% / 7% | 6260 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | -0.4 | 4-3 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 80% | 20% / 18% | 9415 | follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 19-13 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | spread | home **SPLIT** | -0.9 | 4-3 | 6.5 (-110) | 7 | 0.5 | 6.5 ($75,000) |  | away 63% | 37% / 34% | 83248 | follow_move->home (16-21 fit · 26-34-1 fwd*); rlm->home (1-11 fit · 10-18-1 fwd); rlm_quiet->home (1-9 fit · 10-18-1 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home **SPLIT** | -0.9 | 5-2 | -3 (-110) | -2.5 | 0.5 | -3 ($30,000) |  | away 85% | 15% / 14% | 9537 | follow_move->home (16-21 fit · 26-34-1 fwd*); rlm->home (1-11 fit · 10-18-1 fwd); rlm_quiet->home (1-9 fit · 10-18-1 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | away **SPLIT** | -0.9 | 2-2 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 72% / 69% | 10556 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -0.9 | 4-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 73% | 27% / 24% | 6260 | follow_move->away (16-21 fit · 26-34-1 fwd*); rlm->away (1-11 fit · 10-18-1 fwd); rlm_quiet->away (1-9 fit · 10-18-1 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->home (16-3 fit · 16-20 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | under **SPLIT** | -4 | 3-2 | 40.5 (-105) | 40.5 |  | 41 ($3,000) | +0.5 |  | 10% / 18% | 10794 | pre_move->under (1-2 fit · 1-1 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | -4 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | +0.5 |  | 15% / 30% | 10556 | money_delta->under (4-7 fit · 11-15 fwd); pre_move->under (1-2 fit · 1-1 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | moneyline | away | +0 | 6-1 | 152 (+152) | 168 | 2.4 | 162 ($20,000) |  | home 88% | 12% / 14% | 36254 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_home | under | +0 | 1-1 | 26.5 (-122) | 27.5 | 1 | 27.5 ($1,000) | +1 |  | 0% / 0% | 36254 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_home | under | +0 | 1-0 | 24.5 (-111) | 24.5 |  | 22.5 ($1,000) | -2 |  | 0% / 0% | 33003 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_away | under | +0 | 1-0 | 27.5 (-106) | 27.5 |  | 26.5 ($1,000) | -1 |  | 0% / 0% | 33003 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_home | under | +0 | 1-1 | 21.5 (-111) | 22.5 | 1 | 23.5 ($1,000) | +2 |  | 0% / 0% | 19321 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away | +0 | 4-0 | -390 (-390) | -335 | 2.6 | -384 ($20,000) |  |  | 96% / 97% | 14838 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | +0 | 5-1 | 270 (+270) | 280 | 0.8 | 279 ($10,000) |  | home 96% | 4% / 5% | 11692 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 10794 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-111) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 9537 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 9537 | pin_value->over (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | under | +0 | 1-0 | 25.5 (-106) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 5089 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | tt_home | over | +0 | 1-1 | 20.5 (-100) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 4548 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 10556 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-104) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 10743 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-115) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 9415 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +0 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 9415 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-108) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 8486 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 6260 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 6260 | pin_value->under (14-12 fit · 25-24 fwd*) |

