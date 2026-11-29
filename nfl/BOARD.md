# NFL board

Generated 2026-11-29 16:42 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | Pinnacle | 40.5 -> 38 | **+0.5** | 38.5 | 23% | 1.35 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | New Orleans Saints @ Cincinnati Bengals | spread | away | Pinnacle | 10 -> 9.5 | — | 9.5 | 12% | 1.33 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | New York Giants @ Indianapolis Colts | spread | home | Pinnacle | 6.5 -> 5 | — | 4.5 | 26% | 1.38 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | Pinnacle | 153 -> -120 | **+0.7** | -116 | 26% | 1.88 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | Pinnacle | 729 -> 652 | — | 700 | 3% | 1.33 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | Pinnacle | 294 -> 255 | **+0.6** | 260 | 3% | 1.33 | 5-10 fit · 0-4 fwd |
| FanDuel moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | FanDuel | 41.5 -> 38.5 | **+0.5** | 38.5 | 23% | 1.35 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | New Orleans Saints @ Cincinnati Bengals | spread | away | FanDuel | 10 -> 9.5 | — | 9.5 | 12% | 1.33 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | New York Giants @ Indianapolis Colts | spread | home | FanDuel | 7 -> 4.5 | — | 4.5 | 26% | 1.38 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | FanDuel | 144 -> -116 | **+0.7** | -116 | 26% | 1.88 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | FanDuel | 750 -> 700 | — | 700 | 3% | 1.33 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | FanDuel | 300 -> 260 | **+0.6** | 260 | 3% | 1.33 | 6-14 fit · 0-2 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Minnesota Vikings | spread | away | FanDuel | 7 -> 6.5 | — | 6.5 | 22% | 1.0 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Atlanta Falcons @ Minnesota Vikings | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 35% | 1.09 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Baltimore Ravens @ Houston Texans | moneyline | away | FanDuel | 265 -> 235 | — | 235 | 8% | 1.12 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 38% | 1.08 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Las Vegas Raiders @ Cleveland Browns | spread | home | FanDuel | -5 -> -6.5 | — | -6.5 | 30% | 0.97 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Cincinnati Bengals | total | under | FanDuel | 50.5 -> 48.5 | — | 48.5 | 34% | 0.91 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New Orleans Saints @ Cincinnati Bengals | moneyline | away | FanDuel | 430 -> 410 | — | 410 | 2% | 1.0 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Indianapolis Colts | total | under | FanDuel | 42.5 -> 41.5 | — | 41.5 | 22% | 1.09 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Giants @ Indianapolis Colts | moneyline | home | FanDuel | 265 -> 200 | — | 200 | 6% | 0.5 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | New York Jets @ Miami Dolphins | total | under | FanDuel | 41.5 -> 39.5 | — | 39.5 | 27% | 0.85 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Seattle Seahawks @ San Francisco 49ers | spread | away | FanDuel | 2 -> -1.5 | — | -1.5 | 36% | 1.17 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Seattle Seahawks @ San Francisco 49ers | total | under | FanDuel | 46.5 -> 41.5 | — | 41.5 | 24% | 1.17 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Tennessee Titans @ Jacksonville Jaguars | spread | away | FanDuel | 14 -> 13.5 | — | 13.5 | 17% | 1.0 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Arizona Cardinals | spread | home | FanDuel | 7 -> 6.5 | — | 6.5 | 17% | 0.88 | 9-32 fit · 10-5-1 fwd |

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
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | spread | away **SPLIT** | +67.5 | 5-4 | 6.5 (-120) | 5 | 1.5 | 6 ($60,000) | +0.5 | away 70% | 70% / 71% | 35850 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | moneyline | away **SPLIT** | +36.8 | 3-3 | -275 (-275) | -205 | 6 | -279 ($30,000) |  |  | 88% / 87% | 35240 | follow_move->away (17-18 fit · 6-8 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | moneyline | away **SPLIT** | +36.8 | 3-3 | -174 (-174) | -104 | 12.2 | -180 ($30,000) |  |  | 77% / 72% | 26803 | follow_move->away (17-18 fit · 6-8 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | moneyline | home **SPLIT** | +26.5 | 2-2 | -330 (-330) | -310 | 1.1 | -296 ($30,000) |  |  | 97% / 97% | 55828 | follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | moneyline | home **SPLIT** | +8.4 | 4-2 | -255 (-255) | -240 | 1.2 | -241 ($20,000) **retraced +1.5** |  |  | 80% / 57% | 35850 | follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | tt_home | over | +4.6 | 1-0 | 26.5 (-130) | 26.5 |  | 27.5 ($3,000) | -1 |  | 0% / 0% | 48881 | pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | tt_home | over | +4.6 | 1-0 | 30.5 (-115) | 30.5 |  | 31.5 ($3,000) | -1 |  | 0% / 0% | 45074 | pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | tt_away | under | +2.3 | 1-0 | 16.5 (+102) | 17.5 | 1 | 16.5 ($3,000) |  |  | 0% / 0% | 55828 | follow_move->under (9-7 fit · 6-2 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | tt_away | over | +2 | 1-1 | 20.5 (-106) | 19.5 | 1 | 19.5 ($3,000) | +1 |  | 0% / 0% | 48881 | follow_move->over (9-7 fit · 6-2 fwd); pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | tt_away | under | +2 | 1-1 | 23.5 (-113) | 24.5 | 1 | 24.5 ($3,000) | +1 |  | 0% / 0% | 53425 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_away | over | +2 | 1-1 | 19.5 (-122) | 17.5 | 2 | 17.5 ($3,000) | +2 |  | 0% / 0% | 26803 | follow_move->over (9-7 fit · 6-2 fwd); pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_away | under | +2 | 1-1 | 20.5 (-113) | 21.5 | 1 | 21.5 ($3,000) | +1 |  | 0% / 0% | 48189 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_away | under | +2 | 1-1 | 15.5 (-100) | 17.5 | 2 | 17.5 ($3,000) | +2 |  | 0% / 0% | 35850 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | tt_away | over | +0.3 | 1-0 | 19.5 (-113) | 19.5 |  | 20.5 ($3,000) | -1 |  | 0% / 0% | 55036 | pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | tt_away | under | +0.3 | 1-0 | 16.5 (-108) | 16.5 |  | 15.5 ($3,000) | -1 |  | 0% / 0% | 45074 | pin_value->under (14-12 fit · 2-8 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -5.6 | 4-3 | -174 (-174) | -148 | 3.8 | -168 ($30,000) |  |  | 68% / 58% | 15166 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | total | under **SPLIT** | -7.1 | 4-3 | 41.5 (-105) | 42.5 | 1 | 42 ($10,000) | +0.5 | over 78% | 22% / 24% | 53425 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_value->over (12-11 fit · 5-4 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | total | under **SPLIT** | -8.1 | 5-4 | 39.5 (-108) | 41.5 | 2 | 40 ($10,000) | +0.5 | over 73% | 27% / 23% | 35240 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_value->over (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | moneyline | away **SPLIT** | -10 | 8-2 | -116 (-116) | 144 | 12.7 | -120 ($30,000) |  | home 74% | 26% / 49% | 48189 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | total | under **SPLIT** | -16.1 | 6-2 | 48.5 (-115) | 50.5 | 2 | 48 ($5,000) | -0.5 | over 66% | 34% / 31% | 55036 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | total | under **SPLIT** | -24 | 3-3 | 36.5 (-114) | 35.5 | 1 | 36.5 ($10,000) |  |  | 27% / 28% | 26803 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->over (10-9 fit · 12-2 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_move->over (14-13 fit · 15-2 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | spread | home **SPLIT** | -39.2 | 4-3 | 6.5 (-106) | 7 | 0.5 | 6.5 ($60,000) |  | away 83% | 17% / 15% | 34245 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | spread | away **SPLIT** | -54 | 4-2 | 13.5 (-105) | 14 | 0.5 | 13.5 ($60,000) |  | home 83% | 17% / 17% | 45074 | follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | moneyline | home **SPLIT** | -81.2 | 8-2 | 260 (+260) | 300 | 2.8 | 255 ($30,000) |  | away 97% | 3% / 4% | 34245 | follow_move->home (17-18 fit · 6-8 fwd); rlm->home (4-16 fit · 1-2 fwd); rlm_ratio->home (3-7 fit · 0-1 fwd); rlm_quiet->home (2-15 fit · 1-2 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd); pin_rlm->home (2-7 fit · 0-3 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | moneyline | home **SPLIT** | -83.3 | 5-3 | 200 (+200) | 265 | 5.9 | 207 ($30,000) |  | away 94% | 6% / 3% | 53425 | follow_move->home (17-18 fit · 6-8 fwd); rlm->home (4-16 fit · 1-2 fwd); rlm_quiet->home (2-15 fit · 1-2 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | moneyline | away **SPLIT** | -91.9 | 6-2 | 235 (+235) | 265 | 2.4 | 244 ($30,000) |  | home 92% | 8% / 9% | 48881 | follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | spread | home **SPLIT** | -97.2 | 9-2 | 4.5 (-105) | 7 | 2.5 | 5 ($60,000) | -0.5 | away 74% | 26% / 36% | 53425 | money_delta->home (3-14 fit · 2-0 fwd); follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_ratio->home (0-6 fit · 0-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->home (8-10 fit · 3-7 fwd); pin_rlm->home (0-2 fit · 0-1 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | moneyline | away **SPLIT** | -104.1 | 6-2 | 410 (+410) | 430 | 0.9 | 382 ($30,000) |  | home 98% | 2% / 2% | 55036 | follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_value->away (2-7 fit · 2-4 fwd); pin_move->away (15-11 fit · 5-8 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | spread | away **SPLIT** | -142.6 | 5-2 | 6.5 (-105) | 7 | 0.5 | 7 ($60,000) | -0.5 | home 78% | 22% / 22% | 55828 | money_delta->away (3-14 fit · 2-0 fwd); follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | spread | away **SPLIT** | -163.8 | 7-2 | -1.5 (-105) | 2 | 3.5 | -1 ($60,000) | -0.5 | home 64% | 36% / 42% | 48189 | money_delta->away (3-14 fit · 2-0 fwd); follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | spread | home | -1.1 | 3-1 | -6.5 (-105) | -6.5 |  | -6.5 ($60,000) |  |  | 53% / 55% | 48881 | money_delta->away (3-14 fit · 2-0 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | total | under | -3.3 | 9-1 | 38.5 (-120) | 41.5 | 3 | 38 ($10,000) | -0.5 | over 77% | 23% / 31% | 35850 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_ratio->under (3-1 fit · 0-0 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd); pin_rlm->under (3-1 fit · 0-0 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | tt_home | over | -4.6 | 1-0 | 23.5 (-113) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 15166 | follow_move->over (9-10 fit · 5-4 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | total | over | -8.7 | 3-0 | 41.5 (-115) | 41.5 |  | 41.5 ($10,000) |  |  | 79% / 91% | 34245 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | total | over | -8.7 | 3-0 | 43.5 (-115) | 43.5 |  | 43.5 ($10,000) |  |  | 82% / 85% | 15166 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Sun 13:00 | Baltimore Ravens @ Houston Texans | total | over | -9 | 5-0 | 47.5 (-105) | 46.5 | 1 | 47.5 ($10,000) |  |  | 69% / 79% | 48881 | follow_move->over (10-9 fit · 12-2 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd); pin_move->over (14-13 fit · 15-2 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | tt_home | under | -9.2 | 1-1 | 29.5 (-111) | 30.5 | 1 | 30.5 ($3,000) | +1 |  | 0% / 0% | 55036 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | tt_home | under | -9.2 | 1-1 | 16.5 (-113) | 18.5 | 2 | 17.5 ($3,000) | +1 |  | 0% / 0% | 35240 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 13:00 | New York Giants @ Indianapolis Colts | tt_home | over | -9.2 | 1-1 | 18.5 (-111) | 16.5 | 2 | 16.5 ($3,000) | +2 |  | 0% / 0% | 53425 | follow_move->over (9-10 fit · 5-4 fwd); pin_value->under (17-12 fit · 4-6 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_home | under | -9.2 | 1-1 | 16.5 (-115) | 17.5 | 1 | 17.5 ($3,000) | +1 |  | 0% / 0% | 26803 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | tt_home | over | -9.2 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($3,000) | +1 |  | 0% / 0% | 34245 | follow_move->over (9-10 fit · 5-4 fwd); pin_value->under (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_home | under | -9.2 | 1-1 | 20.5 (-128) | 24.5 | 4 | 24.5 ($3,000) | +4 |  | 0% / 0% | 48189 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_home | under | -9.2 | 1-1 | 21.5 (-108) | 23.5 | 2 | 23.5 ($3,000) | +2 |  | 0% / 0% | 35850 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | spread | away | -16.3 | 7-0 | -3 (-116) | 3.5 | 6.5 | -3.5 ($60,000) | +0.5 |  | 55% / 59% | 26803 | follow_move->away (16-21 fit · 6-9-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | total | under | -19.9 | 2-1 | 47.5 (-114) | 47.5 |  | 47.5 ($10,000) **retraced +2.5** |  |  | 23% / 23% | 45074 | money_delta->under (4-7 fit · 2-4 fwd); money_level->over (23-19 fit · 8-9 fwd); money_moving->under (15-18 fit · 8-8 fwd) |
| Sun 13:00 | Atlanta Falcons @ Minnesota Vikings | total | under | -23.2 | 5-1 | 41.5 (-110) | 42.5 | 1 | 41.5 ($10,000) |  | over 65% | 35% / 38% | 55828 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | total | under | -34.1 | 8-1 | 41.5 (-115) | 46.5 | 5 | 41 ($10,000) | -0.5 | over 76% | 24% / 28% | 48189 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd) |
| Sun 13:00 | New Orleans Saints @ Cincinnati Bengals | spread | away | -45.4 | 8-1 | 9.5 (-115) | 10 | 0.5 | 9.5 ($50,000) |  | home 88% | 12% / 16% | 55036 | follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_ratio->away (0-6 fit · 0-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_move->away (8-10 fit · 3-7 fwd); pin_rlm->away (0-2 fit · 0-1 fwd) |
| Sun 13:00 | New York Jets @ Miami Dolphins | spread | away | -69.5 | 5-1 | -6.5 (-105) | -4 | 2.5 | -6 ($60,000) | -0.5 |  | 50% / 51% | 35240 | follow_move->away (16-21 fit · 6-9-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 13:00 | Tennessee Titans @ Jacksonville Jaguars | moneyline | away | -97.7 | 10-1 | 700 (+700) | 750 | 0.6 | 652 ($30,000) |  | home 97% | 3% / 4% | 45074 | follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); rlm_quiet->away (2-15 fit · 1-2 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_value->away (2-7 fit · 2-4 fwd); pin_move->away (15-11 fit · 5-8 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | -108.6 | 7-1 | -3 (-110) | -2.5 | 0.5 | -3 ($50,000) |  | away 62% | 38% / 41% | 15166 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); consensus_gap->home (5-3 fit · 0-2-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |

