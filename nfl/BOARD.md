# NFL board

Generated 2026-12-26 02:35 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 175 | **+0.8** | 180 | 7% | 2.14 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 224 | **+1.3** | 225 | 2% | 3.0 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 132 | — | 134 | 10% | 1.9 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | Pinnacle | 42.5 -> 41 | — | 41.5 | 21% | 1.86 | 5-10 fit · 16-26 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | **+1.3** | 225 | 2% | 3.0 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 33% | 1.27 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | FanDuel | 144 -> 134 | — | 134 | 10% | 1.9 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 21% | 1.86 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home | FanDuel | 140 -> 138 | — | 138 | 19% | 1.84 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | — | 270 | 4% | 1.5 | 6-14 fit · 14-24 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 130 | **+0.5** | 130 | 18% | 0.83 | 9-32 fit · 40-50-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 15% | 0.8 | 9-32 fit · 40-50-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | **+0.8** | -146 | 32% | 0.34 | 9-32 fit · 40-50-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 25% | 0.84 | 9-32 fit · 40-50-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 15% | 1.07 | 9-32 fit · 40-50-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 130 | — | 130 | 15% | 1.0 | 9-32 fit · 40-50-1 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over **SPLIT** | +53.1 | 4-2 | 55.5 (-105) | 54.5 | 1 | 55 ($3,000) | +0.5 |  | 67% / 74% | 12783 | follow_move->over (10-9 fit · 38-18 fwd*); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->over (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_value->under (12-11 fit · 18-14 fwd*); pin_move->over (14-13 fit · 45-19 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | over **SPLIT** | +41.7 | 4-3 | 42.5 (-110) | 41.5 | 1 | 43 ($3,000) | -0.5 |  | 78% / 70% | 19336 | money_delta->under (4-7 fit · 12-15 fwd); follow_move->over (10-9 fit · 38-18 fwd*); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_value->over (12-11 fit · 18-14 fwd*); pin_move->over (14-13 fit · 45-19 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +38.6 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 86% / 80% | 14131 | follow_move->over (10-9 fit · 38-18 fwd*); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_move->over (14-13 fit · 45-19 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +34.3 | 5-2 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 85% | 15% / 16% | 15115 | follow_move->under (10-9 fit · 38-18 fwd*); rlm->under (4-5 fit · 19-11 fwd*); rlm_quiet->under (3-4 fit · 17-10 fwd); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->over (15-18 fit · 40-33 fwd*); pin_value->under (12-11 fit · 18-14 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +65.5 | 6-0 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 70% / 75% | 9799 | follow_move->over (10-9 fit · 38-18 fwd*); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->over (21-22 fit · 41-29 fwd*); money_moving->over (15-18 fit · 40-33 fwd*); pin_value->over (12-11 fit · 18-14 fwd*); pin_move->over (14-13 fit · 45-19 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | +27.3 | 10-1 | 41.5 (-110) | 42.5 | 1 | 41 ($3,000) | -0.5 | over 79% | 21% / 39% | 7759 | money_delta->under (4-7 fit · 12-15 fwd); follow_move->under (10-9 fit · 38-18 fwd*); rlm->under (4-5 fit · 19-11 fwd*); rlm_ratio->under (3-1 fit · 7-4 fwd); rlm_quiet->under (3-4 fit · 17-10 fwd); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_value->under (12-11 fit · 18-14 fwd*); pin_move->under (14-13 fit · 45-19 fwd*); pin_rlm->under (3-1 fit · 7-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +11.6 | 2-1 | 53.5 (-116) | 53.5 |  | 53.5 ($3,000) |  |  | 73% / 77% | 24213 | money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->over (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +11.6 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 70% / 75% | 14686 | money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->over (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | New England Patriots @ New York Jets | total | under **SPLIT** | +2.9 | 3-2 | 40.5 (-105) | 40.5 |  | 41 ($3,000) | +0.5 |  | 12% / 19% | 15964 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_value->over (12-11 fit · 18-14 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | +2.9 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | +0.5 |  | 18% / 27% | 15777 | money_delta->under (4-7 fit · 12-15 fwd); pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*); pin_value->over (12-11 fit · 18-14 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +1 | 4-3 | 250 (+250) | 225 | 1.7 | 229 ($10,000) |  |  | 6% / 11% | 8289 | money_delta->away (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 35-37-1 fwd*); money_level->home (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_value->away (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +1 | 5-3 | 130 (+130) | 134 | 0.7 | 137 ($10,000) |  | away 82% | 18% / 15% | 15777 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 35-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->home (14-19 fit · 32-37-1 fwd*); pin_move->away (15-11 fit · 25-35 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | away **SPLIT** | +0.8 | 3-2 | -215 (-215) | -198 | 1.9 | -201 ($10,000) |  |  | 93% / 85% | 12783 | follow_move->away (17-18 fit · 35-37-1 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->home (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_rlm->home (2-7 fit · 5-16 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | +6 | 3-1 | 41.5 (-110) | 41.5 |  | 41.5 ($3,000) |  |  | 23% / 26% | 7477 | money_delta->under (4-7 fit · 12-15 fwd); money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | under | +6 | 2-1 | 44.5 (-105) | 44.5 |  | 44.5 ($3,000) |  |  | 14% / 15% | 8289 | money_level->over (23-19 fit · 43-33 fwd*); sharp_gap->under (21-22 fit · 41-29 fwd*); money_moving->under (15-18 fit · 40-33 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_away | over | +3.4 | 1-1 | 31.5 (-104) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 24213 | follow_move->over (9-7 fit · 25-20 fwd*); pin_value->under (14-12 fit · 27-25 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +3.4 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 7477 | follow_move->over (9-7 fit · 25-20 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +3.4 | 1-0 | 24.5 (-115) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 15115 | follow_move->under (9-7 fit · 25-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +3.4 | 1-1 | 30.5 (-106) | 29.5 | 1 | 29.5 ($2,000) | +1 |  | 0% / 0% | 12783 | follow_move->over (9-7 fit · 25-20 fwd*); pin_value->under (14-12 fit · 27-25 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away | +0.8 | 3-1 | -420 (-420) | -335 | 3.8 | -401 ($20,000) |  |  | 96% / 96% | 24213 | follow_move->away (17-18 fit · 35-37-1 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); money_moving->home (14-19 fit · 32-37-1 fwd*); pin_move->away (15-11 fit · 25-35 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home **SPLIT** | +0 | 3-2 | -7 (-108) | -6.5 | 0.5 | -7 ($30,000) |  |  | 71% / 73% | 19336 | money_delta->away (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 32-42-1 fwd*); sharp_gap->home (17-25 fit · 34-32-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away **SPLIT** | +0 | 3-2 | 2.5 (+100) | 2.5 |  | 3 ($10,000) | -0.5 |  | 88% / 90% | 15964 | money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*); pin_value->home (16-3 fit · 16-18 fwd*); pin_move->home (8-10 fit · 24-35 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home **SPLIT** | +0 | 5-2 | -3 (-110) | -2.5 | 0.5 | -3 ($30,000) |  | away 85% | 15% / 12% | 14131 | follow_move->home (16-21 fit · 27-34-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); money_moving->home (10-21 fit · 27-43-1 fwd*); pin_move->home (8-10 fit · 24-35 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 42% / 49% | 7477 | money_delta->home (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->home (17-25 fit · 34-32-1 fwd*); money_moving->home (10-21 fit · 27-43-1 fwd*); pin_value->away (16-3 fit · 16-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0 | 3-3 | 6.5 (-110) | 5.5 | 1 | 6.5 ($20,000) |  |  | 37% / 46% | 8289 | money_delta->away (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*); pin_move->home (8-10 fit · 24-35 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home **SPLIT** | +0 | 7-2 | 2.5 (+100) | 3 | 0.5 | 3 ($30,000) | -0.5 | away 67% | 33% / 42% | 15115 | money_delta->home (3-14 fit · 14-15 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_ratio->home (0-6 fit · 3-7 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->home (17-25 fit · 34-32-1 fwd*); money_moving->home (10-21 fit · 27-43-1 fwd*); pin_value->away (16-3 fit · 16-18 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home **SPLIT** | +0 | 2-2 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 39% / 49% | 12783 | pre_move->home (1-3 fit · 2-0 fwd); money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->home (17-25 fit · 34-32-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | +0 | 4-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 75% | 25% / 21% | 9799 | follow_move->away (16-21 fit · 27-34-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 32-42-1 fwd*); sharp_gap->home (17-25 fit · 34-32-1 fwd*); money_moving->home (10-21 fit · 27-43-1 fwd*); pin_value->home (16-3 fit · 16-18 fwd*); pin_move->away (8-10 fit · 24-35 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | -0.8 | 4-3 | -146 (-146) | -132 | 2.5 | -154 ($10,000) |  | away 68% | 32% / 11% | 15964 | follow_move->home (17-18 fit · 35-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_move->home (15-11 fit · 25-35 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | -0.8 | 5-2 | -158 (-158) | -138 | 3.3 | -175 ($20,000) |  |  | 44% / 16% | 14131 | follow_move->home (17-18 fit · 35-37-1 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->home (14-19 fit · 32-37-1 fwd*); pin_value->home (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-35 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | home **SPLIT** | -0.8 | 2-2 | 184 (+184) | 184 |  | 192 ($10,000) |  |  | 11% / 19% | 7477 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->home (21-19 fit · 27-43-1 fwd*); pin_move->away (15-11 fit · 25-35 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home **SPLIT** | -0.8 | 5-3 | 138 (+138) | 140 | 0.4 | 151 ($10,000) |  | away 81% | 19% / 35% | 7759 | follow_move->home (17-18 fit · 35-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->home (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_move->away (15-11 fit · 25-35 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | -0.8 | 4-2 | 130 (+130) | 132 | 0.3 | 138 ($20,000) |  | home 85% | 15% / 15% | 14686 | follow_move->away (17-18 fit · 35-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 51-24-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_move->home (15-11 fit · 25-35 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home **SPLIT** | -0.8 | 7-2 | 134 (+134) | 144 | 1.8 | 132 ($10,000) |  | away 90% | 10% / 19% | 15115 | follow_move->home (17-18 fit · 35-37-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 51-24-1 fwd*); sharp_gap->home (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*); pin_move->home (15-11 fit · 25-35 fwd*); pin_rlm->home (2-7 fit · 5-16 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -0.8 | 6-2 | 225 (+225) | 250 | 1.7 | 224 ($20,000) **retraced +1.3** |  | home 98% | 2% / 6% | 9799 | follow_move->away (17-18 fit · 35-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->home (14-19 fit · 32-37-1 fwd*); pin_rlm->away (2-7 fit · 5-16 fwd) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away | +0 | 5-1 | -7.5 (-110) | -7 | 0.5 | -9.5 ($30,000) | +2 |  | 85% / 87% | 24213 | follow_move->away (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); money_moving->home (10-21 fit · 27-43-1 fwd*); pin_value->away (16-3 fit · 16-18 fwd*); pin_move->away (8-10 fit · 24-35 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 15964 | follow_move->over (9-10 fit · 22-27 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-111) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 14131 | follow_move->over (9-10 fit · 22-27 fwd*); pin_value->under (17-12 fit · 28-24 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 14131 | pin_value->over (14-12 fit · 27-25 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | over | +0 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 8289 | follow_move->over (9-10 fit · 22-27 fwd*); pin_value->under (17-12 fit · 28-24 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +0 | 3-0 | -3 (-115) | -3 |  | -3 ($20,000) |  |  | 61% / 65% | 7759 | money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | away | +0 | 3-0 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 71% / 72% | 15777 | money_level->away (25-17 fit · 32-42-1 fwd*); sharp_gap->away (17-25 fit · 34-32-1 fwd*); pin_move->away (8-10 fit · 24-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 15777 | follow_move->over (9-10 fit · 22-27 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away | +0 | 3-1 | 3 (-115) | 2.5 | 0.5 | 2.5 ($30,000) | +0.5 |  | 52% / 52% | 14686 | follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 32-42-1 fwd*); money_moving->away (10-21 fit · 27-43-1 fwd*); pin_value->away (16-3 fit · 16-18 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-108) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 14686 | follow_move->over (9-10 fit · 22-27 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-102) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 15115 | pin_value->under (17-12 fit · 28-24 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 12783 | follow_move->over (9-10 fit · 22-27 fwd*); pin_value->under (17-12 fit · 28-24 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 9799 | follow_move->over (9-10 fit · 22-27 fwd*); pin_value->under (17-12 fit · 28-24 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 9799 | pin_value->under (14-12 fit · 27-25 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | -0.8 | 6-1 | 270 (+270) | 280 | 0.8 | 281 ($10,000) |  | home 96% | 4% / 6% | 19336 | follow_move->away (17-18 fit · 35-37-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 51-24-1 fwd*); sharp_gap->away (21-19 fit · 27-43-1 fwd*); money_moving->away (14-19 fit · 32-37-1 fwd*) |

