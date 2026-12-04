# NFL board

Generated 2026-12-04 04:45 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | Pinnacle | 401 -> 362 | — | 380 | 6% | 1.67 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | spread | home | Pinnacle | 8 -> 7.5 | **+1** | 7 | 37% | 1.27 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 286 | **+1.8** | 310 | 4% | 1.25 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 241 | — | 270 | 15% | 2.4 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 38 | — | 37.5 | 16% | 1.44 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 145 | — | 138 | 18% | 1.56 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 15% | 1.6 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 3.5 | — | 3.5 | 20% | 2.05 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | total | under | Pinnacle | 48.5 -> 43.5 | — | 42.5 | 30% | 1.4 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | Pinnacle | 225 -> 180 | — | 160 | 5% | 1.2 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | FanDuel | 430 -> 380 | — | 380 | 6% | 1.67 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 37.5 | — | 37.5 | 16% | 1.44 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | FanDuel | 154 -> 138 | — | 138 | 18% | 1.56 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 3.5 | — | 3.5 | 20% | 2.05 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 42.5 | — | 42.5 | 30% | 1.4 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 160 | — | 160 | 5% | 1.2 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 30% | 0.9 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | total | under | FanDuel | 44.5 -> 43.5 | **+0.5** | 43.5 | 31% | 0.9 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | moneyline | home | FanDuel | 260 -> 240 | — | 240 | 6% | 0.5 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 114 | — | 114 | 32% | 1.0 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 44.5 | — | 44.5 | 17% | 0.76 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 280 -> 245 | — | 245 | 7% | 1.14 | 9-32 fit · 14-22-1 fwd |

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
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +80 | 4-3 | -6.5 (-120) | -5.5 | 1 | -7 ($20,000) | +0.5 |  | 61% / 57% | 7855 | money_delta->away (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | away **SPLIT** | +36.8 | 3-3 | -320 (-320) | -270 | 3.5 | -298 ($5,000) |  |  | 95% / 91% | 8633 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +29 | 3-3 | -2200 (-2200) | -1600 | 1.5 | -1341 ($10,000) |  |  | 96% / 71% | 6644 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away **SPLIT** | +28.2 | 3-2 | -4.5 (-110) | -3.5 | 1 | -4.5 ($10,000) |  |  | 79% / 78% | 4877 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | +25.5 | 4-2 | -6.5 (-115) | -5.5 | 1 | -6.5 ($5,000) |  |  | 67% / 73% | 8633 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | home **SPLIT** | +21.6 | 2-2 | -6.5 (-105) | -6.5 |  | -6.5 ($10,000) |  |  | 80% / 84% | 6018 | money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | home **SPLIT** | +16.9 | 4-3 | 6.5 (-116) | 5.5 | 1 | 6 ($20,000) | +0.5 |  | 15% / 13% | 10370 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | over **SPLIT** | +14.8 | 3-2 | 41.5 (-105) | 40.5 | 1 | 41.5 ($3,000) |  |  | 76% / 71% | 6018 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away | +15.8 | 3-1 | -250 (-250) | -245 |  | -232 ($5,000) **retraced +1.2** |  |  | 96% / 99% | 12101 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away | +14 | 4-1 | -220 (-220) | -215 | 0.5 | -218 ($5,000) |  |  | 90% / 93% | 4877 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | +10.7 | 1-1 | 51.5 (-112) | 51.5 |  | 51.5 ($5,000) |  |  | 78% / 78% | 6305 | money_level->over (23-19 fit · 15-13 fwd); money_moving->under (15-18 fit · 16-11 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over **SPLIT** | +7.4 | 2-2 | 46.5 (-115) | 46.5 |  | 46 ($2,000) | +0.5 |  | 81% / 84% | 8633 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over **SPLIT** | +7.4 | 2-2 | 38.5 (-105) | 38.5 |  | 38 ($3,000) | +0.5 |  | 85% / 89% | 4877 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +6.9 | 2-2 | 43.5 (-115) | 43.5 |  | 43.5 ($5,000) |  |  | 88% / 89% | 8890 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | +4.9 | 5-1 | 54.5 (-110) | 52.5 | 2 | 55 ($3,000) | -0.5 |  | 64% / 68% | 12101 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-113) | 18.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 10370 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-115) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 4877 | pin_value->over (17-12 fit · 8-11 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | +4.6 | 1-0 | 30.5 (-125) | 30.5 |  | 29.5 ($2,000) | -1 |  | 0% / 0% | 6305 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | tt_away | over | +2 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($1,000) | +1 |  | 0% / 0% | 6018 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 23.5 (-118) | 27.5 | 4 | 27.5 ($2,000) | +4 |  | 0% / 0% | 11531 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-111) | 28.5 | 2 | 28.5 ($2,000) | +2 |  | 0% / 0% | 12101 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 20.5 (-120) | 22.5 | 2 | 22.5 ($2,000) | +2 |  | 0% / 0% | 12566 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_away | over | +2 | 1-1 | 27.5 (-100) | 26.5 | 1 | 26.5 ($2,000) | +1 |  | 0% / 0% | 8633 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_away | under | +2 | 1-1 | 24.5 (-111) | 26.5 | 2 | 26.5 ($2,000) | +2 |  | 0% / 0% | 10370 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 19.5 (-100) | 21.5 | 2 | 22.5 ($2,000) | +3 |  | 0% / 0% | 9223 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-125) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 6644 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 4877 | pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-132) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 8890 | pin_value->over (14-12 fit · 4-13 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under **SPLIT** | -1.1 | 8-2 | 42.5 (-105) | 48.5 | 6 | 43.5 ($3,000) | +1 | over 70% | 30% / 42% | 11531 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under **SPLIT** | -1.1 | 8-2 | 37.5 (-105) | 40.5 | 3 | 38 ($3,000) | +0.5 | over 84% | 16% / 23% | 9223 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | away **SPLIT** | -9.8 | 2-2 | 6.5 (-106) | 6.5 |  | 6.5 ($20,000) |  |  | 68% / 62% | 6305 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under **SPLIT** | -13.9 | 5-3 | 44.5 (-120) | 47.5 | 3 | 45 ($3,000) | +0.5 | over 83% | 17% / 13% | 12566 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under **SPLIT** | -15 | 5-2 | 43.5 (-110) | 44.5 | 1 | 43.5 ($5,000) |  | over 69% | 31% / 28% | 10370 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | under **SPLIT** | -26.7 | 4-3 | 42.5 (-110) | 42.5 |  | 43 ($3,000) | +0.5 |  | 30% / 38% | 12510 | money_delta->under (4-7 fit · 4-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -51.5 | 5-3 | 270 (+270) | 235 | 2.7 | 257 ($10,000) |  |  | 6% / 8% | 7855 | money_delta->away (4-5 fit · 3-3 fwd); follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away **SPLIT** | -64.8 | 4-3 | 270 (+270) | 265 | 0.3 | 241 ($10,000) |  |  | 15% / 36% | 6305 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -68.9 | 5-3 | 310 (+310) | 280 | 1.9 | 286 ($5,000) **retraced +1.8** |  |  | 4% / 5% | 12510 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -77.4 | 5-4 | 7 (-105) | 5.5 | 1.5 | 7.5 ($10,000) **retraced +1** | -0.5 |  | 37% / 47% | 12510 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -82.3 | 5-3 | 9.5 (-115) | 13 | 3.5 | 10 ($20,000) | -0.5 | away 70% | 30% / 27% | 8890 | follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | home **SPLIT** | -83.3 | 5-3 | 240 (+240) | 260 | 1.6 | 232 ($10,000) |  | away 94% | 6% / 3% | 10370 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -97.7 | 9-2 | 380 (+380) | 430 | 2 | 362 ($10,000) |  | away 94% | 6% / 10% | 8890 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-108) | 25.5 | 1 | 27.5 ($2,000) | -1 |  | 0% / 0% | 6644 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | -4.6 | 1-0 | 16.5 (-100) | 17.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 12510 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-102) | 20.5 | 1 | 19.5 ($2,000) |  |  | 0% / 0% | 8633 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-118) | 15.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 8890 | follow_move->over (9-10 fit · 10-9 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | -4.6 | 4-0 | 44.5 (-105) | 42.5 | 2 | 44.5 ($3,000) |  |  | 70% / 70% | 7855 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 19.5 (-104) | 21.5 | 2 | 21.5 ($2,000) | +2 |  | 0% / 0% | 11531 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_home | over | -9.2 | 1-1 | 24.5 (-104) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 12101 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 23.5 (-113) | 26.5 | 3 | 27.5 ($2,000) | +4 |  | 0% / 0% | 12566 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-108) | 24.5 | 2 | 24.5 ($2,000) | +2 |  | 0% / 0% | 7855 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 18.5 (-113) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 9223 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($3,000) |  |  | 15% / 24% | 6644 | money_delta->under (4-7 fit · 4-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -19.7 | 6-0 | -16.5 (-114) | -15.5 | 1 | -17 ($20,000) | +0.5 |  | 61% / 82% | 6644 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away | -41.2 | 6-0 | 3 (-110) | 3.5 | 0.5 | 3 ($20,000) |  |  | 47% / 57% | 12566 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -5.5 (-106) | -4.5 | 1 | -5.5 ($10,000) |  |  | 87% / 88% | 12101 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -44.6 | 5-0 | 2.5 (-112) | 3 | 0.5 | 2.5 ($20,000) |  |  | 49% / 53% | 9223 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home | -72.3 | 9-1 | 3.5 (-110) | 5.5 | 2 | 3.5 ($20,000) |  | away 80% | 20% / 41% | 11531 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -81.2 | 9-1 | 160 (+160) | 240 | 9 | 180 ($10,000) |  | away 95% | 5% / 6% | 11531 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away | -81.2 | 8-1 | 138 (+138) | 154 | 2.7 | 145 ($10,000) |  | home 82% | 18% / 28% | 12566 | follow_move->away (17-18 fit · 8-17 fwd); rlm->away (4-16 fit · 1-9 fwd); rlm_ratio->away (3-7 fit · 0-5 fwd); rlm_quiet->away (2-15 fit · 1-8 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home | -116 | 6-1 | 114 (+114) | 128 | 2.9 | 114 ($10,000) |  | away 68% | 32% / 32% | 9223 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | -120.3 | 7-1 | 245 (+245) | 280 | 2.8 | 244 ($5,000) |  | home 93% | 7% / 8% | 6018 | follow_move->away (17-18 fit · 8-17 fwd); rlm->away (4-16 fit · 1-9 fwd); rlm_quiet->away (2-15 fit · 1-8 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |

