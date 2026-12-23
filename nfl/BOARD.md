# NFL board

Generated 2026-12-23 03:08 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Philadelphia Eagles | total | under | Pinnacle | 37 -> 36.5 | — | 36.5 | 21% | 1.24 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 174 | — | 184 | 7% | 2.29 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | Pinnacle | 207 -> 164 | — | 160 | 21% | 1.33 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 211 | — | 225 | 2% | 3.5 | 5-10 fit · 15-25 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Miami Dolphins | spread | home | FanDuel | 4.5 -> 3.5 | — | 3.5 | 43% | 1.23 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | FanDuel | 168 -> 160 | — | 160 | 21% | 1.33 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | — | 225 | 2% | 3.5 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home | FanDuel | 140 -> 136 | **+1.1** | 136 | 19% | 2.42 | 6-14 fit · 13-21 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | **+0.7** | 270 | 4% | 1.25 | 6-14 fit · 13-21 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ Chicago Bears | total | under | FanDuel | 49.5 -> 48.5 | **+1.5** | 48.5 | 25% | 1.04 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ Chicago Bears | moneyline | away | FanDuel | 168 -> 148 | — | 148 | 14% | 1.07 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Philadelphia Eagles | moneyline | home | FanDuel | 295 -> 290 | **+2** | 290 | 33% | 0.91 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 29% | 0.97 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 23% | 1.09 | 9-32 fit · 36-49-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 126 | — | 126 | 15% | 0.8 | 9-32 fit · 36-49-1 fwd |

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
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | total | under **SPLIT** | +20.8 | 4-2 | 36.5 (-110) | 36.5 |  | 36.5 ($5,000) |  |  | 21% / 26% | 6694 | pre_move->under (1-2 fit · 1-1 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_move->under (14-13 fit · 43-18 fwd*); pin_rlm->under (3-1 fit · 6-3 fwd) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | total | over | +59.1 | 5-0 | 52.5 (-110) | 51.5 | 1 | 52.5 ($5,000) |  |  | 67% / 78% | 9451 | follow_move->over (10-9 fit · 32-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +50.2 | 4-1 | 49.5 (-115) | 48.5 | 1 | 50 ($3,000) | -0.5 |  | 77% / 77% | 2246 | follow_move->over (10-9 fit · 32-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 18-13 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | over | +25.5 | 4-0 | 40.5 (-115) | 40.5 |  | 41 ($3,000) | -0.5 |  | 81% / 84% | 3150 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 18-13 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | total | over | +20.5 | 3-0 | 40.5 (-108) | 40.5 |  | 40.5 ($5,000) |  |  | 80% / 87% | 5169 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +17.3 | 5-2 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 77% | 23% / 25% | 3226 | follow_move->under (10-9 fit · 32-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 18-13 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | total | under **SPLIT** | +12.3 | 4-2 | 48.5 (-106) | 49.5 | 1 | 48.5 ($5,000) **retraced +1.5** |  | over 75% | 25% / 26% | 9430 | follow_move->under (10-9 fit · 32-18 fwd*); rlm->under (4-5 fit · 16-11 fwd); rlm_quiet->under (3-4 fit · 14-10 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +11.9 | 3-2 | 41.5 (-105) | 40.5 | 1 | 40.5 ($3,000) | +1 |  | 81% / 78% | 3392 | follow_move->over (10-9 fit · 32-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 18-13 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | over | +18.1 | 2-0 | 42.5 (-115) | 42.5 |  | 42.5 ($3,000) |  |  | 84% / 86% | 1585 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +18.1 | 2-0 | 51.5 (-115) | 51.5 |  | 51.5 ($3,000) |  |  | 61% / 74% | 4771 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +15.7 | 2-1 | 53.5 (-115) | 53.5 |  | 53.5 ($3,000) |  |  | 57% / 76% | 5356 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | over | +15.7 | 2-1 | 41.5 (-105) | 41.5 |  | 41.5 ($3,000) |  |  | 78% / 86% | 1640 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | over | +15.7 | 2-1 | 44.5 (-110) | 44.5 |  | 44.5 ($3,000) |  |  | 79% / 80% | 1610 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +15.5 | 3-1 | 54.5 (-110) | 54.5 |  | 54 ($3,000) | +0.5 |  | 63% / 74% | 2983 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 18-13 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | moneyline | home **SPLIT** | +1.8 | 6-2 | 290 (+290) | 295 | 0.3 | 292 ($20,000) **retraced +2** |  | away 67% | 33% / 30% | 6694 | money_delta->home (4-5 fit · 8-13 fwd); follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home **SPLIT** | +1.8 | 6-2 | 136 (+136) | 140 | 0.7 | 135 ($10,000) **retraced +1.1** |  | away 81% | 19% / 46% | 1585 | money_delta->home (4-5 fit · 8-13 fwd); follow_move->home (17-18 fit · 33-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_ratio->home (3-7 fit · 4-11 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away **SPLIT** | +0.9 | 3-2 | -7.5 (+100) | -7 | 0.5 | -7.5 ($20,000) |  |  | 73% / 74% | 5356 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->away (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0.9 | 5-2 | 6.5 (-115) | 5.5 | 1 | 6 ($20,000) | +0.5 |  | 46% / 60% | 1610 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | home **SPLIT** | +0.9 | 3-2 | 3 (-110) | 3 |  | 3 ($20,000) |  |  | 34% / 36% | 3771 | money_delta->home (3-14 fit · 13-14 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | over | +4.9 | 2-1 | 42.5 (-115) | 42.5 |  | 43 ($3,000) | -0.5 |  | 85% / 84% | 3771 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); pin_value->over (12-11 fit · 18-13 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_away | under | +1 | 2-0 | 22.5 (-104) | 23.5 | 1 | 21.5 ($1,000) | -1 |  | 0% / 0% | 9430 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | tt_away | over | +1 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 3458 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +1 | 1-0 | 23.5 (-102) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 1640 | follow_move->over (9-7 fit · 23-20 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_away | over | +1 | 1-1 | 23.5 (-100) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 3771 | follow_move->over (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | spread | away | +0.9 | 5-0 | -7 (-108) | -7 |  | -7.5 ($30,000) | +0.5 |  | 49% / 56% | 6694 | money_delta->away (3-14 fit · 13-14 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | spread | home | +0.9 | 6-0 | 3 (-105) | 3 |  | 3 ($30,000) |  |  | 42% / 55% | 9451 | money_delta->home (3-14 fit · 13-14 fwd); pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | spread | away | +0.9 | 3-0 | 3.5 (-110) | 3.5 |  | 3.5 ($30,000) |  |  | 48% / 63% | 5169 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home | +0.9 | 3-0 | -6.5 (-120) | -6.5 |  | -7 ($20,000) | +0.5 |  | 73% / 85% | 3458 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); pin_value->home (16-3 fit · 16-20 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away | +0.9 | 3-0 | 2.5 (-112) | 2.5 |  | 2.5 ($20,000) |  |  | 82% / 89% | 3150 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home | +0.9 | 4-1 | -2.5 (-114) | -2.5 |  | -2.5 ($20,000) |  |  | 20% / 25% | 3392 | money_delta->home (3-14 fit · 13-14 fwd); pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home | +0.9 | 6-1 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 43% / 53% | 1640 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); rlm_ratio->home (0-6 fit · 3-7 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 16-20 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | home | +0.9 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($20,000) |  |  | 54% / 61% | 4771 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +0.9 | 3-1 | 3 (-105) | 3 |  | 3 ($20,000) |  |  | 33% / 36% | 3226 | money_delta->home (3-14 fit · 13-14 fwd); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +0.9 | 3-0 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 41% / 55% | 2983 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 16:30 | Buffalo Bills @ Denver Broncos | moneyline | away **SPLIT** | +0 | 2-2 | -168 (-168) | -168 |  | -173 ($20,000) **retraced +1** |  |  | 85% / 87% | 9451 | money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | moneyline | away **SPLIT** | +0 | 7-2 | 160 (+160) | 168 | 1.1 | 164 ($20,000) |  | home 79% | 21% / 28% | 5169 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away **SPLIT** | +0 | 4-2 | -370 (-370) | -335 | 1.7 | -324 ($10,000) |  |  | 96% / 98% | 5356 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | +0 | 2-2 | -146 (-146) | -138 | 1.4 | -148 ($10,000) |  |  | 48% / 14% | 3392 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | home **SPLIT** | +0 | 3-3 | -300 (-300) | -275 | 1.7 | -274 ($10,000) |  |  | 94% / 90% | 1610 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->away (2-7 fit · 9-18 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | home **SPLIT** | +0 | 4-3 | -148 (-148) | -156 | 1.3 | -147 ($10,000) |  | home 85% | 85% / 88% | 4771 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | away **SPLIT** | +0 | 3-3 | -220 (-220) | -198 | 2.4 | -200 ($10,000) |  |  | 93% / 84% | 2983 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_value->home (2-7 fit · 9-18 fwd); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | +0 | 8-2 | 225 (+225) | 250 | 1.7 | 211 ($10,000) |  | home 98% | 2% / 7% | 2246 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_value->away (2-7 fit · 9-18 fwd); pin_move->away (15-11 fit · 25-32 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away **SPLIT** | -0.9 | 2-2 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 48% / 42% | 1585 | money_delta->away (3-14 fit · 13-14 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -0.9 | 5-2 | 5.5 (-105) | 6.5 | 1 | 5.5 ($20,000) |  | home 71% | 29% / 28% | 2246 | follow_move->away (16-21 fit · 26-34-1 fwd*); rlm->away (1-11 fit · 10-18-1 fwd); rlm_quiet->away (1-9 fit · 10-18-1 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | under **SPLIT** | -7.1 | 3-2 | 42.5 (-110) | 41.5 | 1 | 41.5 ($3,000) | -1 |  | 21% / 29% | 3458 | follow_move->over (10-9 fit · 32-18 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 18-13 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | spread | home | +0 | 2-1 | -3.5 (-105) | -3.5 |  | -3.5 ($30,000) |  |  | 61% / 61% | 9430 | money_level->home (25-17 fit · 31-40-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | moneyline | away | +0 | 6-1 | 148 (+148) | 168 | 2.6 | 159 ($20,000) |  | home 86% | 14% / 15% | 9430 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_home | under | +0 | 1-1 | 26.5 (-113) | 27.5 | 1 | 27.5 ($1,000) | +1 |  | 0% / 0% | 9430 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_home | under | +0 | 1-0 | 24.5 (-115) | 24.5 |  | 22.5 ($1,000) | -2 |  | 0% / 0% | 9451 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_away | under | +0 | 1-0 | 27.5 (-106) | 27.5 |  | 26.5 ($1,000) | -1 |  | 0% / 0% | 9451 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_home | over | +0 | 1-0 | 22.5 (-111) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 5169 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_away | under | +0 | 1-0 | 18.5 (-113) | 18.5 |  | 17.5 ($1,000) | -1 |  | 0% / 0% | 5169 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | +0 | 5-1 | 270 (+270) | 280 | 0.8 | 273 ($10,000) |  | home 96% | 4% / 5% | 3458 | follow_move->away (17-18 fit · 33-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-11 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | tt_home | over | +0 | 1-1 | 25.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 3458 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | away | +0 | 4-1 | 114 (+114) | 112 | 0.4 | 112 ($10,000) |  |  | 55% / 84% | 3150 | follow_move->home (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 20.5 (-120) | 20.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 3150 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3392 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-122) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3392 | pin_value->over (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | away | +0 | 2-1 | -220 (-220) | -220 |  | -221 ($10,000) |  |  | 89% / 88% | 1640 | money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | under | +0 | 1-0 | 25.5 (-108) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 1610 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | tt_home | over | +0 | 1-1 | 20.5 (-100) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 1585 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | away | +0 | 4-1 | -166 (-166) | -158 | 0.7 | -159 ($10,000) |  |  | 82% / 94% | 3771 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 19.5 (-132) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 3771 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-104) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 4771 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | away | +0 | 2-1 | -184 (-184) | -172 | 1.6 | -173 ($10,000) |  |  | 90% / 77% | 3226 | follow_move->away (17-18 fit · 33-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-113) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 3226 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +0 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 3226 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($1,000) | +1 |  | 0% / 0% | 2246 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 2246 | pin_value->under (14-12 fit · 25-24 fwd*) |

