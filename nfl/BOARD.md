# NFL board

Generated 2026-12-27 13:55 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 162 | — | 162 | 8% | 1.75 | 5-10 fit · 18-27 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 135 | **+0.6** | 136 | 14% | 1.86 | 5-10 fit · 18-27 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | FanDuel | 166 -> 162 | — | 162 | 8% | 1.75 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | — | 225 | 3% | 1.67 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 40% | 1.25 | 6-14 fit · 15-24 fwd |
| FanDuel moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | FanDuel | 144 -> 136 | **+0.6** | 136 | 14% | 1.86 | 6-14 fit · 15-24 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 132 | **+0.5** | 132 | 16% | 1.0 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 17% | 1.18 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | **+3.2** | -146 | 31% | 0.52 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 40% | 0.88 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 26% | 0.77 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 29% | 1.17 | 9-32 fit · 41-50-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 130 | **+0.8** | 130 | 16% | 0.75 | 9-32 fit · 41-50-1 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over **SPLIT** | +49.3 | 4-2 | 55.5 (+100) | 54.5 | 1 | 54.5 ($5,000) | +1 |  | 65% / 72% | 28913 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | under | +72 | 8-1 | 41.5 (-114) | 42.5 | 1 | 41 ($6,000) | -0.5 | over 71% | 29% / 34% | 19614 | money_delta->under (4-7 fit · 14-16 fwd*); follow_move->under (10-9 fit · 39-19 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*); pin_move->under (14-13 fit · 46-20 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +68.9 | 6-0 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 66% / 72% | 15151 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over | +62.9 | 5-0 | 41.5 (-110) | 40.5 | 1 | 41.5 ($6,000) |  |  | 72% / 75% | 35219 | follow_move->over (10-9 fit · 39-19 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_move->over (14-13 fit · 46-20 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +18.4 | 4-3 | 47.5 (-116) | 48.5 | 1 | 47 ($6,000) | -0.5 | over 74% | 26% / 20% | 33306 | follow_move->under (10-9 fit · 39-19 fwd*); rlm->under (4-5 fit · 20-11 fwd*); rlm_quiet->under (3-4 fit · 18-10 fwd); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->under (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | over | +19.7 | 3-0 | 44.5 (-115) | 44.5 |  | 44.5 ($5,000) |  |  | 76% / 79% | 23476 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +12.1 | 2-1 | 51.5 (-110) | 51.5 |  | 51.5 ($6,000) |  |  | 64% / 70% | 29883 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | +4.3 | 3-2 | 42.5 (-105) | 42.5 |  | 43 ($6,000) | +0.5 |  | 26% / 30% | 37138 | money_delta->under (4-7 fit · 14-16 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | home **SPLIT** | +2.1 | 3-2 | 3 (-115) | 3 |  | 3 ($50,000) |  |  | 37% / 38% | 37138 | money_delta->home (3-14 fit · 15-15 fwd*); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +1.3 | 4-3 | 285 (+285) | 225 | 4.7 | 250 ($20,000) |  |  | 6% / 14% | 23476 | money_delta->away (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 37-38-1 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_value->away (2-7 fit · 7-19 fwd); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +1.3 | 5-2 | 132 (+132) | 134 | 0.4 | 138 ($30,000) |  | away 84% | 16% / 16% | 37138 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | away **SPLIT** | +0.5 | 3-2 | -220 (-220) | -220 |  | -217 ($20,000) |  |  | 90% / 86% | 18629 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | home **SPLIT** | +0.5 | 4-3 | -154 (-154) | -156 | 0.3 | -152 ($20,000) |  | home 84% | 84% / 88% | 29883 | follow_move->away (17-18 fit · 37-38-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +5.9 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 18629 | follow_move->over (9-7 fit · 27-20 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_away | under | +5.9 | 1-1 | 18.5 (-113) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 23476 | follow_move->under (9-7 fit · 27-20 fwd*); pin_value->over (14-12 fit · 27-27 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +5.9 | 1-0 | 24.5 (-118) | 25.5 | 1 | 24.5 ($2,000) |  |  | 0% / 0% | 33306 | follow_move->under (9-7 fit · 27-20 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | total | over | +3.3 | 3-1 | 40.5 (-115) | 40.5 |  | 41 ($6,000) | -0.5 |  | 78% / 76% | 34220 | money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->under (21-22 fit · 44-29 fwd*); money_moving->over (15-18 fit · 42-34 fwd*); pin_value->over (12-11 fit · 20-14 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | home | +2.1 | 2-1 | -2.5 (-120) | -2.5 |  | -2.5 ($40,000) |  |  | 13% / 15% | 34220 | money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home | +2.1 | 7-1 | -3 (-108) | -2.5 | 0.5 | -3 ($50,000) |  | away 83% | 17% / 20% | 35219 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_move->home (8-10 fit · 25-37 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +2.1 | 5-0 | -3.5 (-105) | -3 | 0.5 | -3.5 ($40,000) |  |  | 55% / 63% | 19614 | follow_move->away (16-21 fit · 28-35-1 fwd*); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->away (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away | +2.1 | 4-1 | 3 (-112) | 2.5 | 0.5 | 2.5 ($30,000) | +0.5 |  | 50% / 53% | 29883 | follow_move->home (16-21 fit · 28-35-1 fwd*); money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->away (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +2.1 | 6-1 | 2.5 (+100) | 3 | 0.5 | 3 ($50,000) | -0.5 | away 60% | 40% / 50% | 33306 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_ratio->home (0-6 fit · 3-7 fwd); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | away | +0.5 | 4-1 | -176 (-176) | -166 | 1.3 | -177 ($20,000) |  |  | 84% / 79% | 19614 | follow_move->away (17-18 fit · 37-38-1 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->away (15-11 fit · 26-36 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home **SPLIT** | +0 | 4-2 | 3.5 (+100) | 4.5 | 1 | 4 ($30,000) | -0.5 |  | 43% / 43% | 18629 | money_delta->home (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 34-43-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->away (16-3 fit · 18-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | home **SPLIT** | +0 | 4-2 | -7 (-110) | -5.5 | 1.5 | -7.5 ($40,000) | +0.5 |  | 60% / 60% | 23476 | money_delta->away (3-14 fit · 15-15 fwd*); follow_move->home (16-21 fit · 28-35-1 fwd*); money_level->home (25-17 fit · 34-43-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*); pin_value->home (16-3 fit · 18-18 fwd*); pin_move->home (8-10 fit · 25-37 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | -0.5 | 5-2 | -146 (-146) | -132 | 2.5 | -139 ($20,000) **retraced +3.2** |  | away 69% | 31% / 16% | 34220 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | -0.5 | 3-2 | -158 (-158) | -138 | 3.3 | -161 ($30,000) **retraced +2.5** |  |  | 45% / 16% | 35219 | follow_move->home (17-18 fit · 37-38-1 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | home **SPLIT** | -0.5 | 7-2 | 136 (+136) | 144 | 1.4 | 135 ($20,000) |  | away 86% | 14% / 26% | 33306 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home **SPLIT** | -0.5 | 7-2 | 162 (+162) | 166 | 0.6 | 162 ($30,000) |  | away 92% | 8% / 14% | 28913 | follow_move->home (17-18 fit · 37-38-1 fwd*); rlm->home (4-16 fit · 10-22 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-20 fwd*); money_level->away (35-7 fit · 53-25-1 fwd*); sharp_gap->home (21-19 fit · 28-45-1 fwd*); money_moving->away (14-19 fit · 33-39-1 fwd*); pin_move->home (15-11 fit · 26-36 fwd*); pin_rlm->home (2-7 fit · 6-17 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | -0.5 | 5-2 | 225 (+225) | 250 | 1.7 | 228 ($20,000) |  | home 97% | 3% / 5% | 15151 | follow_move->away (17-18 fit · 37-38-1 fwd*); rlm->away (4-16 fit · 10-22 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-20 fwd*); money_level->home (35-7 fit · 53-25-1 fwd*); sharp_gap->away (21-19 fit · 28-45-1 fwd*); money_moving->home (14-19 fit · 33-39-1 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | -2.1 | 5-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 60% | 40% / 35% | 15151 | money_delta->away (3-14 fit · 15-15 fwd*); follow_move->away (16-21 fit · 28-35-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->home (10-21 fit · 29-44-1 fwd*); pin_value->home (16-3 fit · 18-18 fwd*); pin_move->away (8-10 fit · 25-37 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under **SPLIT** | -12.1 | 2-2 | 41.5 (-110) | 41.5 |  | 41.5 ($6,000) |  |  | 35% / 33% | 18629 | money_delta->under (4-7 fit · 14-16 fwd*); money_level->over (23-19 fit · 44-35 fwd*); sharp_gap->over (21-22 fit · 44-29 fwd*); money_moving->under (15-18 fit · 42-34 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 34220 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-113) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 35219 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-120) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 35219 | pin_value->over (14-12 fit · 27-27 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | over | +0 | 1-1 | 26.5 (-120) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 23476 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 37138 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-100) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 29883 | follow_move->over (9-10 fit · 23-28 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-104) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 33306 | pin_value->under (17-12 fit · 29-25 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-115) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 28913 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 15151 | follow_move->over (9-10 fit · 23-28 fwd*); pin_value->under (17-12 fit · 29-25 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 15151 | pin_value->under (14-12 fit · 27-27 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | away | -2.1 | 2-1 | -3.5 (-105) | -3.5 |  | -3.5 ($50,000) |  |  | 55% / 51% | 28913 | money_level->away (25-17 fit · 34-43-1 fwd*); sharp_gap->home (17-25 fit · 37-32-1 fwd*); money_moving->away (10-21 fit · 29-44-1 fwd*) |

