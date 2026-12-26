# NFL board

Generated 2026-12-26 10:34 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 175 | **+0.8** | 176 | 7% | 2.14 | 5-10 fit · 17-27 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 224 | **+1.3** | 225 | 2% | 3.0 | 5-10 fit · 17-27 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 138 | **+1.1** | 134 | 11% | 1.73 | 5-10 fit · 17-27 fwd |
| PINNACLE moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | Pinnacle | 42.5 -> 41 | — | 41.5 | 23% | 1.7 | 5-10 fit · 17-27 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | **+1.3** | 225 | 2% | 3.0 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 33% | 1.24 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | FanDuel | 144 -> 134 | **+1.1** | 134 | 11% | 1.73 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 23% | 1.7 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | — | 270 | 4% | 1.25 | 6-14 fit · 15-24 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 130 | **+0.5** | 130 | 17% | 0.88 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 15% | 0.73 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | **+0.8** | -146 | 32% | 0.34 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 26% | 0.77 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 18% | 0.89 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 130 | — | 130 | 15% | 0.93 | 9-32 fit · 41-50-1 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over **SPLIT** | +52.1 | 4-2 | 55.5 (-105) | 54.5 | 1 | 55 ($3,000) | +0.5 |  | 66% / 73% | 13808 | follow_move->over (10-9 fit · 39-18 fwd*); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->over (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*); pin_value->under (12-11 fit · 19-14 fwd*); pin_move->over (14-13 fit · 46-19 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | over **SPLIT** | +41.9 | 4-3 | 42.5 (-115) | 41.5 | 1 | 43 ($5,000) | -0.5 |  | 73% / 65% | 24930 | money_delta->under (4-7 fit · 13-15 fwd); follow_move->over (10-9 fit · 39-18 fwd*); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*); pin_value->over (12-11 fit · 19-14 fwd*); pin_move->over (14-13 fit · 46-19 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +37.3 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 82% / 76% | 15181 | follow_move->over (10-9 fit · 39-18 fwd*); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*); pin_move->over (14-13 fit · 46-19 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +69.3 | 6-0 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 68% / 74% | 10597 | follow_move->over (10-9 fit · 39-18 fwd*); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->over (21-22 fit · 42-29 fwd*); money_moving->over (15-18 fit · 41-33 fwd*); pin_value->over (12-11 fit · 19-14 fwd*); pin_move->over (14-13 fit · 46-19 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | +30.5 | 10-1 | 41.5 (-110) | 42.5 | 1 | 41 ($3,000) | -0.5 | over 77% | 23% / 39% | 8577 | money_delta->under (4-7 fit · 13-15 fwd); follow_move->under (10-9 fit · 39-18 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_ratio->under (3-1 fit · 8-4 fwd); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*); pin_value->under (12-11 fit · 19-14 fwd*); pin_move->under (14-13 fit · 46-19 fwd*); pin_rlm->under (3-1 fit · 8-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +19.6 | 4-3 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 82% | 18% / 16% | 16605 | follow_move->under (10-9 fit · 39-18 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->over (21-22 fit · 42-29 fwd*); money_moving->over (15-18 fit · 41-33 fwd*); pin_value->under (12-11 fit · 19-14 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +10.6 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 67% / 74% | 15852 | money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->over (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | +4.2 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | +0.5 |  | 20% / 32% | 17019 | money_delta->under (4-7 fit · 13-15 fwd); pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*); pin_value->over (12-11 fit · 19-14 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away **SPLIT** | +1.3 | 3-2 | -460 (-460) | -335 | 5.3 | -410 ($30,000) |  |  | 96% / 96% | 31690 | follow_move->away (17-18 fit · 36-37-1 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); money_moving->home (14-19 fit · 32-38-1 fwd*); pin_value->home (2-7 fit · 6-18 fwd); pin_move->away (15-11 fit · 25-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | away **SPLIT** | +1.3 | 3-2 | -220 (-220) | -220 |  | -223 ($10,000) |  |  | 89% / 82% | 8082 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->home (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_move->away (15-11 fit · 25-36 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | away **SPLIT** | +1.3 | 3-2 | -210 (-210) | -198 | 1.4 | -201 ($10,000) |  |  | 93% / 85% | 13808 | follow_move->away (17-18 fit · 36-37-1 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->home (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_rlm->home (2-7 fit · 5-17 fwd) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +0.5 | 4-3 | 250 (+250) | 225 | 1.7 | 229 ($10,000) |  |  | 6% / 13% | 9082 | money_delta->away (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 36-37-1 fwd*); money_level->home (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_value->away (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-36 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +0.5 | 5-3 | 130 (+130) | 134 | 0.7 | 137 ($10,000) |  | away 83% | 17% / 15% | 17019 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 36-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*); money_moving->home (14-19 fit · 32-38-1 fwd*); pin_move->away (15-11 fit · 25-36 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away **SPLIT** | +0.4 | 3-2 | 2.5 (+100) | 2.5 |  | 3 ($20,000) | -0.5 |  | 88% / 90% | 17246 | money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*); pin_value->home (16-3 fit · 17-18 fwd*); pin_move->home (8-10 fit · 24-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0.4 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 43% / 48% | 8082 | money_delta->home (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->home (17-25 fit · 35-32-1 fwd*); money_moving->home (10-21 fit · 28-43-1 fwd*); pin_value->away (16-3 fit · 17-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0.4 | 3-3 | 6.5 (-110) | 5.5 | 1 | 6.5 ($20,000) |  |  | 38% / 48% | 9082 | money_delta->away (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*); pin_move->home (8-10 fit · 24-36 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home **SPLIT** | +0.4 | 7-2 | 2.5 (+100) | 3 | 0.5 | 3 ($30,000) | -0.5 | away 67% | 33% / 41% | 16605 | money_delta->home (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_ratio->home (0-6 fit · 3-7 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->home (17-25 fit · 35-32-1 fwd*); money_moving->home (10-21 fit · 28-43-1 fwd*); pin_value->away (16-3 fit · 17-18 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home **SPLIT** | +0.4 | 2-2 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 38% / 47% | 13808 | pre_move->home (1-3 fit · 2-0 fwd); money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->home (17-25 fit · 35-32-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | under **SPLIT** | +0.2 | 2-2 | 40.5 (-105) | 40.5 |  | 41 ($3,000) | +0.5 |  | 15% / 19% | 17246 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); pin_value->over (12-11 fit · 19-14 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | under | +8.8 | 4-1 | 53.5 (-114) | 53.5 |  | 53.5 ($5,000) **retraced +1.5** |  |  | 33% / 41% | 31690 | money_delta->under (4-7 fit · 13-15 fwd); pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | +8.8 | 3-1 | 41.5 (-110) | 41.5 |  | 41.5 ($3,000) |  |  | 26% / 28% | 8082 | money_delta->under (4-7 fit · 13-15 fwd); money_level->over (23-19 fit · 43-34 fwd*); sharp_gap->under (21-22 fit · 42-29 fwd*); money_moving->under (15-18 fit · 41-33 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_away | over | +4.7 | 1-1 | 31.5 (-102) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 31690 | follow_move->over (9-7 fit · 26-20 fwd*); pin_value->under (14-12 fit · 27-26 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | tt_away | over | +4.7 | 1-1 | 17.5 (-102) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 24930 | follow_move->over (9-7 fit · 26-20 fwd*); pin_value->under (14-12 fit · 27-26 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +4.7 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 8082 | follow_move->over (9-7 fit · 26-20 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +4.7 | 1-0 | 24.5 (-115) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 16605 | follow_move->under (9-7 fit · 26-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +4.7 | 1-1 | 30.5 (-104) | 29.5 | 1 | 29.5 ($2,000) | +1 |  | 0% / 0% | 13808 | follow_move->over (9-7 fit · 26-20 fwd*); pin_value->under (14-12 fit · 27-26 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | away | +1.3 | 4-1 | -172 (-172) | -166 | 0.7 | -172 ($10,000) |  |  | 81% / 68% | 8577 | follow_move->away (17-18 fit · 36-37-1 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->home (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_move->away (15-11 fit · 25-36 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | over | +0.9 | 1-1 | 44.5 (-115) | 44.5 |  | 44.5 ($3,000) |  |  | 84% / 84% | 9082 | money_level->over (23-19 fit · 43-34 fwd*); money_moving->under (15-18 fit · 41-33 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away | +0.4 | 5-1 | -7.5 (-120) | -7 | 0.5 | -9.5 ($50,000) | +2 |  | 84% / 87% | 31690 | follow_move->away (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); money_moving->home (10-21 fit · 28-43-1 fwd*); pin_value->away (16-3 fit · 17-18 fwd*); pin_move->away (8-10 fit · 24-36 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +0.4 | 3-0 | -3 (-115) | -3 |  | -3 ($20,000) |  |  | 60% / 65% | 8577 | money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | away | +0.4 | 3-0 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 71% / 72% | 17019 | money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); pin_move->away (8-10 fit · 24-36 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home **SPLIT** | +0 | 4-2 | -7 (-108) | -6.5 | 0.5 | -7.5 ($50,000) | +0.5 |  | 69% / 69% | 24930 | money_delta->away (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 33-42-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*); pin_value->home (16-3 fit · 17-18 fwd*); pin_move->home (8-10 fit · 24-36 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home **SPLIT** | -0.4 | 5-2 | -3 (-110) | -2.5 | 0.5 | -3 ($30,000) |  | away 85% | 15% / 11% | 15181 | follow_move->home (16-21 fit · 27-34-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 33-42-1 fwd*); sharp_gap->away (17-25 fit · 35-32-1 fwd*); money_moving->home (10-21 fit · 28-43-1 fwd*); pin_move->home (8-10 fit · 24-36 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -0.4 | 4-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 74% | 26% / 20% | 10597 | follow_move->away (16-21 fit · 27-34-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 33-42-1 fwd*); sharp_gap->home (17-25 fit · 35-32-1 fwd*); money_moving->home (10-21 fit · 28-43-1 fwd*); pin_value->home (16-3 fit · 17-18 fwd*); pin_move->away (8-10 fit · 24-36 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | -1.3 | 4-3 | -146 (-146) | -132 | 2.5 | -154 ($10,000) |  | away 68% | 32% / 11% | 17246 | follow_move->home (17-18 fit · 36-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_move->home (15-11 fit · 25-36 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | -1.3 | 4-2 | -158 (-158) | -138 | 3.3 | -171 ($20,000) **retraced +1.1** |  |  | 44% / 15% | 15181 | follow_move->home (17-18 fit · 36-37-1 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*); money_moving->home (14-19 fit · 32-38-1 fwd*); pin_move->home (15-11 fit · 25-36 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | -1.3 | 4-3 | 130 (+130) | 132 | 0.3 | 138 ($20,000) |  | home 85% | 15% / 14% | 15852 | follow_move->away (17-18 fit · 36-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 52-24-1 fwd*); sharp_gap->home (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_move->home (15-11 fit · 25-36 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home **SPLIT** | -1.3 | 7-2 | 134 (+134) | 144 | 1.8 | 138 ($20,000) **retraced +1.1** |  | away 89% | 11% / 19% | 16605 | follow_move->home (17-18 fit · 36-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 52-24-1 fwd*); sharp_gap->home (21-19 fit · 27-44-1 fwd*); money_moving->away (14-19 fit · 32-38-1 fwd*); pin_move->home (15-11 fit · 25-36 fwd*); pin_rlm->home (2-7 fit · 5-17 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -1.3 | 6-2 | 225 (+225) | 250 | 1.7 | 224 ($20,000) **retraced +1.3** |  | home 98% | 2% / 6% | 10597 | follow_move->away (17-18 fit · 36-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*); money_moving->home (14-19 fit · 32-38-1 fwd*); pin_rlm->away (2-7 fit · 5-17 fwd) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_home | under | +0 | 1-1 | 21.5 (-111) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 31690 | follow_move->under (9-10 fit · 23-27 fwd*); pin_value->over (17-12 fit · 28-25 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | tt_home | over | +0 | 1-1 | 25.5 (-111) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 24930 | follow_move->over (9-10 fit · 23-27 fwd*); pin_value->under (17-12 fit · 28-25 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 17246 | follow_move->over (9-10 fit · 23-27 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-111) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 15181 | follow_move->over (9-10 fit · 23-27 fwd*); pin_value->under (17-12 fit · 28-25 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 15181 | pin_value->over (14-12 fit · 27-26 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | over | +0 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 9082 | follow_move->over (9-10 fit · 23-27 fwd*); pin_value->under (17-12 fit · 28-25 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-102) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 17019 | follow_move->over (9-10 fit · 23-27 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away | +0 | 3-1 | 3 (-115) | 2.5 | 0.5 | 2.5 ($30,000) | +0.5 |  | 52% / 52% | 15852 | follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 33-42-1 fwd*); money_moving->away (10-21 fit · 28-43-1 fwd*); pin_value->away (16-3 fit · 17-18 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-106) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 15852 | follow_move->over (9-10 fit · 23-27 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-102) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 16605 | pin_value->under (17-12 fit · 28-25 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-115) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 13808 | follow_move->over (9-10 fit · 23-27 fwd*); pin_value->under (17-12 fit · 28-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 10597 | follow_move->over (9-10 fit · 23-27 fwd*); pin_value->under (17-12 fit · 28-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 10597 | pin_value->under (14-12 fit · 27-26 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | -1.3 | 5-1 | 270 (+270) | 280 | 0.8 | 282 ($30,000) |  | home 96% | 4% / 5% | 24930 | follow_move->away (17-18 fit · 36-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 52-24-1 fwd*); sharp_gap->away (21-19 fit · 27-44-1 fwd*) |

