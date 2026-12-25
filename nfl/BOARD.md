# NFL board

Generated 2026-12-25 18:58 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Jacksonville Jaguars @ Dallas Cowboys | moneyline | home | Pinnacle | 176 -> 175 | **+0.8** | 180 | 7% | 2.29 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | total | under | Pinnacle | 40.5 -> 39 | — | 38.5 | 18% | 1.28 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | Los Angeles Rams @ Seattle Seahawks | moneyline | away | Pinnacle | 207 -> 167 | — | 172 | 17% | 2.29 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | New York Giants @ Detroit Lions | moneyline | away | Pinnacle | 231 -> 224 | **+1.3** | 225 | 2% | 3.0 | 5-10 fit · 16-26 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ Kansas City Chiefs | moneyline | home | Pinnacle | 151 -> 145 | — | 158 | 10% | 1.6 | 5-10 fit · 16-26 fwd |
| FanDuel moved vs public | Los Angeles Rams @ Seattle Seahawks | total | under | FanDuel | 40.5 -> 38.5 | — | 38.5 | 18% | 1.28 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | New York Giants @ Detroit Lions | moneyline | away | FanDuel | 250 -> 225 | **+1.3** | 225 | 2% | 3.0 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home | FanDuel | 140 -> 130 | **+0.5** | 130 | 19% | 2.21 | 6-14 fit · 14-24 fwd |
| FanDuel moved vs public | Washington Commanders @ Minnesota Vikings | moneyline | away | FanDuel | 280 -> 270 | — | 270 | 4% | 1.25 | 6-14 fit · 14-24 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ Denver Broncos | moneyline | home | FanDuel | 142 -> 138 | — | 138 | 15% | 0.73 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Pittsburgh Steelers | moneyline | home | FanDuel | 134 -> 130 | **+0.5** | 130 | 18% | 0.61 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | Cleveland Browns @ Baltimore Ravens | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 13% | 0.85 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | New England Patriots @ New York Jets | moneyline | home | FanDuel | -132 -> -146 | — | -146 | 33% | 0.33 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Detroit Lions | spread | away | FanDuel | 6.5 -> 5.5 | **+0.5** | 5.5 | 26% | 0.88 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | San Francisco 49ers @ Kansas City Chiefs | total | under | FanDuel | 48.5 -> 47.5 | — | 47.5 | 15% | 1.13 | 9-32 fit · 39-49-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Las Vegas Raiders | moneyline | away | FanDuel | 132 -> 130 | — | 130 | 15% | 0.93 | 9-32 fit · 39-49-1 fwd |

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
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | total | over **SPLIT** | +59.2 | 4-2 | 55.5 (-105) | 54.5 | 1 | 55 ($3,000) | +0.5 |  | 68% / 75% | 11869 | follow_move->over (10-9 fit · 37-17 fwd*); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_value->under (12-11 fit · 17-14 fwd*); pin_move->over (14-13 fit · 44-18 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | total | over **SPLIT** | +42.4 | 4-3 | 42.5 (-110) | 41.5 | 1 | 43 ($3,000) | -0.5 |  | 80% / 69% | 17241 | money_delta->under (4-7 fit · 12-15 fwd); follow_move->over (10-9 fit · 37-17 fwd*); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_value->over (12-11 fit · 17-14 fwd*); pin_move->over (14-13 fit · 44-18 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | total | over **SPLIT** | +40.8 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 88% / 82% | 13161 | follow_move->over (10-9 fit · 37-17 fwd*); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_move->over (14-13 fit · 44-18 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | total | under **SPLIT** | +21.2 | 5-2 | 47.5 (-116) | 48.5 | 1 | 47 ($3,000) | -0.5 | over 85% | 15% / 17% | 13091 | follow_move->under (10-9 fit · 37-17 fwd*); rlm->under (4-5 fit · 18-11 fwd); rlm_quiet->under (3-4 fit · 16-10 fwd); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->over (15-18 fit · 39-32 fwd*); pin_value->under (12-11 fit · 17-14 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | total | under **SPLIT** | +21.1 | 9-2 | 38.5 (-105) | 40.5 | 2 | 39 ($20,000) | +0.5 | over 82% | 18% / 23% | 78138 | money_delta->under (4-7 fit · 12-15 fwd); follow_move->under (10-9 fit · 37-17 fwd*); rlm->under (4-5 fit · 18-11 fwd); rlm_ratio->under (3-1 fit · 7-4 fwd); rlm_quiet->under (3-4 fit · 16-10 fwd); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_value->over (12-11 fit · 17-14 fwd*); pin_move->under (14-13 fit · 44-18 fwd*); pin_rlm->under (3-1 fit · 7-3 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | total | over | +69 | 6-0 | 49.5 (-115) | 48.5 | 1 | 50 ($5,000) | -0.5 |  | 74% / 77% | 9032 | follow_move->over (10-9 fit · 37-17 fwd*); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->over (15-18 fit · 39-32 fwd*); pin_value->over (12-11 fit · 17-14 fwd*); pin_move->over (14-13 fit · 44-18 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | total | over | +60.8 | 4-1 | 52.5 (-120) | 51.5 | 1 | 52.5 ($20,000) |  |  | 75% / 78% | 122294 | follow_move->over (10-9 fit · 37-17 fwd*); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_move->over (14-13 fit · 44-18 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | total | over | +21.4 | 3-0 | 42.5 (-115) | 42.5 |  | 42.5 ($3,000) |  |  | 81% / 85% | 6669 | money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->over (15-18 fit · 39-32 fwd*) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | total | over | +14.8 | 2-1 | 53.5 (-116) | 53.5 |  | 53.5 ($3,000) |  |  | 76% / 81% | 21371 | money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | total | over | +14.8 | 2-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 72% / 77% | 13374 | money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->over (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | New England Patriots @ New York Jets | total | under **SPLIT** | +3.6 | 3-2 | 40.5 (-105) | 40.5 |  | 41 ($3,000) | +0.5 |  | 11% / 17% | 14812 | pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_value->over (12-11 fit · 17-14 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | total | under **SPLIT** | +3.6 | 4-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | +0.5 |  | 16% / 30% | 14409 | money_delta->under (4-7 fit · 12-15 fwd); pre_move->under (1-2 fit · 1-0 fwd); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*); pin_value->over (12-11 fit · 17-14 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | moneyline | away **SPLIT** | +1.8 | 4-3 | 250 (+250) | 225 | 1.7 | 229 ($10,000) |  |  | 5% / 11% | 7633 | money_delta->away (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 34-36-1 fwd*); money_level->home (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_value->away (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-33 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | moneyline | home **SPLIT** | +1.8 | 5-3 | 130 (+130) | 134 | 0.7 | 137 ($10,000) |  | away 82% | 18% / 11% | 14409 | money_delta->home (4-5 fit · 8-14 fwd); follow_move->home (17-18 fit · 34-36-1 fwd*); rlm->home (4-16 fit · 10-21 fwd*); rlm_quiet->home (2-15 fit · 10-19 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->home (14-19 fit · 31-37-1 fwd*); pin_move->away (15-11 fit · 25-33 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | total | under | +5.2 | 3-1 | 41.5 (-110) | 41.5 |  | 41.5 ($3,000) |  |  | 21% / 24% | 6790 | money_delta->under (4-7 fit · 12-15 fwd); money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | total | under | +5.2 | 2-1 | 44.5 (-105) | 44.5 |  | 44.5 ($3,000) |  |  | 12% / 13% | 7633 | money_level->over (23-19 fit · 43-31 fwd*); sharp_gap->under (21-22 fit · 41-28 fwd*); money_moving->under (15-18 fit · 39-32 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_away | over | +2.2 | 1-1 | 28.5 (-104) | 27.5 | 1 | 26.5 ($3,000) | +2 |  | 0% / 0% | 122294 | follow_move->over (9-7 fit · 24-20 fwd*); pin_value->under (14-12 fit · 25-25 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_away | under | +2.2 | 1-0 | 17.5 (-132) | 18.5 | 1 | 17.5 ($3,000) |  |  | 0% / 0% | 78138 | follow_move->under (9-7 fit · 24-20 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | tt_away | over | +2.2 | 1-1 | 31.5 (-104) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 21371 | follow_move->over (9-7 fit · 24-20 fwd*); pin_value->under (14-12 fit · 25-25 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | tt_away | over | +2.2 | 1-0 | 23.5 (-106) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 6790 | follow_move->over (9-7 fit · 24-20 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_away | over | +2.2 | 1-1 | 30.5 (-106) | 29.5 | 1 | 29.5 ($2,000) | +1 |  | 0% / 0% | 11869 | follow_move->over (9-7 fit · 24-20 fwd*); pin_value->under (14-12 fit · 25-25 fwd*) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 16:30 | Buffalo Bills @ Denver Broncos | moneyline | home **SPLIT** | +0 | 4-3 | 138 (+138) | 142 | 0.7 | 146 ($100,000) |  | away 85% | 15% / 11% | 122294 | follow_move->home (17-18 fit · 34-36-1 fwd*); rlm->home (4-16 fit · 10-21 fwd*); rlm_quiet->home (2-15 fit · 10-19 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_move->home (15-11 fit · 25-33 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | moneyline | away **SPLIT** | +0 | 4-2 | 172 (+172) | 168 | 0.5 | 167 ($100,000) |  |  | 17% / 39% | 78138 | follow_move->home (17-18 fit · 34-36-1 fwd*); money_level->home (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_move->away (15-11 fit · 25-33 fwd*); pin_rlm->away (2-7 fit · 5-16 fwd) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | spread | home **SPLIT** | +0 | 3-2 | -7 (-108) | -6.5 | 0.5 | -7 ($30,000) |  |  | 71% / 72% | 17241 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | moneyline | home **SPLIT** | +0 | 5-3 | -146 (-146) | -132 | 2.5 | -158 ($20,000) |  | away 67% | 33% / 11% | 14812 | follow_move->home (17-18 fit · 34-36-1 fwd*); rlm->home (4-16 fit · 10-21 fwd*); rlm_quiet->home (2-15 fit · 10-19 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_value->home (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-33 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | spread | home **SPLIT** | +0 | 5-2 | -3 (-110) | -2.5 | 0.5 | -3 ($30,000) |  | away 87% | 13% / 11% | 13161 | follow_move->home (16-21 fit · 27-34-1 fwd*); rlm->home (1-11 fit · 11-17-1 fwd); rlm_quiet->home (1-9 fit · 11-17-1 fwd); money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_move->home (8-10 fit · 23-35 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | moneyline | home **SPLIT** | +0 | 5-2 | -158 (-158) | -138 | 3.3 | -175 ($20,000) |  |  | 44% / 15% | 13161 | follow_move->home (17-18 fit · 34-36-1 fwd*); rlm_quiet->home (2-15 fit · 10-19 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->home (14-19 fit · 31-37-1 fwd*); pin_value->home (2-7 fit · 6-18 fwd); pin_move->home (15-11 fit · 25-33 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | moneyline | home **SPLIT** | +0 | 3-2 | 184 (+184) | 184 |  | 192 ($10,000) |  |  | 11% / 20% | 6790 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->home (21-19 fit · 25-43-1 fwd*); money_moving->home (14-19 fit · 31-37-1 fwd*); pin_move->away (15-11 fit · 25-33 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | spread | away **SPLIT** | +0 | 3-3 | 6.5 (-110) | 5.5 | 1 | 6.5 ($20,000) |  |  | 37% / 48% | 7633 | money_delta->away (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->home (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*); pin_move->home (8-10 fit · 23-35 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | moneyline | home **SPLIT** | +0 | 5-2 | 130 (+130) | 140 | 1.8 | 138 ($10,000) |  | away 81% | 19% / 42% | 6669 | follow_move->home (17-18 fit · 34-36-1 fwd*); rlm->home (4-16 fit · 10-21 fwd*); rlm_ratio->home (3-7 fit · 4-13 fwd); rlm_quiet->home (2-15 fit · 10-19 fwd); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->home (21-19 fit · 25-43-1 fwd*); pin_move->away (15-11 fit · 25-33 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | spread | away **SPLIT** | +0 | 3-2 | 3 (-115) | 2.5 | 0.5 | 2.5 ($30,000) | +0.5 |  | 53% / 52% | 13374 | follow_move->home (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | moneyline | away **SPLIT** | +0 | 4-3 | 130 (+130) | 132 | 0.3 | 138 ($20,000) |  | home 85% | 15% / 14% | 13374 | follow_move->away (17-18 fit · 34-36-1 fwd*); rlm->away (4-16 fit · 10-21 fwd*); rlm_quiet->away (2-15 fit · 10-19 fwd); money_level->home (35-7 fit · 49-24-1 fwd*); sharp_gap->home (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_move->home (15-11 fit · 25-33 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | moneyline | away **SPLIT** | +0 | 3-3 | -188 (-188) | -172 | 2.2 | -165 ($10,000) |  |  | 90% / 84% | 13091 | follow_move->away (17-18 fit · 34-36-1 fwd*); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->home (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_value->home (2-7 fit · 6-18 fwd); pin_rlm->home (2-7 fit · 5-16 fwd) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | spread | home **SPLIT** | +0 | 2-2 | 3.5 (-105) | 3.5 |  | 3.5 ($20,000) |  |  | 39% / 48% | 11869 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | moneyline | away **SPLIT** | +0 | 3-2 | -215 (-215) | -198 | 1.9 | -201 ($10,000) |  |  | 93% / 84% | 11869 | follow_move->away (17-18 fit · 34-36-1 fwd*); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->home (21-19 fit · 25-43-1 fwd*); money_moving->away (14-19 fit · 31-37-1 fwd*); pin_rlm->home (2-7 fit · 5-16 fwd) |
| Mon 20:15 | New York Giants @ Detroit Lions | spread | away **SPLIT** | +0 | 4-4 | 5.5 (-105) | 6.5 | 1 | 6 ($30,000) | -0.5 | home 74% | 26% / 23% | 9032 | follow_move->away (16-21 fit · 27-34-1 fwd*); rlm->away (1-11 fit · 11-17-1 fwd); rlm_quiet->away (1-9 fit · 11-17-1 fwd); money_level->home (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_value->home (16-3 fit · 15-18 fwd*); pin_move->away (8-10 fit · 23-35 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | moneyline | away **SPLIT** | +0 | 6-2 | 225 (+225) | 250 | 1.7 | 224 ($20,000) **retraced +1.3** |  | home 98% | 2% / 6% | 9032 | follow_move->away (17-18 fit · 34-36-1 fwd*); rlm->away (4-16 fit · 10-21 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-19 fwd); money_level->home (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); money_moving->home (14-19 fit · 31-37-1 fwd*); pin_rlm->away (2-7 fit · 5-16 fwd) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | spread | home | +0 | 5-0 | 3 (-108) | 3 |  | 3 ($100,000) |  |  | 49% / 61% | 122294 | money_delta->home (3-14 fit · 13-14 fwd); money_level->home (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_move->home (8-10 fit · 23-35 fwd*) |
| Fri 16:30 | Buffalo Bills @ Denver Broncos | tt_home | over | +0 | 1-1 | 25.5 (-113) | 24.5 | 1 | 22.5 ($3,000) | +3 |  | 0% / 0% | 122294 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | spread | away | +0 | 3-1 | 3.5 (-105) | 3.5 |  | 3.5 ($100,000) |  |  | 49% / 57% | 78138 | money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_move->away (8-10 fit · 23-35 fwd*) |
| Fri 20:15 | Los Angeles Rams @ Seattle Seahawks | tt_home | under | +0 | 1-1 | 21.5 (-115) | 22.5 | 1 | 23.5 ($3,000) | +2 |  | 0% / 0% | 78138 | follow_move->under (9-10 fit · 21-26 fwd*); pin_value->over (17-12 fit · 27-23 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | spread | away | +0 | 5-1 | -7.5 (-110) | -7 | 0.5 | -9.5 ($30,000) | +2 |  | 85% / 88% | 21371 | follow_move->away (16-21 fit · 27-34-1 fwd*); money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*); pin_move->away (8-10 fit · 23-35 fwd*) |
| Sat 16:30 | Cincinnati Bengals @ Indianapolis Colts | moneyline | away | +0 | 4-0 | -420 (-420) | -335 | 3.8 | -397 ($20,000) |  |  | 96% / 97% | 21371 | follow_move->away (17-18 fit · 34-36-1 fwd*); money_level->away (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*); pin_move->away (15-11 fit · 25-33 fwd*) |
| Sat 20:00 | Washington Commanders @ Minnesota Vikings | moneyline | away | +0 | 5-1 | 270 (+270) | 280 | 0.8 | 281 ($10,000) |  | home 96% | 4% / 5% | 17241 | follow_move->away (17-18 fit · 34-36-1 fwd*); rlm->away (4-16 fit · 10-21 fwd*); rlm_ratio->away (3-7 fit · 4-13 fwd); rlm_quiet->away (2-15 fit · 10-19 fwd); money_level->home (35-7 fit · 49-24-1 fwd*); sharp_gap->away (21-19 fit · 25-43-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | spread | away | +0 | 3-0 | 2.5 (+100) | 2.5 |  | 2.5 ($30,000) |  |  | 88% / 90% | 14812 | money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*) |
| Sun 13:00 | New England Patriots @ New York Jets | tt_home | over | +0 | 1-0 | 21.5 (-111) | 20.5 | 1 | 21.5 ($2,000) |  |  | 0% / 0% | 14812 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_home | over | +0 | 1-1 | 22.5 (-111) | 21.5 | 1 | 20.5 ($2,000) | +2 |  | 0% / 0% | 13161 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Cleveland Browns @ Baltimore Ravens | tt_away | over | +0 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 13161 | pin_value->over (14-12 fit · 25-25 fwd*) |
| Sun 13:00 | Los Angeles Chargers @ Miami Dolphins | spread | home | +0 | 4-1 | 3.5 (+100) | 4.5 | 1 | 4 ($20,000) | -0.5 |  | 43% / 50% | 6790 | money_delta->home (3-14 fit · 13-14 fwd); follow_move->home (16-21 fit · 27-34-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*); pin_value->away (16-3 fit · 15-18 fwd*) |
| Sun 13:00 | Arizona Cardinals @ New Orleans Saints | tt_home | over | +0 | 1-1 | 26.5 (-113) | 25.5 | 1 | 24.5 ($2,000) | +2 |  | 0% / 0% | 7633 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | spread | away | +0 | 3-0 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 61% / 62% | 6669 | money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); money_moving->away (10-21 fit · 26-42-1 fwd*) |
| Sun 13:00 | Tampa Bay Buccaneers @ Atlanta Falcons | tt_home | over | +0 | 1-1 | 20.5 (-100) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 6669 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | spread | away | +0 | 3-0 | -3 (-105) | -3 |  | -3 ($20,000) |  |  | 71% / 72% | 14409 | money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->away (17-25 fit · 33-31-1 fwd*); pin_move->away (8-10 fit · 23-35 fwd*) |
| Sun 13:00 | Carolina Panthers @ Pittsburgh Steelers | tt_home | over | +0 | 1-0 | 20.5 (-100) | 19.5 | 1 | 20.5 ($2,000) |  |  | 0% / 0% | 14409 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:05 | Tennessee Titans @ Las Vegas Raiders | tt_home | over | +0 | 1-0 | 27.5 (-108) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 13374 | follow_move->over (9-10 fit · 21-26 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | spread | home | +0 | 4-1 | 3 (-104) | 3 |  | 3 ($30,000) |  |  | 33% / 40% | 13091 | money_delta->home (3-14 fit · 13-14 fwd); pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 31-41-1 fwd*); sharp_gap->home (17-25 fit · 33-31-1 fwd*); money_moving->home (10-21 fit · 26-42-1 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_home | under | +0 | 1-0 | 22.5 (-115) | 22.5 |  | 21.5 ($2,000) | -1 |  | 0% / 0% | 13091 | pin_value->under (17-12 fit · 27-23 fwd*) |
| Sun 16:25 | San Francisco 49ers @ Kansas City Chiefs | tt_away | under | +0 | 1-0 | 25.5 (-115) | 25.5 |  | 24.5 ($2,000) | -1 |  | 0% / 0% | 13091 | pin_value->under (14-12 fit · 25-25 fwd*) |
| Sun 20:20 | Jacksonville Jaguars @ Dallas Cowboys | tt_home | over | +0 | 1-1 | 25.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 11869 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_home | over | +0 | 1-1 | 28.5 (-104) | 27.5 | 1 | 27.5 ($2,000) | +1 |  | 0% / 0% | 9032 | follow_move->over (9-10 fit · 21-26 fwd*); pin_value->under (17-12 fit · 27-23 fwd*) |
| Mon 20:15 | New York Giants @ Detroit Lions | tt_away | under | +0 | 1-0 | 21.5 (-111) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 9032 | pin_value->under (14-12 fit · 25-25 fwd*) |

