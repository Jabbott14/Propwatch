# NFL board

Generated 2026-11-29 06:16 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Baltimore Ravens @ Houston Texans | moneyline | away | Pinnacle | 253 -> 249 | **+0.5** | 245 | 7% | 1.29 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | Pinnacle | 40.5 -> 39 | **+1.5** | 38.5 | 22% | 1.23 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | New Orleans Saints @ Cincinnati Bengals | moneyline | away | Pinnacle | 421 -> 417 | **+0.6** | 440 | 2% | 1.5 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ San Francisco 49ers | spread | away | Pinnacle | 3 -> -1 | — | -1.5 | 35% | 1.23 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | Pinnacle | 153 -> -120 | — | -118 | 18% | 2.17 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | Pinnacle | 729 -> 652 | — | 660 | 3% | 1.33 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | Pinnacle | 294 -> 247 | — | 260 | 3% | 2.0 | 5-10 fit · 0-4 fwd |
| FanDuel moved vs public | Baltimore Ravens @ Houston Texans | moneyline | away | FanDuel | 265 -> 245 | **+0.5** | 245 | 7% | 1.29 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | FanDuel | 41.5 -> 38.5 | **+1.5** | 38.5 | 22% | 1.23 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Seattle Seahawks @ San Francisco 49ers | spread | away | FanDuel | 2 -> -1.5 | — | -1.5 | 35% | 1.23 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | FanDuel | 144 -> -118 | — | -118 | 18% | 2.17 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | FanDuel | 750 -> 660 | — | 660 | 3% | 1.33 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | FanDuel | 300 -> 260 | — | 260 | 3% | 2.0 | 6-14 fit · 0-2 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Minnesota Vikings | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 33% | 0.97 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 39% | 1.08 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Las Vegas Raiders @ Cleveland Browns | spread | home | FanDuel | -5 -> -5.5 | — | -5.5 | 29% | 0.93 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Cincinnati Bengals | spread | away | FanDuel | 10 -> 9.5 | — | 9.5 | 11% | 1.18 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Cincinnati Bengals | total | under | FanDuel | 50.5 -> 48.5 | — | 48.5 | 37% | 0.68 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Indianapolis Colts | spread | home | FanDuel | 7 -> 5.5 | — | 5.5 | 26% | 0.85 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Indianapolis Colts | moneyline | home | FanDuel | 265 -> 205 | — | 205 | 5% | 0.8 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Miami Dolphins | total | under | FanDuel | 41.5 -> 40.5 | — | 40.5 | 28% | 0.89 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Seattle Seahawks @ San Francisco 49ers | total | under | FanDuel | 46.5 -> 41.5 | — | 41.5 | 21% | 1.1 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Arizona Cardinals | spread | home | FanDuel | 7 -> 6.5 | — | 6.5 | 16% | 1.0 | 9-32 fit · 10-5-1 fwd |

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
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | moneyline | away **SPLIT** | +36.8 | 3-3 | -172 (-172) | -104 | 11.8 | -183 ($30,000) |  |  | 75% / 62% | 15560 | follow_move->away (17-18 fit · 6-8 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | moneyline | home | +22.4 | 2-1 | -330 (-330) | -310 | 1.1 | -305 ($30,000) |  |  | 97% / 97% | 27035 | follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); consensus_gap->away (13-30 fit · 6-11 fwd) |

## B  weighted ROI +10% to +20%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | total | over **SPLIT** | +15.2 | 4-2 | 48.5 (-105) | 47.5 | 1 | 48.5 ($10,000) **retraced +1.5** |  |  | 75% / 76% | 21032 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->over (10-9 fit · 12-2 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_move->over (14-13 fit · 15-2 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | total | under **SPLIT** | +0.6 | 3-3 | 41.5 (-110) | 42.5 | 1 | 41.5 ($10,000) |  | over 67% | 33% / 32% | 27035 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | tt_home | over | +4.6 | 1-0 | 30.5 (-125) | 30.5 |  | 31.5 ($2,000) | -1 |  | 0% / 0% | 21032 | pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | tt_away | under | +2.3 | 1-0 | 16.5 (-100) | 17.5 | 1 | 16.5 ($2,000) |  |  | 0% / 0% | 27035 | follow_move->under (9-7 fit · 6-2 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | tt_away | over | +2 | 1-1 | 20.5 (-100) | 19.5 | 1 | 19.5 ($2,000) | +1 |  | 0% / 0% | 21704 | follow_move->over (9-7 fit · 6-2 fwd); pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | tt_away | under | +2 | 1-1 | 23.5 (-113) | 24.5 | 1 | 24.5 ($2,000) | +1 |  | 0% / 0% | 23713 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_away | over | +2 | 1-1 | 19.5 (-113) | 17.5 | 2 | 17.5 ($2,000) | +2 |  | 0% / 0% | 15560 | follow_move->over (9-7 fit · 6-2 fwd); pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_away | under | +2 | 1-1 | 20.5 (-108) | 21.5 | 1 | 21.5 ($2,000) | +1 |  | 0% / 0% | 26086 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_away | under | +2 | 1-1 | 16.5 (-120) | 17.5 | 1 | 17.5 ($2,000) | +1 |  | 0% / 0% | 20593 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | tt_away | over | +0.3 | 1-0 | 19.5 (-106) | 19.5 |  | 20.5 ($2,000) | -1 |  | 0% / 0% | 24743 | pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | tt_away | under | +0.3 | 1-0 | 16.5 (-100) | 16.5 |  | 15.5 ($2,000) | -1 |  | 0% / 0% | 21032 | pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | total | over | +0.2 | 5-1 | 47.5 (-105) | 46.5 | 1 | 47.5 ($10,000) |  |  | 65% / 76% | 21704 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->over (10-9 fit · 12-2 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_move->over (14-13 fit · 15-2 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | total | under **SPLIT** | -1.1 | 5-3 | 48.5 (-112) | 50.5 | 2 | 48 ($5,000) | -0.5 | over 63% | 37% / 25% | 24743 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | total | under **SPLIT** | -1.1 | 8-2 | 38.5 (-106) | 41.5 | 3 | 39 ($5,000) **retraced +1.5** | +0.5 | over 78% | 22% / 27% | 20593 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_ratio->under (3-1 fit · 0-0 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->over (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd); pin_rlm->under (3-1 fit · 0-0 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | total | under **SPLIT** | -10.3 | 6-3 | 40.5 (-120) | 41.5 | 1 | 40 ($10,000) | -0.5 | over 72% | 28% / 25% | 15762 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | total | under **SPLIT** | -10.4 | 3-2 | 42.5 (-120) | 42.5 |  | 42 ($10,000) | -0.5 |  | 24% / 28% | 23713 | money_delta->under (4-7 fit · 2-4 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | spread | home **SPLIT** | -14.3 | 5-3 | -5.5 (-115) | -5 | 0.5 | -6 ($50,000) | +0.5 | away 71% | 29% / 27% | 20593 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | spread | away **SPLIT** | -27.3 | 4-2 | 7 (-115) | 7 |  | 7 ($50,000) |  |  | 20% / 19% | 27035 | money_delta->away (3-14 fit · 2-0 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); book_lag->away (4-0 fit · 0-0 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | spread | away **SPLIT** | -31.2 | 3-2 | 14.5 (-120) | 14 | 0.5 | 14.5 ($50,000) |  |  | 15% / 17% | 21032 | follow_move->home (16-21 fit · 6-9-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | moneyline | away **SPLIT** | -35 | 4-3 | 146 (+146) | 126 | 3.8 | 147 ($30,000) |  |  | 32% / 41% | 11960 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | moneyline | away **SPLIT** | -38.8 | 9-2 | -118 (-118) | 144 | 13.2 | -120 ($50,000) |  | home 82% | 18% / 39% | 26086 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | moneyline | away **SPLIT** | -39.1 | 4-2 | 210 (+210) | 198 | 1.2 | 201 ($20,000) **retraced +2.1** |  |  | 21% / 49% | 20593 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | moneyline | home **SPLIT** | -53.3 | 4-3 | 220 (+220) | 172 | 5.5 | 206 ($30,000) |  |  | 12% / 17% | 15762 | follow_move->away (17-18 fit · 6-8 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_value->home (2-7 fit · 2-4 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | moneyline | away **SPLIT** | -65.1 | 5-2 | 440 (+440) | 430 |  | 417 ($20,000) |  |  | 2% / 3% | 24743 | pre_move->away (1-3 fit · 0-3 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_value->away (2-7 fit · 2-4 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | spread | home **SPLIT** | -66.1 | 5-3 | 5.5 (-114) | 7 | 1.5 | 5.5 ($50,000) |  | away 74% | 26% / 22% | 23713 | money_delta->home (3-14 fit · 2-0 fwd); follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | moneyline | away **SPLIT** | -77.1 | 7-2 | 245 (+245) | 265 | 1.7 | 249 ($30,000) |  | home 93% | 7% / 9% | 21704 | follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | spread | away **SPLIT** | -80.9 | 4-4 | 9.5 (-105) | 10 | 0.5 | 10.5 ($50,000) | -1 | home 89% | 11% / 13% | 24743 | follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | moneyline | home **SPLIT** | -83.3 | 5-3 | 205 (+205) | 265 | 5.4 | 220 ($30,000) |  | away 95% | 5% / 4% | 23713 | follow_move->home (17-18 fit · 6-8 fwd); rlm->home (4-16 fit · 1-2 fwd); rlm_quiet->home (2-15 fit · 1-2 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | spread | away **SPLIT** | -97.2 | 9-2 | -1.5 (-105) | 2 | 3.5 | -1 ($50,000) | -0.5 | home 65% | 35% / 43% | 26086 | money_delta->away (3-14 fit · 2-0 fwd); follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_ratio->away (0-6 fit · 0-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd); pin_rlm->away (0-2 fit · 0-1 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | moneyline | home **SPLIT** | -97.7 | 9-2 | 260 (+260) | 300 | 2.8 | 247 ($30,000) |  | away 97% | 3% / 6% | 17327 | follow_move->home (17-18 fit · 6-8 fwd); rlm->home (4-16 fit · 1-2 fwd); rlm_ratio->home (3-7 fit · 0-1 fwd); rlm_quiet->home (2-15 fit · 1-2 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_value->home (2-7 fit · 2-4 fwd); pin_move->home (15-11 fit · 5-8 fwd); pin_rlm->home (2-7 fit · 0-3 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | spread | home | -1.1 | 3-1 | -6.5 (-110) | -6.5 |  | -6.5 ($50,000) |  |  | 51% / 52% | 21704 | money_delta->away (3-14 fit · 2-0 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | tt_home | over | -4.6 | 1-0 | 27.5 (-100) | 26.5 | 1 | 27.5 ($2,000) |  |  | 0% / 0% | 21704 | follow_move->over (9-10 fit · 5-4 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | tt_home | over | -4.6 | 1-0 | 23.5 (-113) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 11960 | follow_move->over (9-10 fit · 5-4 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | total | over | -8.7 | 3-0 | 41.5 (-115) | 41.5 |  | 41.5 ($10,000) |  |  | 77% / 83% | 17327 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | total | over | -8.7 | 3-0 | 43.5 (-115) | 43.5 |  | 43.5 ($10,000) |  |  | 81% / 85% | 11960 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | tt_home | under | -9.2 | 1-1 | 29.5 (-104) | 30.5 | 1 | 30.5 ($2,000) | +1 |  | 0% / 0% | 24743 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | tt_home | under | -9.2 | 1-1 | 16.5 (-104) | 18.5 | 2 | 17.5 ($2,000) | +1 |  | 0% / 0% | 15762 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | tt_home | over | -9.2 | 1-1 | 17.5 (-111) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 23713 | follow_move->over (9-10 fit · 5-4 fwd); pin_value->under (17-12 fit · 4-6 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_home | under | -9.2 | 1-1 | 16.5 (-122) | 17.5 | 1 | 17.5 ($2,000) | +1 |  | 0% / 0% | 15560 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | tt_home | over | -9.2 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($2,000) | +1 |  | 0% / 0% | 17327 | follow_move->over (9-10 fit · 5-4 fwd); pin_value->under (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_home | under | -9.2 | 1-1 | 20.5 (-120) | 24.5 | 4 | 24.5 ($2,000) | +4 |  | 0% / 0% | 26086 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_home | under | -9.2 | 1-1 | 22.5 (-111) | 23.5 | 1 | 23.5 ($2,000) | +1 |  | 0% / 0% | 20593 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | spread | away | -16.3 | 7-0 | -3 (-115) | 3.5 | 6.5 | -3.5 ($50,000) | +0.5 |  | 58% / 62% | 15560 | follow_move->away (16-21 fit · 6-9-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | total | under | -24.3 | 3-1 | 35.5 (-110) | 35.5 |  | 35.5 ($10,000) |  |  | 17% / 18% | 15560 | money_delta->under (4-7 fit · 2-4 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | total | under | -34.1 | 8-1 | 41.5 (-110) | 46.5 | 5 | 41 ($10,000) | -0.5 | over 79% | 21% / 23% | 26086 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | spread | away | -61.4 | 4-1 | -5.5 (-114) | -4 | 1.5 | -5.5 ($50,000) |  |  | 45% / 48% | 15762 | follow_move->away (16-21 fit · 6-9-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | spread | home | -75.6 | 4-1 | 6.5 (-106) | 7 | 0.5 | 6.5 ($50,000) |  | away 84% | 16% / 16% | 17327 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | -81.2 | 9-1 | 660 (+660) | 750 | 1.4 | 652 ($20,000) |  | home 97% | 3% / 4% | 21032 | follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | -112 | 6-1 | -3 (-110) | -2.5 | 0.5 | -3 ($50,000) |  | away 61% | 39% / 42% | 11960 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |

