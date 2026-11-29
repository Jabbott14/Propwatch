# NFL board

Generated 2026-11-29 18:11 UTC. Upcoming games with a FanDuel line, grouped by how many signals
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
| PINNACLE moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | Pinnacle | 40.5 -> 38 | **+0.5** | 38.5 | 23% | 1.3 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ San Francisco 49ers | total | under | Pinnacle | 46.5 -> 41 | — | 40.5 | 25% | 1.2 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | Pinnacle | 153 -> -115 | **+1.8** | -120 | 27% | 1.67 | 5-10 fit · 0-4 fwd |
| PINNACLE moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | Pinnacle | 294 -> 250 | — | 260 | 3% | 1.33 | 5-10 fit · 0-4 fwd |
| FanDuel moved vs public | Las Vegas Raiders @ Cleveland Browns | total | under | FanDuel | 41.5 -> 38.5 | **+0.5** | 38.5 | 23% | 1.3 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Seattle Seahawks @ San Francisco 49ers | total | under | FanDuel | 46.5 -> 40.5 | — | 40.5 | 25% | 1.2 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Seattle Seahawks @ San Francisco 49ers | moneyline | away | FanDuel | 144 -> -120 | **+1.8** | -120 | 27% | 1.67 | 6-14 fit · 0-2 fwd |
| FanDuel moved vs public | Washington Commanders @ Arizona Cardinals | moneyline | home | FanDuel | 300 -> 260 | — | 260 | 3% | 1.33 | 6-14 fit · 0-2 fwd |
| line moved off the public (no ratio test) | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | FanDuel | -2.5 -> -3 | — | -3 | 38% | 1.11 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Las Vegas Raiders @ Cleveland Browns | spread | home | FanDuel | -5 -> -6.5 | — | -6.5 | 31% | 0.87 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Seattle Seahawks @ San Francisco 49ers | spread | away | FanDuel | 2 -> -1.5 | — | -1.5 | 37% | 1.14 | 9-32 fit · 10-5-1 fwd |
| line moved off the public (no ratio test) | Washington Commanders @ Arizona Cardinals | spread | home | FanDuel | 7 -> 6.5 | — | 6.5 | 17% | 0.94 | 9-32 fit · 10-5-1 fwd |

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
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | spread | away **SPLIT** | +67.5 | 5-4 | 6.5 (-120) | 5 | 1.5 | 6 ($100,000) | +0.5 | away 69% | 69% / 73% | 49856 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | moneyline | away **SPLIT** | +36.8 | 3-3 | -174 (-174) | -104 | 12.2 | -180 ($75,000) |  |  | 78% / 74% | 36492 | follow_move->away (17-18 fit · 6-8 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd) |

## C  weighted ROI 0 to +10%

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | moneyline | home **SPLIT** | +8.4 | 4-2 | -255 (-255) | -240 | 1.2 | -241 ($75,000) **retraced +1.5** |  |  | 81% / 58% | 49856 | follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->home (14-19 fit · 8-8 fwd); consensus_gap->away (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_away | over | +2 | 1-1 | 19.5 (-122) | 17.5 | 2 | 17.5 ($3,000) | +2 |  | 0% / 0% | 36492 | follow_move->over (9-7 fit · 6-2 fwd); pin_value->under (14-12 fit · 2-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_away | under | +2 | 1-1 | 20.5 (-120) | 21.5 | 1 | 21.5 ($3,000) | +1 |  | 0% / 0% | 67814 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_away | under | +2 | 1-1 | 15.5 (-100) | 17.5 | 2 | 17.5 ($3,000) | +2 |  | 0% / 0% | 49856 | follow_move->under (9-7 fit · 6-2 fwd); pin_value->over (14-12 fit · 2-8 fwd) |

## D  no weighted edge (agreement is all unproven or money-losing signals)

| kickoff (ET) | game | market | lean | wt ROI | raw | FD now | open | move | Pin | gap | public | tix / money (lean) | bets | calls |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | moneyline | home **SPLIT** | -5.6 | 4-3 | -174 (-174) | -148 | 3.8 | -168 ($30,000) |  |  | 68% / 57% | 17796 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->home (17-18 fit · 6-8 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | moneyline | away **SPLIT** | -10 | 8-2 | -120 (-120) | 144 | 13.7 | -115 ($75,000) **retraced +1.8** |  | home 73% | 27% / 45% | 67814 | money_delta->away (4-5 fit · 1-2 fwd); follow_move->away (17-18 fit · 6-8 fwd); rlm->away (4-16 fit · 1-2 fwd); rlm_ratio->away (3-7 fit · 0-1 fwd); money_level->home (35-7 fit · 10-7 fwd); sharp_gap->away (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->away (15-11 fit · 5-8 fwd); pin_rlm->away (2-7 fit · 0-3 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | total | under **SPLIT** | -10.3 | 9-2 | 40.5 (-110) | 46.5 | 6 | 41 ($20,000) | +0.5 | over 75% | 25% / 30% | 67814 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_ratio->under (3-1 fit · 0-0 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->over (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd); pin_rlm->under (3-1 fit · 0-0 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | total | under **SPLIT** | -24 | 3-3 | 36.5 (-114) | 35.5 | 1 | 36.5 ($20,000) |  |  | 28% / 30% | 36492 | money_delta->under (4-7 fit · 2-4 fwd); follow_move->over (10-9 fit · 12-2 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_move->over (14-13 fit · 15-2 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | spread | home **SPLIT** | -39.2 | 4-3 | 6.5 (-106) | 7 | 0.5 | 6.5 ($100,000) |  | away 83% | 17% / 16% | 48922 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | moneyline | home **SPLIT** | -81.2 | 8-2 | 260 (+260) | 300 | 2.8 | 250 ($75,000) |  | away 97% | 3% / 4% | 48922 | follow_move->home (17-18 fit · 6-8 fwd); rlm->home (4-16 fit · 1-2 fwd); rlm_ratio->home (3-7 fit · 0-1 fwd); rlm_quiet->home (2-15 fit · 1-2 fwd); money_level->away (35-7 fit · 10-7 fwd); sharp_gap->home (21-19 fit · 4-12 fwd); money_moving->away (14-19 fit · 8-8 fwd); consensus_gap->home (13-30 fit · 6-11 fwd); pin_move->home (15-11 fit · 5-8 fwd); pin_rlm->home (2-7 fit · 0-3 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | spread | away **SPLIT** | -163.8 | 7-2 | -1.5 (-108) | 2 | 3.5 | -1 ($100,000) | -0.5 | home 63% | 37% / 42% | 67814 | money_delta->away (3-14 fit · 2-0 fwd); follow_move->away (16-21 fit · 6-9-1 fwd); rlm->away (1-11 fit · 3-2-1 fwd); rlm_quiet->away (1-9 fit · 3-2-1 fwd); money_level->home (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); pin_value->home (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | total | under | -3.3 | 9-1 | 38.5 (-120) | 41.5 | 3 | 38 ($20,000) | -0.5 | over 77% | 23% / 30% | 49856 | follow_move->under (10-9 fit · 12-2 fwd); rlm->under (4-5 fit · 6-1 fwd); rlm_ratio->under (3-1 fit · 0-0 fwd); rlm_quiet->under (3-4 fit · 6-1 fwd); money_level->over (23-19 fit · 8-9 fwd); sharp_gap->under (21-22 fit · 8-7 fwd); money_moving->under (15-18 fit · 8-8 fwd); pin_value->under (12-11 fit · 5-4 fwd); pin_move->under (14-13 fit · 15-2 fwd); pin_rlm->under (3-1 fit · 0-0 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | tt_home | over | -4.6 | 1-0 | 23.5 (-113) | 22.5 | 1 | 23.5 ($2,000) |  |  | 0% / 0% | 17796 | follow_move->over (9-10 fit · 5-4 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | total | over | -8.7 | 3-0 | 41.5 (-115) | 41.5 |  | 41.5 ($20,000) |  |  | 79% / 91% | 48922 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | total | over | -8.7 | 3-0 | 43.5 (-115) | 43.5 |  | 43.5 ($10,000) |  |  | 82% / 85% | 17796 | money_level->over (23-19 fit · 8-9 fwd); sharp_gap->over (21-22 fit · 8-7 fwd); money_moving->over (15-18 fit · 8-8 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | tt_home | under | -9.2 | 1-1 | 16.5 (-115) | 17.5 | 1 | 17.5 ($3,000) | +1 |  | 0% / 0% | 36492 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Washington Commanders @ Arizona Cardinals | tt_home | over | -9.2 | 1-1 | 17.5 (-100) | 16.5 | 1 | 16.5 ($3,000) | +1 |  | 0% / 0% | 48922 | follow_move->over (9-10 fit · 5-4 fwd); pin_value->under (17-12 fit · 4-6 fwd) |
| Sun 16:25 | Seattle Seahawks @ San Francisco 49ers | tt_home | under | -9.2 | 1-1 | 19.5 (+102) | 24.5 | 5 | 24.5 ($3,000) | +5 |  | 0% / 0% | 67814 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 20:20 | Las Vegas Raiders @ Cleveland Browns | tt_home | under | -9.2 | 1-1 | 21.5 (-108) | 23.5 | 2 | 23.5 ($3,000) | +2 |  | 0% / 0% | 49856 | follow_move->under (9-10 fit · 5-4 fwd); pin_value->over (17-12 fit · 4-6 fwd) |
| Sun 16:05 | New England Patriots @ Los Angeles Chargers | spread | away | -16.3 | 7-0 | -3 (-116) | 3.5 | 6.5 | -3.5 ($100,000) | +0.5 |  | 55% / 57% | 36492 | follow_move->away (16-21 fit · 6-9-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->away (17-25 fit · 8-8-1 fwd); money_moving->away (10-21 fit · 7-9-1 fwd); consensus_gap->away (5-3 fit · 0-2-1 fwd); pin_value->away (16-3 fit · 2-4 fwd); pin_move->away (8-10 fit · 3-7 fwd) |
| Mon 20:15 | Carolina Panthers @ Tampa Bay Buccaneers | spread | home | -108.6 | 7-1 | -3 (-110) | -2.5 | 0.5 | -3 ($50,000) |  | away 62% | 38% / 42% | 17796 | follow_move->home (16-21 fit · 6-9-1 fwd); rlm->home (1-11 fit · 3-2-1 fwd); rlm_quiet->home (1-9 fit · 3-2-1 fwd); money_level->away (25-17 fit · 3-12-1 fwd); sharp_gap->home (17-25 fit · 8-8-1 fwd); money_moving->home (10-21 fit · 7-9-1 fwd); consensus_gap->home (5-3 fit · 0-2-1 fwd); pin_move->home (8-10 fit · 3-7 fwd) |

