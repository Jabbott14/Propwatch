# NFL board

Generated 2026-12-24 14:14 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Philadelphia Eagles | total | under | Pinnacle | 37 -> 36 | — | 35.5 | 23% | 1.61 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 170 | — | 180 | 7% | 3.0 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | Pinnacle | 207 -> 165 | — | 172 | 19% | 1.84 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 145 | — | 154 | 10% | 1.8 | 5-10 fit · 15-25 fwd |
| FanDuel moved vs public | Houston Texans @ Philadelphia Eagles | total | under | FanDuel | 36.5 -> 35.5 | — | 35.5 | 23% | 1.61 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Miami Dolphins | moneyline | home | FanDuel | 184 -> 180 | — | 180 | 11% | 1.64 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | — | 225 | 2% | 3.5 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home | FanDuel | 140 -> 130 | **+1.4** | 130 | 19% | 2.05 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | — | 270 | 4% | 1.5 | 6-14 fit · 13-21 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Denver Broncos | moneyline | home | FanDuel | 142 -> 140 | **+1.1** | 140 | 14% | 0.93 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 17% | 0.82 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ Chicago Bears | total | under | FanDuel | 49.5 -> 48.5 | **+1.5** | 48.5 | 21% | 1.14 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ Chicago Bears | moneyline | away | FanDuel | 168 -> 152 | — | 152 | 13% | 1.15 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Philadelphia Eagles | moneyline | home | FanDuel | 295 -> 290 | **+1** | 290 | 25% | 1.16 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -148 | — | -148 | 35% | 0.34 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 27% | 0.93 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 22% | 0.91 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 126 | — | 126 | 15% | 1.0 | 9-32 fit · 36-49-1 fwd |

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
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | over **SPLIT** | +41.6 | 4-3 | 42.5 (-110) | 41.5 | 1 | 43 ($3,000) | -0.5 |  | 78% / 68% | 7775 | money_delta->under (4-7 fit · 11-15 fwd); follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over **SPLIT** | +41.6 | 4-2 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 79% / 76% | 4695 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +35.1 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 80% / 75% | 6931 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | total | over | +58.1 | 5-0 | 52.5 (-115) | 51.5 | 1 | 52.5 ($5,000) |  |  | 70% / 76% | 21911 | follow_move->over (10-9 fit · 31-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +46.2 | 4-1 | 54.5 (-115) | 54.5 |  | 55 ($3,000) | -0.5 |  | 67% / 74% | 6235 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | over | +27 | 4-0 | 40.5 (-115) | 40.5 |  | 41 ($3,000) | -0.5 |  | 84% / 85% | 7764 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | total | under **SPLIT** | +14.3 | 8-2 | 35.5 (-110) | 36.5 | 1 | 36 ($20,000) | +0.5 | over 77% | 23% / 37% | 25395 | follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_ratio->under (3-1 fit · 6-3 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*); pin_move->under (14-13 fit · 43-18 fwd*); pin_rlm->under (3-1 fit · 6-3 fwd) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | total | under **SPLIT** | +11.3 | 4-2 | 48.5 (-115) | 49.5 | 1 | 48.5 ($5,000) **retraced +1.5** |  | over 79% | 21% / 24% | 22279 | follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +15.7 | 2-1 | 53.5 (-116) | 53.5 |  | 53.5 ($3,000) |  |  | 58% / 74% | 10869 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | over | +15.7 | 2-1 | 42.5 (-115) | 42.5 |  | 42.5 ($3,000) |  |  | 84% / 85% | 3221 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +15.7 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($3,000) |  |  | 63% / 74% | 8880 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away **SPLIT** | +0.9 | 3-2 | -7.5 (-105) | -7 | 0.5 | -7.5 ($30,000) |  |  | 77% / 81% | 10869 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->away (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home **SPLIT** | +0.9 | 3-2 | -7 (-108) | -6.5 | 0.5 | -7 ($30,000) |  |  | 70% / 76% | 7775 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0.9 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 44% / 49% | 3322 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0.9 | 4-2 | 6.5 (-115) | 5.5 | 1 | 6.5 ($20,000) |  |  | 45% / 52% | 3806 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | home **SPLIT** | +0.9 | 3-2 | 3 (-110) | 3 |  | 3 ($20,000) |  |  | 35% / 36% | 7628 | money_delta->home (3-14 fit · 13-14 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | home **SPLIT** | +0.9 | 3-2 | -3 (-105) | -2.5 | 0.5 | -2.5 ($20,000) | -0.5 |  | 52% / 60% | 8880 | follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | total | over | +6.6 | 1-1 | 40.5 (+100) | 40.5 |  | 40.5 ($5,000) |  |  | 82% / 82% | 12909 | money_level->over (23-19 fit · 43-30 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | +2.5 | 3-1 | 41.5 (-115) | 41.5 |  | 41.5 ($3,000) |  |  | 23% / 24% | 3322 | money_delta->under (4-7 fit · 11-15 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | under | +2.5 | 4-1 | 44.5 (-110) | 44.5 |  | 44.5 ($3,000) |  |  | 19% / 24% | 3806 | money_delta->under (4-7 fit · 11-15 fwd); pre_move->under (1-2 fit · 1-1 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | moneyline | home | +1.8 | 8-1 | 290 (+290) | 295 | 0.3 | 278 ($50,000) **retraced +1** |  | away 75% | 25% / 29% | 25395 | money_delta->home (4-5 fit · 8-13 fwd); follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | tt_away | under | +1 | 1-1 | 21.5 (-113) | 22.5 | 1 | 22.5 ($3,000) | +1 |  | 0% / 0% | 25395 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->over (14-12 fit · 25-24 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_away | under | +1 | 2-0 | 22.5 (-111) | 23.5 | 1 | 21.5 ($1,000) | -1 |  | 0% / 0% | 22279 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_away | under | +1 | 1-0 | 17.5 (-120) | 18.5 | 1 | 17.5 ($1,000) |  |  | 0% / 0% | 12909 | follow_move->under (9-7 fit · 23-20 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_away | over | +1 | 1-1 | 31.5 (-100) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 10869 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | tt_away | over | +1 | 1-1 | 17.5 (+102) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 7775 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +1 | 1-0 | 23.5 (-100) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 3322 | follow_move->over (9-7 fit · 23-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +1 | 1-1 | 30.5 (-104) | 29.5 | 1 | 29.5 ($2,000) | +1 |  | 0% / 0% | 6235 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | spread | away | +0.9 | 4-0 | -7 (-110) | -7 |  | -7.5 ($75,000) | +0.5 |  | 58% / 60% | 25395 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | spread | home | +0.9 | 5-0 | 3 (-105) | 3 |  | 3 ($30,000) |  |  | 47% / 56% | 21911 | money_delta->home (3-14 fit · 13-14 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | spread | away | +0.9 | 3-1 | 3.5 (-105) | 3.5 |  | 3.5 ($30,000) |  |  | 46% / 58% | 12909 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +0.9 | 3-1 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 48% / 49% | 3221 | money_delta->away (3-14 fit · 13-14 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +0.9 | 4-1 | 3 (-105) | 3 |  | 3 ($30,000) |  |  | 35% / 42% | 7098 | money_delta->home (3-14 fit · 13-14 fwd); pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +0.9 | 3-1 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 43% / 55% | 6235 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 16:30 | Buffalo Bills @ Denver Broncos | moneyline | home **SPLIT** | +0 | 5-2 | 140 (+140) | 142 | 0.3 | 153 ($20,000) **retraced +1.1** |  | away 86% | 14% / 13% | 21911 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | moneyline | away **SPLIT** | +0 | 4-2 | 172 (+172) | 168 | 0.5 | 165 ($20,000) |  |  | 19% / 35% | 12909 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | +0 | 4-3 | -148 (-148) | -132 | 2.8 | -147 ($10,000) |  | away 65% | 35% / 12% | 7764 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | +0 | 4-2 | -162 (-162) | -138 | 3.8 | -171 ($20,000) |  |  | 43% / 15% | 6931 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | home **SPLIT** | +0 | 5-3 | 180 (+180) | 184 | 0.5 | 192 ($10,000) |  | away 89% | 11% / 18% | 3322 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_ratio->home (3-7 fit · 4-11 fwd); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | home **SPLIT** | +0 | 3-2 | -295 (-295) | -275 | 1.4 | -271 ($10,000) |  |  | 94% / 92% | 3806 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home **SPLIT** | +0 | 5-3 | 130 (+130) | 140 | 1.8 | 133 ($10,000) **retraced +1.4** |  | away 81% | 19% / 39% | 3221 | follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_ratio->home (3-7 fit · 4-11 fwd); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | +0 | 4-2 | 126 (+126) | 132 | 1.3 | 133 ($10,000) |  | home 85% | 15% / 15% | 8880 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | away **SPLIT** | +0 | 3-3 | -180 (-180) | -172 | 1.6 | -165 ($10,000) |  |  | 90% / 82% | 7098 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | +0 | 4-2 | 180 (+180) | 166 | 1.9 | 170 ($10,000) |  |  | 7% / 21% | 6235 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | +0 | 5-2 | 225 (+225) | 250 | 1.7 | 229 ($20,000) |  | home 98% | 2% / 7% | 4695 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | -0.4 | 4-3 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 78% | 22% / 20% | 7098 | follow_move->under (10-9 fit · 31-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 19-13 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home **SPLIT** | -0.9 | 5-2 | -3 (-110) | -2.5 | 0.5 | -3 ($30,000) |  | away 83% | 17% / 14% | 6931 | follow_move->home (16-21 fit · 26-34-1 fwd*); rlm->home (1-11 fit · 10-18-1 fwd); rlm_quiet->home (1-9 fit · 10-18-1 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -0.9 | 4-2 | 5.5 (-105) | 6.5 | 1 | 5.5 ($30,000) |  | home 73% | 27% / 25% | 4695 | follow_move->away (16-21 fit · 26-34-1 fwd*); rlm->away (1-11 fit · 10-18-1 fwd); rlm_quiet->away (1-9 fit · 10-18-1 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | -4 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | +0.5 |  | 16% / 27% | 7628 | money_delta->under (4-7 fit · 11-15 fwd); pre_move->under (1-2 fit · 1-1 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 19-13 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | spread | home | +0 | 2-1 | -3.5 (-104) | -3.5 |  | -3.5 ($30,000) |  |  | 59% / 59% | 22279 | money_level->home (25-17 fit · 31-40-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | moneyline | away | +0 | 6-1 | 152 (+152) | 168 | 2.4 | 162 ($20,000) |  | home 87% | 13% / 15% | 22279 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_home | under | +0 | 1-1 | 26.5 (-120) | 27.5 | 1 | 27.5 ($1,000) | +1 |  | 0% / 0% | 22279 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_home | under | +0 | 1-0 | 24.5 (-111) | 24.5 |  | 22.5 ($1,000) | -2 |  | 0% / 0% | 21911 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_away | under | +0 | 1-0 | 27.5 (-106) | 27.5 |  | 26.5 ($1,000) | -1 |  | 0% / 0% | 21911 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_home | over | +0 | 1-0 | 22.5 (-113) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 12909 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away | +0 | 4-0 | -400 (-400) | -335 | 2.9 | -373 ($20,000) |  |  | 96% / 97% | 10869 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | +0 | 6-1 | 270 (+270) | 280 | 0.8 | 279 ($10,000) |  | home 96% | 4% / 6% | 7775 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away | +0 | 1-1 | 2.5 (+100) | 2.5 |  | 2.5 ($20,000) |  |  | 83% / 83% | 7764 | money_level->away (25-17 fit · 31-40-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 7764 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-108) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 6931 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-115) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 6931 | pin_value->over (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | under | +0 | 1-0 | 25.5 (-106) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 3806 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | tt_home | over | +0 | 1-1 | 20.5 (-100) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 3221 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | away | +0 | 4-1 | -164 (-164) | -158 | 0.7 | -158 ($10,000) |  |  | 81% / 92% | 7628 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 19.5 (-130) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 7628 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-104) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 8880 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-115) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 7098 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +0 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 7098 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-108) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 6235 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 4695 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 4695 | pin_value->under (14-12 fit · 25-24 fwd*) |

