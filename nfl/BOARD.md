# NFL board

Generated 2026-12-22 14:54 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Houston Texans @ Philadelphia Eagles | total | under | Pinnacle | 37 -> 36.5 | — | 36.5 | 22% | 1.5 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 174 | — | 172 | 6% | 3.0 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | Pinnacle | 207 -> 176 | — | 166 | 23% | 1.52 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 221 | — | 230 | 2% | 5.5 | 5-10 fit · 15-25 fwd |
| PINNACLE moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | Pinnacle | 273 -> 272 | **+0.7** | 280 | 4% | 1.25 | 5-10 fit · 15-25 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Miami Dolphins | spread | home | FanDuel | 4.5 -> 3.5 | — | 3.5 | 41% | 1.24 | 6-14 fit · 13-23 fwd |
| FanDuel moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | FanDuel | 168 -> 166 | — | 166 | 23% | 1.52 | 6-14 fit · 13-23 fwd |
| FanDuel moved vs public | New England Patriots @ New York Jets | moneyline | away | FanDuel | 112 -> 110 |  | 110 | 42% | 1.38 | 6-14 fit · 13-23 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 230 | — | 230 | 2% | 5.5 | 6-14 fit · 13-23 fwd |
| line moved off the public (no ratio test) | Cincinnati Bengals @ Indianapolis Colts | moneyline | home | FanDuel | 270 -> 265 | **+0.6** | 265 | 4% | 0.75 | 9-32 fit · 37-48-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Philadelphia Eagles | moneyline | home | FanDuel | 295 -> 290 | **+1.9** | 290 | 37% | 0.68 | 9-32 fit · 37-48-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 28% | 0.89 | 9-32 fit · 37-48-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 126 | **+0.5** | 126 | 13% | 0.77 | 9-32 fit · 37-48-1 fwd |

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
| Fri 13:00 | Green Bay Packers @ Chicago Bears | total | over **SPLIT** | +24.4 | 3-2 | 49.5 (-114) | 49.5 |  | 50 ($3,000) | -0.5 |  | 73% / 67% | 6063 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); pin_value->over (12-11 fit · 16-14 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | total | over | +42.8 | 3-0 | 51.5 (-110) | 51.5 |  | 51.5 ($3,000) |  |  | 68% / 73% | 6336 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); pin_move->over (14-13 fit · 43-18 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | total | under | +20.9 | 4-1 | 36.5 (-110) | 36.5 |  | 36.5 ($5,000) |  |  | 22% / 33% | 4190 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); pin_move->under (14-13 fit · 43-18 fwd*); pin_rlm->under (3-1 fit · 6-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | total | over | +18.5 | 2-0 | 40.5 (-108) | 40.5 |  | 40.5 ($3,000) |  |  | 80% / 86% | 3301 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +18.5 | 2-0 | 53.5 (-115) | 53.5 |  | 53.5 ($3,000) |  |  | 56% / 78% | 3216 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | over | +18.5 | 2-0 | 42.5 (-110) | 42.5 |  | 42.5 ($3,000) |  |  | 86% / 88% | 1050 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +18.3 | 2-1 | 54.5 (-110) | 54.5 |  | 54 ($3,000) | +0.5 |  | 63% / 73% | 1782 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); pin_value->under (12-11 fit · 16-14 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +16.2 | 3-1 | 48.5 (-115) | 48.5 |  | 49 ($3,000) | -0.5 |  | 75% / 76% | 1373 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->over (12-11 fit · 16-14 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | over | +16 | 2-1 | 41.5 (-105) | 41.5 |  | 41.5 ($3,000) |  |  | 78% / 86% | 1085 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | over | +16 | 2-1 | 44.5 (-110) | 44.5 |  | 44.5 ($3,000) |  |  | 80% / 81% | 999 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +16 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($3,000) |  |  | 60% / 72% | 3352 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->over (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | New York Giants @ Detroit Lions | spread | home **SPLIT** | +0.7 | 4-3 | -5.5 (-115) | -6.5 | 1 | -6.5 ($5,000) | +1 | home 72% | 72% / 75% | 1373 | follow_move->away (16-21 fit · 26-34-1 fwd*); rlm->away (1-11 fit · 10-17-1 fwd); rlm_quiet->away (1-9 fit · 10-17-1 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->home (16-3 fit · 15-18 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | tt_away | under | +1 | 2-0 | 22.5 (-104) | 23.5 | 1 | 21.5 ($1,000) | -1 |  | 0% / 0% | 6063 | follow_move->under (9-7 fit · 23-20 fwd*); pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_away | under | +1 | 1-0 | 17.5 (-111) | 18.5 | 1 | 17.5 ($1,000) |  |  | 0% / 0% | 3301 | follow_move->under (9-7 fit · 23-20 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +1 | 1-0 | 23.5 (-102) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 1085 | follow_move->over (9-7 fit · 23-20 fwd*) |
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | spread | home | +0.7 | 3-1 | 7 (-112) | 7 |  | 7.5 ($10,000) | -0.5 |  | 53% / 54% | 4190 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | spread | away | +0.7 | 2-1 | 3.5 (-108) | 3.5 |  | 3.5 ($20,000) |  |  | 42% / 43% | 6063 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | spread | home | +0.7 | 2-1 | 3 (-105) | 3 |  | 3 ($20,000) |  |  | 40% / 46% | 6336 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); pin_move->home (8-10 fit · 22-35 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | spread | away | +0.7 | 3-1 | 3.5 (-110) | 3.5 |  | 5 ($20,000) | -1.5 |  | 49% / 65% | 3301 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->home (16-3 fit · 15-18 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away | +0.7 | 3-0 | -7.5 (+100) | -7 | 0.5 | -7.5 ($10,000) |  |  | 73% / 84% | 3216 | follow_move->away (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home | +0.7 | 3-0 | -6.5 (-120) | -6.5 |  | -7 ($5,000) | +0.5 |  | 72% / 84% | 2221 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); pin_value->home (16-3 fit · 15-18 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away | +0.7 | 2-0 | 2.5 (-115) | 2.5 |  |  |  |  | 76% / 77% | 1231 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | away | +0.7 | 3-0 | 2.5 (-106) | 2.5 |  | 2.5 ($5,000) |  |  | 81% / 89% | 1974 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home | +0.7 | 6-1 | 3.5 (+100) | 4.5 | 1 | 4 ($5,000) | -0.5 |  | 41% / 51% | 1085 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); rlm_ratio->home (0-6 fit · 3-7 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away | +0.7 | 5-1 | 6.5 (-115) | 5.5 | 1 | 4.5 ($5,000) | +2 |  | 41% / 51% | 999 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 26-34-1 fwd*); money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | home | +0.7 | 3-0 | 3 (-110) | 3 |  | 3 ($5,000) |  |  | 57% / 71% | 1050 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | home | +0.7 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($5,000) |  |  | 50% / 59% | 3352 | money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->away (10-21 fit · 26-41-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | away | +0.7 | 2-0 | -3 (-115) | -3 |  |  |  |  | 67% / 75% | 1862 | money_level->away (25-17 fit · 31-40-1 fwd*); sharp_gap->away (17-25 fit · 33-30-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +0.7 | 4-0 | 3.5 (-108) | 3.5 |  | 3.5 ($5,000) |  |  | 40% / 55% | 1782 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 31-40-1 fwd*); sharp_gap->home (17-25 fit · 33-30-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | under | +0.1 | 2-1 | 40.5 (-105) | 40.5 |  |  |  |  | 19% / 23% | 1231 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | over | +0.1 | 2-1 | 42.5 (-115) | 42.5 |  | 43 ($3,000) | -0.5 |  | 85% / 84% | 2579 | money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); pin_value->over (12-11 fit · 16-14 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under | +0.1 | 2-1 | 48.5 (-120) | 48.5 |  |  |  |  | 22% / 28% | 1862 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 20:15 | Houston Texans @ Philadelphia Eagles | moneyline | home **SPLIT** | +0 | 5-2 | 290 (+290) | 295 | 0.3 | 291 ($5,000) **retraced +1.9** |  | away 63% | 37% / 25% | 4190 | follow_move->home (17-18 fit · 34-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | moneyline | away **SPLIT** | +0 | 7-2 | 166 (+166) | 168 | 0.2 | 176 ($10,000) |  | home 77% | 23% / 35% | 3301 | follow_move->away (17-18 fit · 34-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-12 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | home **SPLIT** | +0 | 4-2 | 265 (+265) | 270 | 0.4 | 269 ($5,000) |  | away 96% | 4% / 3% | 3216 | follow_move->home (17-18 fit · 34-35-1 fwd*); rlm->home (4-16 fit · 10-20 fwd*); rlm_quiet->home (2-15 fit · 10-18 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | +0 | 2-2 | -142 (-142) | -138 | 0.7 | -148 ($5,000) |  |  | 50% / 15% | 1974 | follow_move->home (17-18 fit · 34-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | home **SPLIT** | +0 | 3-2 | -295 (-295) | -275 | 1.4 | -267 ($3,000) |  |  | 95% / 94% | 999 | follow_move->home (17-18 fit · 34-35-1 fwd*); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_value->away (2-7 fit · 6-17 fwd); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | away **SPLIT** | +0 | 3-2 | -168 (-168) | -166 |  | -157 ($3,000) |  |  | 83% / 61% | 1050 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->away (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | away **SPLIT** | +0 | 2-2 | -3 (-110) | -3 |  | -2.5 ($5,000) | -0.5 |  | 67% / 67% | 2579 | money_level->away (25-17 fit · 31-40-1 fwd*); money_moving->home (10-21 fit · 26-41-1 fwd*); pin_value->home (16-3 fit · 15-18 fwd*); pin_move->away (8-10 fit · 22-35 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | home **SPLIT** | +0 | 4-3 | -148 (-148) | -156 | 1.3 | -146 ($3,000) |  | home 87% | 87% / 90% | 3352 | follow_move->away (17-18 fit · 34-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | away **SPLIT** | +0 | 2-2 | -205 (-205) | -198 | 0.8 | -200 ($3,000) |  |  | 94% / 82% | 1782 | follow_move->away (17-18 fit · 34-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); pin_rlm->home (2-7 fit · 5-15 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | +0 | 6-2 | 230 (+230) | 250 | 1.3 | 221 ($3,000) |  | home 98% | 2% / 11% | 1373 | follow_move->away (17-18 fit · 34-35-1 fwd*); rlm->away (4-16 fit · 10-20 fwd*); rlm_ratio->away (3-7 fit · 4-12 fwd); rlm_quiet->away (2-15 fit · 10-18 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | under **SPLIT** | -2.4 | 2-2 | 41.5 (-105) | 41.5 |  | 41.5 ($3,000) |  |  | 19% / 23% | 2221 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->over (15-18 fit · 38-32 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | under **SPLIT** | -17.4 | 3-2 | 41.5 (-115) | 40.5 | 1 | 40.5 ($3,000) | -1 |  | 19% / 24% | 1974 | follow_move->over (10-9 fit · 36-17 fwd*); money_level->over (23-19 fit · 43-30 fwd*); sharp_gap->under (21-22 fit · 40-28 fwd*); money_moving->under (15-18 fit · 38-32 fwd*); pin_value->under (12-11 fit · 16-14 fwd*) |
| Fri 13:00 | Green Bay Packers @ Chicago Bears | moneyline | home | +0 | 1-1 | -200 (-200) | -200 |  | -196 ($10,000) |  |  | 85% / 85% | 6063 | money_level->home (35-7 fit · 48-24-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | moneyline | away | +0 | 2-1 | -168 (-168) | -168 |  | -169 ($10,000) |  |  | 85% / 88% | 6336 | money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_move->home (15-11 fit · 25-32 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_home | under | +0 | 1-0 | 24.5 (-122) | 24.5 |  | 22.5 ($1,000) | -2 |  | 0% / 0% | 6336 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_away | under | +0 | 1-0 | 27.5 (-118) | 27.5 |  | 26.5 ($1,000) | -1 |  | 0% / 0% | 6336 | pin_value->under (14-12 fit · 25-24 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_home | over | +0 | 1-0 | 22.5 (-113) | 22.5 |  | 23.5 ($1,000) | -1 |  | 0% / 0% | 3301 | pin_value->over (17-12 fit · 27-23 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_home | over | +0 | 1-1 | 23.5 (-104) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 3216 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | +0 | 3-1 | 280 (+280) | 280 |  | 272 ($3,000) |  |  | 4% / 5% | 2221 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); pin_rlm->away (2-7 fit · 5-15 fwd) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | away | +0 | 4-0 | 110 (+110) | 112 | 0.4 |  |  |  | 42% / 58% | 1231 | follow_move->away (17-18 fit · 34-35-1 fwd*); rlm_ratio->away (3-7 fit · 4-12 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | under | +0 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 1974 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-128) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 1974 | pin_value->over (14-12 fit · 25-24 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | home | +0 | 3-1 | 184 (+184) | 184 |  | 188 ($3,000) |  |  | 10% / 19% | 1085 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | under | +0 | 1-0 | 25.5 (-108) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 999 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | away | +0 | 4-1 | -162 (-162) | -158 | 0.4 | -158 ($3,000) |  |  | 79% / 95% | 2579 | follow_move->away (17-18 fit · 34-35-1 fwd*); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->away (21-19 fit · 25-42-1 fwd*); money_moving->home (14-19 fit · 31-36-1 fwd*); pin_move->away (15-11 fit · 25-32 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (+102) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 2579 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-102) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 3352 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | +0 | 2-1 | 144 (+144) | 144 |  |  |  |  | 9% / 22% | 1862 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 48-24-1 fwd*); sharp_gap->home (21-19 fit · 25-42-1 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-120) | 21.5 |  | 20.5 ($1,000) | -1 |  | 0% / 0% | 1373 | pin_value->under (14-12 fit · 25-24 fwd*) |

