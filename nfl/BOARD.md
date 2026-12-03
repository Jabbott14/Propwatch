# NFL board

Generated 2026-12-03 02:07 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Buffalo Bills @ New England Patriots | moneyline | home | Pinnacle | 401 -> 368 | — | 460 | 4% | 3.25 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | spread | home | Pinnacle | 8 -> 6.5 | — | 7 | 24% | 1.75 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Cincinnati Bengals @ Cleveland Browns | moneyline | home | Pinnacle | 324 -> 270 | **+0.7** | 295 | 5% | 1.2 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Dallas Cowboys @ Seattle Seahawks | moneyline | away | Pinnacle | 248 -> 241 | — | 265 | 12% | 3.17 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | Pinnacle | 41 -> 39 | — | 38.5 | 18% | 1.5 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | Pinnacle | 174 -> 145 | — | 130 | 18% | 1.72 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Kansas City Chiefs @ Los Angeles Rams | total | under | Pinnacle | 43.5 -> 42.5 | — | 42.5 | 23% | 1.7 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | Pinnacle | 280 -> 250 | — | 260 | 7% | 1.29 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Miami Dolphins @ Denver Broncos | total | under | Pinnacle | 38.5 -> 36.5 | — | 36.5 | 15% | 1.53 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | spread | home | Pinnacle | 6 -> 4 | — | 4.5 | 23% | 2.04 | 5-10 fit · 1-10 fwd |
| PINNACLE moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | Pinnacle | 225 -> 181 | — | 190 | 5% | 1.4 | 5-10 fit · 1-10 fwd |
| FanDuel moved vs public | Houston Texans @ Pittsburgh Steelers | total | under | FanDuel | 40.5 -> 38.5 | — | 38.5 | 18% | 1.5 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Jacksonville Jaguars @ Chicago Bears | moneyline | away | FanDuel | 154 -> 130 | — | 130 | 18% | 1.72 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Kansas City Chiefs @ Los Angeles Rams | total | under | FanDuel | 43.5 -> 42.5 | — | 42.5 | 23% | 1.7 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | FanDuel | 280 -> 260 | — | 260 | 7% | 1.29 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | spread | home | FanDuel | 5.5 -> 4.5 | — | 4.5 | 23% | 2.04 | 6-14 fit · 1-8 fwd |
| FanDuel moved vs public | Washington Commanders @ Tennessee Titans | moneyline | home | FanDuel | 240 -> 190 | — | 190 | 5% | 1.4 | 6-14 fit · 1-8 fwd |
| line moved off the public (no ratio test) | Buffalo Bills @ New England Patriots | spread | home | FanDuel | 13 -> 9.5 | — | 9.5 | 21% | 1.19 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | total | under | FanDuel | 44.5 -> 43.5 | — | 43.5 | 34% | 1.0 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Green Bay Packers @ New Orleans Saints | moneyline | home | FanDuel | 260 -> 235 | — | 235 | 5% | 0.6 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Houston Texans @ Pittsburgh Steelers | moneyline | home | FanDuel | 128 -> 118 | — | 118 | 33% | 0.97 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Jacksonville Jaguars @ Chicago Bears | total | under | FanDuel | 47.5 -> 45.5 | — | 45.5 | 21% | 0.62 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Kansas City Chiefs @ Los Angeles Rams | moneyline | home | FanDuel | 114 -> 104 | — | 104 | 21% | 1.05 | 9-32 fit · 14-22-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Tennessee Titans | total | under | FanDuel | 48.5 -> 44.5 | — | 44.5 | 36% | 1.17 | 9-32 fit · 14-22-1 fwd |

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
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | spread | away **SPLIT** | +72 | 5-2 | -1.5 (-110) | -1.5 |  | -2.5 ($50,000) | +1 |  | 61% / 64% | 18745 | money_delta->home (3-14 fit · 3-4 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); book_lag->away (4-0 fit · 0-0 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | spread | home **SPLIT** | +50.4 | 5-2 | -6.5 (-120) | -5.5 | 1 | -7 ($20,000) | +0.5 |  | 59% / 67% | 4341 | money_delta->away (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | moneyline | away **SPLIT** | +40.1 | 3-2 | -215 (-215) | -215 |  | -222 ($5,000) |  |  | 92% / 94% | 2766 | money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | moneyline | away **SPLIT** | +36.8 | 3-3 | -290 (-290) | -270 | 1.4 | -286 ($5,000) |  |  | 95% / 91% | 5220 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | moneyline | home **SPLIT** | +29 | 3-3 | -2200 (-2200) | -1600 | 1.5 | -1345 ($10,000) |  |  | 96% / 71% | 4054 | follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | moneyline | away **SPLIT** | +28.3 | 4-4 | -370 (-370) | -350 | 1 | -326 ($5,000) |  |  | 95% / 94% | 8082 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | moneyline | away **SPLIT** | +16.3 | 5-2 | -260 (-260) | -245 | 1 | -238 ($5,000) |  |  | 96% / 99% | 7517 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->away (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | total | over **SPLIT** | +13.4 | 3-2 | 42.5 (-105) | 42.5 |  | 43 ($3,000) | -0.5 |  | 74% / 70% | 8082 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | San Francisco 49ers @ New York Giants | total | over **SPLIT** | +7.4 | 2-2 | 46.5 (-105) | 46.5 |  | 46 ($2,000) | +0.5 |  | 78% / 81% | 5220 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | total | over **SPLIT** | +6.9 | 2-2 | 43.5 (-100) | 43.5 |  | 43.5 ($5,000) |  |  | 86% / 88% | 5407 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | spread | home **SPLIT** | +2.5 | 3-2 | -6.5 (-114) | -6.5 |  | -6.5 ($20,000) |  |  | 36% / 44% | 3857 | pre_move->home (1-3 fit · 1-0 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | spread | away **SPLIT** | +1.6 | 3-2 | -6.5 (-106) | -5.5 | 1 | -6.5 ($10,000) **retraced +1** |  |  | 79% / 82% | 6578 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | total | over | +7.3 | 3-1 | 43.5 (-115) | 42.5 | 1 | 43.5 ($3,000) |  |  | 76% / 75% | 4341 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_home | over | +4.6 | 1-0 | 18.5 (-111) | 18.5 |  | 19.5 ($2,000) | -1 |  | 0% / 0% | 6578 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_home | over | +4.6 | 1-0 | 16.5 (-118) | 16.5 |  | 17.5 ($2,000) | -1 |  | 0% / 0% | 2766 | pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_away | under | +2 | 1-1 | 24.5 (-120) | 27.5 | 3 | 27.5 ($2,000) | +3 |  | 0% / 0% | 7098 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_away | over | +2 | 1-1 | 30.5 (-113) | 28.5 | 2 | 28.5 ($2,000) | +2 |  | 0% / 0% | 7517 | follow_move->over (9-7 fit · 11-4 fwd); pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_away | under | +2 | 1-1 | 21.5 (-111) | 22.5 | 1 | 22.5 ($2,000) | +1 |  | 0% / 0% | 7340 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | tt_away | under | +2 | 1-1 | 24.5 (-111) | 26.5 | 2 | 26.5 ($2,000) | +2 |  | 0% / 0% | 6578 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_away | under | +2 | 1-1 | 20.5 (-130) | 21.5 | 1 | 22.5 ($2,000) | +2 |  | 0% / 0% | 5220 | follow_move->under (9-7 fit · 11-4 fwd); pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_away | over | +0.3 | 1-0 | 9.5 (-122) | 9.5 |  | 10.5 ($2,000) | -1 |  | 0% / 0% | 4054 | pin_value->over (14-12 fit · 4-13 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | tt_away | under | +0.3 | 1-0 | 21.5 (-118) | 21.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 2766 | pin_value->under (14-12 fit · 4-13 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_away | over | +0.3 | 1-0 | 26.5 (-128) | 26.5 |  | 27.5 ($2,000) | -1 |  | 0% / 0% | 5407 | pin_value->over (14-12 fit · 4-13 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | total | under **SPLIT** | -10.3 | 9-2 | 38.5 (-105) | 40.5 | 2 | 39 ($3,000) | +0.5 | over 82% | 18% / 27% | 5220 | money_delta->under (4-7 fit · 4-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | total | under **SPLIT** | -13.9 | 5-3 | 45.5 (-106) | 47.5 | 2 | 46 ($3,000) | +0.5 | over 79% | 21% / 13% | 7340 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | spread | away **SPLIT** | -19.9 | 3-2 | -6.5 (-105) | -5.5 | 1 | -6 ($5,000) | -0.5 |  | 72% / 77% | 5220 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | spread | home **SPLIT** | -20.8 | 7-2 | 7 (-105) | 5.5 | 1.5 | 6.5 ($10,000) | +0.5 |  | 24% / 42% | 8082 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | total | under **SPLIT** | -22.7 | 6-2 | 44.5 (-112) | 48.5 | 4 | 45 ($3,000) | +0.5 | over 64% | 36% / 42% | 7098 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | moneyline | away **SPLIT** | -30.7 | 3-3 | 265 (+265) | 235 | 2.7 | 264 ($10,000) |  |  | 6% / 6% | 4341 | money_delta->away (4-5 fit · 3-3 fwd); follow_move->home (17-18 fit · 8-17 fwd); money_level->home (35-7 fit · 21-7 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | spread | away **SPLIT** | -59.9 | 3-3 | 6.5 (-110) | 6.5 |  | 6.5 ($10,000) |  |  | 26% / 21% | 3599 | money_delta->away (3-14 fit · 3-4 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); book_lag->home (4-0 fit · 0-0 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | moneyline | home **SPLIT** | -68.9 | 5-2 | 460 (+460) | 430 | 1 | 368 ($10,000) |  |  | 4% / 13% | 5407 | follow_move->away (17-18 fit · 8-17 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_value->home (2-7 fit · 2-7 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | moneyline | home **SPLIT** | -93.4 | 4-2 | 235 (+235) | 260 | 2.1 | 239 ($5,000) |  | away 95% | 5% / 3% | 6578 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); consensus_gap->home (13-30 fit · 9-19 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | moneyline | home **SPLIT** | -111.7 | 6-2 | 118 (+118) | 128 | 2 | 114 ($10,000) |  | away 67% | 33% / 32% | 5220 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | spread | home **SPLIT** | -136.9 | 6-2 | 9.5 (-104) | 13 | 3.5 | 10 ($20,000) | -0.5 | away 79% | 21% / 25% | 5407 | follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_quiet->home (1-9 fit · 3-10-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->away (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | tt_home | over | +0 | 2-0 | 26.5 (-108) | 25.5 | 1 | 27.5 ($2,000) | -1 |  | 0% / 0% | 4054 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | total | over | -0.1 | 2-1 | 38.5 (-106) | 38.5 |  | 38 ($3,000) | +0.5 |  | 83% / 89% | 2766 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); pin_value->under (12-11 fit · 8-6 fwd) |
| Sun 16:05 | Philadelphia Eagles @ Arizona Cardinals | spread | away | -1.4 | 4-1 | -4.5 (-110) | -3.5 | 1 | -4.5 ($10,000) |  |  | 76% / 80% | 2766 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Cincinnati Bengals @ Cleveland Browns | tt_home | under | -4.6 | 1-0 | 16.5 (-106) | 17.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 8082 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 13:00 | San Francisco 49ers @ New York Giants | tt_home | under | -4.6 | 1-0 | 19.5 (-102) | 20.5 | 1 | 19.5 ($2,000) |  |  | 0% / 0% | 5220 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 16:25 | Buffalo Bills @ New England Patriots | tt_home | over | -4.6 | 1-0 | 16.5 (-104) | 15.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 5407 | follow_move->over (9-10 fit · 10-9 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | tt_home | under | -4.6 | 1-0 | 29.5 (-100) | 30.5 | 1 | 29.5 ($2,000) |  |  | 0% / 0% | 3857 | follow_move->under (9-10 fit · 10-9 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | tt_home | under | -9.2 | 1-1 | 20.5 (-130) | 21.5 | 1 | 21.5 ($2,000) | +1 |  | 0% / 0% | 7098 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | tt_home | over | -9.2 | 1-1 | 24.5 (-100) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 7517 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | tt_home | under | -9.2 | 1-1 | 23.5 (+102) | 26.5 | 3 | 27.5 ($2,000) | +4 |  | 0% / 0% | 7340 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 16:25 | Carolina Panthers @ Minnesota Vikings | tt_home | over | -9.2 | 1-1 | 26.5 (-108) | 24.5 | 2 | 24.5 ($2,000) | +2 |  | 0% / 0% | 4341 | follow_move->over (9-10 fit · 10-9 fwd); pin_value->under (17-12 fit · 8-11 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | tt_home | under | -9.2 | 1-1 | 18.5 (-111) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 5220 | follow_move->under (9-10 fit · 10-9 fwd); pin_value->over (17-12 fit · 8-11 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | total | over | -10.1 | 6-0 | 54.5 (-110) | 52.5 | 2 | 55 ($3,000) | -0.5 |  | 59% / 65% | 7517 | follow_move->over (10-9 fit · 18-4 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->over (21-22 fit · 13-11 fwd); money_moving->over (15-18 fit · 16-11 fwd); pin_value->over (12-11 fit · 8-6 fwd); pin_move->over (14-13 fit · 21-3 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | total | under | -11.3 | 6-1 | 36.5 (-115) | 36.5 |  | 36.5 ($3,000) |  |  | 15% / 23% | 4054 | money_delta->under (4-7 fit · 4-7 fwd); pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | total | under | -11.4 | 9-1 | 42.5 (-104) | 43.5 | 1 | 42.5 ($10,000) |  | over 77% | 23% / 39% | 18745 | money_delta->under (4-7 fit · 4-7 fwd); follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_ratio->under (3-1 fit · 1-0 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_move->under (14-13 fit · 21-3 fwd); pin_rlm->under (3-1 fit · 1-0 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | total | under | -15.1 | 2-1 | 51.5 (-108) | 51.5 |  | 51.5 ($5,000) |  |  | 27% / 28% | 3857 | money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | total | under | -19.2 | 3-1 | 40.5 (-105) | 40.5 |  | 40.5 ($3,000) |  |  | 25% / 30% | 3599 | pre_move->under (1-2 fit · 0-0 fwd); money_level->over (23-19 fit · 15-13 fwd); sharp_gap->under (21-22 fit · 13-11 fwd); money_moving->under (15-18 fit · 16-11 fwd) |
| Sun 16:05 | Miami Dolphins @ Denver Broncos | spread | home | -19.7 | 6-0 | -16.5 (-114) | -15.5 | 1 | -17 ($20,000) | +0.5 |  | 65% / 80% | 4054 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Green Bay Packers @ New Orleans Saints | total | under | -20.5 | 6-1 | 43.5 (-110) | 44.5 | 1 | 43 ($3,000) | -0.5 | over 66% | 34% / 34% | 6578 | follow_move->under (10-9 fit · 18-4 fwd); rlm->under (4-5 fit · 10-3 fwd); rlm_quiet->under (3-4 fit · 10-3 fwd); money_level->over (23-19 fit · 15-13 fwd); money_moving->under (15-18 fit · 16-11 fwd); pin_value->under (12-11 fit · 8-6 fwd); pin_move->under (14-13 fit · 21-3 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | spread | home | -20.8 | 10-1 | 4.5 (-114) | 5.5 | 1 | 4 ($20,000) | +0.5 | away 77% | 23% / 47% | 7098 | money_delta->home (3-14 fit · 3-4 fwd); follow_move->home (16-21 fit · 8-17-1 fwd); rlm->home (1-11 fit · 3-10-1 fwd); rlm_ratio->home (0-6 fit · 0-3 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); consensus_gap->home (5-3 fit · 1-2-1 fwd); pin_value->home (16-3 fit · 6-4 fwd); pin_move->home (8-10 fit · 5-15 fwd); pin_rlm->home (0-2 fit · 0-3 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | spread | away | -41.2 | 6-0 | 3 (-115) | 3.5 | 0.5 | 3 ($20,000) |  |  | 57% / 71% | 7340 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); consensus_gap->away (5-3 fit · 1-2-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 13:00 | Detroit Lions @ Atlanta Falcons | spread | away | -44.6 | 5-0 | -5.5 (-110) | -4.5 | 1 | -5.5 ($10,000) |  |  | 87% / 92% | 7517 | follow_move->away (16-21 fit · 8-17-1 fwd); money_level->away (25-17 fit · 13-13-1 fwd); sharp_gap->away (17-25 fit · 10-13-1 fwd); money_moving->away (10-21 fit · 9-15-1 fwd); pin_move->away (8-10 fit · 5-15 fwd) |
| Sun 20:20 | Houston Texans @ Pittsburgh Steelers | spread | home | -44.6 | 5-0 | 2.5 (-108) | 3 | 0.5 | 2.5 ($20,000) |  |  | 59% / 64% | 5220 | follow_move->home (16-21 fit · 8-17-1 fwd); money_level->home (25-17 fit · 13-13-1 fwd); sharp_gap->home (17-25 fit · 10-13-1 fwd); money_moving->home (10-21 fit · 9-15-1 fwd); pin_move->home (8-10 fit · 5-15 fwd) |
| Mon 20:15 | Dallas Cowboys @ Seattle Seahawks | moneyline | away | -65.1 | 6-1 | 265 (+265) | 265 |  | 241 ($10,000) |  |  | 12% / 38% | 3857 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_value->away (2-7 fit · 2-7 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Washington Commanders @ Tennessee Titans | moneyline | home | -79.4 | 10-1 | 190 (+190) | 240 | 5.1 | 181 ($10,000) |  | away 95% | 5% / 7% | 7098 | money_delta->home (4-5 fit · 3-3 fwd); follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_ratio->home (3-7 fit · 0-5 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd); pin_move->home (15-11 fit · 7-16 fwd); pin_rlm->home (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Los Angeles Chargers @ Tampa Bay Buccaneers | moneyline | away | -81.2 | 9-1 | 260 (+260) | 280 | 1.6 | 250 ($5,000) |  | home 93% | 7% / 9% | 3599 | follow_move->away (17-18 fit · 8-17 fwd); rlm->away (4-16 fit · 1-9 fwd); rlm_ratio->away (3-7 fit · 0-5 fwd); rlm_quiet->away (2-15 fit · 1-8 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Sun 13:00 | Jacksonville Jaguars @ Chicago Bears | moneyline | away | -81.2 | 9-1 | 130 (+130) | 154 | 4.2 | 145 ($10,000) |  | home 82% | 18% / 31% | 7340 | follow_move->away (17-18 fit · 8-17 fwd); rlm->away (4-16 fit · 1-9 fwd); rlm_ratio->away (3-7 fit · 0-5 fwd); rlm_quiet->away (2-15 fit · 1-8 fwd); money_level->home (35-7 fit · 21-7 fwd); sharp_gap->away (21-19 fit · 7-18 fwd); money_moving->away (14-19 fit · 14-12 fwd); consensus_gap->away (13-30 fit · 9-19 fwd); pin_move->away (15-11 fit · 7-16 fwd); pin_rlm->away (2-7 fit · 0-7 fwd) |
| Thu 20:15 | Kansas City Chiefs @ Los Angeles Rams | moneyline | home | -116.2 | 6-1 | 104 (+104) | 114 | 2.3 | 108 ($30,000) |  | away 79% | 21% / 22% | 18745 | follow_move->home (17-18 fit · 8-17 fwd); rlm->home (4-16 fit · 1-9 fwd); rlm_quiet->home (2-15 fit · 1-8 fwd); money_level->away (35-7 fit · 21-7 fwd); sharp_gap->home (21-19 fit · 7-18 fwd); money_moving->home (14-19 fit · 14-12 fwd); consensus_gap->home (13-30 fit · 9-19 fwd) |

