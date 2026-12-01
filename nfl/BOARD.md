# NFL board

Generated 2026-12-01 15:03 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | Pinnacle | 401 -> 368 | — | 430 | 4% | 3.0 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 284 | — | 280 | 3% | 1.67 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 247 | — | 265 | 11% | 3.09 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 164 | — | 160 | 17% | 1.65 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | moneyline | away | Pinnacle | 778 -> 760 | — | 900 | 4% | 10.75 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | San Francisco 49ers @ New York Giants | moneyline | home | Pinnacle | 229 -> 227 | **+1.5** | 220 | 5% | 1.2 | 5-10 fit · 1-10 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 28% | 0.82 | 9-32 fit · 14-22-1 fwd |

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
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | away **SPLIT** | +80 | 4-3 | -6.5 (-115) | -5.5 | 1 | -7 ($10,000) | +0.5 |  | 74% / 73% | 1938 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away **SPLIT** | +63.8 | 5-2 | -4.5 (-116) | -4.5 |  | -5.5 ($10,000) | +1 |  | 85% / 82% | 3216 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); book_lag->away (4-0 fit · 0-0 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | away **SPLIT** | +57.7 | 4-3 | -9.5 (-120) | -13 | 3.5 | -10.5 ($10,000) | +1 | away 72% | 72% / 77% | 2605 | follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | home **SPLIT** | +44.2 | 2-2 | -290 (-290) | -290 |  |  |  |  | 97% / 98% | 1681 | money_level->home (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | away **SPLIT** | +27.5 | 3-2 | -320 (-320) | -320 |  | -330 ($5,000) |  |  | 96% / 98% | 1938 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); book_lag->home (1-1 fit · 0-0 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | moneyline | away | +25.9 | 3-1 | -134 (-134) | -134 |  | -135 ($20,000) |  |  | 80% / 82% | 6144 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away | +25.9 | 3-1 | -245 (-245) | -245 |  | -245 ($5,000) |  |  | 97% / 99% | 3216 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away | +25.9 | 3-1 | -215 (-215) | -215 |  | -222 ($5,000) |  |  | 93% / 96% | 1322 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | over **SPLIT** | +14 | 2-2 | 40.5 (-115) | 40.5 |  | 41 ($3,000) | -0.5 |  | 80% / 77% | 2347 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away | +18.5 | 3-0 | -5.5 (-115) | -5.5 |  | -6 ($5,000) | +0.5 |  | 74% / 81% | 2130 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | home | +15.8 | 3-1 | -350 (-350) | -350 |  |  |  |  | 94% / 96% | 1469 | money_level->home (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | over | +10.7 | 1-1 | 51.5 (-115) | 51.5 |  | 51.5 ($5,000) |  |  | 67% / 67% | 1958 | money_level->over (23-19 fit · 15-13 fwd); money_moving->under (15-18 fit · 16-11 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +6.9 | 2-2 | 43.5 (-100) | 43.5 |  | 43.5 ($3,000) |  |  | 83% / 87% | 2605 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | over **SPLIT** | +0.5 | 2-2 | 47.5 (-110) | 47.5 |  | 47 ($3,000) | +0.5 |  | 73% / 85% | 2923 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | over | +7.6 | 1-1 | 40.5 (-110) | 40.5 |  |  |  |  | 71% / 69% | 1469 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | over | +7.6 | 1-1 | 48.5 (-110) | 48.5 |  | 48.5 ($3,000) |  |  | 58% / 56% | 1923 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | +4.6 | 1-0 | 17.5 (-130) | 17.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 4533 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | over | +4.6 | 1-0 | 26.5 (-106) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 2923 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | +4.6 | 1-0 | 20.5 (-128) | 20.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 2130 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-120) | 18.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 1938 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +4.6 | 1-0 | 25.5 (-122) | 25.5 |  | 27.5 ($2,000) | -2 |  | 0% / 0% | 1524 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-125) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 1322 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | +4.6 | 1-0 | 15.5 (-128) | 15.5 |  | 16.5 ($2,000) | -1 |  | 0% / 0% | 2605 | pin_value->over (17-12 fit · 8-11 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | +4.6 | 1-0 | 30.5 (-122) | 30.5 |  | 29.5 ($2,000) | -1 |  | 0% / 0% | 1958 | pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-142) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 1524 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-113) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 1322 | pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-128) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 2605 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | over | +0.3 | 1-0 | 21.5 (-115) | 21.5 |  | 22.5 ($2,000) | -1 |  | 0% / 0% | 2347 | pin_value->over (14-12 fit · 4-13 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | over **SPLIT** | -7 | 3-2 | 44.5 (-110) | 44.5 |  | 44 ($3,000) | +0.5 |  | 63% / 68% | 1938 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home **SPLIT** | -50.6 | 3-2 | 240 (+240) | 240 |  | 208 ($5,000) |  |  | 4% / 2% | 1923 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | home **SPLIT** | -51.1 | 5-3 | 280 (+280) | 280 |  | 284 ($5,000) |  |  | 3% / 5% | 4533 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); book_lag->away (1-1 fit · 0-0 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away **SPLIT** | -52.4 | 5-2 | 160 (+160) | 154 | 0.7 | 164 ($5,000) |  |  | 17% / 28% | 2923 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | away **SPLIT** | -65.1 | 5-2 | 900 (+900) | 900 |  | 760 ($5,000) |  |  | 4% / 43% | 1524 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -69.2 | 6-2 | 430 (+430) | 430 |  | 368 ($5,000) |  |  | 4% / 12% | 2605 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | total | over | -1.2 | 2-0 | 43.5 (-108) | 43.5 |  | 43.5 ($10,000) |  |  | 73% / 79% | 6144 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | spread | away | -1.4 | 4-1 | -2.5 (-110) | -1.5 | 1 | -2.5 ($30,000) |  |  | 65% / 76% | 6144 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -1.8 | 3-0 | 52.5 (-105) | 52.5 |  | 52.5 ($3,000) |  |  | 54% / 59% | 3216 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home | -2.3 | 4-0 | -6.5 (-115) | -6.5 |  | -6.5 ($20,000) |  |  | 42% / 54% | 1958 | pre_move->home (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | away | -5.6 | 3-1 | 15.5 (-110) | 15.5 |  | 15 ($10,000) | +0.5 |  | 34% / 44% | 1524 | pre_move->away (1-3 fit · 1-0 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); pin_value->away (16-3 fit · 6-4 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | away | -6.5 | 3-1 | -152 (-152) | -152 |  | -151 ($5,000) |  |  | 70% / 72% | 2347 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over | -7.6 | 3-1 | 46.5 (-110) | 46.5 |  | 46 ($2,000) | +0.5 |  | 73% / 79% | 2130 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over | -7.6 | 3-1 | 38.5 (-110) | 38.5 |  | 38 ($3,000) | +0.5 |  | 79% / 86% | 1322 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | over | -8.1 | 3-1 | 36.5 (-105) | 36.5 |  | 36.5 ($3,000) |  |  | 82% / 85% | 1524 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | home | -8.5 | 4-1 | -3.5 (-110) | -3.5 |  | -4 ($10,000) | +0.5 |  | 44% / 48% | 2923 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | -8.7 | 3-0 | 42.5 (-115) | 42.5 |  |  |  |  | 72% / 76% | 1681 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | away | -10.2 | 4-1 | -5.5 (-115) | -5.5 |  | -5.5 ($10,000) |  |  | 80% / 86% | 1923 | money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->away (4-0 fit · 0-0 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | over | -10.4 | 5-0 | 42.5 (-120) | 42.5 |  | 43 ($3,000) | -0.5 |  | 67% / 71% | 4533 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | home | -16.6 | 4-0 | -6.5 (-115) | -6.5 |  |  |  |  | 76% / 86% | 1469 | money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home | -16.6 | 3-0 | -6.5 (-106) | -5.5 | 1 |  |  |  | 73% / 82% | 1681 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -24.6 | 4-0 | 3 (-115) | 3 |  | 3 ($10,000) |  |  | 55% / 57% | 2347 | money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | away | -31.8 | 4-1 | -7.5 (-100) | -5.5 | 2 | -7.5 ($10,000) |  |  | 67% / 69% | 4533 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away | -44.6 | 5-0 | -4.5 (-110) | -3.5 | 1 | -4.5 ($10,000) |  |  | 73% / 82% | 1322 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | home | -48.6 | 5-1 | 220 (+220) | 220 |  | 227 ($5,000) **retraced +1.5** |  |  | 5% / 6% | 2130 | pre_move->home (1-3 fit · 0-3 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away | -65.1 | 5-1 | 265 (+265) | 265 |  | 247 ($10,000) |  |  | 11% / 34% | 1958 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |

