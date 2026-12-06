# NFL board

Generated 2026-12-06 08:03 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | Pinnacle | 42 -> 40.5 | — | 40.5 | 39% | 1.33 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 36.5 | — | 37.5 | 23% | 1.39 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | Pinnacle | 49.5 -> 43 | — | 43.5 | 24% | 1.29 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 22% | 1.32 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 3.5 | — | 3.5 | 24% | 1.33 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | total | under | Pinnacle | 48.5 -> 41.5 | — | 42.5 | 32% | 1.47 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Cincinnati Bengals @ Cleveland Browns | total | under | FanDuel | 42.5 -> 40.5 | — | 40.5 | 39% | 1.33 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | spread | home | FanDuel | 3 -> 2.5 | — | 2.5 | 43% | 1.26 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 37.5 | — | 37.5 | 23% | 1.39 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 43.5 | — | 43.5 | 24% | 1.29 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 3.5 | — | 3.5 | 24% | 1.33 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 42.5 | — | 42.5 | 32% | 1.47 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 27% | 0.74 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | moneyline | home | FanDuel | 430 -> 370 | — | 370 | 4% | 0.75 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | total | under | FanDuel | 44.5 -> 43.5 | **+0.5** | 43.5 | 39% | 0.95 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | moneyline | home | FanDuel | 260 -> 230 | — | 230 | 5% | 0.4 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 108 | **+1.5** | 108 | 30% | 0.7 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Chicago Bears | moneyline | away | FanDuel | 154 -> 140 | **+0.7** | 140 | 17% | 0.65 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away | FanDuel | 6.5 -> 5.5 | — | 5.5 | 24% | 0.79 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 280 -> 245 | — | 245 | 6% | 1.0 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Philadelphia Eagles @ Arizona Cardinals | moneyline | home | FanDuel | 180 -> 176 | **+2.1** | 176 | 8% | 0.25 | 9-32 fit · 14-24-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 176 | — | 176 | 5% | 1.0 | 9-32 fit · 14-24-1 fwd |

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
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away **SPLIT** | +75.4 | 3-2 | -3.5 (-120) | -3.5 |  | -4 ($50,000) | +0.5 |  | 76% / 76% | 16807 | money_delta->home (3-14 fit · 3-5 fwd); money_level->away (25-17 fit · 14-13-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away **SPLIT** | +44.7 | 4-3 | -330 (-330) | -245 | 5.4 | -289 ($10,000) |  |  | 97% / 98% | 35967 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | home **SPLIT** | +29 | 3-3 | -335 (-335) | -330 | 0.3 | -308 ($30,000) |  |  | 86% / 64% | 14767 | follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | +25.5 | 4-2 | -7.5 (-104) | -5.5 | 2 | -7.5 ($50,000) |  |  | 69% / 75% | 27323 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +24.9 | 4-3 | -2200 (-2200) | -1600 | 1.5 | -1398 ($20,000) |  |  | 97% / 81% | 20179 | follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +22.1 | 4-3 | -7 (-110) | -5.5 | 1.5 | -7 ($50,000) |  |  | 53% / 54% | 21012 | money_delta->away (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_move->home (8-10 fit · 5-16 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | home **SPLIT** | +16.9 | 4-3 | 6.5 (-116) | 5.5 | 1 | 6 ($50,000) | +0.5 |  | 13% / 9% | 28313 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over **SPLIT** | +16.5 | 3-2 | 44.5 (-112) | 42.5 | 2 | 44.5 ($10,000) |  |  | 66% / 65% | 21012 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | away **SPLIT** | +16.3 | 5-2 | -390 (-390) | -270 | 6.9 | -339 ($20,000) |  |  | 95% / 96% | 27323 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | away **SPLIT** | +12.3 | 3-2 | -355 (-355) | -350 | 0.3 | -352 ($20,000) **retraced +2** |  |  | 96% / 96% | 34144 | follow_move->away (17-18 fit · 8-18 fwd); money_level->away (35-7 fit · 22-7 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over **SPLIT** | +7.4 | 2-2 | 38.5 (-105) | 38.5 |  | 38 ($10,000) | +0.5 |  | 80% / 82% | 16807 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over | +4.6 | 4-1 | 46.5 (-115) | 46.5 |  | 47.5 ($10,000) | -1 |  | 77% / 78% | 27323 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-120) | 18.5 |  | 19.5 ($3,000) | -1 |  | 0% / 0% | 28313 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-115) | 16.5 |  | 17.5 ($3,000) | -1 |  | 0% / 0% | 16807 | pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | tt_away | over | +2 | 1-1 | 17.5 (-104) | 16.5 | 1 | 16.5 ($3,000) | +1 |  | 0% / 0% | 19482 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 23.5 (-122) | 27.5 | 4 | 27.5 ($3,000) | +4 |  | 0% / 0% | 30877 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_away | under | +2 | 1-1 | 23.5 (-100) | 25.5 | 2 | 25.5 ($3,000) | +2 |  | 0% / 0% | 34144 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-115) | 28.5 | 2 | 28.5 ($3,000) | +2 |  | 0% / 0% | 35967 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 20.5 (-128) | 22.5 | 2 | 22.5 ($3,000) | +2 |  | 0% / 0% | 35351 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_away | over | +2 | 1-1 | 27.5 (-111) | 26.5 | 1 | 26.5 ($3,000) | +1 |  | 0% / 0% | 27323 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_away | under | +2 | 1-1 | 25.5 (-115) | 26.5 | 1 | 26.5 ($3,000) | +1 |  | 0% / 0% | 28313 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_away | over | +2 | 1-1 | 18.5 (-111) | 17.5 | 1 | 17.5 ($3,000) | +1 |  | 0% / 0% | 21012 | follow_move->over (9-7 fit · 12-4 fwd); pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 19.5 (-115) | 21.5 | 2 | 22.5 ($3,000) | +3 |  | 0% / 0% | 21472 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_away | under | +2 | 1-1 | 21.5 (-108) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 14767 | follow_move->under (9-7 fit · 12-4 fwd); pin_value->over (14-12 fit · 4-14 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | away | +1.6 | 2-1 | 6.5 (-104) | 6.5 |  | 6.5 ($50,000) |  |  | 66% / 65% | 14767 | money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under | +0.9 | 8-1 | 42.5 (-115) | 48.5 | 6 | 41.5 ($10,000) | -1 | over 68% | 32% / 47% | 30877 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-120) | 9.5 |  | 10.5 ($3,000) | -1 |  | 0% / 0% | 20179 | pin_value->over (14-12 fit · 4-14 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-120) | 21.5 |  | 20.5 ($3,000) | -1 |  | 0% / 0% | 16807 | pin_value->under (14-12 fit · 4-14 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-130) | 26.5 |  | 27.5 ($3,000) | -1 |  | 0% / 0% | 24158 | pin_value->over (14-12 fit · 4-14 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under **SPLIT** | -15 | 5-2 | 43.5 (-106) | 44.5 | 1 | 43.5 ($10,000) |  | over 61% | 39% / 37% | 28313 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -51.5 | 5-3 | 280 (+280) | 235 | 3.4 | 265 ($20,000) |  |  | 6% / 10% | 21012 | money_delta->away (4-5 fit · 3-4 fwd); follow_move->home (17-18 fit · 8-18 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -60.7 | 5-4 | 9.5 (-115) | 13 | 3.5 | 10 ($50,000) | -0.5 | away 73% | 27% / 20% | 24158 | follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away **SPLIT** | -64.8 | 4-2 | 3 (-106) | 3.5 | 0.5 | 3 ($50,000) |  |  | 45% / 49% | 35351 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -66.8 | 5-4 | 108 (+108) | 128 | 4.2 | 120 ($20,000) **retraced +1.5** |  | away 70% | 30% / 21% | 21472 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | home **SPLIT** | -75.1 | 4-4 | 176 (+176) | 180 | 0.5 | 175 ($30,000) **retraced +2.1** |  | away 92% | 8% / 2% | 16807 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | home **SPLIT** | -79.2 | 4-3 | 230 (+230) | 260 | 2.5 | 235 ($20,000) |  | away 95% | 5% / 2% | 28313 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -83.3 | 5-3 | 140 (+140) | 154 | 2.4 | 148 ($30,000) |  | home 83% | 17% / 11% | 35351 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); sharp_gap->home (21-19 fit · 7-19 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_move->away (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -96.2 | 4-4 | 7 (-110) | 5.5 | 1.5 | 7.5 ($50,000) **retraced +1** | -0.5 |  | 37% / 44% | 34144 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_value->away (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -99.8 | 6-3 | 370 (+370) | 430 | 2.4 | 322 ($50,000) |  | away 96% | 4% / 3% | 24158 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); sharp_gap->away (21-19 fit · 7-19 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_value->home (2-7 fit · 3-7 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away **SPLIT** | -134.2 | 6-3 | 5.5 (-100) | 6.5 | 1 | 6 ($50,000) | -0.5 | home 76% | 24% / 19% | 19482 | money_delta->away (3-14 fit · 3-5 fwd); follow_move->away (16-21 fit · 8-18-1 fwd); rlm->away (1-11 fit · 3-11-1 fwd); rlm_quiet->away (1-9 fit · 3-10-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-115) | 25.5 | 1 | 27.5 ($3,000) | -1 |  | 0% / 0% | 20179 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | over | -0.2 | 4-1 | 41.5 (-110) | 40.5 | 1 | 41.5 ($10,000) |  |  | 69% / 68% | 19482 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | under | -0.8 | 9-0 | 40.5 (-115) | 42.5 | 2 | 40.5 ($10,000) |  | over 61% | 39% / 52% | 34144 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); money_level->under (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | -1.2 | 2-0 | 51.5 (-105) | 51.5 |  | 51.5 ($10,000) |  |  | 77% / 79% | 14767 | money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | -4.6 | 1-0 | 16.5 (-122) | 17.5 | 1 | 16.5 ($3,000) |  |  | 0% / 0% | 34144 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-113) | 20.5 | 1 | 19.5 ($3,000) |  |  | 0% / 0% | 27323 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-122) | 15.5 | 1 | 16.5 ($3,000) |  |  | 0% / 0% | 24158 | follow_move->over (9-10 fit · 10-10 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-102) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 14767 | follow_move->under (9-10 fit · 10-10 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 19.5 (-115) | 21.5 | 2 | 21.5 ($3,000) | +2 |  | 0% / 0% | 30877 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 23.5 (-120) | 26.5 | 3 | 27.5 ($3,000) | +4 |  | 0% / 0% | 35351 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-118) | 24.5 | 2 | 24.5 ($3,000) | +2 |  | 0% / 0% | 21012 | follow_move->over (9-10 fit · 10-10 fwd); pin_value->under (17-12 fit · 9-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 17.5 (-118) | 19.5 | 2 | 19.5 ($3,000) | +2 |  | 0% / 0% | 21472 | follow_move->under (9-10 fit · 10-10 fwd); pin_value->over (17-12 fit · 9-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -10.1 | 6-0 | 53.5 (-110) | 52.5 | 1 | 54 ($5,000) **retraced +1** | -0.5 |  | 60% / 76% | 35967 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->over (21-22 fit · 13-12 fwd); money_moving->over (15-18 fit · 17-11 fwd); pin_value->over (12-11 fit · 9-6 fwd); pin_move->over (14-13 fit · 22-3 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($10,000) |  |  | 22% / 29% | 20179 | money_delta->under (4-7 fit · 5-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under | -12.5 | 10-1 | 43.5 (-112) | 47.5 | 4 | 43 ($10,000) | -0.5 | over 76% | 24% / 31% | 35351 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under | -12.5 | 10-1 | 37.5 (-120) | 40.5 | 3 | 36.5 ($10,000) | -1 | over 77% | 23% / 32% | 21472 | money_delta->under (4-7 fit · 5-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_value->under (12-11 fit · 9-6 fwd); pin_move->under (14-13 fit · 22-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -19.7 | 6-0 | -16.5 (-120) | -15.5 | 1 | -17 ($50,000) | +0.5 |  | 64% / 76% | 20179 | follow_move->home (16-21 fit · 8-18-1 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_value->home (16-3 fit · 7-4 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | under | -24.9 | 4-1 | 43.5 (-100) | 43.5 |  | 43.5 ($10,000) |  |  | 23% / 25% | 24158 | money_delta->under (4-7 fit · 5-7 fwd); money_level->over (23-19 fit · 15-14 fwd); sharp_gap->under (21-22 fit · 13-12 fwd); money_moving->under (15-18 fit · 17-11 fwd); pin_move->under (14-13 fit · 22-3 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -6.5 (-115) | -4.5 | 2 | -6.5 ($10,000) |  |  | 87% / 90% | 35967 | follow_move->away (16-21 fit · 8-18-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->away (17-25 fit · 10-14-1 fwd); money_moving->away (10-21 fit · 9-16-1 fwd); pin_move->away (8-10 fit · 5-16 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -64 | 6-0 | 2.5 (-115) | 3 | 0.5 | 2.5 ($50,000) |  |  | 43% / 54% | 21472 | follow_move->home (16-21 fit · 8-18-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); money_level->home (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->home (8-10 fit · 5-16 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home | -72.3 | 9-1 | 3.5 (-105) | 5.5 | 2 | 3.5 ($50,000) |  | away 76% | 24% / 32% | 30877 | money_delta->home (3-14 fit · 3-5 fwd); follow_move->home (16-21 fit · 8-18-1 fwd); rlm->home (1-11 fit · 3-11-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 14-13-1 fwd); sharp_gap->home (17-25 fit · 10-14-1 fwd); money_moving->home (10-21 fit · 9-16-1 fwd); pin_move->home (8-10 fit · 5-16 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -116 | 6-1 | 176 (+176) | 240 | 6.8 | 180 ($20,000) |  | away 95% | 5% / 5% | 30877 | follow_move->home (17-18 fit · 8-18 fwd); rlm->home (4-16 fit · 1-10 fwd); rlm_quiet->home (2-15 fit · 1-9 fwd); money_level->away (35-7 fit · 22-7 fwd); money_moving->home (14-19 fit · 14-13 fwd); consensus_gap->home (13-30 fit · 10-19 fwd); pin_move->home (15-11 fit · 7-17 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | -132.5 | 7-1 | 245 (+245) | 280 | 2.8 | 230 ($20,000) |  | home 94% | 6% / 6% | 19482 | follow_move->away (17-18 fit · 8-18 fwd); rlm->away (4-16 fit · 1-10 fwd); rlm_quiet->away (2-15 fit · 1-9 fwd); money_level->home (35-7 fit · 22-7 fwd); money_moving->away (14-19 fit · 14-13 fwd); consensus_gap->away (13-30 fit · 10-19 fwd); pin_value->away (2-7 fit · 3-7 fwd); pin_move->away (15-11 fit · 7-17 fwd) |

