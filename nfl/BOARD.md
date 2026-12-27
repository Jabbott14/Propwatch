# NFL board

Generated 2026-12-27 09:05 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Cleveland Browns @ Baltimore Ravens | spread | home | Pinnacle | -2.5 -> -3 | — | -3 | 17% | 1.24 | 5-10 fit · 18-27 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 163 | — | 160 | 8% | 1.75 | 5-10 fit · 18-27 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 135 | **+0.6** | 134 | 13% | 1.85 | 5-10 fit · 18-27 fwd |
| PINNACLE moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | Pinnacle | 42.5 -> 41 | — | 41.5 | 28% | 1.21 | 5-10 fit · 18-27 fwd |
| FanDuel moved vs public | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 17% | 1.24 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | FanDuel | 166 -> 160 | — | 160 | 8% | 1.75 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | — | 225 | 3% | 1.67 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 38% | 1.21 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | FanDuel | 144 -> 134 | **+0.6** | 134 | 13% | 1.85 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 28% | 1.21 | 6-14 fit · 15-24 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 132 | **+0.7** | 132 | 16% | 0.81 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | **+2.9** | -146 | 31% | 0.55 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 40% | 0.88 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 24% | 0.75 | 9-32 fit · 41-50-1 fwd |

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
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +68.9 | 6-0 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 66% / 73% | 14575 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over | +62.9 | 5-0 | 41.5 (-110) | 40.5 | 1 | 41.5 ($5,000) |  |  | 73% / 75% | 30948 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over | +35.7 | 3-1 | 54.5 (-114) | 54.5 |  | 54.5 ($3,000) |  |  | 65% / 72% | 26288 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | +30.7 | 10-1 | 41.5 (-114) | 42.5 | 1 | 41 ($5,000) | -0.5 | over 72% | 28% / 34% | 17236 | money_delta->under (4-7 fit · 14-16 fwd*); follow_move->under (10-9 fit · 39-19 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_ratio->under (3-1 fit · 8-4 fwd); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*); pin_move->under (14-13 fit · 46-20 fwd*); pin_rlm->under (3-1 fit · 8-3 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +18.4 | 4-3 | 47.5 (-116) | 48.5 | 1 | 47 ($5,000) | -0.5 | over 76% | 24% / 18% | 29681 | follow_move->under (10-9 fit · 39-19 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | over | +15.9 | 2-0 | 44.5 (-115) | 44.5 |  | 44.5 ($5,000) |  |  | 77% / 79% | 20422 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +12.1 | 2-1 | 51.5 (-110) | 51.5 |  | 51.5 ($5,000) |  |  | 63% / 70% | 27050 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | +4.3 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($5,000) | +0.5 |  | 25% / 30% | 33048 | money_delta->under (4-7 fit · 14-16 fwd*); pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | home **SPLIT** | +2.1 | 3-2 | 3 (-115) | 3 |  | 3 ($30,000) |  |  | 35% / 37% | 33048 | money_delta->home (3-14 fit · 15-15 fwd*); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home **SPLIT** | +2.1 | 6-2 | 2.5 (+100) | 3 | 0.5 | 3 ($30,000) | -0.5 | away 62% | 38% / 46% | 29681 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_ratio->home (0-6 fit · 3-7 fwd); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +1.3 | 4-3 | 275 (+275) | 225 | 4.4 | 247 ($20,000) |  |  | 6% / 14% | 20422 | money_delta->away (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 37-38-1 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +1.3 | 5-3 | 132 (+132) | 134 | 0.4 | 137 ($20,000) |  | away 84% | 16% / 13% | 33048 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | away **SPLIT** | +0.5 | 3-2 | -220 (-220) | -220 |  | -223 ($20,000) |  |  | 90% / 86% | 16241 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +5.9 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 16241 | follow_move->over (9-7 fit · 27-20 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_away | under | +5.9 | 1-1 | 18.5 (-113) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 20422 | follow_move->under (9-7 fit · 27-20 fwd*); pin_value->over (14-12 fit · 27-27 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +5.9 | 1-0 | 24.5 (-115) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 29681 | follow_move->under (9-7 fit · 27-20 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | over | +3.3 | 3-1 | 40.5 (-115) | 40.5 |  | 41 ($5,000) | -0.5 |  | 78% / 77% | 30857 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | home | +2.1 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($30,000) |  |  | 13% / 14% | 30857 | money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +2.1 | 5-0 | -3.5 (-105) | -3 | 0.5 | -3.5 ($30,000) |  |  | 55% / 65% | 17236 | follow_move->away (16-21 fit · 28-35-1 fwd*); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->away (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home | +2.1 | 1-1 | 3.5 (-115) | 3.5 |  | 3.5 ($30,000) |  |  | 46% / 50% | 26288 | sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | away | +0.5 | 4-1 | -178 (-178) | -166 | 1.7 | -181 ($20,000) |  |  | 83% / 78% | 17236 | follow_move->away (17-18 fit · 37-38-1 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | home | +0.5 | 4-0 | -156 (-156) | -156 |  | -156 ($20,000) |  |  | 84% / 88% | 27050 | money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($30,000) | -0.5 |  | 44% / 44% | 16241 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 34-43-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | -0.5 | 5-2 | -146 (-146) | -132 | 2.5 | -141 ($20,000) **retraced +2.9** |  | away 69% | 31% / 17% | 30857 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | -0.5 | 3-2 | -156 (-156) | -138 | 3 | -162 ($20,000) **retraced +2.3** |  |  | 45% / 15% | 30948 | follow_move->home (17-18 fit · 37-38-1 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home **SPLIT** | -0.5 | 7-2 | 134 (+134) | 144 | 1.8 | 135 ($20,000) |  | away 87% | 13% / 24% | 29681 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | -0.5 | 7-2 | 160 (+160) | 166 | 0.9 | 163 ($20,000) |  | away 92% | 8% / 14% | 26288 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -0.5 | 5-2 | 225 (+225) | 250 | 1.7 | 228 ($20,000) |  | home 97% | 3% / 5% | 14575 | follow_move->away (17-18 fit · 37-38-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | home **SPLIT** | -2.1 | 4-3 | -7 (-110) | -5.5 | 1.5 | -7.5 ($30,000) | +0.5 |  | 60% / 59% | 20422 | money_delta->away (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->away (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_value->home (16-3 fit · 18-18 fwd*); pin_move->home (8-10 fit · 25-37 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -2.1 | 5-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 60% | 40% / 35% | 14575 | money_delta->away (3-14 fit · 15-15 fwd*); follow_move->away (16-21 fit · 28-35-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->home (16-3 fit · 18-18 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 30857 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home | +0 | 9-1 | -3 (-108) | -2.5 | 0.5 | -3 ($30,000) |  | away 83% | 17% / 21% | 30948 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_ratio->home (0-6 fit · 3-7 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_move->home (8-10 fit · 25-37 fwd*); pin_rlm->home (0-2 fit · 4-7 fwd) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-113) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 30948 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-125) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 30948 | pin_value->over (14-12 fit · 27-27 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | over | +0 | 1-1 | 26.5 (-120) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 20422 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 33048 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away | +0 | 2-1 | 3 (-112) | 2.5 | 0.5 | 2.5 ($30,000) | +0.5 |  | 50% / 50% | 27050 | follow_move->home (16-21 fit · 28-35-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-104) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 27050 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-102) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 29681 | pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-118) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 26288 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 14575 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 14575 | pin_value->under (14-12 fit · 27-27 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | -0.9 | 2-1 | 41.5 (-110) | 41.5 |  | 41.5 ($5,000) |  |  | 34% / 34% | 16241 | money_delta->under (4-7 fit · 14-16 fwd*); money_level->over (23-19 fit · 44-35 fwd*); money_moving->under (15-18 fit · 42-34 fwd*) |

